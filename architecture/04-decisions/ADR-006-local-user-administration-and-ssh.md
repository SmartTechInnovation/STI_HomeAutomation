# ADR-006 — Users are managed in Studio, and SSH stays local

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-25
- **Source:** Vision NFR-006, FR-028 and the System Context

## Context

Rights must be clear to the owner, and installation access must not become a remote entry point.

## Decision

The owner manages application users only in Studio. SSH is used only on the local network, for installation, updates and, since the owner's request of 2026-12-26, the [terminal of Studio](../02-domains/P08-diagnostics-operations/bottom-panel.md). Its password is never saved.

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| User management in View | Convenient, but it adds an administrative function to the most exposed interface |
| SSH as the normal connection | Already available, but it gives far more access than needed |

## Consequences

Creating a user needs Studio. Core updates and the terminal need local access until a later decision. The console and diagnostics do not use SSH, so they can later work through STIx Link.

## How to Verify

View offers no user management, and no remote path offers SSH.
