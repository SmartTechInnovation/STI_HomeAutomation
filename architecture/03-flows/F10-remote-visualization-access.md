# F10 — Remote Visualization Access

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** Remote Future
- **Domains:** [P06](../02-domains/P06-visualization-experience/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md)
- **Contracts:** CT-009, CT-016; see the [contract register](../02-domains/contracts.md)

## Purpose

An end user controls the application from outside the building.

- **Actors:** End User
- **Before the flow:** The controller is registered, and the owner enabled remote access. The user exists on Core and needs no Cloud account.
- **After the flow:** The user had no engineering right at any time.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F10.S01 | End User | Opens the address with the MAC address of the controller, or adds the MAC address in the application | — |
| F10.S02 | P09.C11 Remote Access Check | Checks that the controller is registered and allows remote access, and redirects to its generated address | CT-016 |
| F10.S03 | P09.C10 Private Relay | Connects both sides privately, separately from F09; the browser receives View from the controller | CT-016 |
| F10.S04 | P09.C02 Protected Channel | View verifies the controller identity | CT-009 |
| F10.S05 | P09.C01 Core Accounts and Sessions | Core checks user name and password | CT-009 |
| F10.S06 | P06.C02 UI Publisher | Continues with F06, step 4 | CT-009 |
| F10.S07 | P09.C10 Private Relay | Closes the connection and keeps no content | CT-016 |

## Data and Visible States

- **Data:** The same UI data as in F06.
- **States the user can see:** Offline, Connecting, Current, Not current

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| Controller offline | Shown clearly; old values are marked |
| Slow connection | Fewer updates; commands keep their order |
| Browser cannot verify the controller | Access is refused; the solution is proposed in Remote Access, section 4 |
| Unknown or unregistered controller, or remote access turned off | The same general message for all three |
| Wrong password | Refused with growing pauses |

## Diagnostics

Connection times and results; never the content.

## Tests

- **F10.T01:** Compare rights locally and remotely: identical.
- **F10.T02:** Try an engineering request: refused.
- **F10.T03:** Connect without a Cloud account.
- **F10.T04:** Ask for invented MAC addresses: the answer does not show which exist.
- **F10.T05:** Switch between local and remote access without old values shown as current.
