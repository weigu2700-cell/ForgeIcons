"""Apply Forge overrides to the Material file mappings in precedence order."""

from normal_folders import configure as configure_normal_folders
from project import ROOT, read_json, write_theme
from render import LIGHT_NAMES
from rules import ENV_STAGES

# Normal's role icons sit alongside the framework artwork. Match both
# standalone names and compound suffixes without replacing named tool configs.
ROLE_ICONS = {
    "module": "module",
    "controller": "controller",
    "service": "service",
    "store": "store slice reducer",
    "route": "route routes router routing",
    "repository": "repository",
    "plugin": "plugin",
    "api": "api request",
    "hook": "hook composable",
    "dto": "dto types interface",
    "guard": "guard",
    "pipe": "pipe",
    "filter": "filter",
    "interceptor": "interceptor",
}
# Preserve the illustrated faces and cutouts on light backgrounds.
LIGHT_PALETTE = {
    "json": {"#FFCD59": "#B66A05", "#FFA93C": "#D8790C"},
    "yaml": {"#FF799B": "#C12E5F", "#FFB3C5": "#E55579"},
    "toml": {"#AC8BFF": "#7451C2", "#D0BAFF": "#885CD8"},
    "env": {"#24BB8D": "#08795E", "#64E1AF": "#0E9B73"},
    "settings": {"#6296E9": "#5179BF", "#A4D7FF": "#195EB0"},
    "xml": {"#F88257": "#C34927", "#FFBE89": "#D8702F"},
    "schema": {"#9374EA": "#623BB0", "#C7AEFF": "#9066DA"},
    "package": {"#95DC8E": "#52B678", "#46B97C": "#1A8650"},
    "lock": {"#9FAEC4": "#8392AA", "#CCD6E6": "#566A86"},
    "requirements": {"#FFCE4D": "#C38200", "#549FE4": "#307BC5"},
    "pyproject": {"#FFCE4D": "#C38200", "#529FE6": "#307BC5"},
    "route": {"#74E6CC": "#10947E", "#22B89C": "#116E63", "#38D5B1": "#087D66"},
    "service": {"#FFCF52": "#ED960E", "#FF9B32": "#D56115"},
    "spec": {"#A1DFEF": "#588FAE", "#14BDA3": "#008675"},
    "api": {"#47D1BE": "#078979", "#A6EBDD": "#09675D"},
    "hook": {"#81E1F2": "#109BB2", "#36BDD4": "#007A94"},
    "controller": {"#74D7FF": "#179CD7", "#438EF5": "#2668CE"},
    "guard": {"#43CA8E": "#199664", "#18A374": "#087348"},
    "filter": {"#FFABC2": "#EF729C", "#EA78A4": "#BD3876"},
}


def set_language(normal, definitions, field, alias, icon):
    """Keep Material's secondary aliases while replacing a language's artwork."""
    previous = normal[field].get(alias)
    shared_ids = {"typescript", "javascript", "json", "python-misc"}
    if previous and field != "fileNames" and previous not in shared_ids:
        normal["iconDefinitions"][previous] = definitions[icon]
    normal[field][alias] = icon
    for variant in ("light", "highContrast"):
        normal[variant].get(field, {}).pop(alias, None)
    if icon in LIGHT_NAMES:
        light = icon + "-light"
        normal["light"].setdefault(field, {})[alias] = light
        normal["iconDefinitions"][light] = definitions[light]


def apply_languages(normal, definitions, files):
    for mapping in (normal, normal["light"], normal["highContrast"]):
        for field in ("folder", "rootFolder"):
            mapping[field] = "folder-blue"
        for field in ("folderExpanded", "rootFolderExpanded"):
            mapping[field] = "folder-blue-open"
    normal["iconDefinitions"].update(
        {icon: definitions[icon] for icon in ("folder-blue", "folder-blue-open")}
    )
    # Keep Material's full set of Docker aliases, including Compose overrides.
    normal["iconDefinitions"]["docker"] = definitions["file-docker"]
    normal["iconDefinitions"]["docker-light"] = definitions["file-docker-light"]
    for field in ("fileNames", "fileExtensions", "languageIds"):
        for alias, icon in normal[field].items():
            if icon == "docker":
                normal["light"][field][alias] = "docker-light"
    # Keep Forge's language/framework artwork over Material's config coverage.
    forge_logos = set(
        (
            "typescript javascript declaration react react-ts vue vue-index html css scss "
            "less arkts dart flutter harmony shell python java kotlin swift go rust c cpp "
            "csharp graphql prisma nuxt next svelte astro angular tailwind uniapp django fastapi"
        ).split()
    )
    for name, _, _, exts, names, langs in files:
        if name not in forge_logos:
            continue
        icon = "file-" + name
        for field, aliases in (
            ("fileExtensions", exts),
            ("fileNames", names),
            ("languageIds", langs),
        ):
            for alias in aliases.split():
                set_language(normal, definitions, field, alias.lower(), icon)
        normal["iconDefinitions"][icon] = definitions[icon]
    # Material also assigns the Rust mark to .ron outside Forge's aliases.
    for field in ("fileNames", "fileExtensions", "languageIds"):
        for alias, icon in normal[field].items():
            if icon == "rust":
                normal["light"].setdefault(field, {})[alias] = "file-rust-light"
    # Material also uses these IDs on more specific aliases. Anchor both to the
    # original logos explicitly (e.g. its ArkTS aliases can share the TS ID).
    for name in ("typescript", "javascript"):
        normal["iconDefinitions"][name] = definitions["file-" + name]


