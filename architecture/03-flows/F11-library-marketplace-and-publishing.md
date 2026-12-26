# F11 — Library Marketplace and Publishing

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** Cloud R1, steps 4 and 5
- **Domains:** [P05](../02-domains/P05-libraries-extensibility/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md)
- **Contracts:** CT-003, CT-014, CT-015; see the [contract register](../02-domains/contracts.md)

## Purpose

An expert publishes a package, and an installer finds, buys or downloads it.

- **Actors:** Expert, Installer
- **Before the flow:** Both have Cloud accounts, and the expert account is approved.
- **After the flow:** A purchase always has a visible right, and a right always has a source.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F11.S01 | Expert | Uploads a package with description and terms | — |
| F11.S02 | P05.C08 Publishing | Checks format, platforms and version, then publishes it signed | CT-003 |
| F11.S03 | Installer | Searches and reads details and terms | — |
| F11.S04 | P05.C07 Marketplace Catalog | Offers download or purchase | CT-014 |
| F11.S05 | P09.C08 Entitlements | Records the purchase right for this installer | CT-015 |
| F11.S06 | P05.C02 Library Manager | Downloads the package into the Studio library | CT-003 |
| F11.S07 | P05.C04 Package Verifier | Verifies it on the controller during F02 | CT-003 |

## Data and Visible States

- **Data:** Package, terms, purchase right.
- **States the user can see:** Draft, In review, Published, Withdrawn; Free, Purchased, Installed

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| Package check fails | The expert receives the reasons; nothing is published |
| Payment fails | No right is created |
| Download damaged | Repeated |
| Package withdrawn | No new download; existing systems receive a warning |
| Refund | Only the installer who paid can ask for it, within 14 days and before another installer takes over the controller |

## Diagnostics

Version history, checks and purchase status.

## Tests

- **F11.T01:** Publish, buy, install and use a package.
- **F11.T02:** Publish the same version twice: refused.
- **F11.T03:** Interrupt a payment.
