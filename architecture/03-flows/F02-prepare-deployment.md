# F02 — Prepare Deployment

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** MVP
- **Domains:** [P01](../02-domains/P01-project-definition/README.md), [P02](../02-domains/P02-engineering-authoring/README.md), [P05](../02-domains/P05-libraries-extensibility/README.md), [P07](../02-domains/P07-controller-lifecycle/README.md)
- **Contracts:** CT-001, CT-003, CT-006, CT-007; see the [contract register](../02-domains/contracts.md)

## Purpose

A project and its packages are ready for one controller.

- **Actors:** Installer
- **Before the flow:** The project has no blocking errors. The controller has Core, and the installer is signed in.
- **After the flow:** The candidate is complete, or the controller is unchanged.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F02.S01 | Installer | Selects the target controller | — |
| F02.S02 | P07.C05 Controller Health | Reports platform base, Core version, free space and current project revision | CT-006 |
| F02.S03 | P01.C03 Project Rules | Checks the project against that platform base | CT-001 |
| F02.S04 | P05.C03 Dependency Check | Compares required and installed packages | CT-007 |
| F02.S05 | P05.C02 Library Manager | Supplies missing packages from the Studio library | CT-003 |
| F02.S06 | P05.C04 Package Verifier | Verifies each package on the controller | CT-003 |
| F02.S07 | P02.C08 Problem List | Lists missing secrets, retentive values that will be reset, and a newer project on the controller | CT-007 |
| F02.S08 | Installer | Confirms the deployment | — |
| F02.S09 | P07.C04 Deployment Manager | Stores the project as candidate and starts F04 | CT-007 |

## Data and Visible States

- **Data:** Project copy, packages, revision.
- **States the user can see:** Checking, Packages missing, Transferring, Ready, Refused

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| No build for the platform | Choose another version or block; nothing was changed |
| Controller has a newer project | Open it, or replace it after a second confirmation |
| Transfer interrupted | Repeat; complete packages are not sent again |
| Not enough space | Remove unused packages; the active project stays |

## Diagnostics

Transfer progress, and one reason for each refused item.

## Tests

- **F02.T01:** Deploy with one missing package.
- **F02.T02:** Interrupt the transfer: the active project keeps running.
- **F02.T03:** Deploy to the wrong platform base: refused before transfer.
