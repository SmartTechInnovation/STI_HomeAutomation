# ADR-005 — Two separate remote paths through STIx Link

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-25
- **Source:** Vision FR-030 to FR-036

## Context

Installers and end users need remote access for different reasons and with different rights.

## Decision

F09 serves engineering and F10 serves visualization. They have separate requests, rights and sessions. Both use STIx Link, which does not depend on Cloud Services and stores no content.

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| One remote connection for everything | Less work, but an end user connection could reach engineering functions |
| Relay inside Cloud | Fewer services, but a Cloud outage would also end remote access |

## Consequences

The blueprint's wording "VPN in Cloud" is replaced by the later requirements. A relay on port 443 was accepted on 2026-12-26, if it gives the same result as Loxone; see [Remote Access](../01-system-design/remote-access.md) (DEC-011).

## How to Verify

An application user cannot open F09, and an F10 session is refused every engineering request.
