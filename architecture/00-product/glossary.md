# STIx Automation — Product Glossary

- **Document status:** APPROVED; `00-product` is complete and System Design can begin
- **Scope:** controlled product, architecture, requirements, and delivery vocabulary
- **Primary sources:** [Product Vision and Requirements](vision-and-requirements.md), [Product Domain Map](domain-map.md)
- **Structure source:** [STIx Product Architecture Blueprint](../../superpowers/specs/2026-12-19-stix-product-architecture-blueprint-design.md)
- **Purpose:** give every document, diagram, contract, and implementation discussion one consistent vocabulary

## 1. How to Use This Glossary

This glossary defines the **target product language**, not the current implementation status. A defined term does not imply that the corresponding capability is already implemented. Architectural certainty and delivery stage remain separate.

Use the official public names in Section 2 in new architecture documents. Technical role names such as **Configurator**, **Runtime**, **Visualisation**, and **Remote** remain valid when describing responsibilities, flows, or existing code.

Terms whose contract or technology is not decided are marked **UNDECIDED**. The glossary does not close those decisions.

## 2. Official Product Names

| Name | Technical Role | Definition and Boundary |
| --- | --- | --- |
| **STIx Automation** | Complete product | The entire ecosystem for authoring, deploying, executing, visualizing, and diagnosing portable automation projects. |
| **STIx Studio** | Configurator | The authoring and engineering application used to create projects, manage libraries and controllers, deploy Runtime, and perform diagnostics. It does not execute automation logic. |
| **STIx Core** | Runtime | The application running on a Linux controller or PC. It loads `project.xml`, resolves dependencies, executes the configured application, owns canonical live values, and exposes UI and diagnostics. |
| **STIx View** | Visualisation | The web and later native mobile experience that renders the configured application and sends authorized user interactions. It does not own canonical Runtime values. |
| **STIx Cloud** | Cloud services | The service that owns Cloud accounts, workspaces, Cloud Projects, registered hardware, Marketplace records, entitlements, and support records. It is not required for local operation. |
| **STIx Link** | Remote connectivity | The independent server-side service for Runtime presence and private Configurator ↔ Runtime or Runtime ↔ Web/Mobile connections. It does not buffer application data. |
| **STIx Library** | Package ecosystem | The versioned collection and distribution model for blocks, drivers, protocols, interfaces, manifests, ABI packages, and visualization widgets. It is not a sixth software application. |

### 2.1 Naming Rules

1. Use **STIx Automation** for the complete product, not for one application.
2. Use **STIx Studio / STIx Core / STIx View** for public product-part names; use **Configurator / Runtime / Visualisation** for their technical roles.
3. Use **STIx Link** for the independent connectivity service and **Remote** for the capability or communication path.
4. Use **STIx Library** for the package ecosystem and **library item** or **package** for an individual installable unit.
5. Use `project.xml` for the portable project file in new documents. Use alternative capitalization only when quoting an existing identifier or historical source.
6. The repository name `STIx_Config` and existing code identifiers are technical identifiers; they are not public product names and are not renamed by this glossary.
7. **Cloud Projects** and **STIx Link** are independent capabilities. Neither term implies the other.
8. **STIx View Web** and **STIx Website / Cloud Web Access** are separate applications: the first is controller-served, the second is Cloud-hosted.

## 3. Architecture Vocabulary

