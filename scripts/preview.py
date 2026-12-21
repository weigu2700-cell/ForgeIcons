"""Generate the searchable offline catalog."""

import html

from normal_folders import FOLDERS as NORMAL_FOLDERS
from project import ICONS, ROOT
from render import LIGHT_NAMES


def normal_folder_sample(key):
    folder = ROOT / "assets/normal-folders"
    dark = (folder / (key + ".svg")).read_text(encoding="utf-8")
    light = (folder / (key + "-light.svg")).read_text(encoding="utf-8")
    return f'<span class="dark-art">{dark}</span><span class="light-art">{light}</span>'


def write_preview(files):
    sections = []
    cards = []
    for name, (_, aliases, _) in NORMAL_FOLDERS.items():
        key = "folder-" + name
        cards.append(
            f'<article data-search="{html.escape(name + " " + aliases)}">'
            f'<div class="art">{normal_folder_sample(key)}</div>'
            f"<div><b>{html.escape(aliases.split()[0])}</b><p>{html.escape(aliases)}</p></div>"
            f'<div class="native">{normal_folder_sample(key + "-open")}</div></article>'
        )
    sections.append(
        "<h2>常用目录 · NORMAL · 收起 / 展开</h2><section>" + "".join(cards) + "</section>"
    )

    for title, rows, prefix in [
        ("文件与工具 · FILES", files, "file-"),
    ]:
        cards = []
        for row in rows:
            name = row[0]
            artwork = (ICONS / (prefix + name + ".svg")).read_text(encoding="utf-8")
            if prefix + name in LIGHT_NAMES:
                light_art = (ICONS / (prefix + name + "-light.svg")).read_text(encoding="utf-8")
                artwork = f'<span class="dark-art">{artwork}</span><span class="light-art">{light_art}</span>'
            aliases = " ".join(row[3:])
            cards.append(
                f'<article data-search="{html.escape(name + " " + aliases)}">'
                f'<div class="art">{artwork}</div>'
                f"<div><b>{html.escape(name)}</b>"
                f"<p>{html.escape(aliases or '其他文件')}</p></div>"
                f'<div class="native">{artwork}</div>'
                f"</article>"
            )
        sections.append("<h2>" + title + "</h2><section>" + "".join(cards) + "</section>")

    # 文件夹颜色变体对比
    folder_samples = "".join(
        '<div class="variant">'
        + (ICONS / ("folder-" + c + s + ".svg")).read_text(encoding="utf-8")
        + f"<span>{c} {'展开' if s else '收起'}</span>"
        "</div>"
        for c in ["blue", "yellow"]
        for s in ["", "-open"]
    )

    catalog = (
        '<!doctype html><html lang="zh-CN">'
        '<meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        "<title>Forge Icons — 图标目录</title>"
        "<style>"
        ":root{color-scheme:dark;--bg:#20242c;--fg:#dde4ed;--muted:#97a5b8;--line:#3a4350}"
        "*{box-sizing:border-box}"
        "body{margin:0;padding:48px 6vw;background:var(--bg);color:var(--fg);"
        "font:14px/1.5 -apple-system,BlinkMacSystemFont,sans-serif}"
        "body.light{color-scheme:light;--bg:#f6f7fa;--fg:#263549;--muted:#526177;--line:#d8dfe7}"
        "header{display:flex;justify-content:space-between;align-items:flex-start;gap:24px}"
        "h1{font-size:38px;letter-spacing:-1.5px;margin:6px 0}"
        "header p{color:var(--muted);max-width:650px}"
        ".eyebrow{font-size:11px;letter-spacing:3px;color:#83b6e9}"
        "button,input{font:inherit;background:transparent;color:inherit;"
        "border:1px solid var(--line);padding:10px 14px;border-radius:6px}"
        "input{width:100%;margin:22px 0}"
        "h2{font-size:12px;letter-spacing:2px;margin:30px 0 14px;color:var(--muted)}"
        "section{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));"
        "gap:1px;background:var(--line);border:1px solid var(--line)}"
        "article{display:flex;gap:14px;align-items:center;background:var(--bg);"
        "padding:16px;min-width:0}"
        "body.light .dark-art,body:not(.light) .light-art{display:none}"
        ".art svg{width:32px;height:32px}"
        ".native{margin-left:auto;flex-shrink:0}"
        ".native svg{width:16px;height:16px}"
        "article b{font-size:13px}"
        "article p{font-size:10px;color:var(--muted);margin:4px 0 0;max-width:205px;"
        "max-height:46px;overflow:auto;overflow-wrap:anywhere}"
        ".variants{display:flex;gap:28px;flex-wrap:wrap}"
        ".variant{display:flex;align-items:center;gap:10px}"
        ".variant svg{width:32px;height:32px}"
        ".variant span{color:var(--muted);font-size:12px}"
        "footer{margin-top:28px;color:var(--muted);font-size:12px}"
        "[hidden]{display:none!important}"
        "</style>"
        "<header>"
        '<div><div class="eyebrow">FORGE / ICON SYSTEM</div>'
        "<h1>Forge Icons</h1>"
        "<p>VS Code 文件、文件夹和开发工具图标"
        "<br>左侧 32px 预览，右侧为资源管理器中的 16px 实际尺寸。</p></div>"
        '<button id="mode">切换浅色 / 深色</button>'
        "</header>"
        '<div class="variants">' + folder_samples + "</div>"
        '<input id="search" placeholder="搜索图标、扩展名或目录，例如：components / tsx / routes">'
        + "".join(sections)
        + "<footer>文件名和目录名使用 VS Code 原生精确匹配，不支持通配符。"
        "在 scripts/file_types.py 和 scripts/folder_types.py 中扩充名称。图标均为独立 SVG 矢量路径。</footer>"
        "<script>"
        "document.querySelector('#mode').onclick=()=>document.body.classList.toggle('light');"
        "document.querySelector('#search').oninput=e=>{"
        "let q=e.target.value.toLowerCase();"
        "document.querySelectorAll('article').forEach(a=>a.hidden=!a.dataset.search.includes(q))"
        "}</script></html>"
    )

    (ROOT / "preview.html").write_text(catalog, encoding="utf-8")
