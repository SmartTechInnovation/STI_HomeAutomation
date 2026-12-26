# STIx Automation — Product Vision and Requirements

- **Document status:** APPROVED FOR ARCHITECTURE DECOMPOSITION; open decisions remain tracked in Section 8
- **Scope:** the entire STIx Automation ecosystem, with explicit boundaries between the MVP and future stages
- **Structure source:** [STIx Product Architecture Blueprint](../../superpowers/specs/2026-12-19-stix-product-architecture-blueprint-design.md)
- **Purpose:** define the product and its expected outcomes before technical decomposition

## How to Read This Document

**Architectural status** indicates the certainty of a decision:

- **CONFIRMED:** behavior or direction explicitly stated by the owner;
- **PROPOSED:** a recommendation that requires confirmation;
- **UNDECIDED:** an open decision;
- **INFERRED:** a conclusion derived from context but not explicitly confirmed.

**Stage** indicates the targeted delivery stage, not whether the feature already exists. “MVP” is a scope recommendation, not a statement about implementation. Implementation status backed by code evidence will be maintained separately in the delivery documents.

## 1. Product Vision

### 1.1 Product Definition

**Product name: STIx Automation.** The public component names are **STIx Studio** (Configurator), **STIx Core** (Runtime), **STIx View** (Visualisation), **STIx Cloud**, **STIx Link** (Remote connectivity), and **STIx Library** (blocks, drivers, protocols, interfaces, and their packages). The technical role names Configurator, Runtime, Visualisation, and Remote remain in use where they clarify responsibilities or flows. This naming decision does not rename the repository or existing code identifiers.

STIx Automation is an ecosystem for home & industrial automation enthusiasts. This ecosystem connects the all products for the entire lifecycle. The platform is divided in 5 software parts, supported by the STIx Library ecosystem:
		1. STIx Studio - This software part is responsible for creating, deploying, and diagnosing automation projects. The main features for this product is:
		   - Visual Programming is based on visual signals and connection through blocks, and is based on "aha" effect.
		   - You can Create new project, select platform base, and starting to build the automation app.
		   - The project is saved in xml, and this is one source of true for all products: Runtime, Vizualisation Apps.
		   - You can diagnose all device, and interfaces.
		   - On Cloud product is Store with the software for this platform.  On this store we can find drivers for new devices, new function blocks, protocols, etc.
		   - This app works based on templates, and library of drivers, protocols, blocks installed. In this sense we can create home automation products or industrial based on templates. 
		   - Every library item has this components:
		     a. Manifest.xml - This is visual descriptor for STIx Studio, this describes Interface, Drivers, Protocol, Blocks visual for manipulating this on configurator app.
			 b. Visual.js  (not fixed) - This is widget code for representing visual card in the visual products, like in ios / android / web app. This is done for not hard code the blocks card, and interaction with the user. In this scope we can achieve UI library dependency and not app update dependency.
			 c. ABI (Application Binary Interface) - This is compiled code that runs on linux platform, and the interface is described in Manifest.xml, all inputs, outputs, available,
		   - Blocks, Protocols Interfaces, etc, in manifest contains properties, this is a description for editable properties for every instance created.
		   - You can connect and diagnose locally or remotely to the Runtime. Flash Runtime and the initial controller setup are performed locally over SSH.
		2. STIx Core - This software part is running on linux hardware and this running configured software. The main features for this product is:
		   - The Runtime can load project.xml where is located project configuration, program description, how signals are mapped, how drivers, blocks are configured.
		   - After loading we scanning if all libraries are loaded in the runtime library folder. If not the runtime sends a request to configurator to download from local this libraries. Note about this. Every payed library item will be assigned to the runtime, the idea is: for every automation project payed library will need to buy this libraries every time. For future we will make an protocol for that in case of replacing hardware. And 2 hardware cannot run one payed library with the same pay id, this is done for combating piracy and continuing supporting the developers doing own work.
		   - After loading successfully the project, runtime start running the program. The program will be loaded and mapped in a very low level linkage for optimized running and fasts responses. This an architecture design.
		   - On the other hand after loading, the runtime program will reload visual interface from remote devices.
		   - The Runtime is responsible for handling communication, diagnosis, and connection with Configurator in case we need it.
	     3.  STIx Cloud - This software  part is running on a server located in the internet. This part of software will be responsabile for:
	         -  This is source of true for installer users, and experts. In this environment Installer can save all projects in the cloud filtered by workspaces. Can register installed hardware for allowing to acces this hardware remote.
	        - On this platform we can create normal users and can manage existing plants, or can doing custom dashboards, for monitoring multiple systems for examples. (This is not fixed, but in the future..).
			 - On Cloud we will have the software libraries, for searching, downloading, buy, or publish your own software on the market. if you have to sell the software you will receive some payment for every download of this software. For selling software you will need expert account.
			   - On this platform we can send tickets for reporting problems, or suggest ideas.
		   4. STIx Link - This software part is also running on server side, but this will be diferent independent server side. This side is responsabile for:
		      - To connecting Runtime side with Configuration app, or vizualisation app. 
		      - The data is no buffered on the server.
		      - When Runtime will be online, it will ping the STIx Link like about in 2 seconds, and will keep the connection with Runtime. When an Configurator needs to connect to the Runtime remote, the STIx Studio will request a private connection with the runtime. After that the server will be only retransmitting the messages. Probably will be a vpn tunnel.
			  - For vizualisation part will running also like vpn, and after connection the visualisation app will communicate like local connection.
		   5. STIx View - This software part is running on user device, or web platform. It will be responsabile for:
			   - For showing to the user app the interactive part of app from the Runtime.
			   - Interacting with the app, widgets.

