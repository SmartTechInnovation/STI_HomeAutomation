# STIx Automation — Container Architecture

- **Document status:** PROPOSED FOR REVIEW
- **Architecture level:** C4 L2 — Containers
- **Primary sources:** [System Context](system-context.md), [Product Vision and Requirements](../00-product/vision-and-requirements.md), [Product Domain Map](../00-product/domain-map.md), [Product Glossary](../00-product/glossary.md)
- **Related documents:** [Data Architecture](data-architecture.md), [Security Architecture](security-architecture.md), [Deployment Architecture](deployment.md)
- **Structure source:** [STIx Product Architecture Blueprint](../../superpowers/specs/2026-12-19-stix-product-architecture-blueprint-design.md)
- **Purpose:** define the units of STIx Automation that run or deploy separately, what each one is responsible for, and how they communicate
- **Evidence boundary:** only STIx Studio has existing sources; every other container is a target

## 1. How to Read This Document

A **container** is a unit that runs or deploys separately. It is not a Docker container, a product domain or a source-code module. Components inside a container belong to Domain Design.

Status labels follow the Product Glossary. A row without a label restates a confirmed requirement or a System Context rule. In diagrams, solid lines are local MVP and dotted lines are later stages.

## 2. Container Overview

```mermaid
flowchart TB
    Studio[STIx Studio<br/>desktop application]

    subgraph Controller[Controller: Linux controller or PC]
        Gateway[Core Gateway<br/>sessions, permissions, UI, diagnostics]
        Runtime[Core Runtime<br/>execution, Drivers, Protocols, blocks]
        SSHD[External SSH service]
    end

    subgraph Client[User device]
        ViewWeb[STIx View Web<br/>in the browser]
        ViewNative[STIx View native<br/>post-MVP]
    end

    subgraph CloudSide[STIx Cloud]
        Website[Website / Cloud Web Access]
        CloudServices[Cloud Services]
    end

    LinkService[STIx Link<br/>presence and relay]
    Devices[Physical Interfaces and Devices]

    Studio <-->|projects, packages, diagnostics, users| Gateway
    Studio -->|local provisioning only| SSHD
    Gateway <-->|local channel| Runtime
    Runtime <-->|signals and IO| Devices
    Gateway <-->|UI model, values, commands| ViewWeb

    Gateway <-.-> ViewNative
    Website <-.-> CloudServices
    Studio <-.-> CloudServices
    Gateway <-.->|registration, entitlements| CloudServices
    Gateway <-.->|presence, F09, F10| LinkService
    Studio <-.->|F09| LinkService
    ViewWeb <-.->|F10| LinkService
    ViewNative <-.->|F10| LinkService
```

## 3. Container Catalog

| Container | Product Part | Responsibility | Technology | Stage |
| --- | --- | --- | --- | --- |
| **STIx Studio** | Studio | Authoring, validation, package management, provisioning, deployment, diagnostics, application-user administration. | EXISTENT: C++17, Qt 6 / QML | Local MVP |
| **Core Runtime** | Core | Loads the project, resolves references, runs blocks, Drivers and Protocols, owns canonical and retentive values. | Linux process in C++ (CONFIRMED, 2026-12-26) | Local MVP |
| **Core Gateway** | Core | The only network entry point to Core: sessions, permissions, project and package intake, UI publication, diagnostics delivery. | Linux process in C++ (CONFIRMED, 2026-12-26) | Local MVP |
| **Audio Service** | Core | Plays music in STIx rooms and controls external players, for the music player blocks; see [Multiroom Audio](audio.md) (ADR-014). | Separate Linux process; technology UNDECIDED | After the MVP (PROPOSED) |
| **Video Service** | Core | Turns camera video into a form for STIx View. Core Gateway starts it only for a project with a CCTV or interphone block; see [Live Video](camera.md). | Separate Linux process; go2rtc is PROPOSED | Nice to have, after the MVP |
| **Matter Bridge** | Core | Shows chosen functions in Apple Home, Google Home and SmartThings; see [Phones and Cars](phones-and-cars.md). | Separate Linux process; official Matter software in C++ is PROPOSED | After the MVP (PROPOSED) |
| **STIx View Web** | View | Renders the published UI model and sends commands. Served by Core Gateway. | Browser application; framework UNDECIDED | Local MVP |
| **STIx View native** | View | Installed applications for Android and iOS with the same result as in the browser; see [Phones and Cars](phones-and-cars.md). | Shared screens with native parts are PROPOSED | Post-MVP |
| **Cloud Services** | Cloud | Accounts, workspaces, Cloud Projects, hardware registration, Marketplace, entitlements, tickets. | UNDECIDED | Cloud R1 |
| **Website / Cloud Web Access** | Cloud | Public site and web access to Cloud capabilities. | UNDECIDED | Cloud R1 |
| **STIx Link** | Link | Runtime presence and message relay for F09 and F10. | [Relay on port 443](remote-access.md) (DEC-011) | Remote Future |

**STIx Library** is not a container. It is the package ecosystem: native package code runs in Core Runtime, and widget code runs in View.

