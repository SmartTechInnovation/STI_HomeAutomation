# STIx Automation — System Context

- **Document status:** APPROVED FOR CONTAINER ARCHITECTURE; remaining DEC items stay tracked in their source documents
- **Architecture level:** C4 L1 — System Context, with a product-part interaction view
- **Architecture pass:** FULL — product-wide external boundaries, actors, integrations, security-sensitive access, and local/remote flows
- **Primary sources:** [Product Vision and Requirements](../00-product/vision-and-requirements.md), [Product Domain Map](../00-product/domain-map.md), [Product Glossary](../00-product/glossary.md)
- **Structure source:** [STIx Product Architecture Blueprint](../../superpowers/specs/2026-12-19-stix-product-architecture-blueprint-design.md)
- **Purpose:** define where STIx Automation ends, who interacts with it, which external systems it uses, and what crosses each boundary
- **Evidence boundary:** target architecture derived from confirmed product documents; only the existing Configurator sources were previously observed, so no target part is presented as already implemented

## 1. How to Read This Document

The **System Context** treats STIx Automation as one software system and shows its relationships with people and external systems. The supplementary product-part view exposes only the six official product names; it does not define their internal software components.

This document is not a deployment diagram and does not select protocols, VPN technology, widget runtime, or cloud providers. Those decisions belong to later documents or remain open under their DEC identifiers.

Line style in diagrams:

- **solid line** — local MVP direction or an existing local interaction requirement;
- **dotted line** — future, optional, or stage-dependent interaction;
- arrows show logical interactions, not final network routes or implementation calls.

## 2. System Boundary

### 2.1 Inside STIx Automation

| Product Element | Boundary Responsibility | Stage |
| --- | --- | --- |
| **STIx Studio** | Desktop authoring, library and controller management, deployment, flashing, connection, and diagnostics. | Local MVP |
| **STIx Core** | Linux Runtime, project loading, dependency resolution, automation execution, canonical values, UI publication, integration, and diagnostics. | Local MVP |
| **STIx View** | Web visualization and command client; native Android/iOS applications follow Web stabilization. | Web MVP; native post-MVP |
| **STIx Cloud** | Accounts, workspaces, Cloud Projects, hardware registration, Marketplace records, entitlements, and support records. | Cloud R1 and later |
| **STIx Link** | Independent Runtime presence and private remote-connectivity service for F09/F10, without application-data buffering. | Remote Future |
| **STIx Library** | Package ecosystem for manifests, blocks, drivers, protocols, interfaces, ABI artifacts, and visualization widgets. | Local MVP + Cloud distribution later |
| **Shared contracts** | `project.xml`, stable identities, manifests, package compatibility, UI revisions, diagnostics, security, and test contracts. | Defined progressively through architecture documents |

### 2.2 Outside STIx Automation

| External Actor or System | Why It Is External | Interaction with STIx Automation |
| --- | --- | --- |
| **People and roles** | Installer, Expert, End User, System Owner, and future Normal User / Plant Manager are actors, not software components. | Use Studio, View, or Cloud according to their permissions. |
| **Controller hardware** | A Linux controller or PC is a deployment host, not STIx software. | Hosts STIx Core, package storage, retentive values, and the local web-serving environment. |
| **Controller operating system** | Linux and its device endpoints are external platform services. | Provides processes, files, non-volatile storage, network access, and Physical Interfaces such as `/dev/rs485-1`. |
| **SSH service** | An integrated external OS service, not a STIx Core component. | Accepts local-only Studio provisioning, initial controller setup, Flash Runtime workflows, and the terminal of Studio (FR-061, 2026-12-26). Remote SSH is not supported. |
| **Physical Interfaces and field buses** | Hardware/OS communication endpoints and their physical topology are outside the software system. | Core accesses them through the configured integration stack; parent/child hierarchy is described in the project. |
| **Final Devices** | External equipment exposing I/O through a Protocol. | Exchanges signals and I/O through Physical Interface ↔ Driver ↔ Protocol ↔ Device. |
| **Web browser** | An external runtime environment for STIx View Web. | Renders the published UI and sends user interactions; it does not own Runtime values. |
| **Android / iOS platforms** | External operating systems and distribution environments. | Host future native STIx View applications after Web stabilization. |
| **LAN / WAN / Internet** | External communication infrastructure. | Carries local discovery, protected local sessions, Cloud access, and future Remote connectivity. |
| **Cloud and controller infrastructure providers** | Hosting, networking, certificates, payment, identity, or VPN providers are not selected by this document. | **UNDECIDED:** no unselected third-party provider is shown as an existing dependency. |

