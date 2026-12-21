#!/usr/bin/env python3
"""验证资源引用完整性及 VS Code 匹配优先级。"""

import xml.etree.ElementTree as ET

from check_colors import check_colors
from project import ROOT, read_json

CASES = read_json(ROOT / "scripts/validation-cases.json")


def resolve(theme, filename):
    """Match exact names before suffixes and prefer the immediate parent."""
    directory, _, filename = filename.lower().rpartition("/")
    parent = directory.split("/")[-1]
    if parent and f"{parent}/{filename}" in theme["fileNames"]:
        return theme["fileNames"][f"{parent}/{filename}"]
    if filename in theme["fileNames"]:
        return theme["fileNames"][filename]
    parts = filename.split(".")
    for i in range(1, len(parts)):
        suffix = ".".join(parts[i:])
        if parent and f"{parent}/{suffix}" in theme["fileExtensions"]:
            return theme["fileExtensions"][f"{parent}/{suffix}"]
        if suffix in theme["fileExtensions"]:
            return theme["fileExtensions"][suffix]
    return theme["file"]


def check_variants():
    count = 0

    for variant in ["blue", "yellow"]:
        theme = read_json(ROOT / "themes" / f"{variant}-icon-theme.json")
        definitions = theme["iconDefinitions"]

        # ---- 验证 SVG 资源 ----
        for name, definition in definitions.items():
            asset = (ROOT / "themes" / definition["iconPath"]).resolve()
            assert asset.is_relative_to(ROOT), name

            svg = ET.parse(asset).getroot()
            assert svg.attrib["viewBox"] == "0 0 24 24", name
            assert not any(
                n.tag.split("}")[-1] in ["script", "text", "image", "foreignObject"]
                for n in svg.iter()
            ), name

        # ---- 验证别名引用 ----
        for field in [
            "fileNames",
            "fileExtensions",
            "languageIds",
            "folderNames",
            "folderNamesExpanded",
        ]:
            for alias, icon in theme[field].items():
                assert icon in definitions, (field, alias, icon)
                assert alias == alias.lower() and "*" not in alias, alias

        for field, aliases in theme["light"].items():
            for alias, icon in aliases.items():
                assert icon in definitions and icon.endswith("-light"), (field, alias)
        assert theme["light"]["fileNames"][".ruff.toml"] == "file-ruff-light"
        assert theme["light"]["fileExtensions"]["astro"] == "file-astro-light"

        # ---- 验证默认图标 ----
        for field in [
            "file",
            "folder",
            "folderExpanded",
            "rootFolder",
            "rootFolderExpanded",
        ]:
            assert theme[field] in definitions

        # ---- 代表性测试用例 ----
        cases = CASES["files"]

        for filename, expected in cases.items():
            result = resolve(theme, filename)
            assert result == "file-" + expected, (filename, result)
            count += 1

        # ---- 文件夹别名测试 ----
        folder_cases = CASES["folders"]

        for alias, expected in folder_cases.items():
            assert theme["folderNames"][alias.lower()] == "folder-" + expected
            assert theme["folderNamesExpanded"][alias.lower()] == "folder-" + expected + "-open"
            count += 1

        # Native parent-aware extension matching supplements common exact names.
        for directory, role in [
            ("services", "service"),
            ("repositories", "repository"),
            ("schemas", "schema"),
            ("routers", "router"),
            ("dependencies", "dependency"),
            ("workers", "task"),
        ]:
            assert theme["fileExtensions"][directory + "/py"] == "file-python-" + role
        assert theme["folderNames"][".venv"] == "folder-py-env"
        assert theme["folderNames"]["__pycache__"] == "folder-py-cache"
        assert theme["folderNames"]["repositories"] == "folder-py-repositories"

        # ---- 主题级默认值 ----
        assert theme["folder"] == "folder-" + variant
        assert theme["folderExpanded"] == "folder-" + variant + "-open"
        assert theme["hidesExplorerArrows"] is False

    return count


