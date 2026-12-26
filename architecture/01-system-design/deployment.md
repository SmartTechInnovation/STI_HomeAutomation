# STIx Automation — Deployment Architecture

- **Document status:** PROPOSED FOR REVIEW
- **Architecture level:** C4 deployment view
- **Primary sources:** [Container Architecture](containers.md), [System Context](system-context.md), [Data Architecture](data-architecture.md), [Security Architecture](security-architecture.md)
- **Structure source:** [STIx Product Architecture Blueprint](../../superpowers/specs/2026-12-19-stix-product-architecture-blueprint-design.md)
- **Purpose:** show where each container runs, how it gets there, and what each location needs
- **Evidence boundary:** Studio is built for macOS today; every other deployment is a target

## 1. Local MVP Deployment

```mermaid
flowchart TB
    subgraph PC[Installer workstation]
        Studio[STIx Studio]
        Files[(Project folder and Studio store)]
    end
    subgraph LAN[Building network]
        subgraph Ctl[Controller: supported Linux platform base]
            OS[Operating system, service manager, SSH]
            Gateway[Core Gateway]
            Runtime[Core Runtime]
            Store[(Core stores)]
        end
        Tablet[Phone, tablet or PC with a browser]
    end
    Bus[Physical Interfaces and Devices]
    Studio --> Files
    Studio -->|SSH: installation and terminal, local only| OS
    Studio <-->|protected session| Gateway
    Tablet <-->|HTTPS| Gateway
    OS -->|starts and restarts| Gateway
    OS -->|starts and restarts| Runtime
    Gateway <--> Runtime
    Runtime --> Store
    Gateway --> Store
    Runtime <--> Bus
```

This deployment needs no internet connection (NFR-009). Packages the project needs come from Studio.

## 2. Later Stages

```mermaid
flowchart LR
    subgraph Site[Building]
        Core[STIx Core]
    end
    subgraph CloudHost[Cloud hosting]
        Web[Website / Cloud Web Access]
        Services[Cloud Services]
        Data[(Cloud data and packages)]
    end
    subgraph LinkHost[Link hosting, separate]
        Relay[STIx Link]
    end
    Studio[STIx Studio]
    View[STIx View]
    Web -.-> Services
    Services -.-> Data
    Studio -.->|F08 and Marketplace| Services
    Core -.->|registration, entitlements| Services
    Core -.->|outbound presence| Relay
    Studio -.->|F09| Relay
    View -.->|F10| Relay
```

Cloud and Link have separate addresses, configuration, health checks and releases (FR-034, NFR-019). An outage of one must not stop the other.

## 3. What Runs Where

| Location | Runs | Needs | Stage |
| --- | --- | --- | --- |
| **Installer workstation** | STIx Studio | macOS is evidenced by the current build; Windows and Linux support is an open question (DPQ-001) | MVP |
| **Controller** | Core Runtime, Core Gateway, View Web files | A supported platform base, SSH for installation, non-volatile storage | MVP |
| **User device** | Browser | Trust in the controller's certificate (SAQ-002) | MVP |
| **Phone or tablet** | STIx View native | Application store distribution | Post-MVP |
| **Cloud hosting** | Cloud Services, Website | Provider UNDECIDED | Cloud R1 |
| **Link hosting** | STIx Link | Provider UNDECIDED; transport is a private relay on port 443 (DEC-011) | Remote Future |

## 4. Platform Base

A platform base is the kind of controller that a project targets (FR-001). Core supports a platform base only when all of these are published for it:

| Item | Reason |
| --- | --- |
| Processor architecture and minimum operating system | Native packages are built for them |
| Available Physical Interfaces | The project can be checked before deployment |
| Capacity limits | NFR-014 and DEC-004 |
| Storage type and limit for frequent writes | [Retention Strategy](retention-strategy.md) |
| How outputs go off when Core Runtime stops: watchdog or Device timeout | CNQ-002 |

Studio rejects a deployment if a package has no build for the target platform base, or if the project needs an interface that it does not have (FR-007).