### 2.3 Integration Boundary — What Belongs to Each Side

The confirmed integration stack is:

**Physical Interface ↔ Driver ↔ Protocol ↔ Device**

| Stack Element | Inside or Outside STIx Automation | Responsibility |
| --- | --- | --- |
| **Physical Interface** | Outside software; declared inside project configuration | Physical or OS endpoint, potentially part of a parent/child Interface Hierarchy. |
| **Driver** | Inside Core / Library | Aggregates configuration and exposes generic read/write functions and integration diagnostics. |
| **Protocol** | Inside Core / Library | Intermediate communication layer between Driver and Device; may support multiple Devices. |
| **Device** | Outside | Final equipment exposing I/O and communicating through the Protocol. |

Polling is periodic reading of **signals**, not polling of interfaces or devices. A changed polled or event-driven signal updates the Reference Signal owned by Core.

## 3. Human Actors and Access Paths

| Actor | Goals | Product Access | Authorization Boundary |
| --- | --- | --- | --- |
| **Installer** | Create projects, manage libraries and controllers, install Core, configure systems, and diagnose applications. | Studio locally; Cloud workspaces when enabled; F09 for Remote Engineering. | Engineering permissions; Remote access does not bypass Core authentication. |
| **Community Contributor / Expert** | Contribute blocks, drivers, protocols, interfaces, widgets, ideas, and issue reports; publish Marketplace software. | Local contribution workflows; Cloud expert account and Marketplace in Cloud R1. | Expert publishing rights and commercial records are separate from installer engineering rights. |
| **End User** | View and control an automation application. | STIx View Web locally; native later; F10 for Remote Visualization. | Only assigned application functions; no installer authority through F10. |
| **System Owner** | Create and administer Individual Application Users, such as children or guests, and assign their application permissions. | Exclusively STIx Studio; View is only for user authentication/application use, and Cloud does not administer these users. | Core enforces assigned permissions; owner credentials are not shared. |
| **Normal User / Plant Manager** | Manage assigned plants and, later, monitor multiple systems through custom dashboards. | Cloud and View in later-future stages. | Scope remains UNDECIDED under DEC-015. |

## 4. C4 Level 1 — System Context

```mermaid
flowchart LR
    Installer[Installer]
    Expert[Community Contributor / Expert]
    Owner[System Owner]
    User[End User]
    Manager[Normal User / Plant Manager]

    STIx[STIx Automation]

    Browser[Web Browser]
    Mobile[Android / iOS Platform]
    Linux[Controller Hardware and Linux OS]
    SSH[External SSH Service]
    Physical[Physical Interfaces and Field Buses]
    Devices[Final Devices]

    Installer -->|authors deploys and diagnoses| STIx
    Expert -->|contributes and publishes| STIx
    Owner -->|assigns application access| STIx
    User -->|views and controls| Browser
    Browser -->|UI interactions| STIx
    STIx -->|published UI and live values| Browser
    User -.->|future native access| Mobile
    Mobile -.->|future native interactions| STIx
    Manager -.->|future plant management| STIx

    STIx -->|installs and monitors Core| Linux
    STIx -->|provisioning commands| SSH
    SSH -->|controller access| Linux
    STIx <-->|signal IO through integration stack| Physical
    Physical <-->|physical communication| Devices
```

STIx Core is the STIx Automation element deployed on the controller. The black-box diagram intentionally does not show Studio, Core, View, Cloud, Link, and Library as separate external systems; they are parts of the same product.

