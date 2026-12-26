# ADR-010 — Two levels of retention: Retain RAM and Retain NVM

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-25
- **Source:** Owner's decisions of 2026-12-25 and 2026-12-26; design in [Retention Strategy](../01-system-design/retention-strategy.md)

## Context

The owner decided that a block marked to retain returns to its previous state after a restart, that other blocks start fresh, that user settings survive a power cut, and that non-volatile memory must not be overused. These points are CONFIRMED.

## Decision

**CONFIRMED:** a block can be marked **Retain RAM** or **Retain NVM**; without a mark it starts fresh. Retain RAM survives a restart of Core Runtime, but not a power cut. Retain NVM survives both. A retained value is saved at every change, and the block keeps it, not the variable (2026-12-26). **PROPOSED:** both are kept in a memory file outside Core Runtime, and Retain NVM is also saved to storage with SQLite. **CONFIRMED (2026-12-26):** for NVM, a very fast value is saved at most once per save interval. The normal interval is 1 second, and the installer can change it in the properties of the block.

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| Write every change to storage without any limit | Loses nothing, but one fast value wears out flash memory quickly |
| Redis | Fits the idea, but adds a service to every controller and still needs storage for power cuts |
| One level for all retained values | Simpler to explain, but every retained state would be written to storage |

## Consequences

Studio shows the level clearly. A setting is safe at once. Only a very fast value can be older after a power cut, at most by the save interval.

## How to Verify

The tests in Retention Strategy, Section 7.
