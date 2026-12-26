# ADR-008 — The controller does not change the project

- **Architecture status:** PROPOSED
- **Recorded:** 2026-12-25
- **Source:** DAQ-004 in Data Architecture

## Context

If both Studio and Core change the project, two different versions exist without a clear owner.

## Decision

Studio creates project revisions. Core runs a copy and never edits it. Lasting user settings, such as a comfort temperature, are retained values of a Switch or a special block with a card in STIx View (CONFIRMED by the owner, 2026-12-26).

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| Core writes settings into the project | One file for everything, but Studio could overwrite user changes |
| Merge changes in both directions | Flexible, but conflicts need decisions that an end user cannot make |

## Consequences

A setting that users may change needs a block with `Retain`. Studio shows them, but keeps them separate from the project.

## How to Verify

A changed setting remains after a new deployment, and the project revision stays the same.