**PROPOSED:** Cloud Services starts as one service with internal modules that follow the Cloud R1 order. There is no load evidence yet that justifies splitting it. Link stays separate, as FR-034 and NFR-019 require.

## 4. Main Decision: Two Core Processes

**CONFIRMED (CNQ-001, owner, 2026-12-25):** Core consists of two processes, **Core Runtime** and **Core Gateway**. The operating system starts and restarts them, and they are released together as one product.

Custom blocks and Drivers are native code loaded into the process that uses them. A defect in one can terminate that whole process.

| Option | Advantage | Cost |
| --- | --- | --- |
| **A. One process** | Simplest to build. | A faulty package also takes down login, diagnostics and the UI, so Studio cannot show what happened. Package code shares memory with credentials and network sessions. |
| **B. Runtime and Gateway** (chosen) | After a Runtime crash, the controller still answers and reports the cause. Network code and credentials are separate from package code. Slow clients cannot hold up execution. | One local channel to define and version. |
| **C. One process per package** | Strongest isolation. | Block calls would cross processes, which conflicts with direct low-level callbacks (FR-013, NFR-002). |

Option B supports FR-026 (telling an unreachable controller from an unavailable Runtime), NFR-008 and NFR-011. Propagation between blocks stays inside Core Runtime.

**Limit of option B:** it does not keep the automation running when a package crashes. The program stops until Core Runtime restarts. Physical outputs are off in that interval (CNQ-002, CONFIRMED in [ADR-011](../04-decisions/ADR-011-outputs-off-when-runtime-stops.md)).

**Revisit if** a supported platform base is too small for two processes.

## 5. Responsibilities and Boundaries

| Container | Owns | Must Not |
| --- | --- | --- |
| **STIx Studio** | Local project definition, Studio package library, My Controllers. | Execute automation logic, or store credentials in a project. |
| **Core Runtime** | Canonical and retentive values, program state, device communication state. | Accept network clients, authenticate users, or load an unverified package. |
| **Core Gateway** | Sessions, enforcement of application-user permissions, UI revisions, diagnostics delivery. | Compute automation values, access Devices, or load native packages. |
| **Audio Service** | Music playback, groups, connections to players. | Compute automation values, or accept commands from anyone but Core. |
| **Video Service** | Connections to cameras. | Record, or send a picture to a user whom Core Gateway has not checked. |
| **Matter Bridge** | Its pairings with other systems. | Show a function that the installer has not chosen, or bypass Core Gateway. |
| **STIx View** | Temporary rendered state. | Own values, reach Drivers or Devices, or administer application users. |
| **Cloud Services** | Cloud accounts, workspaces, Cloud Projects, registrations, catalog, entitlements, tickets. | Be required for local operation, or administer Individual Application Users. |
| **Website / Cloud Web Access** | Nothing; it is a client of Cloud Services. | Serve or replace STIx View Web. |
| **STIx Link** | Current presence and relay connections. | Queue, store or log application payloads, or grant Core permissions. |

## 6. Communication Between Containers

Protocols are not selected here. The last column names the contract that must be specified before implementation.

| From ↔ To | Carries | Stage | Contract Needed |
| --- | --- | --- | --- |
| Studio ↔ Core Gateway | Projects, packages, live values, diagnostics, user administration | MVP | Studio session protocol, with version negotiation |
| Core Gateway ↔ Core Runtime | Activation, values, commands, state, diagnostics | MVP | Local Core channel, with limited queues |
| View ↔ Core Gateway | UI model, revision, snapshot, live updates, commands | MVP | UI protocol, the same locally and over F10 (FR-031) |
| Core Gateway ↔ Core Gateway of a partner | Shared variables, with OPC UA; see [Controller Partners](controller-communication.md) | After the MVP (PROPOSED) | Controller exchange (CT-018) |
| Core Runtime ↔ Audio Service | Music commands, song, state, lists | After the MVP (PROPOSED) | Audio service interface (CT-019) |
| Core Gateway ↔ Cloud Services | Push notifications | After the MVP (PROPOSED) | Notification message (CT-020) |
| Core Gateway ↔ View native, Matter Bridge | Quick actions: commands and states | After the MVP (PROPOSED) | Quick actions (CT-022) |
| Core Gateway ↔ Video Service | Cameras, pictures, live video | Nice to have | Video service interface (CT-021) |
| Studio → SSH service | Core installation, initial setup, console output, terminal | MVP | Installation procedure with a verifiable result |
| Studio ↔ local network | Discovery broadcast and responses | MVP | Discovery message, without secrets |
| Core Runtime ↔ packages | Block, Driver and Protocol calls | MVP | Native ABI |
| Studio, Website, Core Gateway ↔ Cloud Services | Accounts, projects, registration, packages, entitlements, tickets | Cloud R1 | Cloud API |
| Core Gateway ↔ Link ↔ Studio / View | Presence and relayed sessions | Remote | Link protocol (DEC-011, DEC-012) |

**PROPOSED:** Core Gateway answers discovery. A controller without Core therefore does not appear in the search, and its first installation starts from an address entered in the SSH dialog (FR-028).

