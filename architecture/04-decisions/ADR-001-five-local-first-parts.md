# ADR-001 — Separate parts that work locally first

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-25
- **Source:** Vision FR-034 and NFR-009; owner's D-001 and D-014

## Context

STIx needs a desktop tool, a controller program, user interfaces and later Cloud functions. A building must keep working without the internet.

## Decision

STIx consists of Studio, Core, View, Cloud and Link, with packages in STIx Library. Studio, Core and View Web work without Cloud. Link is a separate service from Cloud.

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| One application on the controller that also edits projects | The controller would need a full desktop interface, and a crash in editing could stop automation |
| Cloud at the center | Simpler accounts, but an internet outage would stop work |

## Consequences

Every interface between parts needs a versioned contract. Cloud functions must never become a hidden requirement of the MVP.

## How to Verify

The MVP exit scenario runs on a network without internet access.
