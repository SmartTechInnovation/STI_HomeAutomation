# ADR-014 — Audio is a separate service for STIx rooms and external players

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-26
- **Source:** Owner's words of 2026-12-26: "i agree we need separate service"; "we need to achive multiroom audio at the final. But also we need to connect to external players". The parts, connectors and order are PROPOSED

## Context

Music must play in several rooms in step, and players that the house already has must be controlled too. Playing sound must not delay automation.

## Decision

An audio service runs as a separate process. Each room has one music player block, which controls the service. The service plays STIx rooms itself and controls external players through connectors, with the same commands for both. Details are in [Multiroom Audio](../01-system-design/audio.md).

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| Play the sound in Core Runtime | A fault or a heavy load in the sound would disturb automation |
| Only external players | No own multiroom audio, which is the final goal |
| A different block for each brand | The program would change whenever a player is replaced |

## Consequences

One more process must be installed, updated and watched. Rooms of different systems do not play in step with each other. AirPlay and Spotify Connect need agreements with their owners.

## How to Verify

One block controls an external player and a STIx room; automation continues when the service is stopped by force; two STIx rooms play without an audible echo.
