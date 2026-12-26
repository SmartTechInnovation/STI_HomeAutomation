# STIx Automation — Product Domain Map

- **Document status:** APPROVED FOR SYSTEM DESIGN; open decisions remain tracked in Section 11
- **Architecture pass:** FULL — product-wide ownership and cross-domain flows; no source-code reassessment in this document
- **Scope:** product domains, ownership, product-part participation, and end-to-end flows
- **Primary source:** [STIx Automation Product Vision and Requirements](vision-and-requirements.md)
- **Structure source:** [STIx Product Architecture Blueprint](../../superpowers/specs/2026-12-19-stix-product-architecture-blueprint-design.md)
- **Purpose:** assign every product capability and state to a clear domain before defining containers and software components
- **Evidence boundary:** confirmed product requirements and owner decisions; this map makes no claim that target capabilities are already implemented

## 1. How to Read This Document

A **product domain** is a capability and responsibility boundary. It is not an application, source-code module, team, or deployment unit. One product part can host several domains, and one domain can span several product parts through explicit contracts.

The five software parts are **STIx Studio** (Configurator), **STIx Core** (Runtime), **STIx Cloud**, **STIx Link** (Remote connectivity), and **STIx View** (Visualisation). **STIx Library** is the supporting package ecosystem, not a sixth software part. Domain participation does not change the confirmed product boundaries:

- local projects do not require Cloud;
- Runtime owns live automation values;
- Cloud and Remote are independent services;
- Remote does not buffer application data;
- Visualisation does not own canonical Runtime values.

The requirement IDs in this document are defined in [vision-and-requirements.md](vision-and-requirements.md). Architectural certainty and delivery stage remain separate: a future requirement can be confirmed even though it is not part of the MVP.

## 2. Domain Map

```mermaid
flowchart LR
    P02[P02 Engineering and Authoring]
    P01[P01 Project Definition]
    P03[P03 Automation Execution]
    P04[P04 Device Integration]
    P05[P05 Libraries and Extensibility]
    P06[P06 Visualization Experience]
    P07[P07 Controller Lifecycle]
    P08[P08 Diagnostics and Operations]
    P09[P09 Identity Cloud and Remote Access]

    P02 -->|authors and validates| P01
    P01 -->|defines executable model| P03
    P01 -->|defines interface configuration| P04
    P01 -->|defines UI configuration| P06
    P05 -->|supplies packages| P02
    P05 -->|supplies ABI and drivers| P03
    P05 -->|supplies drivers and protocols| P04
    P05 -->|supplies visual packages| P06
    P04 -->|updates reference signals| P03
    P03 -->|publishes values and state| P06
    P06 -->|issues authorized commands| P03
    P03 -->|exposes execution diagnostics| P08
    P04 -->|exposes IO diagnostics| P08
    P07 -->|provisions and monitors| P03
    P09 -->|identity and permissions| P02
    P09 -->|identity and permissions| P06
    P09 -->|hardware and license rules| P07
    P09 -->|accounts and entitlements| P05
    P08 -->|remote diagnostic access| P09
```

The arrows show domain dependencies, not direct network connections or implementation calls. Actual containers, channels, and protocols are defined during System Design.

## 3. Domain Summary

| ID | Domain | Primary Responsibility | Main Product Parts | Stage |
| --- | --- | --- | --- | --- |
| P01 | Project Definition | Portable project meaning, stable identities, configuration, and migrations | Studio + Core | MVP |
| P02 | Engineering & Authoring | Project creation, editing, templates, graph authoring, and validation | Studio | MVP |
| P03 | Automation Execution | Runtime values, direct bindings, blocks, scheduling, lifecycle, and retention | Core | MVP |
| P04 | Device Integration | Physical-interface hierarchies, final devices, drivers, protocols, IO mappings, and communication state | Core + Studio descriptors | MVP |
| P05 | Libraries & Extensibility | Packages, manifests, dependencies, compatibility, installation, and Marketplace content | Library + Studio + Core + Cloud | MVP + Cloud R1 |
| P06 | Visualization Experience | UI model, widgets, rendering, commands, live data, and resynchronization | Core + View | Web MVP; mobile post-MVP |
| P07 | Controller Lifecycle | Discovery, saved controllers, provisioning, flashing, health, and replacement | Studio + Core | MVP + Cloud R1 |
| P08 | Diagnostics & Operations | Signal and IO diagnostics, logs, authorized modifications, audit, and support | Studio + Core + Cloud support | MVP + Cloud R1 |
| P09 | Identity, Cloud & Remote Access | Local/Cloud identities, workspaces, Cloud projects, permissions, registration, entitlements, and remote connectivity | Cloud + Link + all clients | Local security in MVP; Cloud/Remote Future |

