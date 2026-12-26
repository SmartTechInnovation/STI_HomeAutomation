#!/usr/bin/env python3
"""Check the cards of a descriptor: picture, script and block must fit (format 1, PROPOSED).

Usage: python3 check_card.py Descriptor.xml [folder of the cards]
The script is read as text, so names that it builds while running are not found.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SVG = "{http://www.w3.org/2000/svg}"
# A picture can only draw. Scripts, links, styles, animations and other files are not in these lists.
SVG_TAGS = {"svg", "g", "path", "rect", "circle", "ellipse", "line", "polyline", "polygon", "text", "tspan",
            "defs", "linearGradient", "radialGradient", "stop", "title"}
SVG_ATTRIBUTES = {"id", "viewBox", "width", "height", "x", "y", "x1", "y1", "x2", "y2", "cx", "cy", "r", "rx", "ry", "d",
                  "points", "transform", "fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin",
                  "stroke-dasharray", "opacity", "fill-opacity", "stroke-opacity", "fill-rule", "font-size",
                  "font-weight", "text-anchor", "offset", "stop-color", "stop-opacity", "gradientUnits"}
ACTIONS = {"move", "rotate", "progress", "color", "text", "show", "dim", "blink", "line", "label", "clear"}


def check_picture(path):
    problems, parts = [], set()
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as error:
        return [f"{path.name}: {error}"], parts
    if root.tag != f"{SVG}svg":
        return [f"{path.name} is not an SVG picture"], parts
    for node in root.iter():
        tag = str(node.tag).removeprefix(SVG)
        if tag not in SVG_TAGS:
            problems.append(f"{path.name}: <{tag}> is not allowed in a picture")
        for key, value in node.attrib.items():
            if key not in SVG_ATTRIBUTES:
                problems.append(f"{path.name}: the attribute {key} is not allowed in a picture")
            elif "url(" in value and not value.startswith("url(#"):
                problems.append(f"{path.name}: {key} must not load another file")
        name = node.get("id")
        if name in parts:
            problems.append(f"{path.name}: two parts have the name {name}")
        if name:
            parts.add(name)
    return problems, parts


def check_script(path, block, parts):
    code = re.sub(r"/\*.*?\*/|//[^\n]*", "", path.read_text(encoding="utf-8"), flags=re.S)
    names = [p.get("ShortName") for tag in ("Input", "Output") for p in block.iterfind(tag)]
    names += [s.get("Name") for s in block.iterfind("Setting")]
    commands = {c.get("Name") for c in block.iterfind("Command")}
    problems = [f"Two values of the block have the name {n}" for n in sorted({n for n in names if names.count(n) > 1})]
    if not re.search(r"\bfunction\s+update\s*\(", code):
        problems.append(f"{path.name} has no function update")
    for part, action in sorted(set(re.findall(r"\bpart\.(\w+)\.(\w+)", code))):
        if part not in parts:
            problems.append(f"{path.name}: the picture has no part {part}")
        if action not in ACTIONS:
            problems.append(f"{path.name}: a part cannot {action}")
    for name in sorted(set(re.findall(r"\bblock\.(\w+)", code)) - set(names)):
        problems.append(f"{path.name}: the block has no value {name}")
    tap = re.search(r"\bfunction\s+tap\s*\(.*", code, flags=re.S)
    for line in re.findall(r"\breturn\b([^;]*);", tap.group()) if tap else []:
        for command in re.findall(r'"(\w+)"', line):
            if command not in commands:
                problems.append(f"{path.name}: the block has no command {command}")
    return problems


def check(block, folder):
    view = block.find("View")
    picture, script = folder / view.get("Picture"), folder / view.get("Script")
    missing = [f"{f.name} is missing" for f in (picture, script) if not f.is_file()]
    if missing:
        return missing
    problems, parts = check_picture(picture)
    return problems + check_script(script, block, parts)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    source = Path(sys.argv[1])
    folder = Path(sys.argv[2]) if len(sys.argv) == 3 else source.parent
    blocks = [b for b in ET.parse(source).getroot().iterfind("Block") if b.find("View") is not None]
    found = [f"{b.get('Type')}: {p}" for b in blocks for p in check(b, folder)]
    print("\n".join(found) or f"OK: {len(blocks)} cards fit their blocks.")
    sys.exit(bool(found))
