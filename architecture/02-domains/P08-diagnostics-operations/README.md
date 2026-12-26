# P08 — Diagnostics & Operations

- **Document status:** PROPOSED FOR REVIEW; the domain boundary is CONFIRMED in the [Domain Map](../../00-product/domain-map.md)
- **Stage:** MVP; support tickets in Cloud R1
- **Flows:** [F04](../../03-flows/F04-runtime-startup.md), [F07](../../03-flows/F07-diagnostics.md), [F09](../../03-flows/F09-remote-engineering-access.md), [F13](../../03-flows/F13-support-tickets.md)

## Purpose

Make behavior, communication and faults visible, and allow controlled changes.

## Capabilities

- Watch signals and blocks live
- Inspect interfaces, devices and telegrams
- Change a signal with permission and a record
- Read logs and faults
- Later: report problems

## Responsibilities

These lists repeat the approved [Domain Map](../../00-product/domain-map.md). If they differ, the Domain Map wins.

**Owns:**

- local and remote diagnostic sessions;
- live signal inspection and authorized modification;
- device, block, interface, IO, telegram, communication, and log views;
- backpressure so slow diagnostic clients do not block execution;
- diagnostic audit records and correlation metadata;
- Cloud support tickets for problems and suggested ideas.

**Does not own:**

- canonical automation values outside an authorized diagnostic operation;
- user identity or permission policy definitions;
- buffering of application payloads by STIx Link;
- general application visualization for end users.

## Components

The architecture status says how certain a responsibility is. The delivery status says how far its implementation is. The division of Core into Core Runtime and Core Gateway is CONFIRMED ([ADR-007](../../04-decisions/ADR-007-two-core-processes.md)).

| ID | Component | Responsibility | Container | Architecture | Delivery | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| P08.C01 | Diagnostic Session | Opens subscriptions and limits data for slow clients | Core Gateway | CONFIRMED | URMEAZĂ | FR-022, NFR-008 |
| P08.C02 | Live Inspector | Shows values and faults on the page and in lists | STIx Studio | CONFIRMED | URMEAZĂ | FR-022, FR-023 |
| P08.C03 | Communication Viewer | Shows interface, protocol and device state, and telegrams | STIx Studio | CONFIRMED | URMEAZĂ | FR-023 |
| P08.C04 | Signal Modification | Changes a signal value within clear rules | Core Gateway and Core Runtime | CONFIRMED | URMEAZĂ | FR-022, NFR-010 |
| P08.C05 | Core Log | Sends the output of Core with source and severity to the [debug console](bottom-panel.md), and keeps only a small error log | Core Gateway | CONFIRMED | URMEAZĂ | FR-023, FR-047, FR-060, NFR-017 |
| P08.C06 | Studio Log | Collects events in Studio | STIx Studio | CONFIRMED | EXISTENT | NFR-017 |
| P08.C07 | Audit Record | Keeps who did what, when and with which result | Core Gateway | CONFIRMED | URMEAZĂ | NFR-010 |
| P08.C08 | Support Tickets | Problems and ideas with their status | Cloud Services | CONFIRMED | VIITOR | FR-044 |
| P08.C09 | Terminal | Command line of the controller over SSH, only on the local network | STIx Studio | CONFIRMED | URMEAZĂ | FR-061 |
| P08.C10 | Block Log | Receives the events of the followed block instances and keeps them in a buffer on the computer; see [Block Logs](bottom-panel.md) | STIx Studio and Core Gateway | CONFIRMED | URMEAZĂ | FR-062, NFR-008 |

## Contracts

| Contract | Name | Owner |
| --- | --- | --- |
| CT-013 | Diagnostics messages | P08 |

Their content and errors are in the [contract register](../contracts.md).

## Data and States

Owns audit records, logs and tickets. Diagnostic values are temporary copies.

A signal in diagnostics is **Normal**, **Modified**, **Not current** or **Faulty**.

## Errors

| Error | What Happens |
| --- | --- |
| Client too slow | Updates are reduced to the latest value, and Studio shows that data was skipped |
| No right to modify | Refused and recorded |
| Studio disconnects during a modification | The modification ends (PROPOSED, DGQ-001) |
| Log is full | The oldest entries are removed first |

## Security

Logs, telegrams and exports are cleaned of secrets. Modifying signals controls real equipment and is always recorded.

## Tests

- **P08.T01:** A modified value is clearly marked and recorded with its author.
- **P08.T02:** A stopped client does not slow execution.
- **P08.T03:** A device fault can be traced to its interface.
- **P08.T04:** An exported diagnostic file holds no secret.
- **P08.T05:** After a forced stop of Core Runtime, the console shows the cause.
- **P08.T06:** Following a block for an hour does not use the storage of the controller.
- **P08.T07:** The terminal is not offered through a remote connection.

## Main Risk

The difference between setting a value once and holding it is not decided (DGQ-001).

## Open Questions

| ID | Question | Recommendation |
| --- | --- | --- |
| **DGQ-001** | Does changing a signal in diagnostics set it once or hold it? | Offer both as separate actions: **Set once**, after which the program may change it again, and **Hold**, which stays until released or until Studio disconnects. |