## 7. Key Container Flows

### 7.1 Deployment and Startup (F02, F04)

```mermaid
sequenceDiagram
    participant S as STIx Studio
    participant G as Core Gateway
    participant R as Core Runtime
    S->>G: Authenticated session, project and dependency list
    G-->>S: Missing or incompatible packages
    S->>G: Required packages
    G->>G: Verify and store as candidate
    G->>R: Activate the candidate
    R->>R: Load, resolve references, link packages
    alt no error affects the program
        R-->>G: Running, or Degraded with localized errors
        G-->>S: Actual state and new UI revision
    else an error affects the program
        R-->>G: Faulted, with component and cause
        G-->>S: Activation failed, with the errors
    end
```

FR-047 confirms the Degraded and Faulted rules. Returning to the previous project after a failed activation is proposed in Data Architecture.

### 7.2 Visualization and Command (F06)

1. View Web loads from Core Gateway, and the user logs in.
2. View sends the UI revision it knows. Core returns a new UI model if it changed, then a snapshot, then live updates.
3. A user action reaches Core Gateway, which checks that user's permission and passes the command to Core Runtime.
4. View shows the value Core reports, not the value the user requested.

### 7.3 Failure Behavior

| Failure | Expected Behavior |
| --- | --- |
| Core Runtime stops unexpectedly | Core Gateway stays reachable, reports the state and last known cause, and marks values as not current. Automatic restarts are limited in number, so that a faulty package cannot cause an endless loop (PROPOSED). |
| Blocks form an endless loop | Only those blocks stop and are shown as faulty; the rest continues in Degraded (DEC-009). |
| Core Gateway stops | Automation continues. Clients reconnect and resynchronize after its restart. |
| Studio or View disconnects | Execution is unaffected. View marks its state as stale. |
| Client is slow | It receives fewer updates; execution never waits. |
| Cloud unavailable | Local operation continues. Paid-package behavior is open (CNQ-003). |
| Link unavailable | Remote sessions end. Local operation continues. |

## 8. Deployment View

| Location | Containers | Delivered By |
| --- | --- | --- |
| Installer workstation | STIx Studio | Desktop installer |
| Controller | Core Runtime, Core Gateway, View Web files | Flash Runtime over local SSH |
| User device | Browser; later the native application | Served by the controller; later the application stores |
| Cloud hosting | Cloud Services, Website | Provider UNDECIDED |
| Link hosting | STIx Link | Separate deployment; provider UNDECIDED |

All Core containers and View Web are released together with one version. Studio and Core can have different versions, so they negotiate the protocol version when a session opens.

## 9. Traceability

| Container | Domains | Main Requirements |
| --- | --- | --- |
| STIx Studio | P01, P02, P05, P07, P08 | FR-001…FR-007, FR-010, FR-022…FR-029, FR-045 |
| Core Runtime | P01, P03, P04, P05 | FR-003, FR-007…FR-009, FR-012…FR-017, FR-046, FR-047, NFR-002, NFR-003 |
| Core Gateway | P05, P06, P08, P09 | FR-011, FR-018, FR-020, FR-022…FR-024, FR-026, FR-027, FR-032, FR-035, NFR-005, NFR-006, NFR-008, NFR-010 |
| STIx View | P06 | FR-019…FR-021, FR-031, NFR-012, NFR-016 |
| Cloud Services and Website | P05, P08, P09 | FR-029, FR-033, FR-037…FR-044, NFR-014 |
| STIx Link | P09 | FR-030, FR-031, FR-034…FR-036, NFR-019 |

Every MVP functional requirement, FR-001…FR-028 and FR-045…FR-047, has at least one owning container.

## 10. Open Questions

| ID | Question | Recommendation |
| --- | --- | --- |
| **CNQ-003** | How long do paid packages keep running when Core cannot reach Cloud? | Without limit. The right is signed for one controller, so Core can check it alone. See [Registration and Paid Packages](registration-and-packages.md). |

DEC-003, DEC-004 and DEC-010 also remain open in the Product Vision. DEC-011, DEC-012 and the part of DEC-008 for STIx View are decided in [Remote Access](remote-access.md). DEC-007 is resolved in [Cards](../02-domains/P06-visualization-experience/widgets.md) and DEC-009 in [Block Execution Model](dec-009-execution-model.md), so the design of Core Runtime and the block interface can start.

## 11. Differences from the Earlier Numbered Documents

The December documents `01`–`08` were written before the approved `00-product` set. They remain valid where the newer set is silent, for example for the direct callbacks in D-003. Where the two differ, the newer set applies. The earlier files were not changed.

| Earlier Text | Current Position |
| --- | --- |
| `01`, `06`, D-014: remote access runs through Cloud. | STIx Link is an independent service (FR-034). |
| Q-008: atomic or partial startup is undecided. | FR-047 confirms Degraded startup for errors that do not affect the program. |
| Q-009: retentive values are undecided. | FR-046 confirms their declaration and persistence. |

## 12. Review Focus

1. Confirm that Cloud can start as one service.
