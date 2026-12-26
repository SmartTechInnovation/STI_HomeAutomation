# P05 — Libraries & Extensibility

- **Document status:** PROPOSED FOR REVIEW; the domain boundary is CONFIRMED in the [Domain Map](../../00-product/domain-map.md)
- **Stage:** MVP; Marketplace in Cloud R1
- **Flows:** [F01](../../03-flows/F01-create-project.md), [F02](../../03-flows/F02-prepare-deployment.md), [F04](../../03-flows/F04-runtime-startup.md), [F06](../../03-flows/F06-visualization-and-command.md), [F11](../../03-flows/F11-library-marketplace-and-publishing.md), [F12](../../03-flows/F12-hardware-registration-and-license-transfer.md)

## Purpose

Extend STIx with separately managed blocks, drivers, protocols, interfaces and widgets.

## Capabilities

- Show installed items in the editor
- Install, update and remove packages
- Save a device as a template, and offer templates under each protocol
- Find and supply missing packages
- Check packages before use
- Later: publish, sell and buy

## Responsibilities

These lists repeat the approved [Domain Map](../../00-product/domain-map.md). If they differ, the Domain Map wins.

**Owns:**

- package identities, versions, dependencies, manifests, compatibility, and integrity metadata;
- Legacy and Custom block packaging and Runtime dynamic loading;
- local library installation, dependency transfer, and controller package state;
- Marketplace package content, search metadata, downloads, and expert publishing;
- visual package contracts, subject to DEC-007;
- technical validation of paid packages before activation.

**Does not own:**

- user accounts or commercial payment rules;
- authoritative license entitlement records, which belong to P09;
- project-specific signal propagation;
- arbitrary widget execution outside the approved visualization contract.

## Components

The architecture status says how certain a responsibility is. The delivery status says how far its implementation is. The division of Core into Core Runtime and Core Gateway is CONFIRMED ([ADR-007](../../04-decisions/ADR-007-two-core-processes.md)).

| ID | Component | Responsibility | Container | Architecture | Delivery | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| P05.C01 | Item Catalog | Loads descriptors and offers blocks and interface types to the editor | STIx Studio | CONFIRMED | EXISTENT | FR-004, FR-010 |
| P05.C02 | Library Manager | Installs, updates and removes packages with a visible result | STIx Studio | CONFIRMED | URMEAZĂ | FR-010 |
| P05.C03 | Dependency Check | Compares what the project needs with what the controller has | STIx Studio and Core Gateway | CONFIRMED | URMEAZĂ | FR-007, FR-011 |
| P05.C04 | Package Verifier | Checks content, source, version and platform before activation | Core Gateway | CONFIRMED | URMEAZĂ | FR-011, NFR-004 |
| P05.C05 | Package Loader | Loads verified native packages at project start | Core Runtime | CONFIRMED | URMEAZĂ | FR-009 |
| P05.C06 | Widget Packages | Supplies View with the pictures and scripts that match the installed package | Core Gateway | PROPOSED | URMEAZĂ | FR-019 |
| P05.C07 | Marketplace Catalog | Search, details, download and purchase | Cloud Services | CONFIRMED | VIITOR | FR-040 |
| P05.C08 | Publishing | Expert upload, review and sales result | Cloud Services | CONFIRMED | VIITOR | FR-041 |
| P05.C09 | Device Templates | Saves a configured device as a template, lists templates under their protocol, downloads them and inserts them into a project | STIx Studio | CONFIRMED | URMEAZĂ | FR-010 |

## Contracts

| Contract | Name | Owner |
| --- | --- | --- |
| CT-002 | Item descriptor | P05 |
| CT-003 | Package format | P05 |
| CT-004 | Native block interface | P03 |
| CT-010 | Widget contract | P06 |
| CT-017 | Device template | P05 |

Their content and errors are in the [contract register](../contracts.md). The proposed format of CT-002 is in [Descriptor](descriptor.md), and that of CT-017 is in [Device Template](device-template.md).

## Data and States

Owns package content and installation state. Purchase rights belong to P09.

A package is **Available**, **Transferred**, **Verified**, **Active**, **Incompatible** or **Refused**. A version in use cannot be removed.

## Errors

| Error | What Happens |
| --- | --- |
| Package missing on the controller | Requested from Studio; the project is not activated without it if it affects the program |
| Damaged content | Refused and deleted; a new transfer is offered |
| No build for the platform | Reported before deployment |
| Update changes ports | Shown as a list of affected blocks; nothing changes until the engineer accepts |

## Security

A native package has the rights of Core Runtime. Checks prove origin and integrity, not safe behavior. See Security Architecture, Section 7.

## Tests

- **P05.T01:** A new block type appears in the editor without rebuilding Studio.
- **P05.T02:** A missing package is transferred, verified and used.
- **P05.T03:** A changed package is refused.
- **P05.T04:** An incompatible version names the item and the required version.
- **P05.T05:** Built-in blocks work without any package.
- **P05.T06:** A device saved as a template and inserted again has the same signals, new identities and no values of the first site.
- **P05.T07:** A changed template does not change an existing project.

## Main Risk

Two descriptor names are in use: `Descriptor.xml` in the templates and `Manifest.xml` in the approved documents (LIQ-001).

## Open Questions

| ID | Question | Recommendation |
| --- | --- | --- |
| **LIQ-004** | Who may put a device template into the shared STIx Library? | In the first version only STIx, after checking it. Installers can give each other the file. Publishing by others comes with the Marketplace. |
| **LIQ-001** | Is there one descriptor file or two? | Two: `Manifest.xml` for identity, version and platforms, and `Descriptor.xml` for ports and properties, as the existing templates use. The approved text names only `Manifest.xml`, so the owner must confirm. |
