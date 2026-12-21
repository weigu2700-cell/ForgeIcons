"""File and folder associations shared by the Blue and Yellow variants."""

from project import ROOT, write_json, write_theme
from python_backend import associations as python_associations
from render import LIGHT_NAMES

ENV_STAGES = [
    "local",
    "development",
    "production",
    "test",
    "testing",
    "staging",
    "stage",
    "dev",
    "prod",
    "example",
    "sample",
    "template",
    "defaults",
    "preview",
    "ci",
    "uat",
    "sit",
]


def assign(target, keys, value):
    """将图标别名分配到目标映射表中，检测冲突。"""
    for key in keys.split():
        key = key.lower()
        if key in target and target[key] != value:
            raise ValueError("别名冲突: " + key)
        target[key] = value


def build_rules(files, folders, definitions):
    base = {
        "iconDefinitions": definitions,
        "file": "file-default",
        "hidesExplorerArrows": False,
        "fileExtensions": {},
        "fileNames": {},
        "languageIds": {},
        "folderNames": {},
        "folderNamesExpanded": {},
    }

    # 分配文件扩展名、精确文件名和语言 ID
    for name, _, _, exts, names, langs in files:
        for field, aliases in [
            ("fileExtensions", exts),
            ("fileNames", names),
            ("languageIds", langs),
        ]:
            assign(base[field], aliases, "file-" + name)

    # Exact Python names override generic Python / TOML icons; parent-aware suffixes
    # also cover arbitrary module names directly within backend role directories.
    python_names, python_suffixes = python_associations()
    base["fileNames"].update(python_names)
    base["fileExtensions"].update(python_suffixes)

    # 多阶段 .env 文件别名
    for stage in ENV_STAGES:
        base["fileNames"][".env." + stage] = "file-env"
        base["fileNames"][".env." + stage + ".local"] = "file-env"

    # 分配文件夹别名
    for name, _, _, aliases in folders:
        assign(base["folderNames"], aliases, "folder-" + name)
        assign(base["folderNamesExpanded"], aliases, "folder-" + name + "-open")

    # Native light overrides cover every exact name and extension, including configs.
    base["light"] = {
        field: {
            alias: icon + "-light" for alias, icon in base[field].items() if icon in LIGHT_NAMES
        }
        for field in ["fileNames", "fileExtensions", "languageIds"]
    }

    return base


def write_variants(base):
    for color in ["blue", "yellow"]:
        theme = dict(
            base,
            folder="folder-" + color,
            folderExpanded="folder-" + color + "-open",
            rootFolder="folder-root-" + color,
            rootFolderExpanded="folder-root-" + color + "-open",
        )
        write_theme(color, theme)
    excluded_keys = ["iconDefinitions", "hidesExplorerArrows", "file"]
    associations = {k: v for k, v in base.items() if k not in excluded_keys}
    write_json(ROOT / "associations.json", associations)
