# Decisions

- **Document status:** living register
- **Rule:** a new decision also updates the domain, flow and contract that it affects

## 1. Decision Records

| Record | Decision | Status |
| --- | --- | --- |
| [ADR-001](ADR-001-five-local-first-parts.md) | Separate parts that work locally first | CONFIRMED |
| [ADR-002](ADR-002-portable-project-file.md) | One portable project file with stable identities | CONFIRMED |
| [ADR-003](ADR-003-connections-stored-on-the-input.md) | Connections are stored on the input | CONFIRMED |
| [ADR-004](ADR-004-direct-callbacks-and-optional-threads.md) | Direct callbacks, with an own thread where needed | CONFIRMED |
| [ADR-005](ADR-005-separate-remote-paths.md) | Two separate remote paths through STIx Link | CONFIRMED |
| [ADR-006](ADR-006-local-user-administration-and-ssh.md) | Users are managed in Studio, and SSH stays local | CONFIRMED |
| [ADR-007](ADR-007-two-core-processes.md) | Core runs as two processes | CONFIRMED |
| [ADR-008](ADR-008-controller-does-not-change-the-project.md) | The controller does not change the project | PROPOSED |
| [ADR-009](ADR-009-two-checks-for-remote-access.md) | Core decides about remote access; Studio needs a second check | CONFIRMED |
| [ADR-010](ADR-010-two-levels-of-retention.md) | Two levels of retention: Retain RAM and Retain NVM | CONFIRMED |
| [ADR-011](ADR-011-outputs-off-when-runtime-stops.md) | Physical outputs are off while Core Runtime is stopped | CONFIRMED |
| [ADR-012](ADR-012-opc-ua-between-controllers.md) | Controllers exchange shared variables with OPC UA | CONFIRMED |
| [ADR-013](ADR-013-cards-as-picture-and-script.md) | A card is a picture and a script | CONFIRMED |
| [ADR-014](ADR-014-separate-audio-service.md) | Audio is a separate service for STIx rooms and external players | CONFIRMED |
| [ADR-015](ADR-015-one-database-for-each-block.md) | One database for each block that saves history | CONFIRMED |
| [ADR-016](ADR-016-one-list-of-quick-actions.md) | One list of quick actions for phones, cars and other smart home systems | PROPOSED |

The supporting rationale from the owner is in the source named in each record. Alternatives and consequences were written during this documentation work and are part of the review.

## 2. Decisions Needed From the Owner

They are listed in the order in which they block work.

| ID | Question | Recommendation | Needed Before |
| --- | --- | --- | --- |
| **LIC-001** | Which licence do Studio, Core and View get? | MPL 2.0: STIx stays open, and authors can sell closed packages. See [The Whole Picture](../00-product/product-picture.md), Section 6; a lawyer must confirm it | Stage 1 |
| **DPQ-001** | On which desktop systems must Studio run? | macOS and Windows, because laptops with a touch screen use Windows; an iPad application after the MVP. See [Working With Touch](../02-domains/P02-engineering-authoring/touch.md) | Stage 1 |
| **XTQ-014** | Is an output that is on no page left alone, or does it become 0? | Leave it alone. An unused output from a template, such as a power limit, would otherwise stop the device | Stage 2 |
| **BLK-001** | Which blocks belong to the MVP? | The 32 blocks in the [Block Library](../02-domains/P05-libraries-extensibility/block-library.md) | Stage 2 |
| **LIQ-004** | Who may put a device template into the shared STIx Library? | In the first version only STIx; installers can give each other the file. See [Device Template](../02-domains/P05-libraries-extensibility/device-template.md) | Stage 3 |
| **LIQ-003** | Do `Provides` and `Needs` decide what fits together? | Yes; a new package then works with existing ones without changing them | Stage 3 |
| **LIQ-001** | One descriptor file or two? | Two: `Manifest.xml` and `Descriptor.xml` | Stage 3 |
| **DAQ-005** | Does a project fix exact package versions? | Yes | Stage 3 |
| **DAQ-003** | May any engineer download the project from a controller? | Yes, with engineering rights | Stage 4 |
| **DGQ-001** | Does a diagnostic change set a value once or hold it? | Offer both as separate actions | Stage 5 |
| **SAQ-002** | How do browsers trust a controller? | Certificate installed on user devices for the MVP | Stage 6 |
| **LNG-001** | Which languages do Studio and View have? | English first, with all texts prepared for translation; then the languages of the first customers | Stage 6 |
| **DAQ-002** | What may be exported when a controller is replaced? | Retentive values, and account names without passwords | Cloud R1 |
| **CNQ-003** | Do paid packages run without Cloud? | Yes. The right is signed for one controller, so Core can check it alone | Cloud R1 |
| **UPD-001** | May Core be updated from outside the house? | Yes, from release 4: signed by STIx, started by the installer, with return to the old version. Until then only locally | Release 4 |