| Term | Definition | Boundary or Note |
| --- | --- | --- |
| **Product Domain (Pxx)** | A capability and responsibility boundary within the product. | Not an application, code module, team, or deployment unit. P01–P09 are defined in the Domain Map. |
| **Product Part** | A named software part of STIx Automation. | One part can host several domains. |
| **Container** | A deployable or runnable unit in C4 System Design. | Its exact boundary is defined during System Design; it is not synonymous with domain. |
| **Component** | A responsibility within a domain or container with explicit contracts. | Component IDs are assigned during Domain Design, not by this glossary. |
| **Contract** | The declared inputs, outputs, behavior, errors, compatibility, security, and test obligations between two parts. | Can be independent of a particular transport or programming language. |
| **Flow (Fxx)** | An end-to-end observable scenario crossing one or more domains and product parts. | F01–F14 are permanent IDs and names approved in the Domain Map. |
| **Owner** | The domain or product part authoritative for a responsibility, value, or state. | Ownership does not necessarily identify the storage technology. |
| **System of Record** | The authoritative store or location of a particular data item or state. | A client copy or relay payload is not automatically a system of record. |
| **Local-first** | Essential authoring, execution, visualization, and diagnostics work without Cloud or Link availability. | Local-first does not mean that Cloud or Remote capabilities are excluded from the product. |
| **MVP** | The first complete demonstrable local outcome defined in the Product Vision. | A delivery scope, not a claim about implementation progress. |
| **Cloud R1** | The first staged Cloud release defined in the Product Vision. | Distinct from the independent Remote stage. |
| **Later Future** | A confirmed product direction outside the first Cloud release and current MVP. | Detailed scope can remain undecided. |

## 4. Project Definition and Authoring

| Term | Definition | Boundary or Note |
| --- | --- | --- |
| **Project** | The portable description of an automation application, including its platform base, declarations, configuration, graph, and visualization definition. | Contains no credentials, private keys, native binaries, or controller-local live state. |
| **`project.xml`** | The XML representation and shared source of truth for Runtime and Visualisation configuration. | Cloud copies are optional and do not replace local project semantics. |
| **Platform Base** | The declared target platform family against which project compatibility is evaluated. | Runtime capacity limits are specified per supported platform base. |
| **Template** | A reusable starting structure for home or industrial automation projects. | A template instantiates project content; it is not a Runtime binary. |
| **Variable** | A named project data declaration that can be referenced according to the P01 project contract. | Its changing Runtime value is not stored as portable project state. |
| **Signal** | A value-bearing identity used to exchange data among variables, drivers, blocks, and other consumers. | Signal references are resolved before execution. |
| **Reference Signal** | The authoritative signal identity that owns the canonical value shared by its instances. | Runtime value ownership belongs to P03, while its portable declaration belongs to P01. |
| **Signal Instance** | A project occurrence that refers to a Reference Signal. | Several instances observe the same canonical value; they are not independent values. |
| **Stable Identity** | A persistent identifier that survives save, reload, and the intended migration operations. | Runtime and Visualisation bind to identities, not display names. |
| **Graph** | The configured network of blocks, signals, variables, and connections. | The graph is resolved at load time before direct Runtime propagation. |
| **Input / Output** | A declared block or signal endpoint used by graph connections. | Connections follow output → input direction. |
| **Multi-source Input** | An input that accepts connections from more than one output. | Resolution behavior must follow the approved P01/P03 contracts. |
| **Multi-destination Output** | An output that propagates to more than one input. | Duplicating the identical relationship is a no-op. |
| **Manifest (`Manifest.xml`)** | The library descriptor used by Studio to display and configure an item, including ports and editable properties. | It avoids item-specific editor hardcoding. |
| **Instance Property** | An editable configuration value declared for a particular library-item instance. | Stored in the project, distinct from live Runtime state. |
| **Unknown Data** | Valid source content not recognized by the current editor or migration. | It must not be silently removed; unresolved references are reported explicitly. |
| **Schema Version** | The version that defines the structure and meaning of a project or package contract. | Used for compatibility checks and migration. |
| **Migration** | A controlled transformation from one declared schema version to another. | Must preserve identities and unknown data according to NFR-018. |

## 5. Blocks and Automation Execution

