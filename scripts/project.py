"""Shared paths and theme output invariants."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ICONS = ROOT / "icons"
THEMES = ROOT / "themes"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def icon_ids(theme: dict) -> set[str]:
    """Collect active mappings including nested light and high-contrast overrides."""
    ids = set()
    for field, value in theme.items():
        if field == "iconDefinitions":
            continue
        if isinstance(value, dict):
            ids.update(icon_ids(value))
        elif isinstance(value, str):
            ids.add(value)
    return ids


def write_theme(name: str, theme: dict):
    definitions = theme["iconDefinitions"]
    used = icon_ids(theme)
    missing = used - definitions.keys()
    if missing:
        raise ValueError(f"{name} references unknown icons: {sorted(missing)}")
    # Filter only the output. The shared catalog also supplies the other themes.
    active = {k: v for k, v in definitions.items() if k in used}
    write_json(THEMES / f"{name}-icon-theme.json", {**theme, "iconDefinitions": active})
