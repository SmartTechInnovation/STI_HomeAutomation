#!/usr/bin/env python3
"""Check the identities and references of a STIx project (format 1, PROPOSED).

Usage: python3 check_project.py Project.xml [Partner.xml ...]
With the projects of its partners, their shared variables are compared too.
The structure is checked separately: xmllint --noout --schema project.xsd Project.xml
"""
import sys
import xml.etree.ElementTree as ET

SECRET_NAMES = {"PswH", "Password", "Psw", "Secret", "Token", "SimPin"}


def name(node):
    return f"{node.tag} \"{node.get('Title') or node.get('ShortName') or node.get('IUuid', '')}\""


def by_identity(root, *paths):
    return {n.get("IUuid"): n for path in paths for n in root.iterfind(path)}


def check(root, partners=()):
    problems = []
    seen = {}
    for node in root.iter():
        iuuid = node.get("IUuid")
        if iuuid in seen:
            problems.append(f"{name(seen[iuuid])} and {name(node)} have the same IUuid")
        elif iuuid:
            seen[iuuid] = node
        for secret in sorted(SECRET_NAMES & set(node.attrib)):
            problems.append(f"{name(node)}: a project must not contain {secret}")

    def refer(node, attribute, allowed, what):
        target = node.get(attribute)
        if target and target not in allowed:
            problems.append(f"{name(node)}: {attribute} does not name {what}")

    rooms, categories = by_identity(root, "Rooms/Room"), by_identity(root, "Categories/Category")
    groups = by_identity(root, "UserGroups/UserGroup")
    for node in root.iter():
        refer(node, "Room", rooms, "a room")
        refer(node, "Category", categories, "a category")
    for user in root.iterfind("Users/User"):
        refer(user, "Group", groups, "a user group")

    users = by_identity(root, "Users/User")
    people = {**users, **groups}
    for notification in root.iterfind("PushNotifications/PushNotification"):
        refer(notification, "To", people, "a user or a user group")
    for signal in root.iterfind("Platform//Signal"):
        settings = signal.find("Settings")
        if signal.get("Type") in ("GsmSendSms", "GsmCall") and (settings is None or settings.get("To") not in people):
            problems.append(f"{name(signal)}: To does not name a user or a user group")

    check_program(root, refer, problems)
    check_partners(root, partners, problems)
    return problems


def check_program(root, refer, problems):
    variables = by_identity(root, "Variables/Variable")
    modes = by_identity(root, "Modes/Mode")
    signals = by_identity(root, "Platform//Signal", "Partners/Partner/Signal")
    notifications = by_identity(root, "PushNotifications/PushNotification")
    for node in root.iter():
        if node.tag != "Block" and node.get("Retain"):
            problems.append(f"{name(node)}: only blocks can be retained")
        if node.get("SaveInterval") and node.get("Retain") != "NVM":
            problems.append(f"{name(node)}: SaveInterval needs Retain=\"NVM\"")

    placed, written = {}, {}
    for page in root.iterfind("Program/Page"):
        title = page.get("Title")
        outputs = {n.get("IUuid") for n in page.iterfind("*/Output")}
        for item in page.iterfind("SignalRef"):
            refer(item, "Ref", signals, "a signal")
            signal = signals.get(item.get("Ref"))
            if signal is None:
                continue
            # An output may be written in several places; the output decides which value it uses.
            if signal.get("IoType") == "In" and item.get("Ref") in placed:
                problems.append(f"{name(signal)} is on page \"{placed[item.get('Ref')]}\" and again on page \"{title}\"")
            placed.setdefault(item.get("Ref"), title)
            expected = "Output" if signal.get("IoType") == "In" else "Input"
            if item.find(expected) is None:
                problems.append(f"{name(signal)} on page \"{title}\" needs an {expected}")
            if item.find("Input") is not None and item.find("Input").get("Value") is not None:
                problems.append(f"{name(signal)} on page \"{title}\": a signal without a connection is 0 or false, not a fixed value")
        for item in [*page.iterfind("VariableRef"), *page.iterfind("ModeRef")]:
            allowed = variables if item.tag == "VariableRef" else modes
            refer(item, "Ref", allowed, f"a {item.tag[:-3].lower()}")
            variable = allowed.get(item.get("Ref"))
            if variable is None or item.find("Input") is None:
                continue
            if variable.get("Shared") == "In":
                problems.append(f"{name(variable)} on page \"{title}\": another controller writes it, so this program can only read it")
            if variable.find("Period") is not None:
                problems.append(f"{name(variable)} on page \"{title}\": its dates switch it, so the program can only read it")
            if item.get("Ref") in written:
                problems.append(f"{name(variable)} is written on page \"{written[item.get('Ref')]}\" and again on page \"{title}\"")
            written.setdefault(item.get("Ref"), title)
        # A push notification may be started from several places.
        for item in page.iterfind("PushNotificationRef"):
            refer(item, "Ref", notifications, "a push notification")
        for port in page.iterfind("*/Input"):
            sources = [s.get("Ref") for s in port.iterfind("Source")]
            if len(sources) != len(set(sources)):
                problems.append(f"{name(port)} on page \"{title}\": the same source appears twice")
            for source in port.iterfind("Source"):
                refer(source, "Ref", outputs, f"an output on page \"{title}\"")


def check_partners(root, projects, problems):
    known = {p.get("IUuid"): p for p in projects}
    used = set()
    for partner in root.iterfind("Partners/Partner"):
        if partner.get("Ref") == root.get("IUuid"):
            problems.append(f"{name(partner)}: a project cannot be its own partner")
        if partner.get("Ref") in used:
            problems.append(f"{name(partner)}: this controller is already a partner")
        used.add(partner.get("Ref"))
        project = known.get(partner.get("Ref"))
        if project is None:
            continue
        # A mode is shared like a variable of the type Bool.
        variables = by_identity(project, "Variables/Variable", "Modes/Mode")
        for signal in partner.iterfind("Signal"):
            variable = variables.get(signal.get("Ref"))
            where = f"{name(partner)}, {name(signal)}"
            if variable is None or not variable.get("Shared"):
                problems.append(f"{where}: the partner does not share this variable")
                continue
            # What the partner gives, this project receives.
            if signal.get("IoType") == variable.get("Shared"):
                problems.append(f"{where}: the partner shares it as {variable.get('Shared')}, so here it must be the opposite")
            data_type = variable.get("DataType", "Bool")
            if signal.get("DataType") != data_type:
                problems.append(f"{where}: its data type is {data_type}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    project, *others = [ET.parse(path).getroot() for path in sys.argv[1:]]
    found = check(project, others)
    print("\n".join(found) or "OK: identities and references are valid.")
    sys.exit(bool(found))
