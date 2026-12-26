# P04 — Device Integration

- **Document status:** PROPOSED FOR REVIEW; the domain boundary is CONFIRMED in the [Domain Map](../../00-product/domain-map.md)
- **Stage:** MVP
- **Flows:** [F01](../../03-flows/F01-create-project.md), [F04](../../03-flows/F04-runtime-startup.md), [F05](../../03-flows/F05-signal-propagation.md), [F07](../../03-flows/F07-diagnostics.md)

## Purpose

Connect final devices to the signal model through Physical Interface ↔ Driver ↔ Protocol ↔ Device.

## Capabilities

- Open interfaces, including child interfaces
- Run Drivers and Protocols, with several devices on one Protocol
- Read signals periodically and receive events
- Write outputs
- Show the state of each layer
- Exchange shared variables with controller partners

## Responsibilities

These lists repeat the approved [Domain Map](../../00-product/domain-map.md). If they differ, the Domain Map wins.

**Owns:**

- Physical Interface endpoints and their parent/child interface hierarchies;
- Driver configuration aggregation and generic read/write behavior;
- Protocol intermediation between Driver and Device, including protocols that support multiple devices;
- periodic signal polling, asynchronous signal events, and IO-mapping behavior;
- conversion of Device updates into reference-signal changes and outgoing IO execution;
- communication status, telegrams, errors, and integration-stack diagnostics;
- Configurator-facing descriptors required to configure these capabilities.

**Does not own:**

- generic block scheduling or application business logic;
- visual cards or end-user commands;
- controller installation or Cloud hardware registration.

## Components

The architecture status says how certain a responsibility is. The delivery status says how far its implementation is. The division of Core into Core Runtime and Core Gateway is CONFIRMED ([ADR-007](../../04-decisions/ADR-007-two-core-processes.md)).

| ID | Component | Responsibility | Container | Architecture | Delivery | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| P04.C01 | Interface Manager | Opens Physical Interfaces and their child interfaces, and lets one Driver use each | Core Runtime | CONFIRMED | URMEAZĂ | FR-003 |
| P04.C02 | Driver Host | Runs Drivers and their generic read and write functions | Core Runtime | CONFIRMED | URMEAZĂ | FR-017 |
| P04.C03 | Protocol Host | Runs Protocols between a Driver and one or more Devices | Core Runtime | CONFIRMED | URMEAZĂ | FR-003, FR-017 |
| P04.C04 | Polling Planner | Plans periodic reads so that devices on one interface share it fairly | Core Runtime | PROPOSED | URMEAZĂ | FR-017 |
| P04.C05 | IO Mapping | Connects device inputs and outputs to signals | Core Runtime | CONFIRMED | URMEAZĂ | FR-003, FR-017 |
| P04.C06 | Communication Monitor | Keeps the state, counters and recent telegrams of each layer | Core Runtime | CONFIRMED | URMEAZĂ | FR-023, NFR-008 |
| P04.C07 | Controller Exchange | Shares chosen variables with partners over OPC UA, and reads and writes theirs | Core Gateway | PROPOSED | VIITOR | FR-049, NFR-005 |
| P04.C08 | Audio Service | Plays music in STIx rooms and controls external players, for the music player blocks | Audio Service | PROPOSED | VIITOR | FR-050 |
| P04.C09 | Video Service | Turns camera video into a form that STIx View can show; started by Core Gateway only if needed | Video Service | PROPOSED | VIITOR | FR-054 |
| P04.C10 | Matter Bridge | Shows chosen STIx functions as devices in Apple Home, Google Home and SmartThings | Matter Bridge | PROPOSED | VIITOR | FR-057 |
| P04.C11 | GSM Module | Sends SMS and calls, and provides the network state and account information as signals | Core Runtime | CONFIRMED | VIITOR | FR-058 |

## Contracts

| Contract | Name | Owner |
| --- | --- | --- |
| CT-005 | Driver and Protocol interface | P04 |
| CT-002 | Item descriptor | P05 |
| CT-018 | Controller exchange | P04 |
| CT-019 | Audio service interface | P04 |
| CT-021 | Video service interface | P04 |

Their content and errors are in the [contract register](../contracts.md).

## Data and States

Owns communication state. Signal values belong to P03 as soon as they are delivered.

Each layer is **Closed**, **Opening**, **Working**, **Disturbed** (some errors) or **Offline**. A device can be Offline while its interface is Working.

## Errors

| Error | What Happens |
| --- | --- |
| Interface missing or in use | Reported on the interface; its devices are Offline; the state follows FR-047 |
| Device does not answer | Retries with increasing pauses; its signals keep the last value and are marked invalid with "!" (XTQ-009); other devices continue |
| Invalid answer | Discarded and counted; the last value stays, marked "!" after repeated errors |
| Write fails | Reported to the output and diagnostics; the requested value is not shown as reached |

## Security

Driver passwords come from the controller's security area and never appear in telegram views or logs.

## Tests

- **P04.T01:** A polled change and an event both update the reference signal.
- **P04.T02:** An unplugged device becomes Offline while the others keep working.
- **P04.T03:** Two devices share one RS485 line without mixed answers.
- **P04.T04:** A child interface works through its parent.
- **P04.T05:** Slow writes do not hold up blocks.
- **P04.T06:** Physical outputs go off when Core Runtime is stopped by force.
- **P04.T07:** A controller that is switched off leaves its last values marked "!" in the others, and their programs continue.
- **P04.T08:** A variable that is not shared cannot be seen or written from another controller.
- **P04.T09:** The audio service is stopped by force, and automation continues.

## Main Risk

The current descriptors go from interface to protocol to device; a Driver layer is not visible in them yet.