Answered questions:

| ID | Answer | Date | Record |
| --- | --- | --- | --- |
| **CNQ-001** | Core runs as two parts, Core Runtime and Core Gateway | 2026-12-25 | [ADR-007](ADR-007-two-core-processes.md) |
| **CNQ-002** | Physical outputs are off while Core Runtime is stopped | 2026-12-25 | [ADR-011](ADR-011-outputs-off-when-runtime-stops.md) |
| **DAQ-006** | Two marks: Retain RAM starts fresh after a power cut, Retain NVM returns | 2026-12-25 | [ADR-010](ADR-010-two-levels-of-retention.md) |
| **XTQ-001** | The Driver is not a level in the project tree; this follows from the owner's format | 2026-12-25 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **XTQ-002** | No longer relevant; the old Variable template is replaced | 2026-12-25 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **XTQ-003** | Controller address and serial number are not in the project; this follows from the owner's format | 2026-12-25 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **XTQ-004** | Replaced by XTQ-012. Earlier answer: the register list stays in the descriptor | 2026-12-26 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **XTQ-005** | Studio gets a new project model, saving, undo and descriptors, and its screens are upgraded to the requirements and to a modern design | 2026-12-25 | [Roadmap](../05-delivery/roadmap.md) |
| **XTQ-006** | STIx is a generic PLC program with custom and scalable functions | 2026-12-25 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **XTQ-007** | An input signal exists in only one instance in the program, as one source of truth | 2026-12-25 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **DAQ-001** | A retained value is saved to RAM or NVM at every change. By default nothing is saved. For NVM, at most once per save interval: normally 1 second, changeable in the properties | 2026-12-26 | [Retention Strategy](../01-system-design/retention-strategy.md) |
| **DAQ-004** | An end user can change a lasting setting, through a Switch or a special block with a card. The block keeps the value, not the variable | 2026-12-26 | [ADR-008](ADR-008-controller-does-not-change-the-project.md) |
| **EXQ-002** | Only the author gives a block its own thread. For the installer, a block is a black box | 2026-12-26 | [Execution Model](../01-system-design/dec-009-execution-model.md) |
| **SAQ-003** | Packages from outside the Marketplace may be installed, with a warning | 2026-12-26 | [Security Architecture](../01-system-design/security-architecture.md) |
| **SAQ-001** | Probably yes: the installer keeps access. A registered controller stays with the first installer until it is removed from that account and added to another one | 2026-12-26 | [Registration and Paid Packages](../01-system-design/registration-and-packages.md) |
| **SAQ-004** | A new installer asks for the release in Studio, connected locally. The first installer is informed by email and accepts or refuses. Without an answer, the controller is released after 5 days | 2026-12-26 | [Registration and Paid Packages](../01-system-design/registration-and-packages.md) |
| **SAQ-005** | If the first installer refuses the release, the owner of the building can call or write to STIx support, and must prove the ownership | 2026-12-26 | [Registration and Paid Packages](../01-system-design/registration-and-packages.md) |
| **CNQ-004** | No refund after another installer took over the controller. Money goes back only to the installer who paid | 2026-12-26 | [Registration and Paid Packages](../01-system-design/registration-and-packages.md) |
| **CNQ-005** | Core is written in C++, because it is fast and can be optimized well | 2026-12-26 | [Containers](../01-system-design/containers.md) |
| **XTQ-008** | Only blocks can be retained (changed on 2026-12-26; before, also variables). A signal that is not connected becomes 0 or false | 2026-12-26 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **XTQ-009** | When a device does not answer, its signals keep the last value and are marked invalid with "!" | 2026-12-26 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **XTQ-010** | A variable is written in only one place, as one source of truth | 2026-12-26 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **XTQ-011** | An output signal may be written in several places. That is the decision of the developer, and the output decides which value it uses | 2026-12-26 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **XTQ-012** | Modbus RTU and Modbus TCP: each signal is described in the project XML, as an input or an output | 2026-12-26 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **XTQ-013** | An installer can save a device as a template. Templates are a sub-item of each protocol in the library and can be downloaded | 2026-12-26 | [Device Template](../02-domains/P05-libraries-extensibility/device-template.md) |
| **XTQ-015** | One project contains one main controller with its hardware and extensions, and can have partners (clients) with shared variables | 2026-12-26 | [Controller Partners](../01-system-design/controller-communication.md) |
| **XTQ-016** | Controllers exchange shared variables, divided into inputs and outputs and found by a scan | 2026-12-26 | [Controller Partners](../01-system-design/controller-communication.md) |
| **XTQ-018** | Every guest room has its own program, because rooms can differ | 2026-12-26 | [Controller Partners](../01-system-design/controller-communication.md) |
| **XTQ-019** | Extensions are modules connected to the main controller, such as extra inputs and outputs, and stand in its hardware tree | 2026-12-26 | [Controller Partners](../01-system-design/controller-communication.md) |
| **REL-001** | History, sun and weather, notifications, audio, live video, phones and cars come after the MVP. The whole picture and a good plan come before the code | 2026-12-26 | [The Whole Picture](../00-product/product-picture.md) |
| **REL-002** | Order of the releases: MVP, complete local house, Cloud, outside access and phones, sound and video, many buildings | 2026-12-26 | [The Whole Picture](../00-product/product-picture.md) |
| **PHO-001** | STIx View works with Android Auto and CarPlay, offers phone widgets and shortcuts for buttons and commands, and can be used in automations of SmartThings, Google or Apple | 2026-12-26 | [Phones and Cars](../01-system-design/phones-and-cars.md) |
| **PHO-002** | Android and iOS have their own installed applications, which work like STIx View in the browser. The technology may change if the result is the same | 2026-12-26 | [Phones and Cars](../01-system-design/phones-and-cars.md) |
| **HIS-001** | A block that wants to save data gets its own SQLite database, named by its `IUuid`. All files are in one folder | 2026-12-26 | [Saved History](../01-system-design/history.md) |
| **NOT-001** | The project tree has only push notifications. They are part of Core and of the project, like a variable, not a block | 2026-12-26 | [Push Notifications](../01-system-design/notifications.md) |
| **GSM-001** | SMS and call notifications belong to a GSM Module under Controller. The module also provides operator, antenna strength, technology, data speed and account information, read with an operator code, a pattern and an interval | 2026-12-26 | [GSM Module](../01-system-design/notifications.md) |
| **LNK-001** | A user connects from outside with the MAC address of the controller, in the browser through a redirect or in the application, and signs in with the account on the controller. No Cloud account. Only registered controllers | 2026-12-26 | [Remote Access](../01-system-design/remote-access.md) |
| **CON-001** | The bottom part of Studio has tabs as in Visual Studio Code: Problems, Debug Console with the output of Core, and Terminal. The Diagnose tab shows the log of each block instance; the buffer is on the computer, not on the controller | 2026-12-26 | [Console, Terminal and Block Logs](../02-domains/P08-diagnostics-operations/bottom-panel.md) |
| **TCH-001** | Studio is touch friendly, for example on a laptop with a touch screen or an iPad | 2026-12-26 | [Working With Touch](../02-domains/P02-engineering-authoring/touch.md) |
| **SIM-001** | Simulation in Studio is not required. Tests are made on real hardware, with live values and live diagnostics | 2026-12-26 | [Vision](../00-product/vision-and-requirements.md) |
| **SUN-001** | Sunrise, sunset and weather are blocks built into Core, with their cards | 2026-12-26 | [Sun and Weather](../01-system-design/sun-and-weather.md) |
| **CAM-001** | Live video is nice to have: CCTV and interphone blocks built into Core. When a project with such a block is loaded, Core asks Core Gateway to create the stream, if needed | 2026-12-26 | [Live Video](../01-system-design/camera.md) |
| **AUD-001** | Sound comes from a separate audio service. One music player block for each room controls it. Multiroom audio is the final goal, and external players are connected too | 2026-12-26 | [Multiroom Audio](../01-system-design/audio.md) |
| **XTQ-020** | The installer signs in to a partner once when adding it | 2026-12-26 | [Controller Partners](../01-system-design/controller-communication.md) |
| **XTQ-017** | Rooms, variables and modes are shown and controlled in the tree of Studio, as in Loxone | 2026-12-26 | [Project XML Tree](../02-domains/P01-project-definition/project-xml.md) |
| **LIQ-002** | A Modbus device needs no code, because its signals are in the project; this follows from XTQ-012 | 2026-12-26 | [Device Template](../02-domains/P05-libraries-extensibility/device-template.md) |
| **DPQ-002** | The first platform base is ARM64 Linux. Only network is assumed; RS485, USB and STIx interface hardware are optional | 2026-12-25 | [Deployment Architecture](../01-system-design/deployment.md) |

