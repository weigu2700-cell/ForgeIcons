"""Render the common SVG library and return only this build's definitions."""

import colorsys

import agent_and_backend_art as refresh_art
from catalog import BRAND_ART, SOLID_ART
from flat_icons import render as render_flat
from folder_design import render_folder
from project import ICONS, ROOT, read_json
from python_backend import ROLES as PYTHON_ROLES

LETTERING = read_json(ROOT / "scripts/lettering.json")
GLYPH_BOUNDS = read_json(ROOT / "scripts/glyph-bounds.json")
LIGHT_SWAPS = {
    "ai-agent": {"#A387EF": "#684CBF"},
    "docker": {"#fffdfa": "#101010"},
    "rust": {"#FFFFFF": "#000000"},
    "astro": {"#F4F5FA": "#000014", "#DCE3F0": "#150426"},
    "ruff": {"#D7FF64": "#526A00"},
    "pnpm": {"#A4ACB8": "#4E4E4E"},
    "nuxt": {"#7CBAAD": "#2F495E"},
}
LIGHT_NAMES = {"file-" + name for name in LIGHT_SWAPS}


def fit_glyph(body, bounds, box=(4, 4, 16, 16), max_scale=float("inf")):
    """将图形适配到指定安全区域内，保持均匀缩放和居中。

    参数：
        body: 图形 SVG 内容
        bounds: (x, y, w, h) 墨迹边界
        box: (bx, by, bw, bh) 目标安全区域
        max_scale: 最大缩放比例
    """
    x, y, w, h = bounds
    bx, by, bw, bh = box
    scale = min(bw / w, bh / h, max_scale)
    tx = bx + bw / 2 - (x + w / 2) * scale
    ty = by + bh / 2 - (y + h / 2) * scale
    return f'<g transform="translate({tx:.6f} {ty:.6f}) scale({scale:.8f})">{body}</g>'


def solid_symbol(art):
    """将 SOLID_ART 条目渲染为适配安全区域的填充图形。"""
    paths_html = "".join(f'<path d="{d}" fill="currentColor"/>' for d in art["paths"])
    return fit_glyph(paths_html, art["bounds"])


# 构建所有通用图形符号
SHAPES = {name: solid_symbol(art) for name, art in SOLID_ART.items()}


def svg(body):
    """包装为完整 SVG 文档。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="24" height="24" viewBox="0 0 24 24">' + body + "</svg>\n"
    )


def badge(name, color, symbol, artwork):
    """Prefer the dedicated renderer, falling back to filled glyphs."""
    if name.startswith("ai-") and name[3:] in refresh_art.ART:
        return refresh_art.file_glyph(refresh_art.ART[name[3:]], fit_glyph)
    if name.startswith("python-") and name[7:] in refresh_art.PYTHON_ROLES:
        return refresh_art.file_glyph(refresh_art.PYTHON_ROLES[name[7:]], fit_glyph)
    if name.startswith("python-") and name[7:] in PYTHON_ROLES:
        role = name[7:]
        motif, role_color, _ = PYTHON_ROLES[role]
        art = artwork[motif]
        body = "".join(f'<path d="{d}" fill="{role_color}"/>' for d in art["paths"])
        return (
            '<g data-role="file-glyph" data-safe-box="2 2 20 20">'
            + fit_glyph(body, art["bounds"], (2, 2, 20, 20))
            + "</g>"
        )
    flat = render_flat(name, fit_glyph)
    if flat is not None:
        return flat
    if name in BRAND_ART:
        art = BRAND_ART[name]
        paths = "".join(
            f'<path d="{d}" fill="{fill}"/>' for d, fill in zip(art["paths"], art["fills"])
        )
        glyph = fit_glyph(paths, art["bounds"])
        return (
            f'<rect x=".6" y=".6" width="22.8" height="22.8" rx="4.5" '
            f'fill="{art["color"]}"/>'
            f'<g data-role="file-glyph" data-safe-box="4 4 16 16">{glyph}</g>'
        )

    palette = {"json": "#F4BD32", "svg": "#F9AF25", "git": "#F77343"}
    if name in palette:
        color = palette[name]
    elif name not in ["default", "text", "lock", "editorconfig"]:
        # 根据原始 color 自动生成调整后的背景色，保证可读性
        r, g, b = (int(color[i : i + 2], 16) / 255 for i in (1, 3, 5))
        h, light, s = colorsys.rgb_to_hls(r, g, b)
        light = max(0.49, min(0.58, light))
        s = min(0.90, max(0.62, s * 1.6))
        color = "#" + "".join(f"{round(c * 255):02X}" for c in colorsys.hls_to_rgb(h, light, s))

    fg = "#382D19" if name in ("json", "svg") else "#FFFFFF"
    if name.startswith("business-"):
        glyph = solid_symbol(artwork[name.removeprefix("business-")])
    elif symbol in SHAPES:
        glyph = SHAPES[symbol]
    else:
        glyph = fit_glyph(LETTERING[symbol], GLYPH_BOUNDS[symbol], max_scale=1.05)
    return (
        f'<rect x=".6" y=".6" width="22.8" height="22.8" rx="4.5" fill="{color}"/>'
        f'<g data-role="file-glyph" data-safe-box="4 4 16 16" color="{fg}">{glyph}</g>'
    )


def render_icons(files, folders, artwork):
    ICONS.mkdir(exist_ok=True)
    images = {}
    for name, color, symbol, *_ in files:
        images["file-" + name] = svg(badge(name, color, symbol, artwork))
    variants = [
        (name, color, refresh_art.FOLDERS.get(name) or artwork[name])
        for name, color, _, _ in folders
    ]
    for name, color in [("blue", "#70A8D8"), ("yellow", "#D9B76E")]:
        variants.extend([(name, color, None), ("root-" + name, color, artwork["root-" + name])])
    for name, color, art in variants:
        for opened in (False, True):
            key = "folder-" + name + ("-open" if opened else "")
            images[key] = svg(render_folder(color, art, opened))
    for name, swaps in LIGHT_SWAPS.items():
        content = images["file-" + name]
        for old, new in swaps.items():
            content = content.replace(old, new)
        images[f"file-{name}-light"] = content
    for key, content in images.items():
        (ICONS / f"{key}.svg").write_text(content, encoding="utf-8")
    return {
        key: {"iconPath": f"../icons/{key}.svg"}
        for key in sorted(images, key=lambda key: key + ".svg")
    }
