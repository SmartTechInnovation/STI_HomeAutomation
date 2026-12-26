# ADR-004 — Direct callbacks, with an own thread where needed

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-25
- **Source:** Owner's words of 2026-12-25; FR-013 to FR-016, FR-047

## Context

Reactions must be as fast as possible, but a slow or waiting block must not stop the others.

## Decision

An output calls the callbacks of its connected inputs directly. A block may only store the value and wait for an external or cyclic event. A block that waits can have its own thread. An endless loop stops only its own blocks, and Core continues in Degraded state.

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| Fixed scan cycle | Predictable order, but every reaction waits for the next cycle |
| One queue for all values | Simple ordering, but slower, and one slow block delays all others |

## Consequences

Blocks can be called from different threads, so Core must let only one thread into a block at a time. The supporting rules are proposed in [DEC-009](../01-system-design/dec-009-execution-model.md).

## How to Verify

Load tests with crossed connections, slow blocks and both kinds of loops.
