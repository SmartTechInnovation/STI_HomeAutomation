# F07 — Diagnostics

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** MVP
- **Domains:** [P03](../02-domains/P03-automation-execution/README.md), [P04](../02-domains/P04-device-integration/README.md), [P07](../02-domains/P07-controller-lifecycle/README.md), [P08](../02-domains/P08-diagnostics-operations/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md)
- **Contracts:** CT-006, CT-008, CT-013; see the [contract register](../02-domains/contracts.md)

## Purpose

An installer finds the cause of a problem and makes a permitted change.

- **Actors:** Installer
- **Before the flow:** Core Gateway is reachable, even if Core Runtime is not.
- **After the flow:** No unintended modification remains, and every change is recorded.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F07.S01 | P09.C01 Core Accounts and Sessions | Opens an authorized session | CT-006 |
| F07.S02 | P07.C05 Controller Health | Shows Core state, version and faults | CT-013 |
| F07.S03 | P08.C02 Live Inspector | Subscribes to the signals and blocks on the open page | CT-013 |
| F07.S04 | P08.C01 Diagnostic Session | Sends a snapshot, then limited updates | CT-013 |
| F07.S05 | P04.C06 Communication Monitor | Supplies the state, counters and telegrams of each integration layer | CT-008 |
| F07.S06 | P08.C03 Communication Viewer | Shows them, with telegrams on request | CT-013 |
| F07.S07 | Installer | Chooses a signal, an action and a value | — |
| F07.S08 | P08.C04 Signal Modification | Checks the right and applies the change | CT-013 |
| F07.S09 | P03.C02 Signal Store | Takes the changed value, which then spreads as in F05 | CT-008 |
| F07.S10 | P08.C07 Audit Record | Records author, time, signal, old and new value | — |
| F07.S11 | P08.C02 Live Inspector | Shows the signal as modified until it is released | CT-013 |

## Data and Visible States

- **Data:** Value copies, telegrams, logs, audit record.
- **States the user can see:** Normal, Modified, Not current, Faulty

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| Core Runtime is not running | State, logs and the last cause remain available; live values do not |
| Project on the controller differs from the open one | Studio warns, and shows values only for matching elements |
| Client is slow | Updates are skipped and this is shown |
| No right | Refused and recorded |

## Diagnostics

The flow is itself diagnostic; its own data loss is shown.

## Tests

- **F07.T01:** Trace a device fault from signal to interface.
- **F07.T02:** Modify and release a signal.
- **F07.T03:** Disconnect Studio during a hold.
- **F07.T04:** Stop reading data: execution time stays the same.
