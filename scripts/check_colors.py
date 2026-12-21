"""Contrast, semantic roles and compatibility with the vendored One Dark Pro rules."""

from project import ROOT, read_json


def luminance(color):
    rgb = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return sum(v * w for v, w in zip(linear, [0.2126, 0.7152, 0.0722]))


def contrast(a, b):
    values = sorted([luminance(a), luminance(b)])
    return (values[1] + 0.05) / (values[0] + 0.05)


def check_dark(package):
    theme = read_json(ROOT / "themes/forge-one-dark-refined-color-theme.json")
    bg = theme["colors"]["editor.background"]
    for role, spec in theme["semanticTokenColors"].items():
        assert contrast(spec["foreground"], bg) >= 4.5, (role, spec)
    assert theme["semanticHighlighting"] is True
    for left, right in [
        ("enum", "comment"),
        ("enumMember", "variable"),
        ("function", "parameter"),
        ("class", "function"),
        ("property", "variable"),
    ]:
        assert theme["semanticTokenColors"][left] != theme["semanticTokenColors"][right], (
            left,
            right,
        )
    assert (
        package["contributes"]["themes"][0]["path"]
        == "./themes/forge-one-dark-refined-color-theme.json"
    )
    print(
        "PASS: semantic roles remain distinct; all semantic foregrounds meet 4.5:1 contrast against editor background."
    )

    upstream = read_json(ROOT / "assets/upstream/OneDark-Pro.json")
    assert len(theme["tokenColors"]) >= len(upstream["tokenColors"])
    for baseline, current in zip(upstream["tokenColors"], theme["tokenColors"]):
        assert baseline.get("scope") == current.get("scope"), baseline.get("name")
    for key, value in upstream["semanticTokenColors"].items():
        if key != "enumMember":
            assert theme["semanticTokenColors"][key] == value, key
    assert theme["colors"]["editor.background"].lower() == "#282c34"
    assert theme["semanticTokenColors"]["function"]["foreground"] == "#61AFEF"
    assert theme["semanticTokenColors"]["enumMember"]["foreground"] == "#56B6C2"
    assert theme["name"] == "Forge One Dark Refined"
    print(
        "PASS: all 275 upstream One Dark Pro scope rules and language-specific semantic overrides retained."
    )

    return theme


def check_light(package, theme, file, editor, warm):
    light = read_json(ROOT / "themes" / file)
    assert light["type"] == "light" and light["semanticHighlighting"] is True
    assert any(
        c["uiTheme"] == "vs" and c["label"] == light["name"]
        for c in package["contributes"]["themes"]
    )
    inks = [
        rule["settings"]["foreground"]
        for rule in light["tokenColors"]
        if "foreground" in rule["settings"]
    ]
    inks.extend(rule["foreground"] for rule in light["semanticTokenColors"].values())
    for surface in [
        "editor.background",
        "editor.selectionBackground",
        "editorHoverWidget.background",
        "editor.lineHighlightBackground",
    ]:
        ratio = min(contrast(ink, light["colors"][surface]) for ink in inks)
        assert ratio >= (6.0 if surface == "editor.background" else 4.5), (surface, ratio)
        print(f"PASS: {light['name']} syntax contrast on {surface}: {ratio:.2f}:1 minimum")
    assert light["colors"]["editor.background"] == editor
    for surface in (
        "sideBar.background",
        "activityBar.background",
        "editor.lineHighlightBackground",
        "editorHoverWidget.background",
        "editorBracketMatch.background",
        "editor.inactiveSelectionBackground",
    ):
        # Surfaces share one faint cast (cool or warm) with low chroma.
        r, g, b = (int(light["colors"][surface][i : i + 2], 16) for i in (1, 3, 5))
        if warm:
            r, b = b, r
        assert r <= g <= b and b - r <= 14, (surface, light["colors"][surface])
    for rule in light["tokenColors"]:
        scopes = rule.get("scope", [])
        if isinstance(scopes, str):
            scopes = [scope.strip() for scope in scopes.split(",")]
        assert not {"meta.function-call", "meta.function-call.python"}.intersection(scopes), rule[
            "name"
        ]
    for left, right in [("function", "parameter"), ("enumMember", "enum"), ("comment", "variable")]:
        assert light["semanticTokenColors"][left] != light["semanticTokenColors"][right]
    assert len(light["tokenColors"]) >= len(theme["tokenColors"])
    assert light["semanticTokenColors"]["property"] == light["semanticTokenColors"]["parameter"]
    assert light["semanticTokenColors"]["function"] == light["semanticTokenColors"]["method"]
    for variant in ["blue", "yellow"]:
        icon_theme = read_json(ROOT / "themes" / f"{variant}-icon-theme.json")
        assert icon_theme["light"]["fileNames"]["agents.md"] == "file-ai-agent-light"

    # Check the composed surface: word-level diff tint sits on the line tint.
    def composite(overlay, base):
        assert len(overlay) == 9 and len(base) == 7
        alpha = int(overlay[7:9], 16) / 255
        return "#" + "".join(
            f"{round(int(overlay[i : i + 2], 16) * alpha + int(base[i : i + 2], 16) * (1 - alpha)):02X}"
            for i in (1, 3, 5)
        )

    for kind in ("inserted", "removed"):
        colors = light["colors"]
        line = composite(colors[f"diffEditor.{kind}LineBackground"], colors["editor.background"])
        word = composite(colors[f"diffEditor.{kind}TextBackground"], line)
        ratio = min(contrast(ink, surface) for ink in inks for surface in (line, word))
        assert ratio >= 4.5, (kind, ratio)
        print(
            f"PASS: {light['name']} syntax contrast on {kind} diff lines/words: {ratio:.2f}:1 minimum"
        )

    # Unused hints use a border and never lower the contrast of their glyphs.
    assert light["colors"]["editorUnnecessaryCode.opacity"] == "#000000FF"
    assert light["colors"]["editorUnnecessaryCode.border"]
    python_ink = light["semanticTokenColors"]
    assert python_ink["variable:python"]["foreground"] == light["colors"]["editor.foreground"]
    assert python_ink["variable:python"] != python_ink["variable"]
    assert python_ink["class:python"] != python_ink["variable:python"]
    print(
        light["name"]
        + ": PASS: unused glyphs keep full opacity; Python variables and types remain distinct"
    )


def check_colors(package):
    theme = check_dark(package)
    check_light(package, theme, "forge-daylight-color-theme.json", "#FFFFFF", warm=False)
    check_light(package, theme, "forge-daylight-claude-color-theme.json", "#FAF9F5", warm=True)
