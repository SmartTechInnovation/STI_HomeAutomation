# F12 — Hardware Registration and License Transfer

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** Cloud R1, steps 3 and 5
- **Domains:** [P05](../02-domains/P05-libraries-extensibility/README.md), [P07](../02-domains/P07-controller-lifecycle/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md)
- **Contracts:** CT-007, CT-014, CT-015; see the [contract register](../02-domains/contracts.md)

## Purpose

A controller is registered, and a paid right moves to replacement hardware.

- **Actors:** Installer, System Owner
- **Before the flow:** Core is installed, and the installer has a workspace.
- **After the flow:** Each pay ID has at most one active controller.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F12.S01 | P09.C07 Hardware Registry | Registers the controller in the installer's account, after proof of access to it | CT-014 |
| F12.S02 | P09.C08 Entitlements | Assigns a purchased package to this one controller, and signs the right | CT-015 |
| F12.S03 | P05.C04 Package Verifier | Checks the right before a paid package becomes active | CT-015 |
| F12.S04 | Installer | Starts a replacement when hardware fails | — |
| F12.S05 | P07.C06 Hardware Replacement | Prepares the new controller with F03 and F02 | CT-007 |
| F12.S06 | P09.C08 Entitlements | Moves all paid packages: ends each old right before it signs the new one | CT-015 |
| F12.S07 | P09.C07 Hardware Registry | Marks the old controller as replaced | CT-014 |

## Data and Visible States

- **Data:** Controller identity, workspace, pay ID, assignment.
- **States the user can see:** Unregistered, Registered, Assigned, Active, Transferred

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| Pay ID active on another controller | Refused, with a way to start a transfer |
| Old controller cannot be reached | The installer declares it as replaced; its rights end in Cloud at once |
| Controller belongs to another installer | Studio names this installer and offers to ask for the release; without an answer it is released after 5 days |
| Controller removed from the account | Its paid packages stay mapped to it; the next installer becomes responsible for them |
| Cloud unavailable | An already active package keeps running, because its right is signed (PROPOSED, CNQ-003) |
| Transfer interrupted | Either the old or the new assignment is valid, never both |

## Diagnostics

Assignment history with time and person.

## Tests

- **F12.T01:** Activate the same pay ID twice: refused.
- **F12.T02:** Replace a dead controller.
- **F12.T03:** Interrupt the transfer at every step.
- **F12.T04:** Ask for a release: accept, refuse, and wait 5 days without an answer.