## 4. Domain Responsibilities

### P01 — Project Definition

**Purpose:** provide one portable, versioned description from which the configured application and its visualization can be derived.

**Owns:**

- `project.xml` structure, schema versions, and migration rules;
- stable project, instance, signal, interface, device, block, and UI identities;
- variables, reference signals, graph connections, instance properties, and platform-base declarations;
- Physical Interface hierarchy declarations and Driver/Protocol/Device associations;
- retentive-state declarations, but not their changing Runtime values;
- visualization configuration used to derive the Runtime UI model;
- preservation of unknown data and explicit reporting of unresolved references.

**Does not own:**

- live signal values or block execution;
- controller credentials, private keys, license secrets, or native binaries;
- Cloud workspace membership or remote presence;
- rendered client-side visual state.

**Primary requirements:** FR-001, FR-002, FR-006, FR-007, FR-018, FR-045, FR-046, NFR-001, NFR-004, NFR-018.

**Primary flows:** F01, F02, F04, F06, F08.

### P02 — Engineering & Authoring

**Purpose:** allow an installer to create and maintain a valid project without knowing the internal representation of every library item.

**Owns:**

- project creation from scratch, platform bases, and reusable templates;
- editing of variables, signals, interfaces, devices, blocks, properties, and connections;
- manifest-driven visual editing and graph behavior;
- authoring-time validation and localized error reporting;
- local project save/reload workflows and Cloud Project authoring entry points.

**Does not own:**

- automation execution or live Runtime values;
- Marketplace accounts, payments, or entitlement records;
- Runtime installation over SSH;
- the Cloud storage service itself.

**Primary requirements:** FR-001…FR-007, FR-045, NFR-018.

**Primary flows:** F01, F02, F08.

### P03 — Automation Execution

**Purpose:** execute the configured application predictably after resolving all references and dependencies.

**Owns:**

- canonical live signal values and reference-signal instances;
- direct low-level callbacks established during project loading;
- block lifecycle, scheduling, propagation, feedback-cycle policy, and deferred processing;
- Runtime states, including Running, Degraded, and Faulted;
- current retentive values in non-volatile controller memory;
- startup error classification and recovery behavior.

**Does not own:**

- project editing or XML schema ownership outside Runtime consumption;
- device protocol implementations;
- visual rendering or client UI state;
- Cloud identity or Remote relay state.

**Primary requirements:** FR-012…FR-017, FR-046, FR-047, NFR-002, NFR-003, NFR-008, NFR-011.

**Primary flows:** F04, F05, F06, F07.

### P04 — Device Integration

**Purpose:** connect final Devices and field buses to the configured signal model through the Physical Interface ↔ Driver ↔ Protocol ↔ Device stack.

**Owns:**

- Physical Interface endpoints and their parent/child interface hierarchies;
- Driver configuration aggregation and generic read/write behavior;
- Protocol intermediation between Driver and Device, including protocols that support multiple devices;
- periodic signal polling, asynchronous signal events, and IO-mapping behavior;
- conversion of Device updates into reference-signal changes and outgoing IO execution;
- communication status, telegrams, errors, and integration-stack diagnostics;
- Configurator-facing descriptors required to configure these capabilities.

**Does not own:**

- generic block scheduling or application business logic;
- visual cards or end-user commands;
- controller installation or Cloud hardware registration.

**Primary requirements:** FR-003, FR-017, FR-022, FR-023, NFR-008.

**Primary flows:** F01, F04, F05, F07.

### P05 — Libraries & Extensibility

**Purpose:** extend STIx Automation through STIx Library with independently managed blocks, drivers, protocols, interfaces, and visual packages.

**Owns:**

- package identities, versions, dependencies, manifests, compatibility, and integrity metadata;
- Legacy and Custom block packaging and Runtime dynamic loading;
- local library installation, dependency transfer, and controller package state;
- Marketplace package content, search metadata, downloads, and expert publishing;
- visual package contracts, subject to DEC-007;
- technical validation of paid packages before activation.

**Does not own:**

- user accounts or commercial payment rules;
- authoritative license entitlement records, which belong to P09;
- project-specific signal propagation;
- arbitrary widget execution outside the approved visualization contract.

**Primary requirements:** FR-004, FR-008…FR-011, FR-019, FR-040, FR-041, NFR-004.

