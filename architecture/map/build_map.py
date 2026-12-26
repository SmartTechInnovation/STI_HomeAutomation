#!/usr/bin/env python3
"""Check the architecture documents and build the data for the interactive map.

Usage: python3 map/build_map.py
Reads the Markdown files, reports problems, and writes map/data.js.
Exit code 1 means that a link, an ID or a table is wrong, and data.js was not changed.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECS = ROOT.parent / "superpowers" / "specs"
PARTS = {
    "00-product": "product",
    "01-system-design": "system",
    "02-domains": "domains",
    "03-flows": "flows",
    "04-decisions": "decisions",
    "05-delivery": "delivery",
    "90-current-implementation": "current",
}
ARCH = {"CONFIRMED", "PROPOSED", "UNDECIDED", "INFERRED"}
DELIVERY = {"EXISTENT", "ÎN LUCRU", "URMEAZĂ", "VIITOR", "BLOCAT"}
problems = []


def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def table(text, first_header):
    """Return the rows of the first table whose first header cell matches."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("|") and cells(line)[0] == first_header:
            rows = []
            for row in lines[i + 2:]:
                if not row.startswith("|"):
                    break
                rows.append(cells(row))
            return rows
    return []


def section(text, title):
    m = re.search(rf"^## {re.escape(title)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m[1].strip() if m else ""


def plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[*`]", "", text).strip()


def title_of(text):
    m = re.search(r"^# (.+)$", text, re.M)
    return m[1].strip() if m else "Untitled"


def expand(text, prefix):
    """FR-001…FR-003 -> the three IDs."""
    out = []
    for m in re.finditer(rf"(?<![A-Z]){prefix}-(\d{{3}})(?:…{prefix}-(\d{{3}}))?", text):
        out += [f"{prefix}-{n:03}" for n in range(int(m[1]), int(m[2] or m[1]) + 1)]
    return out


def slug(heading):
    heading = re.sub(r"[`*]", "", heading).lower()
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", heading))


# --- Read the documents -----------------------------------------------------
files = sorted(p for p in ROOT.rglob("*.md") if "map" not in p.relative_to(ROOT).parts)
files += sorted(SPECS.glob("*.md"))
docs = {}
for path in files:
    text = path.read_text(encoding="utf-8")
    if path.is_relative_to(ROOT):
        rel = path.relative_to(ROOT).as_posix()
        part = PARTS.get(rel.split("/")[0], "earlier" if rel != "README.md" else "product")
    else:
        rel, part = "../superpowers/specs/" + path.name, "system"
    docs[rel] = {"title": title_of(text), "part": part, "text": text}

# --- Tables and links -------------------------------------------------------
for rel, doc in docs.items():
    base = (ROOT / rel).resolve().parent
    text = re.sub(r"```.*?```", "", doc["text"], flags=re.S)
    width = None
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("|"):
            size = len(cells(line))
            if width is not None and size != width:
                problems.append(f"{rel}: table row has {size} cells instead of {width}: {line[:70]}")
            width = width or size
        else:
            width = None
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"[a-z]+:", target):
            continue
        name, _, anchor = target.partition("#")
        goal = (base / name).resolve() if name else (ROOT / rel).resolve()
        if not goal.exists():
            problems.append(f"{rel}: broken link {target}")
        elif anchor and goal.suffix == ".md":
            heads = re.findall(r"^#+ (.+)$", goal.read_text(encoding="utf-8"), re.M)
            if anchor not in {slug(h) for h in heads}:
                problems.append(f"{rel}: missing heading {target}")

# --- Pieces -----------------------------------------------------------------
vision = docs["00-product/vision-and-requirements.md"]["text"]
trace = docs["05-delivery/traceability.md"]["text"]
requirements = {}
for m in re.finditer(r"^\| (N?FR-\d{3}) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \|$", vision, re.M):
    requirements[m[1]] = {"text": plain(m[2]), "stage": plain(m[4]), "test": plain(m[5])}

