# STIx Automation — The Whole Picture

- **Document status:** PROPOSED FOR REVIEW. It adds no new decision, it shows the decided ones together. New proposals are marked.
- **Purpose:** one place to see what the product is, in which order it grows, and what the first version must prepare
- **Details:** [Vision and Requirements](vision-and-requirements.md), [Roadmap](../05-delivery/roadmap.md), [Block Library](../02-domains/P05-libraries-extensibility/block-library.md)

## 1. The Product in One Minute

STIx is an open and flexible automation system for homes and industry. An installer draws the program in **Studio**. The controller runs it with **Core**, also without internet. People use it in **View**. Authors extend it through the **Library**. **Cloud** and **Link** add projects online, a marketplace and access from outside, but the house never depends on them.

```mermaid
flowchart TB
    Installer --> Studio[STIx Studio<br/>draw, install, diagnose]
    Studio -->|project| Core[STIx Core<br/>runs the program]
    Core --- Devices[Devices<br/>Modbus, inputs, outputs, later more]
    Core --> View[STIx View<br/>browser, Android, iOS, car]
    View --- User[People in the building]
    Library[STIx Library<br/>blocks, drivers, protocols, templates, cards] --> Studio
    Library --> Core
    Cloud[STIx Cloud<br/>accounts, projects, marketplace, push] -.-> Studio
    Cloud -.-> Core
    Link[STIx Link<br/>access from outside] -.-> Core
    Link -.-> View
    Link -.-> Studio
```

## 2. What Makes It Different

| Promise | How It Is Kept |
| --- | --- |
| Works without internet | Program, users, cards and history are on the controller |
| Very fast reaction | An output calls the connected inputs directly |
| Anyone can extend it | A block, driver, protocol or template is a package; its card is one picture and one short script |
| One project for everything | One XML file describes hardware, program and screens |
| No fixed hardware | First ARM64 Linux, later other computers and STIx extensions |
| A fault stays small | An endless loop, a bad card, the sound or the video cannot stop the rest of the house. A block that crashes stops Core Runtime; the outputs go off and it starts again |

## 3. The Releases

**CONFIRMED by the owner, 2026-12-26:** the order of the six releases.

Every release is useful alone. The first two need no server.

```mermaid
flowchart LR
    R1[1 · Local system<br/>MVP] --> R2[2 · Complete house<br/>local]
    R1 --> R3[3 · Cloud]
    R3 --> R4[4 · Outside and phones]
    R2 --> R5[5 · Sound, video,<br/>other systems]
    R4 --> R6[6 · Many buildings]
```

| Release | What People Get | Main Parts |
| --- | --- | --- |
| **1. Local system (MVP)** | An installer draws a program, installs it, connects Modbus devices, and people control the house in the browser | Studio, Core, first blocks, View Web, diagnostics |
| **2. Complete house** | Charts, sun and weather, SMS and calls, several controllers, blocks for light, shading, climate and alarm | History, sun and weather, GSM Module, partners, home blocks |
| **3. Cloud** | Projects online, registered controllers, a marketplace with free and then paid packages, support | Cloud R1 in its confirmed order |
| **4. Outside and phones** | Access from anywhere, Android and iOS applications, push notifications, widgets, shortcuts, cars | Link, F09, F10, applications, quick actions |
| **5. Sound, video, other systems** | Music in all rooms, cameras and interphones, Apple Home, Google Home and SmartThings | Audio service, stream service, Matter bridge |
| **6. Many buildings** | Plants and dashboards for several systems | F14 |

- Releases 2 and 3 do not depend on each other. With two people or teams they can run at the same time.
- Release 5 can start after release 2. Its parts are independent, so the order inside can follow the market.
- Push notifications need the Cloud and the phone applications. SMS and calls do not, so they come earlier.

The stages inside release 1 and the dependencies are in the [Roadmap](../05-delivery/roadmap.md).