**Primary flows:** F01, F02, F04, F06, F11, F12.

### P06 — Visualization Experience

**Purpose:** present the same configured application through Web and later native mobile clients, locally and remotely.

**Owns:**

- Runtime-published UI models, UI revisions, and initial value snapshots;
- widget interpretation, visual composition, themes, navigation, and client rendering;
- binding of widget instances to stable Runtime identities;
- declared user actions, permission-checked commands, and live updates;
- client cache, stale-state presentation, reconnect, and resynchronization;
- future custom multi-system dashboards, subject to DEC-015.

**Does not own:**

- canonical Runtime values or automation decisions;
- unrestricted native or Runtime API access from a widget;
- native mobile delivery before the Web UI has stabilized;
- the Remote transport itself;
- the separate STIx Website / Cloud Web Access application for accounts, workspaces, Marketplace, hardware registration, and support.

**Primary requirements:** FR-018…FR-021, FR-031, FR-039, NFR-012, NFR-016.

**Primary flows:** F06, F10, F14.

### P07 — Controller Lifecycle

**Purpose:** make controllers discoverable, provisionable, maintainable, and replaceable throughout their operational life.

**Owns:**

- STIx-specific local broadcast discovery and deduplicated results;
- My Controllers records in Config, excluding reusable secrets from projects;
- local-only SSH connection workflows, initial controller setup, installation console, Runtime flashing, and visible results; remote SSH provisioning is excluded;
- Runtime health, version, installation, and update state;
- hardware-replacement workflow initiation and coordination.

**Does not own:**

- automation block execution;
- Cloud account ownership or license entitlement records;
- generic diagnostics of application signals, which belong to P08;
- the independent Remote relay service.

**Primary requirements:** FR-024, FR-025, FR-028, FR-037, FR-042, FR-043.

**Primary flows:** F02, F03, F04, F09, F12.

### P08 — Diagnostics & Operations

**Purpose:** make application behavior, communication, failures, and administrative operations observable and recoverable.

**Owns:**

- local and remote diagnostic sessions;
- live signal inspection and authorized modification;
- device, block, interface, IO, telegram, communication, and log views;
- backpressure so slow diagnostic clients do not block execution;
- diagnostic audit records and correlation metadata;
- Cloud support tickets for problems and suggested ideas.

**Does not own:**

- canonical automation values outside an authorized diagnostic operation;
- user identity or permission policy definitions;
- buffering of application payloads by STIx Link;
- general application visualization for end users.

**Primary requirements:** FR-022, FR-023, FR-030, FR-044, FR-047, NFR-007…NFR-010, NFR-017.

**Primary flows:** F04, F07, F09, F13.

### P09 — Identity, Cloud & Remote Access

**Purpose:** provide local and Cloud identity, access-control rules, Cloud-owned product records, and an independent remote-connectivity service.

**Owns:**

- Runtime authentication and authorization for local and remote sessions;
- protected-channel requirements for Configurator ↔ Runtime communication;
- installer and expert accounts, normal users, workspaces, and Cloud permissions;
- Cloud Projects and their workspace association;
- creation and administration of individual application users exclusively through STIx Studio, including children, guests, and other users;
- Runtime enforcement of the permissions assigned to individual application users; STIx View and STIx Cloud provide no administration path for these users;
- registered hardware and its association with installers and workspaces;
- paid entitlement records, Runtime assignment, and one-active-controller-per-pay-ID enforcement;
- Runtime presence in STIx Link and private F09/F10 connection establishment;
- non-buffering message relay after a remote connection is established.

**Does not own:**

- local-only project authoring or execution;
- Runtime canonical values or application payloads retained on a relay;
- Marketplace package binaries and technical compatibility, which belong to P05;
- support-ticket operational content, which belongs to P08.

**Primary requirements:** FR-026, FR-027, FR-029…FR-043, NFR-005…NFR-007, NFR-019.

**Primary flows:** F03, F06…F14.

## 5. Product-Part Participation

**Legend:** **L** = leading responsibility; **S** = supporting participation; **—** = no primary responsibility.

| Domain | Studio | Core | Cloud | Link | View |
| --- | --- | --- | --- | --- | --- |
| P01 — Project Definition | L | L | S | — | — |
| P02 — Engineering & Authoring | L | — | S | — | — |
| P03 — Automation Execution | — | L | — | — | — |
| P04 — Device Integration | S | L | — | — | — |
| P05 — Libraries & Extensibility | L | L | L | — | S |
| P06 — Visualization Experience | S | L | S | S | L |
| P07 — Controller Lifecycle | L | S | S | S | — |
| P08 — Diagnostics & Operations | L | L | S | S | S |
| P09 — Identity, Cloud & Remote Access | S | S | L | L | S |