## 3. Open Decisions From the Vision

The full questions are in [Vision and Requirements](../00-product/vision-and-requirements.md). The approved text there remains authoritative.

| ID | Subject | Proposal in These Documents | Blocks |
| --- | --- | --- | --- |
| DEC-003 | Speed limits | Measure on the first platform base, then set limits | MVP acceptance |
| DEC-004 | Capacity for each platform base | Same | MVP acceptance |
| DEC-007 | Widget contract | Decided on 2026-12-26: a card is a picture (`.svg`) and a script (`.js`); see [ADR-013](ADR-013-cards-as-picture-and-script.md) and [Cards](../02-domains/P06-visualization-experience/widgets.md) | Nothing |
| DEC-008 | Remote rights | Decided for View on 2026-12-26: no Cloud account, sign-in on the controller. For Studio, a second check is proposed: [ADR-009](ADR-009-two-checks-for-remote-access.md) | F09 |
| DEC-010 | Behavior without a connection | Show values as not current; disable commands | F06 acceptance |
| DEC-011 | Remote transport | Accepted on 2026-12-26, if the result is the same as with Loxone: [private relay on port 443](../01-system-design/remote-access.md), encrypted from end to end | Nothing; a real test over the internet is needed |
| DEC-012 | Reconnection | Accepted on 2026-12-26: growing pauses up to 60 seconds, then a new session; see [Remote Access](../01-system-design/remote-access.md) | — |
| DEC-013 | Payment rules | Refund rule decided: only the installer who paid, within 14 days. Payment and revenue share are open; see [Registration and Paid Packages](../01-system-design/registration-and-packages.md) | Paid packages |
| DEC-014 | Transfer of purchase rights | Decided: all paid packages move to the new controller. The steps are proposed in [Registration and Paid Packages](../01-system-design/registration-and-packages.md) | Paid packages |
| DEC-015 | Plant dashboards | None | F14 |

