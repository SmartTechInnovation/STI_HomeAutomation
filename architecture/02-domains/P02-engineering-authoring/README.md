# P02 — Engineering & Authoring

- **Document status:** PROPOSED FOR REVIEW; the domain boundary is CONFIRMED in the [Domain Map](../../00-product/domain-map.md)
- **Stage:** MVP
- **Flows:** [F01](../../03-flows/F01-create-project.md), [F02](../../03-flows/F02-prepare-deployment.md), [F08](../../03-flows/F08-cloud-projects.md)

## Purpose

Let an installer create and maintain a valid project visually.

## Capabilities

- Start from an empty project or a template
- Place blocks and signals, connect them and set properties
- Configure interfaces, protocols and devices
- See errors while working, and undo every change

## Responsibilities

These lists repeat the approved [Domain Map](../../00-product/domain-map.md). If they differ, the Domain Map wins.

**Owns:**

- project creation from scratch, platform bases, and reusable templates;
- editing of variables, signals, interfaces, devices, blocks, properties, and connections;
- manifest-driven visual editing and graph behavior;
- authoring-time validation and localized error reporting;
- local project save/reload workflows and Cloud Project authoring entry points.

**Does not own:**

- automation execution or live Runtime values;
- Marketplace accounts, payments, or entitlement records;
- Runtime installation over SSH;
- the Cloud storage service itself.

## Components

The architecture status says how certain a responsibility is. The delivery status says how far its implementation is. The division of Core into Core Runtime and Core Gateway is CONFIRMED ([ADR-007](../../04-decisions/ADR-007-two-core-processes.md)).

| ID | Component | Responsibility | Container | Architecture | Delivery | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| P02.C01 | Project Workspace | Open projects as tabs, recent projects, new, open and save | STIx Studio | CONFIRMED | EXISTENT | FR-001 |
| P02.C02 | Page Editor | Pages with blocks and signals; place, move, select and remove, also [with touch](touch.md) | STIx Studio | CONFIRMED | EXISTENT | FR-002, FR-004, FR-059 |
| P02.C03 | Connection Editor | Draws, selects and removes output-to-input connections | STIx Studio | CONFIRMED | ÎN LUCRU | FR-005 |
| P02.C04 | Properties Editor | Edits properties that the descriptor declares | STIx Studio | CONFIRMED | EXISTENT | FR-004 |
| P02.C05 | Interface and Device Tree | Configures Physical Interfaces, Drivers, Protocols and Devices | STIx Studio | CONFIRMED | ÎN LUCRU | FR-003 |
| P02.C06 | Project Templates | Reusable starting projects for homes and industry; platform base selection | STIx Studio | CONFIRMED | URMEAZĂ | FR-001, FR-045 |
| P02.C07 | Change History | Undo and redo for every document change | STIx Studio | CONFIRMED | EXISTENT | NFR-018 |
| P02.C08 | Problem List | Shows errors and loop warnings, and opens the affected element | STIx Studio | PROPOSED | URMEAZĂ | FR-007 |

## Contracts

| Contract | Name | Owner |
| --- | --- | --- |
| CT-001 | Project format | P01 |
| CT-002 | Item descriptor | P05 |

Their content and errors are in the [contract register](../contracts.md).

## Data and States

Owns no lasting data apart from the open document, which belongs to P01. View position and zoom are temporary.

Unchanged, Modified, Saving, Save failed. A connection can be **Valid** or **Source missing**.

## Errors

| Error | What Happens |
| --- | --- |
| Connection to a missing port, in the wrong direction or across pages | Refused; the document does not change |
| Same connection drawn twice | Nothing happens and no undo step is added |
| Save fails | The project stays open and modified; the old file remains |
| Block type not installed | The block is kept and shown as unavailable |

## Security

Studio shows secret fields as "set" or "not set" and stores their values outside the project.

## Tests

- **P02.T01:** The twelve automated tests of the Connection Editor design pass.
- **P02.T02:** Deleting a block removes its connections in one undo step, and undo restores them.
- **P02.T03:** A template creates a project with its structure and package list.
- **P02.T04:** Undo and redo return exactly the same project.

## Main Risk

Connections cannot be created or shown yet, so no executable graph can be authored. This is the first delivery item.
