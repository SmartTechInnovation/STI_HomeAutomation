# STIx Automation — Data Architecture

- **Document status:** PROPOSED FOR REVIEW
- **Primary sources:** [Product Domain Map, Section 6](../00-product/domain-map.md), [Container Architecture](containers.md), [Product Vision and Requirements](../00-product/vision-and-requirements.md)
- **Related document:** [Security Architecture](security-architecture.md) for credentials, keys and access rules
- **Purpose:** define where each kind of data lives, how it changes, how versions stay compatible, and how it is recovered
- **Evidence boundary:** Studio already stores the project as an XML tree with stable identities; controller, Cloud and Link stores are targets

## 1. Data Principles

1. Each kind of data has one authoritative owner. Every other copy is a cache, a snapshot or a backup.
2. `project.xml` contains the application's configuration. It never contains credentials, native binaries or live values.
3. **Configuration**, **retentive values** and **live values** stay separate on a controller (Section 4).
4. Unknown content and unresolved references are preserved and reported, never removed silently (NFR-018).
5. A new project or package becomes active only after it has been verified completely.

## 2. Data Stores

| Store | Location | Contents | Loss Means |
| --- | --- | --- | --- |
| **Project folder** | Installer workstation | `project.xml` and optional assets | Loss of the engineering source, unless a controller or Cloud copy exists |
| **Studio store** | Installer workstation | Installed packages, My Controllers, pinned controller certificates, settings | Packages are downloaded again; controllers are paired again |
| **Core project store** | Controller | Active and previous project | The controller has no program |
| **Core package store** | Controller | Verified packages, side by side by version | Packages are sent again |
| **Core memory store** | Controller, memory outside Core Runtime | All retained values | Values marked **Retain RAM** start fresh |
| **Core state store** | Controller, non-volatile | **Retain NVM** values, fault records | These values return to initial values |
| **Block history** | Controller, non-volatile | One SQLite file for each block that saves data; see [Saved History](history.md) | Charts of the past are empty; the program is not affected |
| **Core security store** | Controller, non-volatile | Controller key, accounts, password hashes, audit records | The controller must be paired again and accounts recreated |
| **View cache** | User device | UI model and widget files by version | Downloaded again |
| **Cloud data store** | STIx Cloud | Accounts, workspaces, Cloud Projects, registrations, entitlements, tickets | Service loss; needs its own backup policy |
| **Cloud package storage** | STIx Cloud | Published packages | Marketplace downloads stop |
| **Link state** | STIx Link | Current presence and connection records | Presence rebuilds itself from heartbeats |

Link holds no application payload, queue or history (FR-036).

## 3. Core Data Model

```mermaid
erDiagram
    PROJECT ||--o{ REQUIRED_PACKAGE : declares
    PROJECT ||--o{ INTERFACE : contains
    INTERFACE ||--o{ INTERFACE : "parent of"
    INTERFACE ||--o{ DRIVER_INSTANCE : "used by"
    DRIVER_INSTANCE ||--o{ PROTOCOL_INSTANCE : "talks through"
    PROTOCOL_INSTANCE ||--o{ DEVICE : serves
    DEVICE ||--o{ SIGNAL : exposes
    PROJECT ||--o{ VARIABLE : contains
    PROJECT ||--o{ PAGE : contains
    PAGE ||--o{ BLOCK_INSTANCE : contains
    BLOCK_INSTANCE ||--o{ INPUT : has
    BLOCK_INSTANCE ||--o{ OUTPUT : has
    BLOCK_INSTANCE ||--o{ PROPERTY : has
    INPUT ||--o{ SOURCE_REF : receives
    SOURCE_REF }o--|| OUTPUT : "refers to"
    PROJECT ||--o{ APPLICATION_USER : "names, without credentials"
```

`SOURCE_REF` can also refer to a signal or a variable. The diagram shows meaning, not the XML element layout. The Interface–Driver–Protocol–Device part follows the approved integration stack. How the existing XML schema expresses it must be checked during Domain Design.

### Identity Rules

| Identity | Identifies | Rule |
| --- | --- | --- |
| `Uuid` | A type, such as a block type | Stable for the life of the type |
| `IUuid` | One instance in a project | Stable across save, reload, deployment and migration |
| `Source@Ref` | A connection | Points to an `IUuid`; stored only on the input |
| Package identity, version and content hash | One package build | All three must match (PROPOSED) |

Titles, positions and list indexes are never identities.

## 4. Configuration, Retentive Values and Live Values

| | Configuration | Retentive Value | Live Value |
| --- | --- | --- | --- |
| **Meaning** | How the application is built and set up | A state that must survive a restart, and if marked, a power cut | The current value of a signal |
| **Stored in** | `project.xml` | Core memory store, and Core state store for Retain NVM | Memory only |
| **Changed by** | The engineer, in Studio | Core Runtime | Drivers, blocks and commands |
| **Saved** | On save and deployment | At every change; for NVM at most once per `SaveInterval`, normally 1 second | Never |
| **Visible to the engineer** | In the project | Through diagnostics | Through diagnostics |