**STIx Library** is the package ecosystem used primarily by P05 and consumed by P01, P02, P03, P04, and P06 through versioned contracts. A leading product part hosts behavior for that domain; it does not become the owner of every related data item. Data ownership is defined separately below.

## 6. State and Data Ownership

| Data or State | Authoritative Owner | System of Record | Important Boundary |
| --- | --- | --- | --- |
| Local project definition | P01 / P02 | Local `project.xml` | Portable; contains no credentials or native binaries. |
| Cloud Project copy | P09 | STIx Cloud workspace | Optional; not required for local authoring or execution. |
| Runtime live signal values | P03 | STIx Core | Clients receive copies, never ownership. |
| Retentive Runtime values | P03 | Controller non-volatile memory | Declared in `project.xml`; restored after reset or power cycle. |
| Device and communication state | P04 | STIx Core integration stack — Physical Interface ↔ Driver ↔ Protocol ↔ Device | Exposed to STIx Studio through diagnostics. |
| Installed package state | P05 | STIx Core library storage and STIx Studio library state | Compatibility and integrity are verified before activation. |
| Marketplace package catalog | P05 | STIx Cloud Marketplace | Package content is distinct from purchaser identity. |
| Purchase and license entitlement | P09 | STIx Cloud | STIx Core enforces activation; pay ID cannot run on two controllers simultaneously. |
| Visualization definition | P01 | `project.xml` and referenced STIx Library packages | STIx Core derives the published UI model. |
| Published UI revision | P06 | STIx Core | STIx View resolves packages and resynchronizes by revision. |
| Rendered client state | P06 | STIx View client | Temporary presentation state, not automation truth. |
| Saved local controllers | P07 | STIx Studio — My Controllers | Public identity is saved; project files do not contain credentials. |
| Registered hardware | P09 | STIx Cloud | Associates hardware with authorized installers and workspaces. |
| Remote Runtime presence | P09 | STIx Link | Approximately 2-second heartbeat; offline after 30 seconds without a valid heartbeat. |
| Diagnostic session and observations | P08 | STIx Core + STIx Studio diagnostic session | Audited and backpressured; STIx Link does not retain application payloads. |
| Support tickets | P08 | STIx Cloud support records | Cloud hosts the records; P08 owns their operational meaning. |
| Individual application users and permissions | P09 | STIx Studio administration surface and STIx Core permission enforcement | Only Studio creates and administers these users; View and Cloud do not. Credential storage is defined in Data/Security Architecture. |
| Account credentials and secrets | P09 | Approved identity and secret stores | Never stored in `project.xml` or emitted in logs. |

## 7. End-to-End Flow Catalog

The flow IDs and names F11–F14 are approved as permanent product flows. Their detailed steps, contracts, and failure handling remain subject to their separate flow documents.

| ID | Flow | Observable Result | Domains | Product Parts | Stage |
| --- | --- | --- | --- | --- | --- |
| F01 | Create Project | Valid project authored, saved, and reloaded | P01, P02, P05 | Studio + Library | MVP |
| F02 | Prepare Deployment | Project and compatible dependencies prepared for a target controller | P01, P02, P05, P07 | Studio + Library + Core target | MVP |
| F03 | Controller Provisioning | Runtime installed and verified; controller saved | P07, P09 | Studio + Core | MVP |
| F04 | Runtime Startup | Dependencies linked, graph resolved, and execution Running or explicitly Degraded/Faulted | P01, P03, P04, P05, P08 | Core + Library + Studio for missing packages | MVP |
| F05 | Signal Propagation | Value propagated through direct bindings without hot-path string lookup | P03, P04 | Core + Library | MVP |
| F06 | Visualization and Command | Interface rendered; authorized command reflected by Runtime state | P01, P03, P06, P09 | Core + Library + View | Web MVP; mobile post-MVP |
| F07 | Diagnostics | State inspected, authorized modification applied, and operation audited | P03, P04, P08, P09 | Studio + Core | MVP |
| F08 | Cloud Projects and Workspaces | Project saved to or reopened from a Cloud workspace | P01, P02, P09 | Studio + Cloud | Cloud R1 — Step 2 |
| F09 | Remote Engineering Access | Private Configurator ↔ Runtime session established through STIx Link | P08, P09 | Studio + Link + Core | Remote Future |
| F10 | Remote Visualization Access | Private Runtime ↔ Web/Mobile session established through STIx Link | P06, P09 | View + Link + Core | Remote Future |
| F11 | Library Marketplace and Publishing | Package discovered, published, purchased, or downloaded with a visible result | P05, P09 | Cloud + Library + Studio + Core | Cloud R1 — Steps 4–5 |
| F12 | Hardware Registration and License Transfer | Hardware registered or paid entitlement moved to an authorized replacement | P05, P07, P09 | Studio + Core + Cloud + Library | Cloud R1 — Steps 3 and 5 |
| F13 | Support Tickets | Problem or idea submitted and tracked | P08, P09 | Cloud + Studio or web access | Cloud R1 — Step 6 |
| F14 | Plant Management and Custom Dashboards | Assigned plants monitored through a custom multi-system dashboard | P06, P09 | Cloud + View + Core | Later Future |

