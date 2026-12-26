# ADR-002 — One portable project file with stable identities

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-25
- **Source:** Vision FR-001, FR-002, NFR-001; owner's D-002 and D-004

## Context

Studio, Core and later Cloud must understand the same project. Names and positions change while an engineer works.

## Decision

`project.xml` describes the whole application. Every element has a stable identity, and references use identities, never names or list positions. The file holds no binary code, passwords or purchase rights.

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| Database per project | Better for very large projects, but harder to copy, compare and archive |
| References by name | Easier to read, but renaming breaks them |

## Consequences

The format needs a version and upgrades. Unknown content must survive saving. Names are shown to people only.

## How to Verify

A project survives save, reload, upgrade and copying with all identities and references.