## 4. What the First Version Must Prepare

These functions come later, but a wrong first version would make them expensive. Each point costs little now.

| Later Function | Prepared in Release 1 |
| --- | --- |
| Partners, push notifications, GSM Module | The elements are already in the project format. Core and Studio keep them, even before they can use them |
| History | The block interface has a version and room for new services, so old blocks continue to work |
| Phone applications | View Web uses only the UI protocol (CT-009) and has no special path into Core. The same screens can then go into the applications |
| Cards with photos, lists and sliders | A command can carry a value from the beginning |
| Access from outside | Studio and View use one protected session, which can later go through Link without a change |
| Registration and paid packages | Each controller creates its own key and identity at the first installation |
| Audio, video, Matter | Installation and updates can handle additional services, not only the two Core processes |
| SMS, players, cameras | One protected store for passwords and telephone numbers, never the project |
| Studio on an iPad | All screens of Studio work [with touch](../02-domains/P02-engineering-authoring/touch.md) from the beginning |
| Other languages | Texts of Studio, View and packages are kept apart from the code (PROPOSED) |

## 5. What Was Missing Until Now

This review compared all documents. These subjects had no owner decision or no document:

| Gap | Why It Matters | Proposal |
| --- | --- | --- |
| **Licence of the open source parts** | It decides whether authors may sell closed packages for STIx | See Section 6 |
| **List of blocks** | Without it, nobody knows when release 1 is complete | [Block Library](../02-domains/P05-libraries-extensibility/block-library.md), 32 blocks for release 1 |
| **Updating Core on installed controllers** | Today only locally over SSH. A security fault would need a visit to every house | Release 1: local update from Studio. Release 4: update from outside, signed by STIx, started by the installer |
| **Languages** | An application for people must speak their language | English first; the texts prepared for others |
| **Correct time** | Operating times, sunset and certificates depend on it | The controller takes the time from the network; without a valid time, time blocks show "!" |
| **Backup of a controller** | Settings and history exist only there | Export and import in Studio, with DAQ-002 |
| **Rules made by the resident** | Discussed, not answered | Not planned. The phone automations of release 4 and 5 cover simple cases |

Five documents still called the remote connection undecided or named a VPN. They now show the accepted decision (DEC-011).

## 6. Decision About the Licence

The Vision calls STIx an open source framework, and authors must be able to sell packages. Not every open source licence allows both, because a block runs **inside** Core Runtime.

| Licence for Studio, Core and View | Closed, Paid Packages Inside Core | What Others Must Share |
| --- | --- | --- |
| **GPL** | Not without a special exception: linked plug-ins and program [count as one program](https://www.gnu.org/licenses/old-licenses/gpl-2.0-faq) | Everything they distribute |
| **MPL 2.0** | [Allowed](https://www.mozilla.org/en-US/MPL/2.0/FAQ/) | Their changes to STIx files |
| **Apache 2.0** | Allowed | Nothing |

**PROPOSED:** MPL 2.0 for Studio, Core and View. Improvements of STIx itself stay open, and authors can sell closed packages. Cloud and Link stay closed, because they are the service that STIx sells.

Studio uses Qt. Under the LGPL, Qt has [its own duties](https://www.qt.io/development/open-source-lgpl-obligations), and some of its modules are only under the GPL. **A lawyer should confirm the licence before the first public release.** This is a technical comparison, not legal advice.

## 7. Biggest Risks

| Risk | Answer |
| --- | --- |
| The product is very large | Six releases; each one is useful alone; no work on release 5 before release 1 is accepted |
| Release 1 itself is too large | Seven stages with a demonstration after each |
| The block interface changes later and breaks packages | Agree and test it in stages 2 and 3, before others write packages |
| The first controller is too slow | Measure in stage 2, not at the end |
| Apple, Google or Spotify refuse something | Nothing in releases 1 to 3 depends on them; ask early |
