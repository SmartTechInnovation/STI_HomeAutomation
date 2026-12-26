# F03 — Controller Provisioning

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** MVP
- **Domains:** [P07](../02-domains/P07-controller-lifecycle/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md)
- **Contracts:** CT-006, CT-011, CT-012; see the [contract register](../02-domains/contracts.md)

## Purpose

Core is installed and verified, and the controller is saved.

- **Actors:** Installer
- **Before the flow:** The controller is on the local network and has an SSH account.
- **After the flow:** Studio can open a protected session, or shows that installation failed.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F03.S01 | P07.C01 Controller Search | Searches for controllers; a controller without Core does not answer | CT-011 |
| F03.S02 | Installer | Selects a controller or types its address, then the SSH user name and password | — |
| F03.S03 | P07.C03 Provisioning | Shows the SSH host fingerprint and connects | CT-012 |
| F03.S04 | P07.C03 Provisioning | Checks platform base, space and installed version | CT-012 |
| F03.S05 | P07.C03 Provisioning | Copies, verifies and installs Core with visible output | CT-012 |
| F03.S06 | P07.C05 Controller Health | Core starts and reports its version and state | CT-006 |
| F03.S07 | P09.C02 Protected Channel | Studio reads the controller identity over SSH and remembers it | CT-012 |
| F03.S08 | P09.C01 Core Accounts and Sessions | The first account is created | CT-006 |
| F03.S09 | P07.C02 My Controllers | Saves the controller without credentials | — |

## Data and Visible States

- **Data:** Core release, controller identity, first account.
- **States the user can see:** Connecting, Checking, Installing, Verifying, Installed, Failed

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| SSH login refused | Correct the account; nothing was changed |
| Unsupported platform | Installation stops before copying |
| Core does not start | The previous version returns, or the controller stays without Core; the console shows why |
| Host fingerprint changed | Stop and check the controller |

## Diagnostics

Full console output, without the password.

## Tests

- **F03.T01:** Install on a new controller.
- **F03.T02:** Break the network during installation, then repeat it.
- **F03.T03:** Search logs and project for the SSH password: not found.
