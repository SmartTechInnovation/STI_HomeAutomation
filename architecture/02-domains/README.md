# Product Domains

| Domain | Purpose | Stage | Components |
| --- | --- | --- | --- |
| [P01 — Project Definition](P01-project-definition/README.md) | Provide one portable, versioned description from which the application and its interface are derived. | MVP | 7 |
| [P02 — Engineering & Authoring](P02-engineering-authoring/README.md) | Let an installer create and maintain a valid project visually. | MVP | 8 |
| [P03 — Automation Execution](P03-automation-execution/README.md) | Execute the configured application predictably after all references are resolved. | MVP | 9 |
| [P04 — Device Integration](P04-device-integration/README.md) | Connect final devices to the signal model through Physical Interface ↔ Driver ↔ Protocol ↔ Device. | MVP | 11 |
| [P05 — Libraries & Extensibility](P05-libraries-extensibility/README.md) | Extend STIx with separately managed blocks, drivers, protocols, interfaces and widgets. | MVP; Marketplace in Cloud R1 | 9 |
| [P06 — Visualization Experience](P06-visualization-experience/README.md) | Let people see and control the application on the web, and later in native applications. | Web MVP; native post-MVP | 11 |
| [P07 — Controller Lifecycle](P07-controller-lifecycle/README.md) | Find, install, deploy to, maintain and replace controllers. | MVP; registration and replacement in Cloud R1 | 6 |
| [P08 — Diagnostics & Operations](P08-diagnostics-operations/README.md) | Make behavior, communication and faults visible, and allow controlled changes. | MVP; support tickets in Cloud R1 | 10 |
| [P09 — Identity, Cloud & Remote Access](P09-identity-cloud-remote/README.md) | Decide who may do what, and later provide Cloud records and private remote connections. | Local security in the MVP; Cloud and Remote later | 11 |

The interfaces between domains are in the [contract register](contracts.md).