| Term | Definition | Boundary or Note |
| --- | --- | --- |
| **Block** | A reusable automation function with declared inputs, outputs, properties, and execution behavior. | A Custom block is a black box to Core behind its public contract. |
| **Legacy Block** | A block compiled together with STIx Core. | It does not require a separate Custom library for that block. |
| **Custom Block** | A block delivered in a separate compiled package and linked dynamically when the project starts. | Its ABI and compatibility must be validated before activation. |
| **Block Instance** | A configured occurrence of a block inside a project. | Has stable identity and instance properties, separate from the library definition. |
| **Canonical Value** | The authoritative current Runtime value for a Reference Signal or Runtime state. | View and diagnostic clients hold copies, not ownership. |
| **Direct Binding** | A low-level reference established during project loading between a value source and its consumer. | Avoids hot-path XML parsing and string-based lookup. |
| **Direct Callback** | The generic invocation mechanism through which a bound source notifies or updates its consumer. | The block decides how to process or propagate the received value. |
| **Load-time Resolution** | The process of resolving identities, references, dependencies, and callbacks before execution starts. | Unresolved program-impacting references prevent execution. |
| **Hot Path** | The execution path used for continuous value propagation after startup. | Must not parse XML or perform string-based reference lookup. |
| **Propagation** | The movement of a value change through direct bindings, signals, blocks, and consumers. | Subject to the approved scheduler and cycle policy. |
| **Scheduler** | The policy that orders and controls execution work. | Resolved by [DEC-009](../01-system-design/dec-009-execution-model.md): direct callbacks, cyclic events, and an optional thread per block. |
| **Feedback Cycle** | A graph path in which propagated values can return to an earlier participant. | Cycles are supported; uncontrolled recursion must be prevented. |
| **Deferred Processing** | A block behavior that retains an input for later processing instead of immediately propagating it. | Controlled by the block contract and Runtime policy. |
| **Retentive State Declaration** | The portable project declaration that a state must survive restart or power loss. | Declared in `project.xml`; it is not the stored current value. |
| **Retentive Value** | The current value persisted by Core in non-volatile controller memory and restored after restart or power cycle. | Owned by P03, not stored in portable `project.xml`. |
| **Running** | Runtime state in which the configured program executes without a declared degraded condition. | Does not mean that all optional Cloud services are available. |
| **Degraded** | Runtime state in which the unaffected configured program runs with visible, non-impacting local errors. | Program-impacting errors at startup prevent both Running and Degraded execution. An endless loop found while running stops only its own blocks and leads to Degraded. |
| **Faulted** | Runtime state in which loading or execution cannot proceed according to the project and lifecycle contract. | The cause must be diagnosable; Faulted is not a false success state. |

## 6. Device Integration

| Term | Definition | Boundary or Note |
| --- | --- | --- |
| **Physical Interface** | A physical or operating-system communication endpoint, such as `/dev/rs485-1`, through which the integration stack exchanges data. | Replaces the ambiguous term Communication Interface; distinct from a user interface. |
| **Interface Hierarchy** | A parent/child tree of Physical Interfaces in which an interface can contain or extend another interface. | Example: CAN-based communication with RS485 extensions. Hierarchy relationships are part of the project configuration. |
| **Device** | Final equipment that exposes I/O and communicates through a protocol. | The device is the final endpoint, not an intermediate protocol or the controller running Core. |
| **Driver** | A software component that aggregates integration configuration and exposes read/write functions in a generic way. | Positioned between Physical Interface and Protocol; also exposes communication diagnostics. |
| **Protocol** | The intermediate communication layer between Driver and Device that defines their data-exchange rules. | One protocol can support multiple devices; Modbus RTU is an example. |
| **IO** | Inputs and outputs exposed by final devices and exchanged through the integration stack. | IO state is diagnosable and is not owned by View. |
| **IO Mapping** | The configured relationship between device IO and project signals or variables. | Resolved into direct Runtime references during loading. |
| **Polling** | Periodic reading of signals through the integration stack. | Polling targets signals, not interfaces or devices; a changed signal value updates the Reference Signal. |
| **Event** | An asynchronous signal update received through the integration stack without a periodic read. | Events and polling share the canonical signal model. |
| **Telegram** | A protocol-level communication unit exposed for diagnostics where supported. | Diagnostic visibility does not make the telegram an application-level canonical value. |
| **Communication State** | The current health and observable condition of a Physical Interface, Driver, Protocol, or Device connection. | Owned by P04 and exposed through P08 diagnostics. |

The confirmed integration stack is:

**Physical Interface ↔ Driver ↔ Protocol ↔ Device**