### 1.2 Problem Statement

STIx Automation aims to offer an open source PLC Framework, very flexible and not expensive. Which can run on diferent platforms bases. Projects will be portables, easy maintenables and secure. And main scope is to start an comunity devoloping new features for this product, and we can replace old - expensive hardware with new modern and easy maintable one. 

### 1.3 Product Value

- **One portable project** for configuration, execution, visualization, and diagnostics.
- **Extensibility through blocks and drivers**, without modifying the core for every new function.
- **Autonomous local operation**, with no Cloud dependency.
- **Local and remote diagnostics** for signals, IO, communication, and system state.
- **The same application available locally and remotely**, on web and mobile.
- **Incremental delivery:** the local product can evolve before Cloud services are enabled.

### 1.4 Product Principles

1. **Project-first:** the project is the shared description of the configured product.
2. **Local-first:** essential functions do not depend on internet connectivity.
3. **Platform-independent:** the project contains no binaries or controller-specific credentials.
4. **Extensible-by-design:** blocks, drivers, and cards are manageable packages.
5. **Observable-by-design:** signals, IO, state, and errors are diagnosable.
6. **Secure-by-design:** local and remote control requires protected channels and authorization.
7. **Progressive delivery:** the local MVP and Cloud services are separate stages.

### 1.5 Overview

![STIx Automation product overview — Local, Remote, and Cloud Services communication paths](assets/stix-automation-product-overview.png)

## 2. Actors and Product Parts

### 2.1 Human Actors

| Actor | Purpose and Responsibility |
| --- | --- |
| Installer | Creates projects from templates or from scratch, manages libraries and controllers, installs Runtime, and diagnoses local or remote applications. |
| Community Contributor / Expert | Contributes features, drivers, blocks, protocols, ideas, and issue reports to the open-source ecosystem. Publishes software on the Cloud Marketplace and can sell libraries under an expert account. |
| End User | Views and controls an application through STIx View within their permissions. |
| Normal User / Plant Manager | Manages plants and, in a future stage, custom dashboards across multiple systems. The exact role model is not fixed. |

### 2.2 Product and External System Actors

| Actor | Type | Purpose and Responsibility |
| --- | --- | --- |
| STIx Studio (Configurator) | Product part | Authoring, template management, library usage, deployment, flashing, connection, and diagnostics. |
| STIx Core (Runtime) | Product part | Loads `project.xml`, resolves dependencies, executes the configured application, integrates devices and field buses through drivers and protocols, and exposes UI and diagnostics. |
| STIx Cloud | Product part | Source of truth for installer and expert accounts, workspaces, Cloud projects, registered hardware, marketplace content, licenses, and support tickets. |
| STIx Link (Remote) | Independent product part | Maintains Runtime availability and brokers private Configurator or Visualisation connections without buffering application data. |
| STIx View (Visualisation) | Product part | Runs on a user device or web platform, renders the Runtime interface, and sends user interactions. |
| STIx Library | Package ecosystem | Provides versioned blocks, drivers, protocols, interfaces, manifests, ABI libraries, and visualization widgets used by the other product parts. |
| STIx Website / Cloud Web Access | Separate Cloud web application | Provides public product, account, workspace, Marketplace, hardware-registration, and support access. It is separate from the controller-served STIx View Web application and is not required for local visualization. |

## 3. Product Scope

### 3.1 Included in the Product

- The five software parts defined in Section 1.1 — STIx Studio, STIx Core, STIx Cloud, STIx Link, and STIx View — supported by the STIx Library package ecosystem.
- Platform-base selection, reusable templates, and portable XML projects.
- Library items containing a `Manifest.xml`, compiled ABI, editable instance properties, and optional visualization code.
- Dependency and package management on the controller, including paid-library assignment.
- Generated web/mobile interfaces and their local or remote data flows.
- Discovery, My Controllers, connection, diagnostics, and Runtime installation over SSH.
- Cloud accounts, workspaces, projects, registered hardware, marketplace, and support tickets.
- Future normal-user plant management and custom multi-system dashboards.
- Independent Remote connectivity for Configurator and Visualisation clients.

### 3.2 Boundaries

- STIx Studio creates and administers projects; it does not execute automation logic.
- STIx Core executes the project and owns canonical runtime values.
- Projects can be created, edited, saved, and used locally without a Cloud account or Cloud storage; Cloud Projects is optional, not mandatory.
- STIx Cloud is the source of truth for Cloud accounts and for workspaces, projects, hardware registration, marketplace records, and licenses stored or managed in Cloud.
- STIx Link is an independent server-side connectivity service, not the Cloud project store and not the owner of application state.
- STIx Link retransmits messages and does not buffer application data.
- STIx View renders and interacts with the application; it does not own canonical Runtime values.
- STIx View Web and STIx Website / Cloud Web Access are separate applications with independent deployment and availability boundaries; the Cloud Website is not required for local visualization.
- A system owner creates and administers individual application users exclusively through STIx Studio, including users such as children or guests, without sharing the owner's credentials. STIx View is used only for authentication and application use; STIx Cloud does not administer these application users. Each user receives only the functions and permissions assigned by the owner, and Runtime enforces those permissions.
- The SSH service used for Runtime installation is an integrated external system.
- Cloud and Remote are not required for the local authoring, execution, visualization, and diagnostics path.
- F09 and F10 have different actors and permissions: installer engineering versus end-user visualization/control.

### 3.3 Current Implementation versus Target

