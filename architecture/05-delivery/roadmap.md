# Delivery Roadmap

- **Document status:** PROPOSED FOR REVIEW
- **Order:** derived from the dependencies in the domain and flow documents
- **No calendar:** dates and effort need the size of the team and the first controller

## 1. MVP Stages

**CONFIRMED by the owner, 2026-12-25:** the project XML tree and agreement on the architecture come first. The first protocol comes later, and will probably be Modbus TCP or Modbus RTU.

Each stage ends with something that can be demonstrated.

```mermaid
flowchart LR
    S1[1 · Project and connections] --> S2[2 · Execution core]
    S2 --> S3[3 · Packages]
    S2 --> S4[4 · Controller connection]
    S3 --> S5[5 · Devices and diagnostics]
    S4 --> S5
    S4 --> S6[6 · View Web]
    S5 --> S7[7 · MVP acceptance]
    S6 --> S7
```

| Stage | Build | Demonstration | Contracts to Finish First |
| --- | --- | --- | --- |
| **1. Project and connections** | Agreed [project XML tree](../02-domains/P01-project-definition/project-xml.md); rework of the Studio project model; P02.C03 Connection Editor; P01 rules, format version and unknown content; remove passwords from projects; first automated tests | F01: create, connect, save, reload and undo without losing anything | CT-001, CT-002 |
| **2. Execution core** | P03 resolver, signals, blocks, timers, loops, retained values; built-in blocks; project loading | A saved project runs on Linux with simulated inputs; both loop cases behave as decided | CT-001, CT-004 operations, CT-008 |
| **3. Packages** | P05 installation, verification and loading; one sample package | A new block type is added without rebuilding Studio or Core | CT-002, CT-003, CT-004 |
| **4. Controller connection** | P07 search, provisioning and deployment; P09 accounts and protected channel | F02, F03 and F04 on a real controller, with return to the previous project | CT-006, CT-007, CT-011, CT-012 |
| **5. Devices and diagnostics** | P04 with the first protocol, probably Modbus TCP or Modbus RTU; P08 live values, telegrams, modification and records | F05 and F07 with a real device, including unplugging it | CT-005, including how outputs go off; CT-013 |
| **6. View Web** | P06 model, web shell, cards, and commands | F06 in a browser with two different users | CT-009, CT-010 |
| **7. MVP acceptance** | Measurements, security tests, documentation | The MVP exit scenario in the Vision, without internet access | DEC-003, DEC-004 |

Stages 5 and 6 can run in parallel after stage 4. The project format contains `Partners` and `PushNotifications` from stage 1, so later releases do not change existing projects. What else the MVP must prepare is in [The Whole Picture](../00-product/product-picture.md), Section 4.

## 2. Rework of Studio

**CONFIRMED by the owner, 2026-12-25:** the existing implementation needs a rework. The project format is new and generic; see [Project XML Tree](../02-domains/P01-project-definition/project-xml.md). The rework includes the project model, saving, undo and descriptors (XTQ-005). The owner answered "probably yes" to this extent, so it can still change. The screens are upgraded as well: they must follow the requirements and get a modern design.

**PROPOSED** order in stage 1:

1. Agree the descriptor format (CT-002, [Descriptor](../02-domains/P05-libraries-extensibility/descriptor.md)). The project format is agreed.
2. Build a new project model for the generic format. It has no dependency on the screens, so Core and tests can use it too. Studio and Core are both written in C++ (CONFIRMED, 2026-12-26), so they can share this code. See the [Plan for the New Project Model](project-model-plan.md).
3. Test it from the start: load and save, undo and redo, unknown content, comments, and a changed setting after a restart.
4. Convert the block and interface templates to the new descriptors.
5. Design the new screens for the MVP requirements. The owner confirms them only when the screens and the workspace are good (2026-12-26), and they are built after that. This can start now, beside steps 1 to 4.
6. Build the new screens on the new model: tree, page, properties, adding Modbus signals, and saving and inserting device templates.
7. Add the Connection Editor, following the approved design.

Old projects are not converted (PROPOSED).

The faults in [Current Implementation](../90-current-implementation/README.md) are not repaired one by one in the old code. Each of them becomes a test for the new model.

## 3. MVP Acceptance

The MVP is ready when:

