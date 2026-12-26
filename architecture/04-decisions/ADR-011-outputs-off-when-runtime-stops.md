# ADR-011 — Physical outputs are off while Core Runtime is stopped

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-25
- **Source:** Owner's decision of 2026-12-25; CNQ-002

## Context

Core Runtime can stop because of a crash, an update or a new project. Equipment must then be in a known state.

## Decision

Physical outputs are off while Core Runtime is stopped. After the restart, retained blocks return to their previous state and set their outputs again. **PROPOSED:** an output can be given another setting where the hardware supports it. The Digital Output template in Studio already has one, `SafeState`, with Off, On and Keep, and Off as the default.

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| Hold the last value by default | Fewer visible interruptions, but a heater or pump could stay on without control |
| Choose a setting for every output, without a default | Precise, but easy to forget |

## Consequences

A crashed program cannot switch anything off itself. Something else must do it: a watchdog on the controller or STIx interface hardware, or the timeout setting of the Device. Each Driver must state which method it supports, and Studio must warn when an output has none. Lights and other loads also go off during a restart, so restarts must be short.

## How to Verify

Stop Core Runtime by force with real equipment connected: every supported output goes off within its stated time. Then restart it and check the retained outputs.