The inspected sources contain Configurator modules for projects, XML, descriptors, pages, and QML editing. No Runtime, Cloud, Remote, or Visualisation application sources were provided. The requirements in this document describe the target ecosystem and do not claim that these product parts are implemented.

## 4. Functional Requirements

“MVP” indicates the approved local scope for validation. Cloud and Remote capabilities are future-stage requirements unless their stage is explicitly changed during review.

| ID | Requirement | Architectural Status | Stage | Acceptance Criterion |
| --- | --- | --- | --- | --- |
| FR-001 | The installer can create, open, modify, and save an automation project, including selecting its platform base. | CONFIRMED | MVP | A new project records the selected platform base and retains its content after saving and reloading. |
| FR-002 | The project supports the definition and management of variables and signals. | CONFIRMED | MVP | A variable or signal created in the project has a stable identity and can be referenced after reloading. |
| FR-003 | The project supports the configuration of Physical Interfaces, including parent/child interface hierarchies, and final Devices used by the application through the Physical Interface ↔ Driver ↔ Protocol ↔ Device stack. | CONFIRMED | MVP | Physical-interface hierarchy, driver/protocol associations, and device configuration are saved in the project and can be read by Runtime without manual reconfiguration. |
| FR-004 | STIx Studio uses `Manifest.xml` descriptors to display and manipulate interfaces, drivers, protocols, and blocks. | CONFIRMED | MVP | A library item added in Config has the visual definition, ports, and editable instance properties declared by its manifest, without item-specific editor hardcoding. |
| FR-005 | The editor supports output → input connections, with multiple destinations per output and multiple sources per input. | CONFIRMED | MVP | The graph preserves multi-source and multi-destination relationships; duplicating the same relationship is a no-op. |
| FR-006 | The XML project is the shared source of truth for Runtime and Visualisation configuration and uses stable identities. | CONFIRMED | MVP | Saving and reloading preserve `Uuid`, `IUuid`, and `Source@Ref`; Runtime and Visualisation derive their configuration from the same project. |
| FR-007 | The product validates project structure, platform compatibility, and dependencies before execution. | CONFIRMED | MVP | An invalid project produces localized errors; a project with unresolved dependencies is not reported as fully running. |
| FR-008 | Legacy blocks are available by being compiled together with Runtime. | CONFIRMED | MVP | A project using only compatible Legacy blocks can execute without loading a Custom library for those blocks. |
| FR-009 | Custom library items provide compiled Linux ABI code and their public interface through `Manifest.xml`. | CONFIRMED | MVP | A compatible ABI library is loaded at startup and exposes the manifest-defined inputs, outputs, and properties to Runtime. |
| FR-010 | Library Manager supports downloading, installing, and managing blocks, drivers, protocols, and interfaces. | CONFIRMED | MVP | The installer can view package status and install or update a compatible package with a visible result. |
| FR-011 | At startup, Runtime scans its library folder and can request missing packages from the Configurator. | CONFIRMED | MVP | A locally missing dependency is requested from Config, transferred, and verified before linking. |
| FR-012 | Runtime loads and interprets `project.xml`, including program description, signal mappings, drivers, and block configuration. | CONFIRMED | MVP | Runtime builds the configured application model or reports precise errors without entering the Running state. |
| FR-013 | Connections between signals, blocks, and variables are resolved at load time and executed through low-level direct callbacks. | CONFIRMED | MVP | After binding, a value change requires neither XML parsing nor string-based reference lookup. |
| FR-014 | A reference signal owns the canonical value shared by all its instances. | CONFIRMED | MVP | Updating the signal produces the same value for every instance and every registered subscriber. |
| FR-015 | A block decides whether to process immediately, retain the value, or propagate other signals. | CONFIRMED | MVP | A test block can perform each of the three behaviors through its contract without changing the editor. |
| FR-016 | The model supports cycles, and Runtime controls propagation to prevent uncontrolled recursion. | CONFIRMED | MVP | A project with feedback is accepted. An endless loop is stopped together with only its own blocks, which are shown as faulty, while the rest of the program continues in Degraded state ([DEC-009](../01-system-design/dec-009-execution-model.md)). |
| FR-017 | Drivers aggregate integration configuration, expose generic read/write functions, update signals when values change, and expose IO communication state. | CONFIRMED | MVP | A value received through periodic signal polling or an asynchronous signal event updates the reference signal and produces integration diagnostic information. |
| FR-018 | Project and block configuration generate the Visualisation interface. | CONFIRMED | MVP | A UI configuration change modifies the published interface model without manually editing the Visualisation client. |
| FR-019 | A library item can provide a card, made of a picture (`.svg`) and a script (`.js`), so cards and interactions depend on the UI library rather than a client application update. | CONFIRMED (DEC-007) | MVP | A compatible widget can be added or updated through its library package without rebuilding the Visualisation application shell. |
| FR-020 | Runtime provides the application's web interface and its data flow. | CONFIRMED | MVP | A browser opens the controller interface, receives initial values, and receives updates after signals change. |
| FR-021 | STIx View runs on user devices and web platforms and receives updated interfaces and Runtime data. Native mobile applications are delivered after the web UI has stabilized. | CONFIRMED | Web — MVP; Native — Post-MVP | After a UI revision change or reconnect, the client resynchronizes and displays current values and interactive widgets. Native delivery begins only after the web UI stabilization criteria are met. |
| FR-022 | STIx Studio can read and modify signals during local or remote diagnostics. | CONFIRMED | MVP | An authorized installer sees the current value and can perform the permitted modification with a visible and audited result. |
| FR-023 | Diagnostics cover devices, blocks, Physical Interfaces, drivers, protocols, IO flow, telegrams, communication, and logs. | CONFIRMED | MVP | For an active device or Physical Interface, state and available communication data are visible and errors can be correlated with their source in the integration stack. |
| FR-024 | Search Local Network discovers controllers through a STIx-specific broadcast message. | CONFIRMED | MVP | Compatible controllers respond and appear deduplicated in the list; no response is not treated as authentication or a project error. |
| FR-025 | STIx Studio saves previously used controllers in My Controllers. | CONFIRMED | MVP | A saved controller can be selected later without re-entering its public identity; credentials do not appear in the project. |
| FR-026 | Connect initiates a local or remote Runtime connection and authentication when Runtime is available. | CONFIRMED | MVP | Config distinguishes an unreachable controller, unavailable Runtime, and required authentication; after success it opens an authorized session. |
| FR-027 | Communication between STIx Studio and Runtime is encrypted locally and remotely. | CONFIRMED | MVP | All session messages, including authentication and diagnostics, use the approved protected channel. |
| FR-028 | Flash Runtime and the initial controller setup are performed locally over SSH with IP/port, username, password, and an installation console. Remote SSH provisioning is not supported. | CONFIRMED | MVP | The installer establishes a local SSH connection and sees commands, output, and installation result; a failure is not displayed as success, and no remote-SSH path is offered. |
| FR-029 | Cloud Projects saves installer projects in Cloud workspaces and allows them to be reopened. | CONFIRMED | Cloud — Future | After authentication, the installer can save a project in a selected workspace and reopen it from the same account without starting a Remote connection. |
| FR-030 | F09 provides a private remote connection between Configurator ↔ Runtime through STIx Link for configuration and diagnostics. | CONFIRMED | Remote — Future | An authorized installer can open a Runtime session through F09 and perform permitted engineering workflows without saving a Cloud project. |
| FR-031 | F10 provides a private remote connection between Runtime ↔ Web/Mobile through STIx Link, after which Visualisation communicates as it does locally. | CONFIRMED | Remote — Future | An authorized Visualisation client receives the interface and data through F10 and controls the application without opening F09. |
| FR-032 | Remote access does not bypass Runtime authentication and authorization. | CONFIRMED | Remote — Future | A relayed connection without valid Runtime permission does not allow signal reading, commands, flashing, or diagnostics. |
| FR-033 | STIx Cloud is the source of truth for installer and expert accounts and their Cloud permissions. | CONFIRMED | Cloud — Future | Account creation, authentication, role changes, and revocation are reflected consistently in Cloud project, hardware, and marketplace access. |
| FR-034 | STIx Link is deployed as an independent server-side service, separate from STIx Cloud. | CONFIRMED | Remote — Future | Remote connectivity and Cloud project storage have separate service identities, configurations, health states, and deployment boundaries. |
| FR-035 | Online Runtime instances maintain their STIx Link availability with a heartbeat of approximately 2 seconds and a persistent connection. STIx Link marks Runtime offline after 30 seconds without a valid heartbeat. | CONFIRMED | Remote — Future | A Runtime registered as online emits heartbeats at the agreed interval and is marked offline when no valid heartbeat is received for 30 seconds; recovery follows the approved reconnect policy. |
| FR-036 | After a private connection is established, STIx Link only retransmits messages and does not buffer application data. | CONFIRMED | Remote — Future | Relay tests show end-to-end message delivery without a Remote-side application-data queue, history, or persistent payload copy. |
| FR-037 | Installers can register installed hardware in STIx Cloud to enable authorized remote access. | CONFIRMED | Cloud + Remote — Future | A registered controller is associated with the correct installer/workspace and can be selected for an authorized F09 or F10 connection. |
| FR-038 | STIx Cloud can create normal users and manage existing plants. | PROPOSED; scope not fixed | Cloud — Later Future | A normal user receives only the assigned plant permissions, and plant membership changes are reflected in available systems. |
| FR-039 | STIx Cloud can provide custom dashboards for monitoring multiple systems. | PROPOSED; scope not fixed | Cloud — Later Future | An authorized user can compose a dashboard from multiple assigned systems and see their current monitoring state. |
| FR-040 | The Cloud Marketplace supports searching, downloading, and buying drivers, blocks, protocols, interfaces, and other library items. | CONFIRMED | Cloud — Future | A user can find an item, view its terms, and download or purchase it with a visible entitlement result. |
| FR-041 | Experts can publish their own software and receive payment for paid downloads under an expert account. | CONFIRMED; payment rules UNDECIDED | Cloud — Future | An approved expert can publish an item, define its paid terms, and see the payable result of each eligible download. |
| FR-042 | Each paid library item is assigned to a Runtime, and the same pay ID cannot run simultaneously on two hardware instances. | CONFIRMED | Cloud + Runtime — Future | License validation prevents concurrent activation of the same pay ID on two controllers and records the Runtime assignment. |
| FR-043 | A license-transfer protocol supports paid libraries when controller hardware is replaced. | CONFIRMED as future direction; protocol UNDECIDED | Cloud — Later Future | An authorized replacement revokes the old hardware assignment before activating the same paid entitlement on the replacement controller. |
| FR-044 | Cloud users can submit tickets for problems and suggested ideas. | CONFIRMED | Cloud — Future | An authenticated user can create a ticket, view its status, and associate the ticket with the relevant product or project context. |
| FR-045 | STIx Studio supports reusable templates and installed libraries for home and industrial automation applications. | CONFIRMED | MVP | A user can create an application from a home or industrial template and obtain the included project structure and library dependencies. |
| FR-046 | Retentive states are declared in `project.xml`, and Runtime persists their current values in non-volatile memory that survives controller resets and power cycles. | CONFIRMED | MVP | A state marked retentive in the project is restored with its last successfully persisted value after a Runtime restart, controller reset, or power cycle; a non-retentive state is not restored from that memory. |
| FR-047 | Runtime can start in a Degraded state with localized errors only when those errors do not impact the configured Runtime program. Program-impacting errors prevent execution from starting. | CONFIRMED | MVP | A non-impacting local error allows the unaffected program to start in Degraded state with the error visible in diagnostics; a program-impacting error prevents both Running and Degraded execution and reports the affected dependency or component. While the program is running, an endless loop stops only its own blocks and moves Runtime to Degraded. |
| FR-048 | One project contains one main controller with its hardware devices and extensions. The project can have controller partners (clients) with shared variables. Every partner has its own project and program. | CONFIRMED | After MVP (PROPOSED) | A project with a partner is deployed only to its main controller, and the project of the partner is neither needed nor changed. |
| FR-049 | Controllers exchange only variables that are explicitly shared, divided into inputs and outputs, and found automatically by scanning the partner. Partners do not affect each other's work. | CONFIRMED | After MVP (PROPOSED) | A scan lists exactly the shared variables with their direction; a partner that is switched off leaves its last values marked invalid, and the other controllers continue. |
| FR-050 | A music player block controls the music of one room through a separate audio service. The service supports multiroom audio in STIx rooms and connects external players. | CONFIRMED | After MVP | One block controls an external player and a STIx room without a change in the program; two STIx rooms play in step; automation continues when the service stops. |
| FR-051 | A block that wants to save history gets its own SQLite database on the controller. All files are in one folder, one for each block, named by its `IUuid`. | CONFIRMED | After MVP | A chart shows the saved values after a restart, and after the block was moved to another page. |
| FR-052 | Push notifications are part of Core and of the project, like variables. They are sent to STIx View and need only internet. | CONFIRMED | After MVP | A test event reaches a locked phone. |
| FR-053 | Blocks built into Core provide sunrise, sunset and weather, with their own cards. | CONFIRMED | After MVP | Sunrise and sunset are available without internet; an outdated forecast is marked invalid. |
| FR-054 | CCTV and interphone blocks built into Core show live video in their card and in the details. Core Gateway creates the stream only if a loaded project needs it. | CONFIRMED as nice to have | After MVP | A user with the right sees live video in the details; a stopped video service does not affect automation. |
| FR-055 | The native STIx View offers widgets for the phone screen, and shortcuts for buttons and commands. | CONFIRMED | After MVP | A gate is opened from a widget and from a shortcut by a user with the right; without the right it is not offered. |
| FR-056 | The native STIx View works with Android Auto and CarPlay. | CONFIRMED; CarPlay depends on a permission from Apple | After MVP | The state of the gate is visible in the car, and one touch opens it. |
| FR-057 | STIx functions can be used in automations made with Apple, Google or SmartThings. | CONFIRMED | After MVP | A STIx lamp is switched by an automation in each of the three systems. |
| FR-058 | A GSM Module under Controller sends SMS and call notifications. It provides operator, antenna strength, technology and data speed as signals, and account information that is read with an operator code and a pattern at a set interval. | CONFIRMED | After MVP | Without internet, a test event arrives as an SMS and a call; the remaining data appears as a number and is marked invalid when the operator does not answer. |
| FR-059 | STIx Studio can be used completely by touch, for example on a laptop with a touch screen or an iPad. | CONFIRMED; devices and release PROPOSED | MVP; iPad application after MVP (PROPOSED) | A person creates, connects, saves and deploys a project with a finger only. |
| FR-060 | STIx Studio shows the live output of Core in a debug console. | CONFIRMED | MVP | A message of Core appears with its time and source; after a forced stop of Core Runtime, the cause is shown. |
| FR-061 | STIx Studio has a terminal to work with the controller. | CONFIRMED; SSH and the limit to the local network PROPOSED | MVP | The terminal opens on the local network after login to the controller, and is not offered through a remote connection. |
| FR-062 | The Diagnose tab shows the log of each block instance. The buffer is on the installer's computer; the controller only sends the data. | CONFIRMED | MVP | Two instances of one block type have separate logs, and an hour of logging does not use the storage of the controller. |
| FR-063 | A registered controller is reached from outside with its MAC address: in the browser through an address of the STIx website that redirects to a generated address, or in the application by adding the MAC address. The user signs in with the account on the controller and needs no Cloud account. | CONFIRMED | Remote — Future | A user without a Cloud account opens View from a mobile network with the MAC address, user name and password; an unregistered controller is not reachable. |