## 5. Product-Part Interaction Context

```mermaid
flowchart TB
    Installer[Installer]
    Expert[Expert]
    Owner[System Owner]
    User[End User]

    Studio[STIx Studio]
    Core[STIx Core]
    View[STIx View]
    Cloud[STIx Cloud]
    Link[STIx Link]
    Library[(STIx Library)]

    SSH[External Controller SSH]
    Physical[External Physical Interface Hierarchy]
    Devices[External Final Devices]

    Installer --> Studio
    Expert --> Studio
    Owner -->|creates and administers application users| Studio
    User --> View

    Studio -->|project and deployment| Core
    Studio <-->|protected diagnostics and signal operations| Core
    Studio -->|Flash Runtime| SSH
    Studio <-->|local package management| Library
    Core <-->|loads verified packages| Library
    Core <-->|local UI model snapshot commands and live updates| View

    Core <-->|Driver and Protocol integration| Physical
    Physical <-->|field-bus communication| Devices

    Studio <-.->|F08 Cloud Projects and workspaces| Cloud
    Expert <-.->|Marketplace publishing| Cloud
    Cloud <-.->|Marketplace packages| Library
    Core <-.->|hardware registration and entitlement validation| Cloud

    Studio <-.->|F09 Remote Engineering| Link
    Link <-.->|F09 Remote Engineering| Core
    View <-.->|F10 Remote Visualization| Link
    Link <-.->|F10 Remote Visualization| Core
    Core -.->|heartbeat and presence| Link
```

The F09/F10 lines are **logical remote relationships**, not a selected network topology. The final transport is UNDECIDED under DEC-011. Each remote session still requires Core authentication and authorization.

## 6. Product-Part Responsibilities at the Boundary

| Product Part | Receives from Outside | Sends to Outside | Never Owns or Does |
| --- | --- | --- | --- |
| **Studio** | Installer and System Owner actions, local project files, package content, controller discovery responses, local SSH output, Runtime diagnostics. | Projects, packages, local provisioning commands, application-user administration, diagnostic modifications, Cloud Project saves. | Automation execution, canonical live values, or delegation of application-user administration to View/Cloud. |
| **Core** | Project and packages, Physical Interface/Device I/O, authorized Studio and View operations, presence/entitlement responses. | Canonical-value updates, UI models, diagnostics, device outputs, heartbeat, installation/health state. | Project authoring, Cloud account ownership, or client-rendered state. |
| **View** | Published UI models, UI revisions, snapshots, live values, user actions. | Authorized application commands and resynchronization requests. | Canonical Runtime values or direct Driver/Protocol access. |
| **Cloud** | Accounts, workspaces, Cloud Projects, hardware registrations, Marketplace content, purchases, support tickets. | Cloud records, entitlements, package catalog results, account and workspace permissions. | Local-only project requirement, Runtime live values, Link application payloads, or administration of Individual Application Users. |
| **Link** | Runtime heartbeat and authorized F09/F10 connection messages. | Presence state and retransmitted private-connection messages. | Application-data queue, history, persistent payload copy, or Cloud Project storage. |
| **Library** | Versioned package artifacts and metadata from local or Marketplace distribution. | Manifests, ABI packages, drivers, protocols, interfaces, and widget packages after compatibility/integrity checks. | Purchaser identity, entitlement records, or arbitrary unverified execution. |

## 7. Communication Channel Catalog