**CONFIRMED (DPQ-002, owner, 2026-12-25):** the first platform base is ARM64 Linux. It may be a simple computer with only network and USB, so RS485 is optional. STIx interface hardware will also be supported.

| Interface | On the First Platform Base |
| --- | --- |
| Network | Required |
| Non-volatile storage | Required |
| USB | Optional; can carry adapters, for example for RS485 |
| RS485 | Optional, built in or through USB |
| STIx interface hardware | Optional; needs its own Driver package. Its connection is not specified yet |

The project lists the interfaces it needs, and Studio compares them with the selected controller before deployment. The first protocol comes after the project XML tree is agreed, and will probably be Modbus TCP or Modbus RTU.

## 5. Controller Layout

The names below are logical areas, not final paths.

| Area | Contents | Written By | Kept During a Core Update |
| --- | --- | --- | --- |
| **Program** | Core Runtime, Core Gateway, View Web | Provisioning only | Replaced |
| **Projects** | Candidate, active and previous project | Core Gateway | Yes |
| **Packages** | Verified packages by version | Core Gateway | Yes |
| **State** | Retentive values, fault records | Core Runtime | Yes |
| **History** | One folder with one database for each block that saves data | Core Runtime | Yes |
| **Security** | Controller key, accounts, Driver secrets, audit records | Core Gateway | Yes |
| **Logs** | Size-limited logs | Both | Yes |

Core Runtime and Core Gateway use different operating system accounts. Core Runtime cannot read the security area. When a Driver needs a password, Core Gateway passes only that secret to Core Runtime at startup.

## 6. Installation and Update

1. The installer enters the controller's address and SSH account in Studio.
2. Studio confirms the host, checks the platform base, free space and any installed Core version.
3. Studio copies the Core release, and the controller checks it before use.
4. The controller installs the new version beside the old one, then switches to it.
5. The operating system starts both Core processes.
6. Studio reads the controller's identity over SSH, opens a protected session, and checks the version and state.
7. If the new version does not start, the old version is restored and Studio shows the failure.

Step 7 is PROPOSED. A failed installation is never shown as successful (FR-028).

**Downgrade:** allowed only if the older Core version can read the stored project and state. Otherwise Studio refuses and explains why.

## 7. Network Rules

| Connection | Direction | Rule |
| --- | --- | --- |
| Discovery | Studio → local broadcast → controllers | Local network only; carries no secrets |
| Studio session | Studio → Core Gateway | Protected; one configurable port |
| View Web | Browser → Core Gateway | HTTPS; no unprotected fallback |
| SSH | Studio → controller | Local only; can be disabled after installation |
| Cloud and Link | Controller → internet | Outbound only, and only when the owner enables them |
| Controller ↔ controller | Core Gateway → Core Gateway | OPC UA, always encrypted; off until something is shared; see [Controller Partners](controller-communication.md) |
| Core Gateway ↔ Core Runtime | Inside the controller | Not reachable from the network |

Port numbers and the discovery address are not chosen yet. Broadcast normally does not cross between network segments, so Studio must also accept a typed address (FR-026).

## 8. Development and Test Environments

| Environment | Purpose |
| --- | --- |
| **Developer PC** | Studio, plus Core on Linux in a virtual machine or container, with simulated Drivers |
| **Test controller** | One real controller for each supported platform base, with real field buses |
| **Pilot site** | A real installation, only after the security gate in Security Architecture passes |

## 9. Availability

- A controller works alone, also when it exchanges values with others. Two controllers that take over from each other are not in scope.
- A power cut returns the controller to the active project with the values marked to survive power loss (FR-046).
- Core Gateway can restart without stopping automation.
- Core Runtime restarts stop automation for a short time; physical outputs are off during that time (CNQ-002).

## 10. Open Questions

| ID | Question | Recommendation |
| --- | --- | --- |
| **DPQ-001** | Which desktop systems must Studio support in the MVP? | macOS and Windows first, because many installers use Windows, and laptops with a touch screen need it. An iPad application comes after the MVP. This is an assumption to confirm. |

## 11. Review Focus

1. Name the exact first controller model, so that speed, memory and storage can be measured.
2. Confirm the desktop systems for Studio (DPQ-001).