## 4. Risks

Impact and likelihood are judgments, not measurements.

| ID | Risk | Impact | Likelihood | Response | Domains |
| --- | --- | --- | --- | --- | --- |
| R-001 | Native block interface changes break packages | High | High | Version it, and test old packages against new Core versions | [P03](../02-domains/P03-automation-execution/README.md), [P05](../02-domains/P05-libraries-extensibility/README.md) |
| R-002 | Loops recurse without end | High | High | Step count and total call limit, with load tests | [P03](../02-domains/P03-automation-execution/README.md) |
| R-003 | Several threads enter one block | High | High | One thread inside a block at a time | [P03](../02-domains/P03-automation-execution/README.md) |
| R-004 | Diagnostics slow down execution | Medium | Medium | Rate limits, and a separate process | [P08](../02-domains/P08-diagnostics-operations/README.md) |
| R-005 | A widget misuses its access | High | Medium | Isolation, few permitted actions, check on Core | [P06](../02-domains/P06-visualization-experience/README.md) |
| R-006 | Damaged or harmful package | High | Medium | Verification, named source, clear warning | [P05](../02-domains/P05-libraries-extensibility/README.md) |
| R-007 | An update or save loses project content | High | High; seen in the current code | Keep all content; save and reload tests | [P01](../02-domains/P01-project-definition/README.md) |
| R-008 | Studio and Core judge a project differently | Medium | Medium | Same rules and shared test projects | [P01](../02-domains/P01-project-definition/README.md), [P03](../02-domains/P03-automation-execution/README.md) |
| R-009 | Passwords are exposed | High | High; seen in the current code | Secret Store; no secrets in projects or logs | [P01](../02-domains/P01-project-definition/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md) |
| R-010 | No automated tests | High | Certain | Tests start with the Connection Editor | [P01](../02-domains/P01-project-definition/README.md), [P02](../02-domains/P02-engineering-authoring/README.md) |
| R-011 | An output stays on after a crash, because the hardware has no watchdog or timeout | High | Medium | Each Driver states how its outputs go off; Studio warns when they cannot | [P03](../02-domains/P03-automation-execution/README.md), [P04](../02-domains/P04-device-integration/README.md) |
| R-014 | Flash memory wears out | High | Medium | Save a very fast value at most once per save interval; warning in Studio | [P03](../02-domains/P03-automation-execution/README.md) |
| R-012 | First controller is too slow or small | Medium | Unknown | Measure early in stage 2 | [P03](../02-domains/P03-automation-execution/README.md) |
| R-013 | The MVP is too large for one release | High | High | Deliver in stages, each with a usable result | [Roadmap](../05-delivery/roadmap.md) |