| Channel | Purpose and Data | Stage | Security and Boundary Rule |
| --- | --- | --- | --- |
| **Studio ↔ Core — Project Deployment** | Transfers portable `project.xml` content and coordinates activation. | Local MVP | Protected Studio ↔ Core channel; no credentials or native binaries in the project. |
| **Studio / Cloud → Core — Package Transfer** | Supplies missing or updated verified packages and dependency metadata. | Local MVP; Cloud later | Compatibility and integrity are checked before linking or activation. |
| **Studio ↔ Core — Diagnostics** | Snapshots, live signal/IO observations, logs, telegrams, and authorized modifications. | Local MVP; F09 later | Encrypted local/remote sessions, Runtime authorization, audit, and backpressure. |
| **Studio ↔ Controller — Discovery** | STIx-specific local broadcast and deduplicated controller responses. | Local MVP | Discovery is not authentication and does not authorize control. |
| **Studio → SSH → Controller** | Local-only initial setup, Runtime installation/update commands, console output, and the terminal of Studio. | Local MVP | Remote SSH is not supported; SSH is separate from discovery, Runtime control, and project storage. |
| **Core ↔ View — Local UI** | Published UI model, revisions, snapshots, live updates, commands, and resynchronization. | Web MVP | Protected control channel; View has no direct Driver or Device access. |
| **Studio ↔ Cloud — Cloud Projects** | Account/workspace access and optional project save/reopen. | Cloud R1 | Independent of F09/F10 and not required for local projects. |
| **Studio / Expert ↔ Cloud — Identity and Marketplace** | Accounts, expert publishing, package search, downloads, purchases, and support. | Cloud R1 | Cloud permissions, Marketplace content, and entitlements have distinct owners. |
| **Core / Studio ↔ Cloud — Hardware and Entitlements** | Hardware registration, Runtime assignment, license validation, and replacement coordination. | Cloud R1 | Cloud owns records; Core enforces technical activation. |
| **Studio ↔ Link ↔ Core — F09** | Private Remote Engineering for configuration and diagnostics. | Remote Future | Installer-specific authorization; transport UNDECIDED; no Cloud Project prerequisite. |
| **View ↔ Link ↔ Core — F10** | Private Remote Visualization and application control. | Remote Future | End-user authorization; no engineering authority; transport UNDECIDED. |
| **Core → Link — Presence** | Persistent availability connection and approximately 2-second heartbeat. | Remote Future | Offline after 30 seconds without valid heartbeat; recovery follows DEC-012. |
| **Core Integration Stack — Physical Interface ↔ Driver ↔ Protocol ↔ Device** | Signal polling, events, I/O, protocol telegrams, and communication state. | Local MVP | Physical Interface and Device are external; Driver and Protocol are product software within Core/Library. |

## 8. Data Crossing the System Boundary

| Data or State | Authoritative Owner | Boundary Copy or Exchange | Prohibited Boundary Assumption |
| --- | --- | --- | --- |
| **Local project definition** | P01 / P02 — local `project.xml` | Studio ↔ Core; optional Studio ↔ Cloud copy | Cloud is not required for local authoring or execution. |
| **Packages and manifests** | P05 / STIx Library | Local or Marketplace distribution to Studio and Core | Package possession is not proof of paid entitlement. |
| **Canonical live values** | P03 / STIx Core | Copies and updates to Studio and View | View, Studio, Cloud, and Link do not become value owners. |
| **Retentive values** | P03 / controller non-volatile memory | Restored by Core after restart or power cycle | Portable `project.xml` stores declarations, not changing values. |
| **Device I/O and communication state** | P04 / Core integration stack | Signal updates to P03; diagnostics to Studio | Physical Interface and Device are not canonical application-value owners. |
| **UI definition** | P01 / project and referenced packages | Core derives the published UI model | A rendered client does not redefine the portable project. |
| **Published UI revision and snapshot** | P06 / Core | Core → View | A stale client copy is not presented as current. |
| **User and diagnostic commands** | Authorized actor through View or Studio | View/Studio → Core for permission and execution handling | A client never writes around Core authorization. |
| **Cloud identity and workspace records** | P09 / Cloud | Cloud ↔ Studio, View, Core as stage requires | Local project files are not credential stores. |
| **Individual Application Users and permissions** | P09; Core enforces assigned permissions | System Owner → Studio for exclusive administration; View only for authentication/application use | Cloud and View provide no administration path; credential storage is defined in Data/Security Architecture. |
| **Entitlements and hardware assignment** | P09 / Cloud | Validation and activation results to Core/Studio | Package catalog and entitlement records are separate states. |
| **Remote presence** | P09 / Link | Core heartbeat → Link; availability to authorized clients | Presence is not authentication and not application-data history. |
| **Support tickets** | P08 / Cloud support records | User/Installer ↔ Cloud | Link does not own operational support records. |

