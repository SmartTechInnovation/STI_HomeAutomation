# ADR-013 — A card is a picture and a script

- **Architecture status:** CONFIRMED
- **Recorded:** 2026-12-26
- **Source:** Owner's words of 2026-12-26, after a working demo: "cards will go like this, this is a good strategy". The script engine and the list of actions are PROPOSED

## Context

The author of a block must be able to draw any card, such as a gauge or a gate that opens and closes. Cards of other authors must not harm the page or the building.

## Decision

A card has two files: a picture (`.svg`) whose moving parts have names, and a script (`.js`) that changes these parts when values change and returns a command after a touch. The descriptor of the block names both. STIx View changes the picture, not the script. The same script lists what the screen behind the card shows, with ready charts or the author's own drawings. Details are in [Cards](../02-domains/P06-visualization-experience/widgets.md).

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| A web page in a closed frame for each card | Every design is possible, but it was refused by the owner; native applications need a browser for each card |
| An XML card with ready elements | One look for all cards, but it was refused by the owner; one more format to learn |
| Qt/QML cards | Known from Studio, but without protection against the code of others |

## Consequences

Authors need only a drawing program and simple JavaScript. Video, 3D, maps and web pages are not possible. The list of actions must grow carefully, because every STIx View must support it.

## How to Verify

The switch, gauge and gate from the examples run with real blocks in STIx View Web and later in the native applications; a script with an endless loop does not stop the others.
