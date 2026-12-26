#!/usr/bin/env python3
"""Check a STIx project or a device template against the descriptors of its types (format 1, PROPOSED).

Usage: python3 check_descriptors.py Project-or-Template.xml Descriptor.xml [Descriptor.xml ...]
"""
import re
import sys
import xml.etree.ElementTree as ET

ROLES = ("Platform", "Interface", "Protocol", "Device", "Partner", "Signal", "Block")
# Read by the common part of every device, so a device descriptor does not repeat them.
COMMON = {"Device": ("Label", "Enabled")}
FORMATS = {
    "Bool": r"true|false",
    "Int": r"-?\d+",
    "Float": r"-?\d+(\.\d+)?",
    "Date": r"\d{4}-\d\d-\d\d(T\d\d:\d\d:\d\d)?",
    "Time": r"([01]\d|2[0-3]):[0-5]\d:[0-5]\d",
}


def name(node):
    settings = node.find("Settings")
    label = settings.get("Label") if settings is not None else None
    return f"{node.tag} \"{label or node.get('Title')}\""


def value_problem(setting, value):
    data_type = setting.get("DataType")
    if not re.fullmatch(FORMATS.get(data_type, r"(?s).*"), value):
        return f"\"{value}\" is not {data_type}"
    options = [o.get("Value") for o in setting.iterfind("Option")]
    if options and value not in options:
        return f"\"{value}\" is not one of {', '.join(options)}"
    if data_type in ("Int", "Float"):
        if setting.get("Min") is not None and float(value) < float(setting.get("Min")):
            return f"{value} is below {setting.get('Min')}"
        if setting.get("Max") is not None and float(value) > float(setting.get("Max")):
            return f"{value} is above {setting.get('Max')}"
    return None


def load_types(descriptors):
    types, problems = {}, []
    for root in descriptors:
        for item in [*root, *root.iterfind("*/Signal")]:
            if item.get("Uuid") in types:
                problems.append(f"{item.get('Type')} and {types[item.get('Uuid')].get('Type')} have the same Uuid")
            types[item.get("Uuid")] = item
    for item in types.values():
        for setting in item.iterfind("Setting"):
            wrong = value_problem(setting, setting.get("Default")) if setting.get("Default") is not None else None
            if wrong:
                problems.append(f"{item.get('Type')}: the default of {setting.get('Name')} is wrong: {wrong}")
    return types, problems


def check(project, descriptors):
    types, problems = load_types(descriptors)
    unique = {}
    is_template = project.tag == "Template"

    def check_settings(node, kind, parent):
        settings = node.find("Settings")
        values = dict(settings.attrib) if settings is not None else {}
        known = {s.get("Name"): s for s in kind.iterfind("Setting")}
        for key, value in values.items():
            if is_template and (key in COMMON.get(node.tag, ()) or (key in known and known[key].get("Site") == "true")):
                problems.append(f"{name(node)}: {key} belongs to one site and must not be in a template")
                continue
            if key in COMMON.get(node.tag, ()):
                continue
            if key not in known:
                problems.append(f"{name(node)}: {kind.get('Type')} has no setting {key}")
                continue
            if known[key].get("Secret") == "true":
                problems.append(f"{name(node)}: {key} is secret and must not be in the project")
                continue
            wrong = value_problem(known[key], value)
            if wrong:
                problems.append(f"{name(node)}: {key}: {wrong}")
        for key, setting in known.items():
            if setting.get("Required") == "true" and key not in values:
                problems.append(f"{name(node)}: {key} is missing")
            scope = setting.get("Unique")
            value = values.get(key, setting.get("Default"))
            if scope and value is not None:
                place = (id(parent) if scope == "Parent" else None, scope, key, value)
                if place in unique:
                    problems.append(f"{name(unique[place])} and {name(node)} both use {key} {value}")
                unique.setdefault(place, node)

    def check_ports(block, kind):
        for tag in ("Input", "Output"):
            expected = [p.get("ShortName") for p in kind.iterfind(tag)]
            found = [p.get("ShortName") for p in block.iterfind(tag)]
            if expected != found:
                problems.append(f"{name(block)}: {tag} ports are {found}, but {kind.get('Type')} has {expected}")

    def walk(node, parent):
        if node.tag in ROLES:
            kind = types.get(node.get("Uuid"))
            if kind is None:
                problems.append(f"{name(node)}: unknown type {node.get('Type') or node.get('Uuid')}; its package is missing")
            elif kind.tag != node.tag:
                problems.append(f"{name(node)}: {kind.get('Type')} is a {kind.tag}, not a {node.tag}")
            else:
                for key in ("Type", "IoType", "DataType"):
                    allowed = kind.get(key, "").split() if key == "DataType" else [kind.get(key)]
                    if node.get(key) and node.get(key) not in allowed:
                        problems.append(f"{name(node)}: {key} is {node.get(key)}, but the descriptor says {kind.get(key)}")
                host = types.get(parent.get("Uuid")) if parent.tag in ROLES else None
                if kind.get("Needs") and host is not None and kind.get("Needs") not in (host.get("Provides") or "").split():
                    problems.append(f"{name(node)} needs {kind.get('Needs')}, but {name(parent)} does not provide it")
                if node.tag == "Signal" and not kind.get("Needs") and host is not None and kind not in list(host):
                    problems.append(f"{name(node)}: {host.get('Type')} has no signal {kind.get('Type')}")
                check_settings(node, kind, parent)
                if node.tag == "Block":
                    check_ports(node, kind)
        for child in node:
            if child.tag != "Settings":
                walk(child, node)

    walk(project, project)
    return problems


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    found = check(ET.parse(sys.argv[1]).getroot(), [ET.parse(p).getroot() for p in sys.argv[2:]])
    print("\n".join(found) or "OK: the file matches the descriptors of its types.")
    sys.exit(bool(found))