## 5. Where the Earlier Decisions Went

Every confirmed decision in [the earlier register](../07-decisions-risks.md) is kept in the new structure.

| Earlier | Now In |
| --- | --- |
| D-001, D-014 | [ADR-001](ADR-001-five-local-first-parts.md), [ADR-005](ADR-005-separate-remote-paths.md). The word "VPN" in D-014 became an open transport choice, DEC-011. |
| D-002, D-004 | [ADR-002](ADR-002-portable-project-file.md), [P01](../02-domains/P01-project-definition/README.md), [P03](../02-domains/P03-automation-execution/README.md) |
| D-003, D-005 | [ADR-004](ADR-004-direct-callbacks-and-optional-threads.md) |
| D-006 | [P03](../02-domains/P03-automation-execution/README.md), [P05](../02-domains/P05-libraries-extensibility/README.md) |
| D-007 | [F02](../03-flows/F02-prepare-deployment.md), [F04](../03-flows/F04-runtime-startup.md) |
| D-008 | [P08](../02-domains/P08-diagnostics-operations/README.md), [F07](../03-flows/F07-diagnostics.md) |
| D-009, D-010 | [P07](../02-domains/P07-controller-lifecycle/README.md), [F03](../03-flows/F03-controller-provisioning.md) |
| D-011 | [Security Architecture](../01-system-design/security-architecture.md), [P09](../02-domains/P09-identity-cloud-remote/README.md) |
| D-012 | [P06](../02-domains/P06-visualization-experience/README.md), [F06](../03-flows/F06-visualization-and-command.md) |
| D-013 | [ADR-013](ADR-013-cards-as-picture-and-script.md) |
| D-015, D-016, D-017, D-018 | [ADR-003](ADR-003-connections-stored-on-the-input.md), [P02](../02-domains/P02-engineering-authoring/README.md) |

| Earlier Question | Now |
| --- | --- |
| Q-001 | CT-004; operations proposed in DEC-009, exact interface to be specified |
| Q-002, Q-003 | Resolved by DEC-009 |
| Q-004, Q-005 | CT-002, CT-003, CT-004, LIQ-001 |
| Q-006 | CT-006, CT-009; direction proposed in Security Architecture |
| Q-007 | Resolved by DEC-007; CT-010 |
| Q-008 | FR-047 |
| Q-009 | FR-046, DAQ-001, DAQ-004 |
| Q-010 | DGQ-001 |
| Q-011 | SAQ-003 and Security Architecture |
| Q-012 | DEC-008, DEC-011 |