## 5. Non-Functional Requirements

The initial capacity targets are 10,000 concurrent Cloud users, a maximum of 200 workspaces per installer account, and more than 2,000 Marketplace drivers. Runtime capacity depends on the hardware used and must be specified per supported platform base. The Remote heartbeat remains approximately 2 seconds, with a confirmed offline timeout of 30 seconds without a valid heartbeat. Other missing performance and capacity targets remain open decisions rather than estimates presented as requirements.

| ID | Requirement | Architectural Status | Stage | Acceptance Criterion |
| --- | --- | --- | --- | --- |
| NFR-001 | The project is portable across supported platform bases and contains no binaries, passwords, private keys, or controller-local state. | CONFIRMED | MVP | Inspection finds no secrets or native artifacts; platform and dependencies are declared through portable references. |
| NFR-002 | The Runtime hot path uses neither XML parsing nor string lookup for value propagation. | CONFIRMED | MVP | The propagation test demonstrates that references are resolved at load time and calls use direct low-level bindings. |
| NFR-003 | The Runtime lifecycle has explicit states and verifiable outcomes, including Degraded startup for non-impacting local errors. | CONFIRMED | MVP | Every transition from loading to Running, Degraded, or Faulted is visible and has a diagnosable cause; Degraded execution is permitted only under FR-047. |
| NFR-004 | Projects, templates, manifests, ABI libraries, widget packages, and public contracts are versioned and compatibility-checked. | CONFIRMED | MVP | An incompatible version is rejected before activation and identifies the incompatible item and required contract. |
| NFR-005 | Local and remote control channels protect data confidentiality and integrity. | CONFIRMED | MVP + Remote | An unprotected or invalid channel cannot be promoted to an authenticated control or visualization session. |
| NFR-006 | Control operations use authentication and least-privilege permissions for installer, expert, normal user, and end-user roles. Individual application users are created and administered exclusively through STIx Studio, while Runtime enforces their permissions. | CONFIRMED | MVP + Cloud/Remote | Only Studio can create, modify, or revoke individual application users; View and Cloud offer no administration path for them. Commands without permission are rejected by Runtime or Cloud according to the resource owner, regardless of local, UI, or Remote origin. |
| NFR-007 | Credentials and license secrets are not stored in `project.xml` and do not appear in logs. | CONFIRMED | MVP + Cloud/Remote | Persistence and logging tests find no passwords, tokens, private keys, or reusable license secrets in projects, messages, or journals. |
| NFR-008 | Diagnostics cannot block driver and block execution. | CONFIRMED | MVP | A slow or disconnected client causes throttling/backpressure, not execution-flow blockage. |
| NFR-009 | Local product functions operate without Cloud or Remote services. | CONFIRMED | MVP | Local authoring, execution, UI, flashing, and diagnostics complete while Cloud and Remote are unavailable. |
| NFR-010 | Diagnostic modifications, license changes, marketplace operations, and administrative actions are visible and audited. | CONFIRMED | MVP + Cloud/Remote | Each successful sensitive operation has an investigable actor, time, target, and result. |
| NFR-011 | Restart and reconnection do not leave the product in a false success state. | CONFIRMED | MVP + Cloud/Remote | After restart or reconnect, clients and Runtime resynchronize or explicitly report the unresolved state. |
| NFR-012 | A visualization widget error does not stop automation logic. | CONFIRMED | MVP | Failure of a test widget affects its visualization while signals and drivers continue according to Runtime state. |
| NFR-013 | Performance objectives are measurable for loading, propagation, UI, diagnostics, and Remote connection establishment. | UNDECIDED | To Be Measured | The performance document defines accepted metrics and thresholds, and tests report results against them. |
| NFR-014 | Cloud supports 10,000 concurrent users, a maximum of 200 workspaces per installer account, and more than 2,000 Marketplace drivers. Runtime capacity is hardware-dependent and specified per supported platform base; capacity objectives are also defined for signals, blocks, devices, clients, and controllers. | Initial Cloud targets CONFIRMED; remaining targets UNDECIDED | Cloud R1 + To Be Measured | Cloud load tests demonstrate the stated user, workspace, and Marketplace targets with defined degradation behavior. Each Runtime platform base publishes validated capacity limits, and the capacity matrix defines nominal and maximum loads for the remaining dimensions. |
| NFR-015 | Contracts between product parts are testable independently and through end-to-end flows. | CONFIRMED | MVP + Cloud/Remote | Every public contract has success, failure, and compatibility tests, and critical flows have end-to-end criteria. |
| NFR-016 | Clients support reconnect and resynchronization without presenting stale values as current. | CONFIRMED | MVP + Cloud/Remote | After connection loss, state is marked; after reconnect, snapshot/resync occurs before live display resumes. |
| NFR-017 | Product state and errors are observable through diagnostics and correlated logs without storing Remote application payloads. | CONFIRMED | MVP + Cloud/Remote | Errors can be localized to their product part and instance using metadata and logs that exclude buffered application data. |
| NFR-018 | Unknown data and missing references are not silently removed during editing, template instantiation, or migration. | CONFIRMED | MVP | Round-trip tests preserve unknown content and explicitly report unresolved references. |
| NFR-019 | Cloud and Remote can be deployed, scaled, and diagnosed independently. | CONFIRMED | Cloud + Remote — Future | A Cloud outage does not corrupt an active Remote relay, and a Remote outage does not make Cloud project or marketplace records unavailable. |
| NFR-020 | The open-source framework supports maintainable community contributions across multiple platform bases. | CONFIRMED as direction | Continuous | Contribution and compatibility workflows allow an external contributor to propose, test, and review a feature without changing unrelated product parts. |

