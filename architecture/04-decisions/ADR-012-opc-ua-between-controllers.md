# ADR-012 — Controllers exchange shared variables with OPC UA

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-26
- **Source:** Owner's proposal of 2026-12-26: "I think use OPC UA for this type of communication, but if you have a better option I'll hear you"; no better option was found, and the owner did not object in the review of the same day. The place in Core Gateway and the library are PROPOSED

## Context

A hotel has one controller in the plant room and one in each guest room. They must exchange a few values safely, and each must keep working alone.

## Decision

Controllers exchange only variables and modes that are marked as shared, as input or output. They use OPC UA with server and client, always encrypted, without a central server. Server and client run in Core Gateway. A project contains one main controller. Another controller is a Partner, whose signals are its shared variables. Details are in [Controller Partners](../01-system-design/controller-communication.md).

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| MQTT with a broker | Light, but every controller depends on the broker |
| Modbus TCP | Simple, but without a list of variables and without encryption |
| Own STIx protocol | Fits exactly, but STIx must build and secure everything, and no other system understands it |

## Consequences

Studio must create and exchange certificates, because installers should not do this by hand. Core gets one more library, probably open62541. SCADA systems can later read the shared variables, if the owner allows it.

## How to Verify

Ten rooms and one plant room on real controllers: switch one off, change values, and try to connect an unknown controller.