def check_normal():
    # Normal uses layered symbols for common directories and a plain blue fallback.
    normal = read_json(ROOT / "themes/normal-icon-theme.json")
    for mapping in (normal, normal["light"], normal["highContrast"]):
        for field in ("rootFolderNames", "rootFolderNamesExpanded"):
            assert not mapping.get(field), field
        assert mapping["folder"] == mapping["rootFolder"] == "folder-blue"
        assert mapping["folderExpanded"] == mapping["rootFolderExpanded"] == "folder-blue-open"
        for field in ("fileExtensions", "fileNames", "languageIds"):
            for alias, icon in mapping.get(field, {}).items():
                assert icon in normal["iconDefinitions"], (alias, icon)
    # Closed/open and dark/light variants must resolve to the same role, even
    # when the role also has a file icon. Keep root and unknown folders plain.
    folder_names = normal["folderNames"]
    for name, role in CASES["normalFolders"].items():
        assert folder_names[name] == "folder-" + role, name
    assert "unknown-directory" not in folder_names
    for light, mapping in ((False, normal), (True, normal["light"])):
        assert (
            mapping["folderNames"].keys()
            == mapping["folderNamesExpanded"].keys()
            == folder_names.keys()
        )
        for alias, key in folder_names.items():
            assert alias == alias.lower() and "*" not in alias, alias
            for field, suffix in (("folderNames", ""), ("folderNamesExpanded", "-open")):
                icon = key + suffix + ("-light" if light else "")
                assert mapping[field][alias] == icon, (field, alias, icon)
                definition = normal["iconDefinitions"][icon]
                assert definition["iconPath"] == f"../assets/normal-folders/{icon}.svg", icon
    for key in set(folder_names.values()):
        for suffix in ("", "-light"):
            closed, opened = [
                ET.parse(ROOT / "assets/normal-folders" / f"{key}{state}{suffix}.svg")
                for state in ("", "-open")
            ]
            assert closed.find(".//*[@data-role='folder-front']").get("d") != opened.find(
                ".//*[@data-role='folder-front']"
            ).get("d")
            assert ET.tostring(closed.find(".//*[@data-role='business-motif']")) == ET.tostring(
                opened.find(".//*[@data-role='business-motif']")
            )
    print(
        f"PASS: Normal has {len(set(folder_names.values()))} folder designs for {len(folder_names)} aliases in four states"
    )
    for icon, definition in normal["iconDefinitions"].items():
        asset = (ROOT / "themes" / definition["iconPath"]).resolve()
        assert asset.is_relative_to(ROOT) and asset.is_file(), icon
        svg = ET.parse(asset).getroot()
        assert not any(n.tag.split("}")[-1] in ("script", "foreignObject") for n in svg.iter()), (
            icon
        )

    # The generic YAML icon must never override Docker Compose on light surfaces.
    for variant in ("blue", "yellow", "normal"):
        data = read_json(ROOT / "themes" / f"{variant}-icon-theme.json")
        for field in ("fileNames", "fileExtensions", "languageIds"):
            for alias, icon in data[field].items():
                if icon in ("docker", "file-docker"):
                    light_icon = data["light"][field][alias]
                    assert data["iconDefinitions"][icon]["iconPath"] == "../icons/file-docker.svg"
                    assert (
                        data["iconDefinitions"][light_icon]["iconPath"]
                        == "../icons/file-docker-light.svg"
                    )

    for filename, expected in CASES["normalFiles"].items():
        result = resolve(normal, filename)
        assert result == expected, (filename, result, expected)
    assert normal["fileNames"]["app/page.tsx"] == "normal-page"
    assert normal["fileNames"]["app/layout.tsx"] == "normal-layout"
    for ext in ("json", "jsonc", "yaml", "yml", "toml", "env", "ini"):
        icon = normal["fileExtensions"][ext]
        assert normal["light"]["fileExtensions"][ext] == icon + "-light"
        assert normal["iconDefinitions"][icon]["iconPath"].startswith("../assets/normal/")
    python_svg = ET.parse(ROOT / "icons/file-python.svg").getroot()
    assert not any(node.tag.endswith(("Gradient", "filter")) for node in python_svg.iter())
    forge = read_json(ROOT / "themes/blue-icon-theme.json")
    for filename, original in CASES["originals"].items():
        icon = resolve(normal, filename)
        assert normal["iconDefinitions"][icon] == forge["iconDefinitions"]["file-" + original], (
            filename
        )
    assert normal["light"]["fileExtensions"]["astro"] == "file-astro-light"
    assert (
        normal["iconDefinitions"]["file-astro-light"]
        == forge["iconDefinitions"]["file-astro-light"]
    )
    print(
        "PASS: original Forge language/framework assets, Material configs and default blue folders"
    )


def main():
    if not __debug__:
        raise RuntimeError("Validation requires Python assertions. Run without -O.")
    package = read_json(ROOT / "package.json")
    assert "main" not in package and "activationEvents" not in package
    assert len(package["contributes"]["iconThemes"]) == 3
    assert any(t["id"] == "forge-icons-normal" for t in package["contributes"]["iconThemes"])

    count = check_variants()
    check_normal()
    check_colors(package)
    print(f"PASS: {count} Blue/Yellow matching checks plus Normal and color themes.")


if __name__ == "__main__":
    main()