## 6. MVP and Future Scope

### 6.1 Local MVP

**CONFIRMED:** the first complete demonstrable outcome is a local system in which the installer can create a project from scratch or a template, install Runtime, execute the project on a controller, visualize the web application, and diagnose signals, devices, and IO.

Approved scope:

- platform-base selection, templates, authoring, and portable model: FR-001…FR-007 and FR-045;
- local libraries and dependencies: FR-008…FR-011;
- execution, integration, retentive-state persistence, and controlled Degraded startup: FR-012…FR-017 and FR-046…FR-047;
- web UI and library-provided widgets: FR-018…FR-020;
- local diagnostics: FR-022…FR-023, FR-060…FR-062;
- discovery, My Controllers, connection, and flash: FR-024…FR-028;
- non-functional requirements applicable locally.

### 6.2 STIx View on User Devices

STIx View on user devices and web platforms is confirmed as a product part. **CONFIRMED:** native mobile applications will be delivered after the web UI has stabilized. The web UI is the first Visualisation client and is included in the approved local MVP; native mobile delivery follows as a post-MVP stage.

### 6.3 STIx Cloud — Future Stage

**CONFIRMED:** the first Cloud release is delivered in the following order:

1. **Installer/expert identity and workspaces** — FR-033.
2. **Cloud Projects** — FR-029.
3. **Hardware registration** — FR-037.
4. **Marketplace and expert publishing** — FR-040 and FR-041.
5. **Paid-library licensing and hardware-replacement transfer** — FR-042 and FR-043.
6. **Support tickets** — FR-044.

