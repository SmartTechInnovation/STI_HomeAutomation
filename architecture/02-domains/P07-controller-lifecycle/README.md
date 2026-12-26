# P07 — Controller Lifecycle

- **Document status:** PROPOSED FOR REVIEW; the domain boundary is CONFIRMED in the [Domain Map](../../00-product/domain-map.md)
- **Stage:** MVP; registration and replacement in Cloud R1
- **Flows:** [F02](../../03-flows/F02-prepare-deployment.md), [F03](../../03-flows/F03-controller-provisioning.md), [F04](../../03-flows/F04-runtime-startup.md), [F07](../../03-flows/F07-diagnostics.md), [F09](../../03-flows/F09-remote-engineering-access.md), [F12](../../03-flows/F12-hardware-registration-and-license-transfer.md)

## Purpose

Find, install, deploy to, maintain and replace controllers.

## Capabilities

- Search the local network
- Remember used controllers
- Install Core and set up a controller over local SSH
- Activate a project and return to the previous one
- Show version and health

## Responsibilities

These lists repeat the approved [Domain Map](../../00-product/domain-map.md). If they differ, the Domain Map wins.

**Owns:**

- STIx-specific local broadcast discovery and deduplicated results;
- My Controllers records in Config, excluding reusable secrets from projects;
- local-only SSH connection workflows, initial controller setup, installation console, Runtime flashing, and visible results; remote SSH provisioning is excluded;
- Runtime health, version, installation, and update state;
- hardware-replacement workflow initiation and coordination.

**Does not own:**

- automation block execution;
- Cloud account ownership or license entitlement records;
- generic diagnostics of application signals, which belong to P08;
- the independent Remote relay service.

## Components

The architecture status says how certain a responsibility is. The delivery status says how far its implementation is. The division of Core into Core Runtime and Core Gateway is CONFIRMED ([ADR-007](../../04-decisions/ADR-007-two-core-processes.md)).

| ID | Component | Responsibility | Container | Architecture | Delivery | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| P07.C01 | Controller Search | Sends the STIx broadcast and removes duplicate answers | STIx Studio and Core Gateway | CONFIRMED | URMEAZĂ | FR-024 |
| P07.C02 | My Controllers | Saves known controllers without credentials | STIx Studio | CONFIRMED | URMEAZĂ | FR-025 |
| P07.C03 | Provisioning | SSH connection, installation console and verified result | STIx Studio | CONFIRMED | URMEAZĂ | FR-028 |
| P07.C04 | Deployment Manager | Receives a project and its packages, activates them and keeps the previous project | Core Gateway | CONFIRMED | URMEAZĂ | FR-011, NFR-011 |
| P07.C05 | Controller Health | Reports Core version, state, storage and connection | Core Gateway | CONFIRMED | URMEAZĂ | FR-026, NFR-017 |
| P07.C06 | Hardware Replacement | Guides the move to a new controller | STIx Studio and Cloud Services | CONFIRMED | VIITOR | FR-037, FR-043 |

## Contracts

| Contract | Name | Owner |
| --- | --- | --- |
| CT-011 | Discovery message | P07 |
| CT-012 | Provisioning procedure | P07 |
| CT-007 | Deployment transfer | P07 |

Their content and errors are in the [contract register](../contracts.md).

## Data and States

Owns the My Controllers list and the installation state.

A controller is **Found**, **Without Core**, **Installed**, **Reachable**, **Not reachable** or **Needs pairing**.

## Errors

| Error | What Happens |
| --- | --- |
| No controller answers | Studio suggests typing the address; this is not an error |
| SSH login refused | Shown in the console; nothing was changed |
| Installation interrupted | The old version stays active; the installation can be repeated |
| Activation fails | The previous project returns, and both facts are shown |

## Security

Search results are not trusted. SSH passwords are never saved. SSH works only on the local network.

## Tests

- **P07.T01:** One controller with two addresses appears once.
- **P07.T02:** A saved controller can be opened later and holds no password.
- **P07.T03:** A failed installation is shown as failed and can be repeated.
- **P07.T04:** A faulty project does not replace the working one.
- **P07.T05:** No path offers SSH over a remote connection.

## Main Risk

The connection panel in Studio is only a visual shell today.