Physical Interfaces can form a hierarchy. The stack defines integration responsibilities; it does not change P03 ownership of canonical signal values.

## 7. Libraries, Packages, and Licensing

| Term | Definition | Boundary or Note |
| --- | --- | --- |
| **Library Item** | A versioned block, driver, protocol, interface, or related visual extension described by a manifest and package contract. | The generic concept; an installable representation is a package. |
| **Package** | The installable and verifiable distribution unit for a library item and its artifacts. | Package content belongs to P05; purchaser entitlement belongs to P09. |
| **Library Manager** | The product capability for searching, downloading, installing, updating, and managing packages. | Can operate locally and, in later stages, through Marketplace. |
| **Dependency** | A package or contract required by a project or another package. | Missing dependencies must be resolved and verified before linking. |
| **Compatibility** | The declared ability of project, platform, package, ABI, and public-contract versions to work together. | Incompatible versions are rejected before activation. |
| **ABI (Application Binary Interface)** | The binary contract through which compiled Custom code integrates with STIx Core on Linux. | The detailed ABI is designed separately; `Manifest.xml` describes the public item interface. |
| **Dynamic Loading** | Runtime linking of a compatible Custom package when the configured project starts. | Preceded by dependency and compatibility validation. |
| **Marketplace** | The Cloud catalog for searching, downloading, buying, and publishing library packages. | Package catalog ownership is P05; account and purchase records are P09. |
| **Entitlement** | The authoritative commercial right to use a paid library under defined terms. | Stored in Cloud; it is not the package binary. |
| **Pay ID** | The identifier associated with a paid entitlement and its Runtime assignment. | The same pay ID cannot run simultaneously on two hardware instances. |
| **License Transfer** | The controlled movement of a paid entitlement from replaced hardware to an authorized replacement. | **UNDECIDED:** the secure transfer and recovery protocol is DEC-014. |

## 8. Visualization Experience

| Term | Definition | Boundary or Note |
| --- | --- | --- |
| **Visualization / Visualisation** | The product capability through which users view and control the configured application. | The two spellings denote the same concept; STIx View is the public product-part name. |
| **STIx View Web** | The separate controller-served web application generated from the current project, with live values and authorized commands. | Works locally without Cloud; remote visualization uses F10 when enabled. |
| **STIx Website / Cloud Web Access** | The separate Cloud-hosted application for public product access, accounts, workspaces, Marketplace, hardware registration, and support. | Part of the Cloud product surface, not STIx View; not required for local visualization and not an administration surface for Individual Application Users. |
| **UI Definition** | The portable visualization configuration declared by the project and referenced packages. | Owned by P01; it is not rendered client state. |
| **Published UI Model** | The Runtime-derived interface representation exposed to View clients. | Owned by P06 and published by Core. |
| **UI Revision** | The version identity used to detect and resynchronize a changed published interface. | A revision change triggers package resolution and resynchronization. |
| **Widget / Card** | The visual and interactive representation of a configured block or application element. | Communicates with Core only through the approved UI data and command contract. |
| **`Visual.js`** | The earlier candidate name for the script of a card. | Replaced: a card has one `.svg` and one `.js` file, named in the descriptor; see DEC-007. |
| **Snapshot** | The initial set of current values supplied with or after the published UI model. | Prevents a newly connected client from presenting uninitialized values as current. |
| **Live Update** | A subsequent Runtime value or UI change delivered to a connected client. | A reconnect requires snapshot/resync before live display resumes. |
| **Command** | An authorized user action sent from View to Core. | View does not directly overwrite canonical values; Core performs permission and execution handling. |
| **Rendered Client State** | Temporary presentation state held by a View client. | Not automation truth and not authoritative Runtime state. |
| **Stale State** | Client data whose freshness is no longer guaranteed after disconnection or failed synchronization. | Must not be presented as current. |
| **Resynchronization** | The process of restoring the current UI revision, packages, snapshot, and values after connection or revision changes. | Completes before live display resumes. |
| **Web-first** | The delivery rule that stabilizes the web UI before native mobile applications are delivered. | Web is in the local MVP; native mobile is post-MVP. |