Each step builds on the previous steps and must have its own verifiable acceptance outcome before the next capability is considered complete. Normal-user plant management and custom multi-system dashboards remain later-future capabilities: FR-038 and FR-039.

Cloud Projects is a core first-release capability delivered immediately after identity and workspaces. It is part of the Cloud workspace and account model defined in Section 1.1.

### 6.4 STIx Link — Future Independent Service

Remote includes:

1. **F09 — Remote Engineering:** FR-030, Configurator ↔ Runtime for installers.
2. **F10 — Remote Visualization:** FR-031, Runtime ↔ Web/Mobile for application users.
3. Independent deployment, Runtime availability, heartbeat, and non-buffering relay: FR-034…FR-036.

The Runtime heartbeat is approximately 2 seconds. **CONFIRMED:** STIx Link marks Runtime offline after 30 seconds without a valid heartbeat. The reconnect and recovery policy was accepted on 2026-12-26 (DEC-012).

The transport was accepted by the owner on 2026-12-26: a private relay on port 443, encrypted from end to end, on the condition that it gives the same result as Loxone. See [Remote Access](../01-system-design/remote-access.md).

### 6.5 MVP Exit Criterion

The local MVP is demonstrable when the following scenario can be executed without Cloud or Remote:

1. The installer creates a project from scratch or a template, with signals, interfaces, blocks, and connections.
2. Dependencies are resolved and Runtime is installed on the controller.
3. The project starts with a resolved graph, and signals propagate through direct callbacks.
4. The user opens the web UI and controls an authorized function.
5. The installer observes signals, devices, and communication and performs a permitted diagnostic modification.
6. A dependency error and a disconnection are visible and recoverable.

