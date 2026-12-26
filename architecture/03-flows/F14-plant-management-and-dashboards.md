# F14 — Plant Management and Custom Dashboards

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** Later Future
- **Domains:** [P06](../02-domains/P06-visualization-experience/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md)
- **Contracts:** CT-009, CT-014, CT-016; see the [contract register](../02-domains/contracts.md)

## Purpose

A person sees several assigned systems on one page.

- **Actors:** Normal User / Plant Manager
- **Before the flow:** DEC-015 has defined the scope. The systems are registered.
- **After the flow:** No system gained rights in another one.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F14.S01 | P09.C05 Cloud Accounts and Workspaces | Shows the plants assigned to this person | CT-014 |
| F14.S02 | Actor | Builds a page from values of these plants | — |
| F14.S03 | P09.C10 Private Relay | Opens a separate F10 connection for each system | CT-016 |
| F14.S04 | P09.C01 Core Accounts and Sessions | Each Core checks its own rights | CT-009 |
| F14.S05 | P06.C09 Multi-System Dashboards | Shows the values with their system and state | CT-009 |

## Data and Visible States

- **Data:** Plant assignment, page layout, value copies.
- **States the user can see:** Current, Partly current, Offline for each system

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| One system is offline | Only its values are marked; the others work |
| Right was withdrawn | Its values disappear at the next check |

## Diagnostics

State of each connection.

## Tests

- **F14.T01:** Combine two systems and disconnect one.
- **F14.T02:** Withdraw one plant.
