# ADR-009 — Core decides about remote access; Studio needs a second check

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-25
- **Source:** Owner's decision of 2026-12-26 on DEC-008 for STIx View; the second check for Studio is PROPOSED

## Context

People in a building should not need an online account to use their own house. Studio can change the whole program, so it needs more protection.

## Decision

**CONFIRMED:** a user of STIx View needs no Cloud account. The registered controller is found by its MAC address, and the user signs in with the user name and password of the controller. Unregistered controllers work only locally. **PROPOSED:** for Studio, the Cloud account of the installer must also be allowed to reach the controller.

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| A Cloud account for every user | Better protection against strangers, but two logins for every person in the house; refused by the owner |
| Cloud decides everything | One login, but a stolen Cloud account would control buildings |

## Consequences

The sign-in page of a registered controller can be found from the internet, because a MAC address can be guessed. Core therefore needs strong passwords and growing pauses after wrong ones; see [Remote Access](../01-system-design/remote-access.md).

## How to Verify

A user without a Cloud account signs in from outside. An unregistered controller is not reachable. Studio with a Core account but without the Cloud account is refused.