**PROPOSED:** a controller never changes its `project.xml`. The project on the controller is then always identical to one that an engineer deployed, and an upload cannot silently erase user settings, because those are retentive values (DAQ-004).

### Retentive Values After a Project Change

**PROPOSED:** when a new project is activated, a stored retentive value is kept only if the same `IUuid` still exists, is still marked retentive and has the same data type. Otherwise the initial value is used, and Studio lists what was reset before the upload starts.

**Levels and saving:** the [Retention Strategy](retention-strategy.md) defines two levels of retention, that a value is saved at every change (CONFIRMED), and how storage is protected from very fast values.

## 5. Project Lifecycle and Revisions

```mermaid
stateDiagram-v2
    [*] --> Edited: Studio
    Edited --> Candidate: validated and transferred
    Candidate --> Edited: rejected, with errors
    Candidate --> Active: loaded successfully
    Active --> Previous: a newer project is activated
    Previous --> Active: rollback
```

**PROPOSED rules:**

- The controller keeps the active project and the last project that ran successfully.
- A candidate that ends in Faulted is not kept as active. Core returns to the previous project and reports both the failure and the return, so the result is never shown as a successful deployment.
- Each saved project has a revision. If the controller's project is not the one the engineer started from, for example because a colleague deployed a change, Studio warns before replacing it.
- Combining two edited versions automatically is outside the MVP.

**Cloud Projects (PROPOSED):** Cloud stores project revisions and refuses a save based on an outdated one, so that two people cannot overwrite each other unnoticed. Cloud never sends a project to a controller by itself. The number of kept revisions is open.

## 6. Versions and Compatibility

NFR-004 requires versions and compatibility checks. The rules below are **PROPOSED**.

| Versioned Item | Rule |
| --- | --- |
| **Project format** | Small versions only add content. A structural change needs an explicit migration that keeps unknown elements and the original file. Studio refuses to save over a project whose format it does not understand. |
| **Package** | The project declares every package it needs, with its version. Whether that is an exact version or a range is open (DAQ-005). |
| **Native ABI** | An incompatible package is rejected before loading. The ABI itself is not designed yet. |
| **Studio and UI protocols** | The version is negotiated when a session opens. |
| **Widget contract** | Versioned separately. A card is a picture and a script; see [Cards](../02-domains/P06-visualization-experience/widgets.md). |
| **UI model** | A revision tells View whether its copy is current. |

A project does not run with a package that does not meet its declaration. The mismatch is reported before deployment.

## 7. Recovery

| Situation | Recovery |
| --- | --- |
| Power loss during a save | The file is written to a temporary name and then renamed, so the previous version stays valid. |
| Faulty new project | The previous project keeps running, or Studio starts a rollback. |
| Workstation lost | Studio downloads the project from the controller; Cloud Projects adds a second copy later. |
| Controller replaced | Studio provisions the new controller and uploads the project. Retentive values and accounts exist only on the old controller, unless they were exported (DAQ-002). Paid packages move to the new controller, see [Registration and Paid Packages](registration-and-packages.md). |
| Damaged retentive store | Initial values are used and the loss is reported; it is never hidden. |

## 8. Retention and Privacy

| Data | Proposed Rule |
| --- | --- |
| Diagnostic values and telegrams | Not stored by default; the installer can export a recording |
| Audit records | Kept on the controller in a size-limited store, with the oldest removed first; minimum period open |
| Logs | Size-limited; contain no credentials or tokens |
| Application-user data | Only the name, rights and credential hash that access requires |
| Cloud personal data | Retention, deletion and export rules must be defined before Cloud R1 |

## 9. Open Questions

| ID | Question | Recommendation |
| --- | --- | --- |
| **DAQ-002** | Can retentive values and accounts be exported for a controller replacement? | Yes for retentive values. For accounts, export names and rights only, and set new passwords. |
| **DAQ-003** | Can any engineer download the full project from a controller? | Yes, for users with engineering rights, because it allows recovery after a workstation is lost. The project may contain confidential engineering work, so the owner should confirm this. |
| **DAQ-004** | Can an application user change a lasting setting, such as a comfort temperature? | Answered on 2026-12-26: yes, as a retained value. A Switch or a special block with a card holds it, and the block keeps the value, not the variable. |
| **DAQ-005** | Does a project require exact package versions? | Yes. An updated package is then used only after the engineer has accepted it and deployed the project again. |

## 10. Traceability

FR-001, FR-002, FR-006, FR-007, FR-010, FR-011, FR-029, FR-036, FR-042, FR-046, NFR-001, NFR-004, NFR-007, NFR-011, NFR-016…NFR-018.

## 11. Review Focus

1. Confirm that a controller never changes the project (Section 4).
2. Confirm what happens to retentive values when a project changes.
3. Answer DAQ-002, DAQ-003 and DAQ-005 here.
