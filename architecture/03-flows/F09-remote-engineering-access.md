# F09 — Remote Engineering Access

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** Remote Future
- **Domains:** [P08](../02-domains/P08-diagnostics-operations/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md)
- **Contracts:** CT-006, CT-014, CT-016; see the [contract register](../02-domains/contracts.md)

## Purpose

An installer configures and diagnoses a controller from another location.

- **Actors:** Installer
- **Before the flow:** The owner enabled remote access. The controller is registered and online.
- **After the flow:** The connection is closed, and actions are recorded on the controller.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F09.S01 | P09.C09 Presence | Receives the controller's heartbeat about every 2 seconds | CT-016 |
| F09.S02 | Installer | Chooses the controller in Studio | — |
| F09.S03 | P09.C11 Remote Access Check | Checks that this Cloud account may reach the controller for engineering | CT-014 |
| F09.S04 | P09.C10 Private Relay | Connects Studio and the controller privately | CT-016 |
| F09.S05 | P09.C02 Protected Channel | Studio verifies the controller identity through the connection | CT-006 |
| F09.S06 | P09.C01 Core Accounts and Sessions | Core checks the installer's own account and rights | CT-006 |
| F09.S07 | P08.C01 Diagnostic Session | Diagnostics and deployment work as they do locally | CT-006 |
| F09.S08 | P09.C10 Private Relay | Closes the connection and keeps no content | CT-016 |

## Data and Visible States

- **Data:** Relayed messages, readable only at the two ends.
- **States the user can see:** Online, Offline, Connecting, Connected, Ended

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| No heartbeat for 30 seconds | Shown as offline with the last time; no connection is attempted |
| Connection lost during deployment | The active project stays; the state is checked again after reconnection |
| Account may not reach the controller | Refused before the controller is contacted |
| Link unavailable | Local access still works |

## Diagnostics

Connection times and results; never the content.

## Tests

- **F09.T01:** Application user account is refused.
- **F09.T02:** Installation over SSH is not offered.
- **F09.T03:** Link stores no content.
- **F09.T04:** Cloud is down: an open connection continues.
