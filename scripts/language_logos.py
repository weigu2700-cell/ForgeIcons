"""Embed reviewed upstream SVG artwork without changing paths or colors.

Only passive vector elements are retained. Editorial metadata is omitted;
original downloads, checksums, attribution and usage policies ship in source.
"""

import re
import xml.etree.ElementTree as ET

from project import ROOT

ALLOWED = {
    "svg",
    "g",
    "defs",
    "path",
    "ellipse",
    "rect",
    "circle",
    "polygon",
    "linearGradient",
    "radialGradient",
    "stop",
    "clipPath",
}


def artwork(name):
    root = ET.parse(ROOT / "assets" / "logos" / (name + ".svg")).getroot()
    # Inline upstream class-based fills so SVGs remain self-contained.
    rules = {}
    for style in root.iter():
        if style.tag.split("}")[-1] == "style":
            rules.update(re.findall(r"\.([\w-]+)\s*\{([^}]*)\}", style.text or ""))

    def clean(node):
        tag = node.tag.split("}")[-1]
        if tag not in ALLOWED:
            return None
        out = ET.Element(tag)
        for css_class in node.get("class", "").split():
            for declaration in rules.get(css_class, "").split(";"):
                if ":" in declaration:
                    key, value = declaration.split(":", 1)
                    if key.strip() in ("fill", "opacity", "fill-rule"):
                        out.set(key.strip(), value.strip())
        for key, value in node.attrib.items():
            local = key.split("}")[-1]
            if key.startswith("{") and local != "href":
                continue
            if local.startswith("on") or local in ("version", "space"):
                continue
            if local == "href" and not value.startswith("#"):
                raise ValueError("External SVG references are not allowed")
            if local == "id":
                value = name + "-" + value
            value = re.sub(r"url\(#([^)]*)\)", lambda m: "url(#" + name + "-" + m[1] + ")", value)
            if local == "href":
                value = "#" + name + "-" + value[1:]
            out.set(local, value)
        for child in node:
            result = clean(child)
            if result is not None:
                out.append(result)
        return out

    # Carry inherited paint rules, but use one 24x24 canvas and uniform scale.
    outer = ET.Element(
        "g", {k: v for k, v in root.attrib.items() if k in ("fill", "style", "fill-rule")}
    )
    for child in root:
        result = clean(child)
        if result is not None:
            outer.append(result)
    return ET.tostring(outer, encoding="unicode")
