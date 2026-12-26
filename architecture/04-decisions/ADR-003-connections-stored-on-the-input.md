# ADR-003 — Connections are stored on the input

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-25
- **Source:** Connection Editor design of 2026-12-19; owner's D-015 to D-018

## Context

One output can feed many inputs, and one input can receive several outputs. Two lists of the same connection could contradict each other.

## Decision

Each connection is stored once, as `Input/Source@Ref` with the identity of the output. Core builds the list of callbacks on the output while loading. The editor does not reject types or cycles; the block handles values, and Core handles loops.

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| Store on both sides | Faster lookup in the file, but it can become inconsistent |
| A separate list of connections | Clear, but every move and delete needs changes in two places |

## Consequences

Deleting an element must also remove the references to it, in the same undo step. Missing sources are kept and shown.

## How to Verify

The twelve tests in the Connection Editor design pass.