## 8. Flow Relationships

```mermaid
flowchart TB
    subgraph Local[Local Product Path]
        F01[F01 Create Project] --> F02[F02 Prepare Deployment]
        F02 --> F03[F03 Controller Provisioning]
        F03 --> F04[F04 Runtime Startup]
        F04 --> F05[F05 Signal Propagation]
        F04 --> F06[F06 Visualization and Command]
        F04 --> F07[F07 Diagnostics]
    end

    subgraph Cloud[Cloud Product Path]
        F08[F08 Cloud Projects and Workspaces]
        F11[F11 Marketplace and Publishing]
        F12[F12 Hardware Registration and License Transfer]
        F13[F13 Support Tickets]
        F14[F14 Plant Management and Dashboards]
    end

    subgraph Remote[Independent Remote Connectivity]
        F09[F09 Remote Engineering Access]
        F10[F10 Remote Visualization Access]
    end

    F08 -.optional project source.-> F01
    F11 -.packages.-> F02
    F12 -.hardware and entitlement.-> F03
    F09 -.remote channel.-> F07
    F10 -.remote channel.-> F06
```

Dotted lines show optional enablement or reuse, not mandatory local dependencies. F09 and F10 are separate flows with different actors, permissions, contracts, and acceptance tests.

## 9. Cross-Domain Rules

1. **Local-first:** P01–P08 provide the approved local MVP without Cloud or Remote availability.
2. **Portable projects:** P01 stores declarations and stable identities, not credentials, native binaries, or controller-local live state.
3. **Runtime authority:** P03 is the sole owner of canonical live automation values.
4. **Load-time resolution:** P03 and P04 resolve identities before execution; the Runtime hot path performs no XML parsing or string-based reference lookup.
5. **Explicit retention:** P01 declares retentive state; P03 persists and restores its current value.
6. **Controlled degradation:** P03 may start in Degraded state only for errors that do not impact the configured Runtime program.
7. **Manifest-driven extension:** P05 supplies descriptors and packages without item-specific editor hardcoding.
8. **UI independence:** P06 consumes versioned packages and UI revisions; DEC-007 defines the final widget contract before implementation.
9. **Controller security:** P07 may use SSH for provisioning, but project files never become credential stores.
10. **Non-blocking diagnostics:** P08 applies backpressure and never blocks P03/P04 execution because a diagnostic client is slow or disconnected.
11. **Cloud/Remote independence:** P09 separates Cloud records from Remote presence and relay availability.
12. **No Remote application-data buffering:** STIx Link retransmits messages without an application-data queue, history, or persistent payload copy.
13. **Separate remote permissions:** F09 installer engineering and F10 end-user visualization/control are independently authorized.
14. **Cloud Projects optional:** F08 is not a prerequisite for F09, F10, local projects, or local execution.
15. **Paid-library enforcement:** P09 owns entitlement records; P05 and Runtime perform technical validation and activation.
16. **Web-first visualization:** P06 stabilizes the Web UI before native mobile application delivery.
17. **Studio-only application-user administration:** P09 uses STIx Studio as the exclusive creation and administration surface for individual application users; Core enforces their permissions, while View and Cloud provide no administration path.
18. **Local-only SSH provisioning:** P07 performs Flash Runtime and initial controller setup locally over SSH; no remote SSH provisioning path is offered.
19. **Separate web applications:** P06 owns STIx View Web as the controller-served application; P09/Cloud owns the separate STIx Website / Cloud Web Access application. Their deployment and availability are independent.

### 9.1 Cross-Cutting Quality Ownership

