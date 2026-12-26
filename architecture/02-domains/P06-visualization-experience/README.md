# P06 — Visualization Experience

- **Document status:** PROPOSED FOR REVIEW; the domain boundary is CONFIRMED in the [Domain Map](../../00-product/domain-map.md)
- **Stage:** Web MVP; native post-MVP
- **Flows:** [F04](../../03-flows/F04-runtime-startup.md), [F05](../../03-flows/F05-signal-propagation.md), [F06](../../03-flows/F06-visualization-and-command.md), [F10](../../03-flows/F10-remote-visualization-access.md), [F14](../../03-flows/F14-plant-management-and-dashboards.md)

## Purpose

Let people see and control the application on the web, and later in native applications.

## Capabilities

- Create the interface from the project
- Show current values and accept commands
- Show clearly when values are not current
- Load widgets from packages

## Responsibilities

These lists repeat the approved [Domain Map](../../00-product/domain-map.md). If they differ, the Domain Map wins.

**Owns:**

- Runtime-published UI models, UI revisions, and initial value snapshots;
- widget interpretation, visual composition, themes, navigation, and client rendering;
- binding of widget instances to stable Runtime identities;
- declared user actions, permission-checked commands, and live updates;
- client cache, stale-state presentation, reconnect, and resynchronization;
- future custom multi-system dashboards, subject to DEC-015.

**Does not own:**

- canonical Runtime values or automation decisions;
- unrestricted native or Runtime API access from a widget;
- native mobile delivery before the Web UI has stabilized;
- the Remote transport itself;
- the separate STIx Website / Cloud Web Access application for accounts, workspaces, Marketplace, hardware registration, and support.

## Components

The architecture status says how certain a responsibility is. The delivery status says how far its implementation is. The division of Core into Core Runtime and Core Gateway is CONFIRMED ([ADR-007](../../04-decisions/ADR-007-two-core-processes.md)).

| ID | Component | Responsibility | Container | Architecture | Delivery | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| P06.C01 | UI Model Builder | Creates the interface model from the project and gives it a revision | Core Gateway | CONFIRMED | URMEAZĂ | FR-018 |
| P06.C02 | UI Publisher | Sends model, snapshot and live updates to each client | Core Gateway | CONFIRMED | URMEAZĂ | FR-020, FR-021, NFR-008, NFR-016 |
| P06.C03 | View Shell | Login, navigation, themes and rendering in the browser | STIx View Web | CONFIRMED | URMEAZĂ | FR-020, FR-021 |
| P06.C04 | Standard Widgets | The widgets of STIx for switches, values and texts | STIx View Web | PROPOSED | URMEAZĂ | FR-018, FR-020 |
| P06.C05 | Widget Host | Runs the scripts of cards safely and changes their pictures | STIx View Web | PROPOSED | URMEAZĂ | FR-019, NFR-012 |
| P06.C06 | Command Handler | Checks the right and passes a command to Core Runtime | Core Gateway | CONFIRMED | URMEAZĂ | FR-020, NFR-006 |
| P06.C07 | View Synchronization | Keeps the local copy, marks old values and reconnects | STIx View Web | CONFIRMED | URMEAZĂ | FR-021, NFR-016 |
| P06.C08 | Native View | Android and iOS application | STIx View native | CONFIRMED | VIITOR | FR-021, FR-031 |
| P06.C09 | Multi-System Dashboards | Values from several systems on one page | Cloud Services and STIx View Web | PROPOSED | VIITOR | FR-039 |
| P06.C10 | Push Notifications | Sends push notifications to STIx View | Core Runtime, Core Gateway and Cloud Services | CONFIRMED | VIITOR | FR-052 |
| P06.C11 | Quick Actions | One short list of commands and states for widgets, shortcuts, phone automations and cars | Core Gateway and STIx View native | PROPOSED | VIITOR | FR-055, FR-056, FR-057 |

## Contracts

| Contract | Name | Owner |
| --- | --- | --- |
| CT-009 | UI protocol | P06 |
| CT-010 | Widget contract | P06 |
| CT-020 | Push notification message | P06 |
| CT-022 | Quick actions | P06 |

Their content and errors are in the [contract register](../contracts.md).

## Data and States

Owns the UI revision and temporary screen state. Values belong to P03.

View is **Connecting**, **Current**, **Not current** or **Signed out**. A command is **Sent**, **Confirmed** or **Refused**.

## Errors

| Error | What Happens |
| --- | --- |
| Connection lost | Values are marked as not current; commands are disabled until synchronization ends (PROPOSED for DEC-010) |
| Command refused | The control returns to the real value and shows the reason |
| Widget fails | PROPOSED: its card keeps the last picture with the mark "!"; the error is in diagnostics, and all other widgets work |
| UI revision changed | View loads the new model, then a new snapshot |

## Security

View shows only what the user may see, and Core checks every command again. A widget cannot reach the login, network or other blocks, and sends a command only after a touch by a person.

## Tests

- **P06.T01:** A project change appears in View without rebuilding it.
- **P06.T02:** After reconnection, no old value is shown as current.
- **P06.T03:** A user cannot control a function that was not assigned, even with a direct request.
- **P06.T04:** A failing widget does not affect automation.
- **P06.T05:** A slow browser does not delay blocks.

## Main Risk

[Cards](widgets.md) are confirmed as picture and script. Dragging and entering values are not designed yet.