domains, components, flows, contracts = {}, {}, {}, {}
for rel, doc in docs.items():
    text = doc["text"]
    m = re.match(r"02-domains/(P\d\d)-[^/]+/README\.md$", rel)
    if m:
        did = m[1]
        stage = re.search(r"^- \*\*Stage:\*\* (.+)$", text, re.M)
        domains[did] = {
            "name": doc["title"].split(" — ", 1)[1],
            "purpose": plain(section(text, "Purpose")),
            "capabilities": [plain(x[2:]) for x in section(text, "Capabilities").splitlines() if x.startswith("- ")],
            "stage": plain(stage[1]) if stage else "",
            "contracts": [r[0] for r in table(text, "Contract")],
            "risk": plain(section(text, "Main Risk")),
            "doc": rel,
        }
        for name in ("Purpose", "Capabilities", "Responsibilities", "Components", "Contracts", "Data and States",
                     "Errors", "Security", "Tests"):
            if not section(text, name):
                problems.append(f"{rel}: section {name} is missing")
        for row in table(text, "ID"):
            if not re.fullmatch(r"P\d\d\.C\d\d", row[0]):
                continue
            cid, name, purpose, container, arch, delivery, reqs = row
            if arch not in ARCH or delivery not in DELIVERY:
                problems.append(f"{cid}: unknown status {arch} / {delivery}")
            reqs = [r.strip() for r in reqs.split(",")]
            for r in reqs:
                if r not in requirements:
                    problems.append(f"{cid}: unknown requirement {r}")
            future = delivery == "VIITOR" or not any(
                "MVP" in requirements.get(r, {}).get("stage", "") for r in reqs)
            components[cid] = {
                "name": name, "purpose": purpose, "container": container, "arch": arch,
                "delivery": delivery, "reqs": reqs, "domain": did,
                "stage": "future" if future else "mvp", "doc": rel}
    m = re.match(r"03-flows/(F\d\d)-", rel)
    if m:
        fid = m[1]
        stage = re.search(r"^- \*\*Stage:\*\* (.+)$", text, re.M)
        steps = [{"id": r[0], "who": r[1], "action": plain(r[2]), "contract": "" if r[3] == "—" else r[3]}
                 for r in table(text, "Step")]
        head = re.search(r"^- \*\*Domains:\*\* (.+)$", text, re.M)
        flows[fid] = {
            "name": doc["title"].split(" — ", 1)[1], "steps": steps, "stage": plain(stage[1]) if stage else "",
            "goal": plain(section(text, "Purpose").split("\n")[0]),
            "domains": re.findall(r"\[(P\d\d)\]", head[1]) if head else [],
            "future": "MVP" not in stage[1] if stage else False, "doc": rel}
        for name in ("Purpose", "Steps", "Data and Visible States", "Errors and Recovery", "Diagnostics", "Tests"):
            if not section(text, name):
                problems.append(f"{rel}: section {name} is missing")

for row in table(docs["02-domains/contracts.md"]["text"], "ID"):
    contracts[row[0]] = {"name": row[1], "domain": row[2], "between": row[3], "purpose": plain(row[4]),
                         "errors": plain(row[5]), "status": plain(row[6]),
                         "flows": [f for f in row[7].split(", ") if f != "—"], "doc": "02-domains/contracts.md"}

