# P03 — Automation Execution

- **Document status:** PROPOSED FOR REVIEW; the domain boundary is CONFIRMED in the [Domain Map](../../00-product/domain-map.md)
- **Stage:** MVP
- **Flows:** [F04](../../03-flows/F04-runtime-startup.md), [F05](../../03-flows/F05-signal-propagation.md), [F06](../../03-flows/F06-visualization-and-command.md), [F07](../../03-flows/F07-diagnostics.md)

## Purpose

Execute the configured application predictably after all references are resolved.

## Capabilities

- Resolve references and callbacks before execution
- Call connected blocks directly when a value changes
- Run timed work and blocks with their own thread
- Stop endless loops and keep the rest running
- Keep retentive values

## Responsibilities

These lists repeat the approved [Domain Map](../../00-product/domain-map.md). If they differ, the Domain Map wins.

**Owns:**

- canonical live signal values and reference-signal instances;
- direct low-level callbacks established during project loading;
- block lifecycle, scheduling, propagation, feedback-cycle policy, and deferred processing;
- Runtime states, including Running, Degraded, and Faulted;
- current retentive values in non-volatile controller memory;
- startup error classification and recovery behavior.

**Does not own:**

- project editing or XML schema ownership outside Runtime consumption;
- device protocol implementations;
- visual rendering or client UI state;
- Cloud identity or Remote relay state.

## Components

The architecture status says how certain a responsibility is. The delivery status says how far its implementation is. The division of Core into Core Runtime and Core Gateway is CONFIRMED ([ADR-007](../../04-decisions/ADR-007-two-core-processes.md)).

| ID | Component | Responsibility | Container | Architecture | Delivery | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| P03.C01 | Reference Resolver | Turns identities into direct callbacks at load time | Core Runtime | CONFIRMED | URMEAZĂ | FR-012, FR-013, NFR-002 |
| P03.C02 | Signal Store | Holds the one current value of each reference signal | Core Runtime | CONFIRMED | URMEAZĂ | FR-014 |
| P03.C03 | Block Host | Creates blocks, calls their inputs, lets only one thread into a block, and runs own-thread blocks | Core Runtime | CONFIRMED | URMEAZĂ | FR-013, FR-015, NFR-002 |
| P03.C04 | Timer Service | Delivers cyclic and timed events | Core Runtime | CONFIRMED | URMEAZĂ | FR-015 |
| P03.C05 | Loop Guard | Counts steps and calls, and stops the blocks of an endless loop | Core Runtime | CONFIRMED | URMEAZĂ | FR-016 |
| P03.C06 | Runtime State | Decides Running, Degraded or Faulted and keeps the cause | Core Runtime | CONFIRMED | URMEAZĂ | FR-007, FR-047, NFR-003, NFR-011 |
| P03.C07 | Retentive Store | Keeps retained values in memory outside Core Runtime, and saves those that must survive a power cut at every change | Core Runtime | CONFIRMED | URMEAZĂ | FR-046 |
| P03.C08 | Legacy Blocks | Blocks built into Core, later also sun, weather, CCTV and interphone | Core Runtime | CONFIRMED | URMEAZĂ | FR-008, FR-053, FR-054 |
| P03.C09 | Block History | Gives a block its own database, writes in the background and answers questions for charts | Core Runtime | CONFIRMED | VIITOR | FR-051 |

## Contracts

| Contract | Name | Owner |
| --- | --- | --- |
| CT-004 | Native block interface | P03 |
| CT-008 | Local Core channel | P03 |

Their content and errors are in the [contract register](../contracts.md).

## Data and States

Owns live values, retentive values and program state. All other parts receive copies.

```mermaid
stateDiagram-v2
    [*] --> Loading
    Loading --> Running: everything resolved
    Loading --> Degraded: error outside the program
    Loading --> Faulted: error affects the program
    Running --> Degraded: endless loop stopped
    Degraded --> Running: fault cleared
    Running --> Loading: new project
    Degraded --> Loading: new project
    Faulted --> Loading: corrected project
```

## Errors

| Error | What Happens |
| --- | --- |
| Reference cannot be resolved | Loading reports the element; the state becomes Degraded or Faulted under FR-047 |
| Endless loop | Only its blocks stop; the state becomes Degraded |
| Block takes too long | Reported with its duration; an own thread is suggested |
| Block crashes | Core Runtime stops; Core Gateway reports the cause; restart is limited in number |
| Retentive store damaged | Initial values are used and the loss is reported |

## Security

Core Runtime accepts work only from Core Gateway. Package code runs here, so no login data is kept in this process.

## Tests

- **P03.T01:** A value reaches several blocks without a name lookup.
- **P03.T02:** A block can process now, keep the value, or send another value.
- **P03.T03:** A latch settles, and an inverter loop is stopped while other blocks continue.
- **P03.T04:** No block is entered by two threads at once under load.
- **P03.T05:** A retained block returns to its state after a restart, and other blocks start fresh.
- **P03.T06:** A value marked for power loss returns after a power cut.
- **P03.T07:** A very fast value is saved to NVM at most once per save interval.

## Main Risk

The execution rules were tried only in a small prototype. Speed and memory on a real controller are unknown.