## 9. Controller Lifecycle

| Term | Definition | Boundary or Note |
| --- | --- | --- |
| **Controller** | A Linux controller or PC on which STIx Core is installed and executes a project. | Hardware-specific capacity is defined per platform base. |
| **Discovery / Search Local Network** | Controller discovery through a STIx-specific local broadcast and deduplicated responses. | A discovery response is not authentication. |
| **My Controllers** | Studio's saved list of previously used controllers and their public identities. | Credentials are not stored in the project. |
| **Provisioning** | Preparing and verifying a controller so that Core and the configured project can operate. | Includes visible installation and verification outcomes. |
| **Flash Runtime** | The Studio workflow for locally installing or updating Core over SSH, including the initial controller setup and console output. | Local only; remote SSH provisioning is not supported, and failure must not be displayed as success. |
| **SSH** | The integrated external secure-shell mechanism used for local-only Runtime installation, initial controller setup, and the terminal of Studio. | Remote SSH provisioning is not supported; SSH credentials never become portable project content. |
| **Controller Health** | The observable installation, version, availability, and operational condition of a controller. | Distinct from application-signal diagnostics, although correlated through diagnostics. |
| **Hardware Replacement** | The controlled lifecycle process for moving configuration and authorized entitlements to replacement hardware. | License transfer follows DEC-014; project credentials are not copied from `project.xml`. |

## 10. Diagnostics and Operations

| Term | Definition | Boundary or Note |
| --- | --- | --- |
| **Diagnostic Session** | An authorized local or remote interaction through which Studio inspects Runtime state and performs permitted operations. | Remote transport does not bypass Runtime authorization. |
| **Inspection** | Read-only observation of signals, blocks, devices, IO, communication, logs, or health. | Subject to permission and backpressure rules. |
| **Diagnostic Modification / Override** | An authorized intentional change to a signal or operational value during diagnostics. | It is audited and does not transfer canonical ownership away from Core. |
| **Audit Record** | The investigable actor, time, target, action, and result of a sensitive operation. | Required for diagnostic modifications and administrative or licensing operations. |
| **Backpressure** | Controlled slowing, shedding, or throttling of diagnostic delivery when a consumer cannot keep up. | A slow client must not block P03/P04 execution. |
| **Correlation Metadata** | Shared identifiers that connect an error or observation to its product part, instance, and operation. | Must not require retaining Remote application payloads. |
| **Support Ticket** | A Cloud-hosted record for a reported problem or suggested idea. | P08 owns its operational meaning; Cloud hosts the record. |

## 11. Identity, Cloud, and Remote Access

| Term | Definition | Boundary or Note |
| --- | --- | --- |
| **Installer** | The actor who authors projects, manages libraries and controllers, installs Core, and diagnoses applications. | Remote engineering permissions are distinct from end-user permissions. |
| **Community Contributor / Expert** | The actor who contributes to the ecosystem and, under an expert account, publishes Marketplace software. | Commercial rules are covered by DEC-013. |
| **End User** | The actor who views and controls an application through View within assigned permissions. | Does not receive installer engineering authority through F10. |
| **Normal User / Plant Manager** | A future Cloud role for assigned plants and potentially multi-system dashboards. | Final scope is UNDECIDED under DEC-015. |
| **Individual Application User** | A named person, such as a child or guest, who receives an individual identity and only the application permissions assigned by the System Owner. | Created and administered exclusively through STIx Studio; authenticates and uses the application through View, with Core enforcing permissions. |
| **System Owner** | The owner who creates and administers Individual Application Users exclusively through STIx Studio. | View and Cloud do not administer these users; owner credentials are not shared with them. |
| **Workspace** | The Cloud-owned container for installer projects, hardware associations, and related permissions. | Cloud workspaces are not required for local projects. |
| **Cloud Project** | An optional Cloud-stored project copy associated with an account and workspace. | Saving a Cloud Project does not establish F09 or F10. |
| **Registered Hardware** | A controller associated in Cloud with the correct installer, workspace, and remote-access permissions. | Registration is not Runtime authentication by itself. |
| **F09 — Remote Engineering Access** | The private Configurator ↔ Runtime connection through STIx Link for installer configuration and diagnostics. | Independent from F10 and from Cloud Projects. |
| **F10 — Remote Visualization Access** | The private Runtime ↔ Web/Mobile connection through STIx Link for application visualization and control. | Independent from F09 and does not grant installer permissions. |
| **Presence** | Link's current view of whether a registered Runtime is available for Remote connectivity. | Presence does not replace Runtime authentication or health diagnostics. |
| **Heartbeat** | The approximately 2-second Runtime availability signal sent over the persistent Link connection. | Reconnect policy accepted on 2026-12-26 (DEC-012). |
| **Offline Timeout** | The 30-second interval without a valid heartbeat after which Link marks Runtime offline. | Recovery accepted on 2026-12-26 (DEC-012). |
| **Non-buffering Relay** | Link behavior that retransmits established-connection messages without an application-data queue, history, or persistent payload copy. | Transport metadata and application payload storage are different concerns. |
| **VPN Candidate** | An earlier idea for the transport of F09/F10. | Replaced on 2026-12-26 by a private relay on port 443; see DEC-011. |