- the exit scenario in the Vision passes on the first platform base without internet access;
- every MVP requirement in [Traceability](traceability.md) has a passed test;
- the security gate in [Security Architecture](../01-system-design/security-architecture.md) passes;
- the limits in DEC-003 and DEC-004 are set and measured;
- every supported output goes off when Core Runtime is stopped by force (CNQ-002).

## 4. After the MVP

**CONFIRMED by the owner, 2026-12-26:** history, sun and weather, notifications, audio, live video, phones and cars come after the MVP. The order inside Cloud R1 is CONFIRMED in the Vision. The order of the releases is CONFIRMED (2026-12-26); see [The Whole Picture](../00-product/product-picture.md).

```mermaid
flowchart LR
    MVP[1 · MVP] --> H[2a · History, sun, weather]
    MVP --> G[2b · GSM Module]
    MVP --> P[2c · Partners]
    MVP --> B[2d · Home blocks]
    MVP --> C1[3 · Accounts, projects,<br/>registration]
    C1 --> C2[3 · Marketplace, paid packages,<br/>tickets]
    C1 --> L[4a · Link, F09, F10]
    MVP --> N[4b · Android and iOS]
    C1 --> PU[4c · Push]
    N --> PU
    N --> W[4d · Widgets, shortcuts, cars]
    L --> W
    MVP --> AU[5a · Audio]
    MVP --> V[5b · Live video]
    MVP --> M[5c · Matter bridge]
    L --> F[6 · Plants and dashboards]
```

| Release | Contents | Demonstration | Depends On |
| --- | --- | --- | --- |
| **2a** | [Saved history](../01-system-design/history.md), [Sun and Weather](../01-system-design/sun-and-weather.md) | A chart survives a restart; garden lights follow the sunset without internet | CT-004, CT-009 with history |
| **2b** | [GSM Module](../01-system-design/notifications.md): SMS, calls, network state, account information | A water leak sends an SMS without internet; the remaining data is visible | Stage 5, CT-005 |
| **2c** | [Controller partners](../01-system-design/controller-communication.md) over OPC UA | A plant room and two rooms, with one of them switched off | CT-018 |
| **2d** | Home blocks of the [Block Library](../02-domains/P05-libraries-extensibility/block-library.md) | A house with light, shading, climate and alarm | 2a for sun and meters |
| **3, step 1** | Accounts and workspaces | An installer signs in and invites a colleague | CT-014 |
| **3, step 2** | Cloud Projects, F08 | A project is saved and opened on another computer | Stage 1 |
| **3, step 3** | Hardware registration, first part of F12 | A controller is registered, and released to another installer | Stage 4 |
| **3, step 4** | Marketplace with free packages, F11 | A package of an expert is found and installed | Stage 3 |
| **3, step 5** | Paid packages and transfer of rights, F11 and F12 | A paid package moves to a replaced controller | DEC-013, DEC-014 |
| **3, step 6** | Support tickets, F13 | A ticket is sent and answered | Step 1 |
| **4a** | STIx Link: presence, then F09, then F10 | The house is controlled from a mobile network | Registration, a link domain, a higher certificate limit, server provider |
| **4b** | [Android and iOS applications](../01-system-design/phones-and-cars.md) | The same screens as in the browser | Stage 6 |
| **4c** | [Push notifications](../01-system-design/notifications.md) | A message reaches a locked phone | 4b, registration, CT-020 |
| **4d** | Widgets, shortcuts, phone automations, Android Auto, CarPlay | The gate opens from a widget and from the car | 4a, 4b, CT-022, permission from Apple |
| **5a** | [Audio](../01-system-design/audio.md): external players, then multiroom | One block controls an external player and a STIx room | CT-019 |
| **5b** | [CCTV and interphone](../01-system-design/camera.md), nice to have | A doorbell opens the live picture | CT-021 |
| **5c** | [Matter bridge](../01-system-design/phones-and-cars.md) | A STIx lamp is switched from Apple Home, Google Home and SmartThings | CT-022, certification before selling |
| **6** | Plant management and dashboards, F14 | One page shows several buildings | DEC-015, 4a |

Presence in Link should be built before F09, because F09 and F10 both need it.

## 5. Blocked Work

| Blocked | By | Work That Can Continue |
| --- | --- | --- |
| Paid packages | DEC-013, DEC-014 | Free packages |
