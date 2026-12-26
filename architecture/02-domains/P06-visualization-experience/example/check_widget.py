#!/usr/bin/env python3
"""Check a STIx widget against its block and its pictures (format 1, PROPOSED).

Usage: python3 check_widget.py Widget.xml Descriptor.xml BlockType
The structure is checked separately: xmllint --noout --schema widget.xsd Widget.xml
"""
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


def check_picture(path):
    problems, parts = [], set()
    if not path.is_file():
        return [f"{path.name} is missing"], parts
    for node in ET.parse(path).getroot().iter():
        tag = str(node.tag).removeprefix(SVG)
        if tag not in SVG_TAGS:
            problems.append(f"{path.name}: <{tag}> is not allowed in a picture")
        for key, value in node.attrib.items():
            if key not in SVG_ATTRIBUTES:
                problems.append(f"{path.name}: the attribute {key} is not allowed in a picture")
            elif "url(" in value and not value.startswith("url(#"):
                problems.append(f"{path.name}: {key} must not load another file")
        parts.add(node.get("id"))
    return problems, parts


def check(widget, block, folder):
    problems = []
    ports = {p.get("ShortName") for tag in ("Input", "Output") for p in block.iterfind(tag)}
    commands = {c.get("Name") for c in block.iterfind("Command")}
    script = widget.get("Script")
    if script and not (folder / script).is_file():
        problems.append(f"{script} is missing")
    for node in widget.find("Card").iter():
        if node.get("Port") and node.get("Port") not in ports:
            problems.append(f"{node.tag}: the block has no port {node.get('Port')}")
        if node.get("Command") and node.get("Command") not in commands:
            problems.append(f"{node.tag}: the block has no command {node.get('Command')}")
        if node.get("Port") and node.get("State"):
            problems.append(f"{node.tag}: use Port or State, not both")
        if node.get("Command") and node.get("Event"):
            problems.append(f"{node.tag}: use Command or Event, not both")
        if (node.get("State") or node.get("Event")) and not script:
            problems.append(f"{node.tag}: State and Event need a script")
        if node.tag == "Picture":
            found, parts = check_picture(folder / node.get("File"))
            problems += found
            for bind in node.iterfind("Bind"):
                if bind.get("Part") not in parts:
                    problems.append(f"{node.get('File')} has no part {bind.get('Part')}")
    return problems


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    path = Path(sys.argv[1])
    blocks = {b.get("Type"): b for b in ET.parse(sys.argv[2]).getroot().iterfind("Block")}
    if sys.argv[3] not in blocks:
        sys.exit(f"{sys.argv[2]} has no block {sys.argv[3]}")
    found = check(ET.parse(path).getroot(), blocks[sys.argv[3]], path.parent)
    print("\n".join(found) or "OK: the widget fits its block.")
    sys.exit(bool(found))
