# P09 — Identity, Cloud & Remote Access

- **Document status:** PROPOSED FOR REVIEW; the domain boundary is CONFIRMED in the [Domain Map](../../00-product/domain-map.md)
- **Stage:** Local security in the MVP; Cloud and Remote later
- **Flows:** [F03](../../03-flows/F03-controller-provisioning.md), [F06](../../03-flows/F06-visualization-and-command.md), [F07](../../03-flows/F07-diagnostics.md), [F08](../../03-flows/F08-cloud-projects.md), [F09](../../03-flows/F09-remote-engineering-access.md), [F10](../../03-flows/F10-remote-visualization-access.md), [F11](../../03-flows/F11-library-marketplace-and-publishing.md), [F12](../../03-flows/F12-hardware-registration-and-license-transfer.md), [F13](../../03-flows/F13-support-tickets.md), [F14](../../03-flows/F14-plant-management-and-dashboards.md)

## Purpose

Decide who may do what, and later provide Cloud records and private remote connections.

## Capabilities

- Accounts, rights and sessions on Core
- Protected channels
- Application users managed in Studio
- Later: Cloud accounts, workspaces, projects, hardware and purchase rights
- Later: separate remote engineering and visualization

## Responsibilities

These lists repeat the approved [Domain Map](../../00-product/domain-map.md). If they differ, the Domain Map wins.

**Owns:**

- Runtime authentication and authorization for local and remote sessions;
- protected-channel requirements for Configurator ↔ Runtime communication;
- installer and expert accounts, normal users, workspaces, and Cloud permissions;
- Cloud Projects and their workspace association;
- creation and administration of individual application users exclusively through STIx Studio, including children, guests, and other users;
- Runtime enforcement of the permissions assigned to individual application users; STIx View and STIx Cloud provide no administration path for these users;
- registered hardware and its association with installers and workspaces;
- paid entitlement records, Runtime assignment, and one-active-controller-per-pay-ID enforcement;
- Runtime presence in STIx Link and private F09/F10 connection establishment;
- non-buffering message relay after a remote connection is established.

**Does not own:**

- local-only project authoring or execution;
- Runtime canonical values or application payloads retained on a relay;
- Marketplace package binaries and technical compatibility, which belong to P05;
- support-ticket operational content, which belongs to P08.

## Components

The architecture status says how certain a responsibility is. The delivery status says how far its implementation is. The division of Core into Core Runtime and Core Gateway is CONFIRMED ([ADR-007](../../04-decisions/ADR-007-two-core-processes.md)).

| ID | Component | Responsibility | Container | Architecture | Delivery | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| P09.C01 | Core Accounts and Sessions | Login, rights, session time and withdrawal | Core Gateway | CONFIRMED | URMEAZĂ | FR-026, NFR-006 |
| P09.C02 | Protected Channel | Encrypted connection and controller identity | STIx Studio and Core Gateway | CONFIRMED | URMEAZĂ | FR-027, NFR-005 |
| P09.C03 | Application User Administration | The owner creates users and assigns rights | STIx Studio | CONFIRMED | URMEAZĂ | NFR-006 |
| P09.C04 | Secret Store | Keeps password hashes, keys and Driver passwords | Core Gateway | CONFIRMED | URMEAZĂ | NFR-007 |
| P09.C05 | Cloud Accounts and Workspaces | Installer, expert and later normal users | Cloud Services | CONFIRMED | VIITOR | FR-033, FR-038 |
| P09.C06 | Cloud Projects | Saves and reopens project revisions | Cloud Services | CONFIRMED | VIITOR | FR-029 |
| P09.C07 | Hardware Registry | Links controllers to workspaces | Cloud Services | CONFIRMED | VIITOR | FR-037 |
| P09.C08 | Entitlements | Purchase rights and their controller; one active controller per pay ID | Cloud Services and Core Gateway | CONFIRMED | VIITOR | FR-042, FR-043 |
| P09.C09 | Presence | Receives heartbeats and marks controllers offline after 30 seconds | STIx Link | CONFIRMED | VIITOR | FR-034, FR-035 |
| P09.C10 | Private Relay | Connects the two sides and passes messages without storing them | STIx Link | CONFIRMED | VIITOR | FR-030, FR-031, FR-034, FR-036 |
| P09.C11 | Remote Access Check | For View: finds a registered controller by its MAC address and redirects to its generated address. For Studio: also checks the Cloud account. Core always checks the rights | Cloud Services and Core Gateway | CONFIRMED | VIITOR | FR-032, FR-063 |

## Contracts

| Contract | Name | Owner |
| --- | --- | --- |
| CT-006 | Studio session | P09 |
| CT-014 | Cloud interface | P09 |
| CT-015 | Entitlement | P09 |
| CT-016 | Link connection | P09 |

Their content and errors are in the [contract register](../contracts.md).

## Data and States

Owns accounts, rights, sessions, Cloud records, entitlements and presence.

A session is **Open**, **Expired** or **Withdrawn**. Presence is **Online** or **Offline**. An entitlement is **Free**, **Assigned**, **Active** or **Transferred**.

## Errors

| Error | What Happens |
| --- | --- |
| Wrong login | Refused with growing pauses, and recorded |
| Controller identity changed | Connection stops until pairing is repeated |
| Cloud unavailable | Local functions continue; Cloud functions show the outage |
| Controller offline in Link | Shown with the time of the last heartbeat; no session is opened |
| Pay ID already active | Activation refused with the name of the other controller, if the user may see it |

## Security

This domain defines the rules in Security Architecture. A Cloud account never gives rights on Core by itself.

## Tests

- **P09.T01:** Each role is refused every right it does not have.
- **P09.T02:** A right withdrawn in Studio ends the user's session.
- **P09.T03:** Local work continues without internet access.
- **P09.T04:** F09 refuses an application user, and F10 gives no engineering right.
- **P09.T05:** Link keeps no copy of relayed content.
- **P09.T06:** A second controller cannot activate the same pay ID.

## Main Risk

The remote transport (DEC-011) is accepted, but tested only on one computer. Browser access (SAQ-002) waits for approval; see [Remote Access](../../01-system-design/remote-access.md). They do not block the MVP.