## 9. Website and STIx View Web Separation

**CONFIRMED:** STIx View Web and STIx Website / Cloud Web Access are **separate applications**, not two views of the same application:

| Surface | Responsibility | Stage |
| --- | --- | --- |
| **STIx View Web** | Separate controller-served application derived from the current project, with live values and authorized commands. | Local MVP; F10 later |
| **STIx Website / Cloud Web Access** | Separate Cloud-hosted application for the public product entry point, accounts, workspaces, Marketplace, hardware registration, and support. It belongs to the Cloud product surface, not to View. | Cloud stages |

The Website is not a prerequisite for opening a controller's local STIx View Web interface. The two applications have independent deployment and availability boundaries, although they may share a design system. Neither STIx View nor Cloud Web Access administers Individual Application Users; their creation and administration occur exclusively in STIx Studio. The exact web containers, hosting, routing, and shared authentication mechanisms are defined in `containers.md` and `security-architecture.md`.

## 10. Stage Boundaries

### 10.1 Local MVP

The local path requires only Studio, Core, View Web, Library, the controller host, SSH for provisioning, and integrated Physical Interfaces/Devices:

**Create Project → Prepare Deployment → Controller Provisioning → Runtime Startup → Signal Propagation / Visualization / Diagnostics**

Cloud and Link availability is not required. Native mobile applications are post-MVP.

### 10.2 Cloud R1

Cloud adds identity/workspaces, Cloud Projects, hardware registration, Marketplace/publishing, paid licensing and support in the order approved in the Product Vision. These capabilities do not merge Cloud and Link into one service.

### 10.3 Remote Future

Link adds two independent logical access paths:

- **F09:** Studio ↔ Link ↔ Core for Installer engineering;
- **F10:** View ↔ Link ↔ Core for End-User visualization/control.

Cloud Projects remains optional for both. Link does not buffer application data.

### 10.4 Later Future

Normal-user plant management and custom multi-system dashboards remain later-future capabilities under DEC-015.

## 11. System Boundary Rules

1. **Local-first:** Studio, Core, View Web, and Library provide the approved local path without Cloud or Link.
2. **Runtime authority:** Core owns canonical live values; clients receive copies or request authorized changes.
3. **Portable project:** `project.xml` contains declarations and stable identities, never credentials, private keys, native binaries, or controller-local live state.
4. **Integration boundary:** Physical Interface and Device are external; Driver and Protocol are internal product software delivered through Core/Library.
5. **Interface hierarchy:** parent/child Physical Interface relationships are project configuration and must survive deployment.
6. **Signal polling:** polling reads signals periodically; it is not defined as polling an interface or device object.
7. **No UI shortcut:** View and widgets never bypass Core to access Drivers, Protocols, Physical Interfaces, or Devices.
8. **Discovery separation:** discovery identifies candidates but does not authenticate a controller or authorize a session.
9. **Local-only SSH:** initial setup and Flash Runtime use local SSH only; remote SSH provisioning is not supported, and SSH remains distinct from Runtime communication and diagnostics.
10. **Cloud/Link independence:** Cloud records and Remote presence/relay are separate services and failure domains.
11. **F09/F10 separation:** engineering and visualization have different actors, permissions, contracts, and tests.
12. **No Remote payload retention:** Link retransmits messages without application-data queue, history, or persistent payload copy.
13. **Cloud Projects optional:** F08 is not a prerequisite for local operation, F09, or F10.
14. **Package/entitlement separation:** Library owns package content; Cloud owns purchase and entitlement records; Core enforces activation.
15. **No unselected provider assumption:** third-party hosting, identity, payment, and VPN technologies remain absent until explicitly chosen.
16. **Web-first:** native mobile follows Web UI stabilization and does not change Core ownership.
17. **Studio-only application-user administration:** System Owners create and administer Individual Application Users exclusively in Studio; View is only for authentication/application use, Cloud has no administration path, and Core enforces permissions.
18. **Separate web applications:** STIx View Web is controller-served; STIx Website / Cloud Web Access is a separate Cloud-hosted application. Their deployment and availability are independent.

