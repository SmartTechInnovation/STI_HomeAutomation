# ADR-007 — Core runs as two processes

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-25
- **Source:** Owner's decision of 2026-12-25; CNQ-001 in Container Architecture

## Context

Network connections and logins are exposed to attacks and overload. Package code can crash.

## Decision

Core Runtime executes automation and Drivers. Core Gateway handles Studio, View and later Cloud and Link connections.

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| One process | Less work and memory, but a crash in either part stops both, and package code can read login data |
| One process for each block | Strongest protection, but slow callbacks and high memory use |

## Consequences

A local channel between the two must be specified (CT-008). Both are installed and released as one product. Core uses a little more memory. Blocks and Drivers all stay in Core Runtime, so their callbacks remain direct. Automation still stops if Core Runtime crashes; physical outputs are then off (CNQ-002).

## How to Verify

Stopping Core Gateway does not interrupt automation. After a Core Runtime crash, the cause is visible in Studio.
