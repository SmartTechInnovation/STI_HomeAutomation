# F06 — Visualization and Command

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** Web MVP; native post-MVP
- **Domains:** [P01](../02-domains/P01-project-definition/README.md), [P03](../02-domains/P03-automation-execution/README.md), [P06](../02-domains/P06-visualization-experience/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md)
- **Contracts:** CT-001, CT-008, CT-009; see the [contract register](../02-domains/contracts.md)

## Purpose

A user sees current values and controls an assigned function.

- **Actors:** End User
- **Before the flow:** Core is Running or Degraded. The owner has created the user in Studio.
- **After the flow:** The screen shows the value that Core reports.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F06.S01 | P06.C03 View Shell | Loads View from Core Gateway and asks for login | CT-009 |
| F06.S02 | P09.C01 Core Accounts and Sessions | Checks the user and opens a session | CT-009 |
| F06.S03 | P01.C06 UI Definition | Provides the interface definition from which the UI model was created | CT-001 |
| F06.S04 | P06.C02 UI Publisher | Sends the UI model if its revision changed | CT-009 |
| F06.S05 | P06.C02 UI Publisher | Sends a snapshot, then live updates | CT-009 |
| F06.S06 | End User | Uses a control | — |
| F06.S07 | P06.C06 Command Handler | Checks the right for this user and function | CT-009 |
| F06.S08 | P03.C03 Block Host | Delivers the command to the block input as a new value | CT-008 |
| F06.S09 | P06.C02 UI Publisher | Sends the resulting value | CT-009 |
| F06.S10 | P06.C07 View Synchronization | Shows the confirmed value | CT-009 |

## Data and Visible States

- **Data:** UI model, value copies, command.
- **States the user can see:** Connecting, Current, Not current, Sent, Confirmed, Refused

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| Command refused | The control shows the real value and the reason |
| Connection lost | Values are marked; the command is not repeated automatically, because its result is unknown |
| Widget fails | Its card keeps the last picture with the mark "!"; all others work |
| User was removed | The session ends |

## Diagnostics

Session, UI revision and refused commands.

## Tests

- **F06.T01:** Two users with different rights see different functions.
- **F06.T02:** Lose the connection during a command.
- **F06.T03:** Deploy a changed project while View is open.
- **F06.T04:** Send a forbidden command directly to Core.