## 12. Open Context Questions and Decisions

| ID | Open Item | Impact | Current Direction |
| --- | --- | --- | --- |
| **SCQ-001** | Which product surface hosts System Owner management of Individual Application Users and permissions? | Container responsibility and UI/security flows | **RESOLVED:** users are created and administered exclusively in STIx Studio. View is only for authentication/application use; Cloud has no administration path; Core enforces permissions. |
| **SCQ-002** | Which protected remote path carries Flash Runtime / SSH when Core is unavailable or not installed? | Remote provisioning, recovery, and the boundary between SSH and F09 | **RESOLVED:** no remote SSH path is provided. Initial controller setup and Flash Runtime are local-only. No alternative remote update mechanism is assumed. |
| **DEC-007** | What widget contract, runtime environment, and sandbox/API are approved? | View and Library boundary | **RESOLVED 2026-12-26:** a card is a picture (`.svg`) and a script (`.js`). See [Cards](../02-domains/P06-visualization-experience/widgets.md). |
| **DEC-008** | How are F09/F10 authorized separately and mapped to Core permissions? | Remote actor and permission boundaries | F10 decided 2026-12-26: account on the controller, no Cloud account. F09: two checks PROPOSED. See [Remote Access](remote-access.md). |
| **DEC-010** | What offline behavior do View clients have? | Browser/mobile state outside Core | Cache, stale display, and disconnected commands open. |
| **DEC-011** | What is the final Remote transport? | F09/F10 topology and external dependencies | **ACCEPTED 2026-12-26:** a private relay on port 443, if it gives the same result as Loxone. See [Remote Access](remote-access.md). |
| **DEC-012** | How does Remote presence reconnect and recover? | Link/Core availability behavior | **ACCEPTED 2026-12-26**, see [Remote Access](remote-access.md). |
| **DEC-013** | What commercial rules apply to Marketplace publishing? | External payment/provider boundaries | Deferred for later review; no provider assumed. |
| **DEC-014** | How are paid entitlements transferred during replacement? | Cloud/Core/controller lifecycle | Direction confirmed; protocol open. |
| **DEC-015** | What is the final plant and dashboard scope? | Future Cloud/View boundary | Later-future placement confirmed; scope open. |

SCQ-001 and SCQ-002 are resolved System Context decisions. Application-user administration is Studio-only, and initial setup/Flash Runtime is local-only over SSH. Credential storage and the detailed local security mechanism remain within Data and Security Architecture; no remote provisioning transport is introduced.

## 13. Current Implementation Evidence Boundary

The previously inspected sources contain Configurator functionality for projects, XML, descriptors, pages, and QML editing. No STIx Core, Cloud, Link, or View application sources were provided in the inspected project evidence.

Therefore:

- **Studio** has existing implementation evidence, detailed separately under `90-current-implementation` when that map is produced;
- **Core, Cloud, Link, and View** are target product parts in this document;
- this System Context makes no claim that their target interactions are already implemented;
- no code-level debt or convention finding is made in this document because the current implementation was not reinspected.

## 14. Review Focus

1. Are the internal/external system boundaries correct, especially controller OS, SSH, Physical Interfaces, Driver, Protocol, and Devices?
2. Does the communication catalog cover every intended interaction without merging F08, F09, and F10?
3. Is the product-part interaction view clear enough to show the complete local, Cloud, and Remote product picture?

SCQ-001 and SCQ-002 are resolved and no longer require review choices: application-user administration is Studio-only, and initial setup/Flash Runtime is local-only over SSH. The separation between STIx View Web and STIx Website / Cloud Web Access is also confirmed: they are separate applications.