These requirements affect several domains and therefore are not assigned artificially to a single product part. Their measurable thresholds and delivery evidence remain subject to the referenced decisions and later quality documents.

| Requirement | Accountable Domains | Ownership Rule |
| --- | --- | --- |
| NFR-013 — Measurable performance objectives | P03, P06, P08, P09 | Each domain defines and measures its own loading, propagation, UI, diagnostics, or connection metrics under DEC-003. |
| NFR-014 — Capacity objectives | P03, P04, P05, P07, P09 | Runtime limits are published per platform base; Cloud limits are tested independently under DEC-004. |
| NFR-015 — Independently testable contracts | P01–P09 | Every domain contract has success, failure, compatibility, and relevant end-to-end tests before its flow is accepted. |
| NFR-020 — Maintainable open-source contributions | P01–P09 | Changes identify their domain and public contracts, include compatibility evidence, and avoid unrelated product-part modifications. |

## 10. Architecture Assessment

No Critical or High ownership conflict remains in this target-domain revision. The map deliberately separates the boundaries most likely to create conflicting sources of truth:

- **Project copies:** P01/P02 own local project definition; P09 owns optional Cloud workspace copies.
- **Live values:** P03 is authoritative; P06 and P08 receive or modify values only through authorized contracts.
- **Packages and licenses:** P05 owns package content and technical compatibility; P09 owns commercial entitlements and hardware assignment.
- **Support operations:** P08 owns the operational meaning of tickets; STIx Cloud hosts their records.
- **Remote connectivity:** P09 owns presence and connection establishment; STIx Link does not become an application-data store.
- **Visualization state:** P01 owns UI definition, P06 owns published revisions and rendering, and P03 retains automation authority.

**Code-level debt and convention findings:** not assessed in this document. The current implementation was not reinspected, so their absence here is not a claim that the implementation is debt-free.

## 11. Open Decisions by Domain

| Decision | Affected Domains | Current Impact |
| --- | --- | --- |
| DEC-003 — Performance thresholds | P03, P06, P08, P09 | Acceptance targets remain unmeasured. |
| DEC-004 — Runtime and controller capacity | P03, P04, P05, P07 | Cloud targets are confirmed; hardware-specific limits remain open. |
| DEC-007 — Widget contract | P05, P06 | **RESOLVED 2026-12-26:** a card is a picture (`.svg`) with named parts and a script (`.js`) that changes them. See [Cards](../02-domains/P06-visualization-experience/widgets.md). |
| DEC-008 — F09/F10 authorization mapping | P06, P08, P09 | **DECIDED for F10 2026-12-26:** account on the controller, no Cloud account. F09: two checks PROPOSED. See [Remote Access](../01-system-design/remote-access.md). |
| DEC-009 — Scheduler, threading, and cycles | P03 | **RESOLVED 2026-12-25:** direct callbacks, optional thread per block, and endless loops stop only their own blocks. See [DEC-009](../01-system-design/dec-009-execution-model.md). |
| DEC-010 — Visualisation offline behavior | P06 | Cache, stale display, and command behavior while disconnected are open. |
| DEC-011 — Remote transport | P09 | **ACCEPTED 2026-12-26:** a private relay on port 443, if it gives the same result as Loxone. See [Remote Access](../01-system-design/remote-access.md). |
| DEC-012 — Remote reconnect and recovery | P09 | **ACCEPTED 2026-12-26:** growing pauses up to 60 seconds, then a new session. See [Remote Access](../01-system-design/remote-access.md). |
| DEC-013 — Marketplace commercial rules | P05, P09 | Deferred for later review. |
| DEC-014 — License transfer protocol | P05, P07, P09 | Replacement direction is confirmed; protocol is open. |
| DEC-015 — Plant and dashboard scope | P06, P09 | Later-future placement is confirmed; detailed scope is open. |

## 12. Review Outcome

**APPROVED:** the owner confirmed the following decisions on 2026-12-25:

1. The nine domain boundaries and their non-responsibilities are correct.
2. Ownership of Cloud Projects, paid entitlements, support tickets, and Runtime UI revisions is approved as mapped.
3. The participation matrix correctly represents the five software parts and the supporting STIx Library ecosystem.
4. F11–F14 are approved as permanent flow IDs and names.
5. No domain or flow will be split before System Design begins.

The next Product Blueprint document is `glossary.md`; System Design follows the completion of `00-product`. No domain or flow split is required before that stage. Detailed component, contract, and transport decisions remain in their designated documents; this approval does not close the open decisions in Section 11.
