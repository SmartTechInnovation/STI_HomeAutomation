# P01 — Project Definition

- **Document status:** PROPOSED FOR REVIEW; the domain boundary is CONFIRMED in the [Domain Map](../../00-product/domain-map.md)
- **Stage:** MVP
- **Flows:** [F01](../../03-flows/F01-create-project.md), [F02](../../03-flows/F02-prepare-deployment.md), [F04](../../03-flows/F04-runtime-startup.md), [F06](../../03-flows/F06-visualization-and-command.md), [F08](../../03-flows/F08-cloud-projects.md)

## Purpose

Provide one portable, versioned description from which the application and its interface are derived.

## Capabilities

- Read and write a project without losing content
- Give every element a stable identity
- Declare interfaces, devices, signals, blocks, connections, retentive states and UI
- Check the project and upgrade older formats

## Responsibilities

These lists repeat the approved [Domain Map](../../00-product/domain-map.md). If they differ, the Domain Map wins.

**Owns:**

- `project.xml` structure, schema versions, and migration rules;
- stable project, instance, signal, interface, device, block, and UI identities;
- variables, reference signals, graph connections, instance properties, and platform-base declarations;
- Physical Interface hierarchy declarations and Driver/Protocol/Device associations;
- retentive-state declarations, but not their changing Runtime values;
- visualization configuration used to derive the Runtime UI model;
- preservation of unknown data and explicit reporting of unresolved references.

**Does not own:**

- live signal values or block execution;
- controller credentials, private keys, license secrets, or native binaries;
- Cloud workspace membership or remote presence;
- rendered client-side visual state.

## Components

The architecture status says how certain a responsibility is. The delivery status says how far its implementation is. The division of Core into Core Runtime and Core Gateway is CONFIRMED ([ADR-007](../../04-decisions/ADR-007-two-core-processes.md)).

| ID | Component | Responsibility | Container | Architecture | Delivery | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| P01.C01 | Project Document | Holds the project as one XML tree; loads and saves it | STIx Studio | CONFIRMED | EXISTENT | FR-001, FR-006, FR-048, NFR-018 |
| P01.C02 | Identity Index | Finds elements by instance identity and resolves references | STIx Studio | CONFIRMED | EXISTENT | FR-002, FR-006 |
| P01.C03 | Project Rules | Checks structure, identities, references and platform needs; the same rules apply in Studio and Core | STIx Studio and Core Runtime | CONFIRMED | URMEAZĂ | FR-007, NFR-001 |
| P01.C04 | Format Migration | Upgrades older projects and keeps the original | STIx Studio | CONFIRMED | URMEAZĂ | NFR-004, NFR-018 |
| P01.C05 | Project Reader | Reads the project once and builds the model for execution | Core Runtime | CONFIRMED | URMEAZĂ | FR-006, FR-012 |
| P01.C06 | UI Definition | Describes rooms, categories, visible elements and their order | STIx Studio and Core Gateway | CONFIRMED | URMEAZĂ | FR-018 |
| P01.C07 | Retentive Declaration | Marks which states survive a restart, and which also survive a power cut | STIx Studio and Core Runtime | CONFIRMED | URMEAZĂ | FR-046 |

## Contracts

| Contract | Name | Owner |
| --- | --- | --- |
| CT-001 | Project format | P01 |

Their content and errors are in the [contract register](../contracts.md). The proposed structure of CT-001 is in [Project XML Tree](project-xml.md).

## Data and States

Owns the project definition and its revision. The controller holds a deployed copy that it does not change (PROPOSED in Data Architecture).

New → Edited → Saved. A project can also be **Read-only**, when its format is newer than Studio supports, or **With errors**, when references are missing.

## Errors

| Error | What Happens |
| --- | --- |
| Damaged XML | The file is not opened; the message shows the line; the backup is offered |
| Missing reference | Kept in the file and shown at the element that uses it |
| Duplicate identity | Reported; deployment is refused |
| Unknown element | Kept unchanged on save |

## Security

The project contains no passwords, keys or licenses (NFR-001, NFR-007). It may describe a building in detail, so access to it still needs protection.

## Tests

- **P01.T01:** Save and reload keeps every identity, connection, unknown element, text and comment.
- **P01.T02:** A project with a missing reference is reported and not changed.
- **P01.T03:** An older format is upgraded and the original is kept.
- **P01.T04:** A search of a saved project finds no password or key.

## Main Risk

The current file reader drops text and comments, and some descriptors store passwords as project attributes. See Current Implementation.