## 7. Success Criteria

| ID | Observable Outcome | Related Requirements |
| --- | --- | --- |
| SC-001 | A project created from scratch or a template completes authoring → save → reload without loss of platform selection, identities, or connections. | FR-001…FR-007, FR-045, NFR-001, NFR-018 |
| SC-002 | A valid project starts on a controller and propagates a value from a device to a block and back to a consumer. | FR-011…FR-017, NFR-002 |
| SC-003 | A missing library can be imported, verified, and used without recompiling STIx Studio. | FR-008…FR-011, NFR-004 |
| SC-004 | The installer can discover, save, connect to, flash, and diagnose a controller locally with visible results. | FR-022…FR-028 |
| SC-005 | A web application is generated from the project and reflects Runtime values after reconnect. | FR-018…FR-020, NFR-016 |
| SC-006 | Diagnostics provide signals, devices, IO, and logs without blocking execution or exposing credentials. | FR-022…FR-023, NFR-007…NFR-010 |
| SC-007 | STIx View receives current widgets and values after a library/UI revision change or reconnect. | FR-019, FR-021, NFR-012, NFR-016 |
| SC-008 | The installer diagnoses a remote Runtime exclusively through F09, with Runtime authorization and no Remote payload buffering. | FR-030, FR-032, FR-034…FR-037, NFR-005, NFR-006 |
| SC-009 | An end user controls the application remotely exclusively through F10 without installer permissions or F09. | FR-031, FR-032, FR-034…FR-036, NFR-005, NFR-006 |
| SC-010 | A project is saved and reopened inside a Cloud workspace without activating F09 or F10. | FR-029, FR-033 |
| SC-011 | A registered controller is associated with the correct workspace and can be selected for authorized Remote access. | FR-033, FR-037 |
| SC-012 | An expert publishes a paid library, a customer purchases it, and the resulting entitlement is recorded. | FR-040, FR-041, NFR-010 |
| SC-013 | The same paid pay ID is rejected on a second simultaneously active controller. | FR-042 |
| SC-014 | An authorized hardware replacement transfers a paid entitlement and revokes the old assignment. | FR-043 |
| SC-015 | A Cloud user submits a problem or idea and tracks the resulting ticket. | FR-044 |
| SC-016 | A normal user sees only assigned plants and, when enabled, monitors them through a custom dashboard. | FR-038, FR-039, NFR-006 |

## 8. Open Decisions