def apply_configs(normal, base):
    normal["fileNames"][".env"] = "tune"
    for stage in ENV_STAGES:
        normal["fileNames"][".env." + stage] = "tune"
        normal["fileNames"][".env." + stage + ".local"] = "tune"
    # Reuse the full filename/extension/language coverage, including JSONC,
    # JSON5, staged dotenv files and YAML variants. Tool-specific matches win.
    config_icons = {
        "json": "json",
        "yaml": "yaml",
        "toml": "toml",
        "tune": "env",
        "settings": "settings",
        "xml": "xml",
        "lock": "lock",
        "json_schema": "schema",
        "tsconfig": "tsconfig",
        "jsconfig": "jsconfig",
    }
    for field in ("fileExtensions", "fileNames", "languageIds"):
        for alias, previous in normal[field].items():
            if previous in config_icons:
                normal[field][alias] = "normal-" + config_icons[previous]
                for variant in ("light", "highContrast"):
                    normal[variant].get(field, {}).pop(alias, None)
    normal["languageIds"]["dotenv"] = "normal-env"
    normal["fileNames"].update(
        {
            ".envrc": "normal-env",
            "package.json": "normal-package",
            "package-lock.json": "normal-lock",
            "pyproject.toml": "normal-pyproject",
            "tsconfig.base.jsonc": "normal-tsconfig",
            "tsconfig.jsonc": "normal-tsconfig",
            "jsconfig.jsonc": "normal-jsconfig",
            "pipfile": "normal-pyproject",
        }
    )
    for alias, icon in base["fileNames"].items():
        if icon == "file-python-deps":
            normal["fileNames"][alias] = "normal-requirements"
    normal["languageIds"]["pip-requirements"] = "normal-requirements"


def apply_roles(normal):
    source_extensions = ("ts", "mts", "cts", "js", "mjs", "cjs")
    for icon, roles in ROLE_ICONS.items():
        extensions = source_extensions
        if icon in ("store", "service", "route", "hook"):
            extensions += ("tsx", "jsx")
        for role in roles.split():
            for ext in extensions:
                alias = f"{role}.{ext}"
                normal["fileNames"][alias] = "normal-" + icon
                normal["fileExtensions"][alias] = "normal-" + icon

    for suffix, icon in {
        "middleware": "routing",
        "resolver": "graphql",
        "migration": "database",
        "schema": "normal-schema",
    }.items():
        for ext in source_extensions:
            normal["fileExtensions"][f"{suffix}.{ext}"] = icon

    for suffix, icon in normal["fileExtensions"].items():
        if icon in ("test-ts", "test-js", "test-jsx"):
            normal["fileExtensions"][suffix] = "normal-spec"

    # Parent-aware extensions tie with compound suffixes in VS Code's CSS.
    # Explicitly retain tests and declarations in hook and plugin directories.
    for directory, icon in [("hooks", "hook"), ("composables", "hook"), ("plugins", "plugin")]:
        for ext in ("ts", "js"):
            normal["fileExtensions"][f"{directory}/{ext}"] = "normal-" + icon
            for suffix in ("test", "spec", "e2e-spec"):
                normal["fileExtensions"][f"{directory}/{suffix}.{ext}"] = "normal-spec"
        normal["fileExtensions"][f"{directory}/d.ts"] = "file-declaration"

    for icon, aliases in {
        "normal-page": "app/page.tsx app/page.jsx",
        "normal-layout": "app/layout.tsx app/layout.jsx",
        "file-next": "app/loading.tsx app/error.tsx app/not-found.tsx next.config.mts",
        "file-svelte": "+page.ts +page.server.ts +layout.ts +layout.server.ts +server.ts",
        "routing": "middleware.ts middleware.js",
        "nodejs": "entry-server.ts entry-server.tsx",
        "prisma": "prisma.config.mts prisma.config.cts",
        "drizzle": "drizzle-dev.config.ts drizzle-prod.config.ts",
        "vitest": "vitest.unit.config.ts vitest.integration.config.ts vitest.browser.config.ts vitest.config.e2e.ts vitest.e2e.config.ts",
        "playwright": "playwright.e2e.config.ts playwright.component.config.ts",
    }.items():
        for alias in aliases.split():
            normal["fileNames"][alias] = icon


def apply_contrast(normal):
    light_dir = ROOT / "assets/normal-light"
    light_dir.mkdir(exist_ok=True)
    for name, colors in LIGHT_PALETTE.items():
        artwork_svg = (ROOT / "assets/normal" / (name + ".svg")).read_text(encoding="utf-8")
        for original, replacement in colors.items():
            artwork_svg = artwork_svg.replace(original, replacement)
        (light_dir / (name + ".svg")).write_text(artwork_svg, encoding="utf-8")
        normal["iconDefinitions"][f"normal-{name}-light"] = {
            "iconPath": f"../assets/normal-light/{name}.svg"
        }
    for field in ("fileNames", "fileExtensions"):
        for alias, icon in normal[field].items():
            if icon.startswith("normal-") and icon[7:] in LIGHT_PALETTE:
                normal["light"][field][alias] = icon + "-light"


def write_normal(base, files):
    normal = read_json(ROOT / "assets/material-icon-theme/base-icon-theme.json")
    apply_languages(normal, base["iconDefinitions"], files)
    for path in sorted((ROOT / "assets/normal").glob("*.svg")):
        normal["iconDefinitions"]["normal-" + path.stem] = {
            "iconPath": "../assets/normal/" + path.name
        }
    apply_configs(normal, base)
    apply_roles(normal)
    apply_contrast(normal)
    configure_normal_folders(ROOT, normal)
    normal["hidesExplorerArrows"] = False
    write_theme("normal", normal)
