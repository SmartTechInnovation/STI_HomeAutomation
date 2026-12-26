# F01 — Create Project

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** MVP
- **Domains:** [P01](../02-domains/P01-project-definition/README.md), [P02](../02-domains/P02-engineering-authoring/README.md), [P05](../02-domains/P05-libraries-extensibility/README.md)
- **Contracts:** CT-001, CT-002; see the [contract register](../02-domains/contracts.md)

## Purpose

A valid project is authored, saved and reloaded.

- **Actors:** Installer
- **Before the flow:** Studio is installed, and at least the built-in item descriptors are available.
- **After the flow:** Reloading gives the same platform base, identities, connections and properties.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F01.S01 | Installer | Chooses an empty project or a template, and a platform base | — |
| F01.S02 | P02.C06 Project Templates | Creates the project with its structure and package list | CT-001 |
| F01.S03 | P05.C01 Item Catalog | Offers the installed blocks, Drivers, Protocols and interface types | CT-002 |
| F01.S04 | P02.C05 Interface and Device Tree | Adds interfaces, Drivers, Protocols and Devices from the catalog | CT-002 |
| F01.S05 | P02.C02 Page Editor | Places blocks and signals on pages | CT-002 |
| F01.S06 | P02.C03 Connection Editor | Connects outputs to inputs | CT-001 |
| F01.S07 | P02.C04 Properties Editor | Sets properties, and marks retentive states | CT-002 |
| F01.S08 | P01.C03 Project Rules | Checks structure, references and platform needs | CT-001 |
| F01.S09 | P02.C08 Problem List | Shows problems at the affected elements | — |
| F01.S10 | P01.C01 Project Document | Saves the project and keeps a backup | CT-001 |

## Data and Visible States

- **Data:** Project definition; no live values.
- **States the user can see:** Modified, Saving, Saved, With errors

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| Block type is missing | The block stays, marked as unavailable; install the package |
| Save fails | The old file remains; choose another folder or fix the permission |
| Project has errors | It can be saved, but not deployed |

## Diagnostics

Problem List and Studio Log.

## Tests

- **F01.T01:** Create from a template, save, reload and compare.
- **F01.T02:** Draw a duplicate connection: nothing changes.
- **F01.T03:** Undo everything: the project returns to its starting point.
