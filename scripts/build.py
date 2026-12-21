#!/usr/bin/env python3
"""Build from source. Extension metadata is maintained directly in package.json."""

import generate_focus_theme
import generate_light_theme as daylight
from catalog import create_catalog
from normal_theme import write_normal
from preview import write_preview
from project import ROOT, THEMES
from render import render_icons
from rules import build_rules, write_variants


def main():
    THEMES.mkdir(exist_ok=True)
    files, folders, artwork = create_catalog()
    definitions = render_icons(files, folders, artwork)
    base = build_rules(files, folders, definitions)
    write_variants(base)
    write_normal(base, files)
    dark = generate_focus_theme.generate(ROOT)
    daylight.generate(ROOT, dark)
    daylight.generate(ROOT, dark, daylight.CLAUDE, daylight.CLAUDE_NAME, daylight.CLAUDE_FILE)
    write_preview(files)
    print(
        f"Built {len(definitions)} SVGs, "
        f"{len(base['fileExtensions'])} extensions, "
        f"{len(base['fileNames'])} filenames, "
        f"{len(base['folderNames'])} folder aliases."
    )


if __name__ == "__main__":
    main()
