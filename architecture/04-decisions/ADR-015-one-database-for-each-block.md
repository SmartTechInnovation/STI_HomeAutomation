# ADR-015 — One database for each block that saves history

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-26
- **Source:** Owner's words of 2026-12-26: each block that wants can create a SQLite database, named by the IUuid of the block, and all of them are in one folder. Background writing and the rule for removed blocks are PROPOSED

## Context

Charts and reports need the past, not only the last value. Only the author of a block knows what is worth saving.

## Decision

A block that wants to save data gets its own SQLite file, named by its `IUuid`. All files are in one folder. Core creates missing files when it loads a project, keeps the file of a removed block, and writes in the background. Details are in [Saved History](../01-system-design/history.md).

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| One folder for each page | Files would have to be moved whenever a block moves to another page |
| One database for all blocks | Writes less, but one fault or one careless block affects all history, and removing one block is harder |
| Each block opens files by itself | Slow storage would delay the program, and nobody could limit the space |
| History only in STIx Cloud | Charts would need internet |

## Consequences

Moving, removing and repairing one block is simple. Many files write more than one file, so Core writes in groups, once an hour. History exists only on the controller until it is exported.

## How to Verify

A moved block keeps its chart; a power cut damages no file; slow storage does not delay the program.