## 12. Requirement, Decision, and Traceability IDs

| ID Form | Meaning |
| --- | --- |
| **P01–P09** | Product domain defined in the Domain Map. |
| **F01–F14** | Permanent end-to-end product flow defined in the Domain Map. |
| **FR-xxx** | Functional requirement defined in the Product Vision. |
| **NFR-xxx** | Non-functional requirement defined in the Product Vision. |
| **SC-xxx** | Observable product success criterion defined in the Product Vision. |
| **DEC-xxx** | Open product or architecture decision tracked in the Product Vision and Domain Map. |
| **ADR-xxx** | Architecture Decision Record created when an architecture decision is formally recorded. |
| **CT-xxx** | Independently referenced contract, when such an identifier is needed. |
| **P03.C04** | Example component identifier within a domain. |
| **F05.S03** | Example step identifier within a flow. |

The required traceability chain is:

**Requirement → Domain → Component → Flow → Contract → Test → Delivery Stage**

## 13. Architectural Status Labels

| Label | Meaning |
| --- | --- |
| **CONFIRMED** | Explicitly decided or confirmed by the owner. |
| **PROPOSED** | A recommendation that has not been approved. |
| **UNDECIDED** | A decision is still required. |
| **INFERRED** | Derived from evidence but not explicitly confirmed. |
| **UNVERIFIED** | No sufficient source has been inspected; verify before relying on the claim. |

Delivery labels describe implementation progress separately: **EXISTENT**, **ÎN LUCRU**, **URMEAZĂ**, **VIITOR**, and **BLOCAT**. A capability can therefore be **CONFIRMED** and **VIITOR** without contradiction.

## 14. Review Outcome

**APPROVED:** the owner confirmed the glossary on 2026-12-25.

The official product names, technical aliases, state ownership, package/licensing vocabulary, and traceability IDs are approved for use in System Design. No additional terminology decision blocks the next stage.

Section 6 was explicitly corrected and confirmed with the following integration model:

- **Physical Interface**, including parent/child **Interface Hierarchies**;
- **Device** as final equipment exposing I/O through a Protocol;
- **Driver** as the software component aggregating configuration and generic read/write functions;
- **Protocol** as the intermediate layer between Driver and Device, with multi-device support;
- **Polling** as periodic reading of signals, not interfaces or devices;
- the confirmed stack **Physical Interface ↔ Driver ↔ Protocol ↔ Device**.

During System Context review, the owner additionally confirmed that Individual Application Users are created and administered exclusively through STIx Studio, with Core enforcing their permissions and no administration path in View or Cloud. Initial controller setup and Flash Runtime are local-only over SSH; remote SSH provisioning is not supported. STIx View Web and STIx Website / Cloud Web Access are separate applications with independent deployment and availability boundaries.

The Product Blueprint documents in `00-product` are now complete. The next document is `01-system-design/system-context.md`; open DEC items remain tracked in their source documents.