| ID | Decision | Impact | Current Direction |
| --- | --- | --- | --- |
| DEC-003 | What thresholds apply to loading, propagation, UI, diagnostics, and Remote connection establishment? | Performance testing and acceptance | UNDECIDED; no additional values are invented. |
| DEC-004 | What nominal and maximum capacity must be supported for Runtime signals, blocks, devices, clients, and controllers? | Hardware-specific sizing, backpressure, and degradation | CONFIRMED initial Cloud targets: 10,000 concurrent users, 200 workspaces per installer account, and more than 2,000 Marketplace drivers. Runtime limits depend on the hardware and are defined per platform base; remaining Runtime and controller targets are UNDECIDED. |
| DEC-007 | Is `Visual.js` the final widget contract, and which sandbox/API does it receive on web and mobile? | Security, UI library reuse, and client independence | **RESOLVED 2026-12-26:** a card is a picture (`.svg`) with named parts and a script (`.js`) that changes them. See [Cards](../02-domains/P06-visualization-experience/widgets.md). |
| DEC-008 | How are F09 and F10 authorized separately, and how do Cloud identities map to Runtime permissions? | Installer versus end-user access security | **DECIDED for F10 on 2026-12-26:** no Cloud account; the user signs in with the account on the controller, which must be registered. F09: two checks PROPOSED. See [Remote Access](../01-system-design/remote-access.md). |
| DEC-009 | What are the scheduler, threading, and cycle-propagation rules? | Determinism and the contract of every block | **RESOLVED 2026-12-25:** outputs call the connected input callbacks directly; a block may save a value and wait for an external or cyclic event; a block can have its own thread; an endless loop stops only its own blocks. See [DEC-009](../01-system-design/dec-009-execution-model.md). |
| DEC-010 | What offline behavior do Visualisation clients have? | Caching, state display, and commands while disconnected | UNDECIDED. |
| DEC-011 | Is the Remote transport a VPN tunnel, another private relay, or a hybrid? | Remote protocol, deployment, security, and client compatibility | **ACCEPTED 2026-12-26:** a private relay on port 443, if it gives the same result as Loxone. See [Remote Access](../01-system-design/remote-access.md). |
| DEC-012 | What reconnect and recovery policy applies after Runtime is marked offline? | Reconnection, presence recovery, and false-offline behavior | Approximately 2-second heartbeat and 30-second offline timeout CONFIRMED; reconnect and recovery policy **ACCEPTED 2026-12-26**, see [Remote Access](../01-system-design/remote-access.md). |
| DEC-013 | What payment, revenue-share, refund, and download-eligibility rules apply to expert publishers? | Marketplace accounting and publisher payout | Payment per paid download confirmed; commercial rules UNDECIDED. |
| DEC-014 | How are paid licenses transferred securely during hardware replacement and disaster recovery? | Anti-piracy, legitimate maintenance, and controller recovery | Transfer protocol required; design UNDECIDED. |
| DEC-015 | What is the final scope of normal-user plant management and custom multi-system dashboards? | Cloud roles, data ownership, and future visualization architecture | Placement outside the first Cloud release CONFIRMED as later-future capabilities; final scope remains UNDECIDED. |

## 9. Traceability

### 9.1 Requirements → Product Domains

| Domain | Primary Requirements |
| --- | --- |
| P01 — Project Definition | FR-001, FR-002, FR-006, FR-007, FR-018, FR-045, FR-046, FR-048 |
| P02 — Engineering & Authoring | FR-001…FR-007, FR-045, FR-059 |
| P03 — Automation Execution | FR-012…FR-016, FR-046, FR-047, FR-051, FR-053 |
| P04 — Device Integration | FR-003, FR-017, FR-049, FR-050, FR-054, FR-057, FR-058 |
| P05 — Libraries & Extensibility | FR-004, FR-008…FR-011, FR-019, FR-040…FR-043 |
| P06 — Visualization Experience | FR-018…FR-021, FR-039, FR-052, FR-055…FR-057 |
| P07 — Controller Lifecycle | FR-024, FR-025, FR-028, FR-037, FR-042, FR-043 |
| P08 — Diagnostics & Operations | FR-022, FR-023, FR-044, FR-047, FR-060…FR-062 |
| P09 — Identity, Cloud & Remote Access | FR-026, FR-027, FR-029…FR-044, FR-063 |

### 9.2 Requirements → End-to-End Flows

F11–F14 are approved as permanent product flow IDs and names in [domain-map.md](domain-map.md). Their detailed steps, contracts, and failure handling will be defined in separate flow documents.

| Flow | Primary Requirements |
| --- | --- |
| F01 — Create Project | FR-001…FR-007, FR-045, FR-048, FR-059 |
| F02 — Prepare Deployment | FR-007…FR-011, FR-042, NFR-001, NFR-004 |
| F03 — Controller Provisioning | FR-024, FR-025, FR-028 |
| F04 — Runtime Startup | FR-007…FR-017, FR-042, FR-046, FR-047, NFR-002…NFR-004 |
| F05 — Signal Propagation | FR-013…FR-017, FR-049, FR-058, NFR-002 |
| F06 — Visualization and Command | FR-018…FR-021, FR-050…FR-057, NFR-012, NFR-016 |
| F07 — Diagnostics | FR-022, FR-023, FR-026, FR-027, FR-060…FR-062, NFR-007…NFR-010 |
| F08 — Cloud Projects and Workspaces | FR-029, FR-033, FR-037 |
| F09 — Remote Engineering Access | FR-030, FR-032, FR-034…FR-037, NFR-005, NFR-006 |
| F10 — Remote Visualization Access | FR-031, FR-032, FR-034…FR-037, FR-063, NFR-005, NFR-006 |
| F11 — Library Marketplace and Publishing | FR-040…FR-043 |
| F12 — Hardware Registration and License Transfer | FR-033, FR-037, FR-042, FR-043 |
| F13 — Support Tickets | FR-044 |
| F14 — Plant Management and Custom Dashboards | FR-038, FR-039 |

## 10. Review Checklist

1. Are the marketplace payment and expert-publisher requirements aligned with the intended commercial model? — DEC-013; deferred for later review.
