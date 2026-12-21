#!/usr/bin/env python3
"""Package the files referenced by the extension and its documentation."""

import re
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

from project import ROOT, icon_ids, read_json

NOTICES = (
    "LICENSE",
    "THIRD-PARTY-NOTICES.txt",
    "LICENSE-APACHE-2.0.txt",
    "LICENSE-OFL-Barlow.txt",
    "LICENSE-devicon.txt",
    "LICENSE-OneDark-Pro.txt",
    "ICON-LICENSE-AUDIT.md",
    "assets/material-icon-theme/LICENSE.txt",
    "assets/material-icon-theme/SOURCE.json",
    "assets/sources.json",
)


def manifest(p):
    return (
        '<?xml version="1.0" encoding="utf-8"?>'
        '<PackageManifest Version="2.0.0" '
        'xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" '
        'xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">'
        "<Metadata>"
        f'<Identity Language="en-US" Id="{p["name"]}" Version="{p["version"]}" '
        f'Publisher="{p["publisher"]}"/>'
        f"<DisplayName>{escape(p['displayName'])}</DisplayName>"
        f'<Description xml:space="preserve">{escape(p["description"])}</Description>'
        f"<Icon>extension/{p['icon']}</Icon>"
        f"<Tags>{escape(','.join(p['keywords']))}</Tags>"
        f"<Categories>{escape(','.join(p['categories']))}</Categories>"
        "<GalleryFlags>Public</GalleryFlags>"
        "<Properties>"
        f'<Property Id="Microsoft.VisualStudio.Code.Engine" Value="{p["engines"]["vscode"]}"/>'
        '<Property Id="Microsoft.VisualStudio.Code.ExtensionDependencies" Value=""/>'
        '<Property Id="Microsoft.VisualStudio.Code.ExtensionPack" Value=""/>'
        '<Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="ui"/>'
        '<Property Id="Microsoft.VisualStudio.Code.LocalizedLanguages" Value=""/>'
        '<Property Id="Microsoft.VisualStudio.Code.EnabledApiProposals" Value=""/>'
        '<Property Id="Microsoft.VisualStudio.Code.ExecutesCode" Value="false"/>'
        "</Properties>"
        "<License>extension/LICENSE</License>"
        "</Metadata>"
        "<Installation>"
        '<InstallationTarget Id="Microsoft.VisualStudio.Code"/>'
        "</Installation>"
        "<Dependencies/>"
        "<Assets>"
        '<Asset Type="Microsoft.VisualStudio.Code.Manifest" '
        'Path="extension/package.json" Addressable="true"/>'
        '<Asset Type="Microsoft.VisualStudio.Services.Content.Details" '
        'Path="extension/README.md" Addressable="true"/>'
        '<Asset Type="Microsoft.VisualStudio.Services.Content.License" '
        'Path="extension/LICENSE" Addressable="true"/>'
        '<Asset Type="Microsoft.VisualStudio.Services.Icons.Default" '
        f'Path="extension/{p["icon"]}" Addressable="true"/>'
        "</Assets>"
        "</PackageManifest>"
    )


CONTENT_TYPES = (
    '<?xml version="1.0" encoding="utf-8"?>'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="json" ContentType="application/json"/>'
    '<Default Extension="svg" ContentType="image/svg+xml"/>'
    '<Default Extension="png" ContentType="image/png"/>'
    '<Default Extension="md" ContentType="text/markdown"/>'
    '<Default Extension="vsixmanifest" ContentType="text/xml"/>'
    '<Default Extension="txt" ContentType="text/plain"/>'
    '<Default Extension="" ContentType="text/plain"/>'
    "</Types>"
)


def relative_asset(path: Path) -> str:
    resolved = path.resolve()
    if not resolved.is_relative_to(ROOT) or not resolved.is_file():
        raise ValueError(f"Missing or unsafe package asset: {path}")
    return resolved.relative_to(ROOT).as_posix()


def preview_paths(markdown: str) -> set[str]:
    """Match local Markdown image links, including HTML picture variants."""
    return set(
        re.findall(
            r'(?:srcset="|src="|\()((?:assets/brand|previewIcon)/[\w.-]+\.(?:png|svg))(?="|\))',
            markdown,
        )
    )


def package_files(package: dict) -> list[str]:
    files = {"package.json", "README.md", "CONTRIBUTING.md", package["icon"], *NOTICES}
    files.update(preview_paths((ROOT / "README.md").read_text(encoding="utf-8")))
    for group in ("themes", "iconThemes"):
        for entry in package["contributes"][group]:
            path = ROOT / entry["path"]
            files.add(relative_asset(path))
            if group == "iconThemes":
                theme = read_json(path)
                for icon in icon_ids(theme):
                    asset = theme["iconDefinitions"][icon]["iconPath"]
                    files.add(relative_asset(path.parent / asset))
    return sorted({relative_asset(ROOT / name) for name in files})


def build_vsix(output: Path):
    package = read_json(ROOT / "package.json")
    files = package_files(package)

    # Explicit timestamps and modes prevent local metadata from changing the archive.
    def add(archive, name, data):
        item = zipfile.ZipInfo(name)
        item.create_system = 3
        item.external_attr = 0o100644 << 16
        archive.writestr(item, data, compress_type=zipfile.ZIP_DEFLATED)

    with zipfile.ZipFile(output, "w") as archive:
        add(archive, "extension.vsixmanifest", manifest(package))
        add(archive, "[Content_Types].xml", CONTENT_TYPES)
        for name in files:
            add(archive, "extension/" + name, (ROOT / name).read_bytes())


def main():
    package = read_json(ROOT / "package.json")
    output = ROOT.parent / f"{package['name']}-{package['version']}.vsix"
    build_vsix(output)
    print(output)


if __name__ == "__main__":
    main()