# --- References between pieces ----------------------------------------------
declared = "\n".join(d["text"] for d in docs.values())
known_questions = {r[0].strip("*") for d in docs.values() for h in ("ID",) for r in table(d["text"], h)}
known_questions |= {m for m in re.findall(r"^\| \*{0,2}([A-Z]{3}-\d{3})\*{0,2} \|", declared, re.M)}
for rel, doc in docs.items():
    if doc["part"] == "earlier" or rel.startswith("../"):
        continue
    text = doc["text"]
    for c in set(re.findall(r"P\d\d\.C\d\d", text)) - set(components):
        problems.append(f"{rel}: unknown component {c}")
    for c in set(re.findall(r"CT-\d{3}", text)) - set(contracts):
        problems.append(f"{rel}: unknown contract {c}")
    for c in set(re.findall(r"\bF\d\d\b", text)) - set(flows):
        problems.append(f"{rel}: unknown flow {c}")
    for c in set(re.findall(r"\bN?FR-\d{3}", text)) - set(requirements):
        problems.append(f"{rel}: unknown requirement {c}")
    for c in set(re.findall(r"\b(?:DEC|CNQ|DAQ|SAQ|DPQ|EXQ|LIQ|DGQ|XTQ)-\d{3}", text)) - known_questions:
        problems.append(f"{rel}: unknown decision or question {c}")
    for s in set(re.findall(r"F\d\d\.S\d\d", text)):
        if s not in {x["id"] for f in flows.values() for x in f["steps"]}:
            problems.append(f"{rel}: unknown step {s}")
for fid, flow in flows.items():
    for s in flow["steps"]:
        m = re.match(r"(P\d\d\.C\d\d) (.+)", s["who"])
        s["comp"] = m[1] if m else ""
        if m and m[1] in components and components[m[1]]["name"] != m[2]:
            problems.append(f"{s['id']}: {m[1]} is called {m[2]} here")
traced = {r[0]: r for r in table(trace, "Requirement")}
for rid in requirements:
    if not re.search(rf"^\| {rid} \| P", trace, re.M):
        problems.append(f"{rid}: not in the traceability document")
for cid, c in components.items():
    c["flows"] = sorted({f for f, x in flows.items() if any(s["comp"] == cid for s in x["steps"])}
                        | {f for r in c["reqs"] if r in traced for f in traced[r][3].split(", ")
                           if c["domain"] in flows.get(f, {}).get("domains", [])})
    c["contracts"] = sorted({s["contract"] for x in flows.values() for s in x["steps"]
                             if s["comp"] == cid and s["contract"]})
    near = set()
    for x in flows.values():
        chain = [s["comp"] for s in x["steps"] if s["comp"]]
        for a, b in zip(chain, chain[1:]):
            if cid in (a, b):
                near |= {a, b} - {cid}
    c["related"] = sorted(near)
for did, d in domains.items():
    d["flows"] = [f for f, x in flows.items() if did in x["domains"]]

decisions = [{"id": r[0], "text": plain(r[1]), "proposal": plain(r[2]), "before": plain(r[3])}
             for r in (lambda s: [cells(x) for x in s.splitlines() if x.startswith("| **")])
             (section(docs["04-decisions/README.md"]["text"], "2. Decisions Needed From the Owner").split("Answered questions:")[0])]
for d in decisions:
    d["id"] = d["id"].strip("*")
records = [{"id": re.search(r"ADR-\d{3}", r[0])[0], "text": plain(r[1]), "status": r[2],
            "doc": "04-decisions/" + re.search(r"\(([^)]+)\)", r[0])[1]}
           for r in table(docs["04-decisions/README.md"]["text"], "Record")]
stages = [{"name": plain(r[0]), "build": plain(r[1]), "demo": plain(r[2])}
          for r in table(docs["05-delivery/roadmap.md"]["text"], "Stage")]
findings = [{"id": r[0].strip("*"), "text": plain(r[1]), "effect": plain(r[3])}
            for r in table(docs["90-current-implementation/README.md"]["text"], "ID")]

if problems:
    print("\n".join(problems))
    sys.exit(f"{len(problems)} problems. map/data.js was not changed.")

data = {"domains": domains, "components": components, "flows": flows, "contracts": contracts,
        "requirements": requirements, "decisions": decisions, "records": records, "stages": stages,
        "findings": findings, "docs": docs}
out = Path(__file__).with_name("data.js")
out.write_text("// Generated by build_map.py from the Markdown files. Do not edit.\nwindow.STIX = "
               + json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/") + ";\n", encoding="utf-8")
print(f"OK: {len(docs)} documents, {len(domains)} domains, {len(components)} components, {len(flows)} flows, "
      f"{len(contracts)} contracts, {len(requirements)} requirements, {len(decisions)} open questions.")
