# F04 — Runtime Startup

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** MVP
- **Domains:** [P01](../02-domains/P01-project-definition/README.md), [P03](../02-domains/P03-automation-execution/README.md), [P04](../02-domains/P04-device-integration/README.md), [P05](../02-domains/P05-libraries-extensibility/README.md), [P06](../02-domains/P06-visualization-experience/README.md), [P08](../02-domains/P08-diagnostics-operations/README.md)
- **Contracts:** CT-001, CT-004, CT-005, CT-007, CT-008, CT-009; see the [contract register](../02-domains/contracts.md)

## Purpose

The project runs with everything resolved, or the reason is visible.

- **Actors:** Core, started by power-on or by F02
- **Before the flow:** A candidate or an active project exists.
- **After the flow:** No XML reading or name lookup is needed during execution.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F04.S01 | P01.C05 Project Reader | Reads the project and its version | CT-001 |
| F04.S02 | P01.C03 Project Rules | Checks structure and identities | CT-001 |
| F04.S03 | P05.C03 Dependency Check | Checks that all packages are present; missing ones are requested from a connected Studio | CT-007 |
| F04.S04 | P05.C05 Package Loader | Loads the verified native packages | CT-004 |
| F04.S05 | P03.C03 Block Host | Creates built-in and package blocks with their properties | CT-004 |
| F04.S06 | P03.C01 Reference Resolver | Resolves references into direct callbacks | — |
| F04.S07 | P03.C07 Retentive Store | Restores retained values, from memory after a restart or from storage after a power cut | — |
| F04.S08 | P04.C01 Interface Manager | Opens interfaces, then Drivers, Protocols and Devices | CT-005 |
| F04.S09 | P03.C06 Runtime State | Decides Running, Degraded or Faulted | CT-008 |
| F04.S10 | P06.C01 UI Model Builder | Creates the UI model and its revision | CT-009 |
| F04.S11 | P08.C05 Core Log | Records the duration of each stage and every error | — |

## Data and Visible States

- **Data:** Project, packages, retentive values, model in memory.
- **States the user can see:** Loading, Running, Degraded, Faulted

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| Error affects the program | Faulted; after a deployment, the previous project returns |
| Error does not affect the program | Degraded, with the affected element named |
| Package missing and Studio not connected | Handled by FR-047; the missing package is named |
| Core Runtime crashes repeatedly | Restarts stop after a limit; Core Gateway stays reachable |

## Diagnostics

Each stage with its duration, and a list of errors with element identities.

## Tests

- **F04.T01:** Start with everything present: Running.
- **F04.T02:** Break an unused device: Degraded.
- **F04.T03:** Break a required reference: Faulted.
- **F04.T04:** Restart Core Runtime: retained blocks return to their state.
- **F04.T05:** Cut the power: values marked for power loss return.
