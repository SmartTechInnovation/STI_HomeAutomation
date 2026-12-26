# STIx Automation — Security Architecture

- **Document status:** PROPOSED FOR REVIEW
- **Primary sources:** [System Context](system-context.md), [Container Architecture](containers.md), [Data Architecture](data-architecture.md), [Product Vision and Requirements](../00-product/vision-and-requirements.md)
- **Purpose:** define who is trusted with what, how sessions and packages are protected, and which security decisions remain open
- **Status of rules:** rules that restate a requirement name it; all other rules are PROPOSED
- **Evidence boundary:** target design; no security control described here has been observed in existing code

## 1. What Must Be Protected

STIx controls physical equipment, so the most serious outcome is an unauthorized or false command, not only a data leak. In order of importance:

1. Control of outputs and signals.
2. The integrity of the project, the packages and Core itself.
3. Credentials and keys.
4. Availability of local automation.
5. Private data, such as presence at home, user names and engineering work.

## 2. Trust Boundaries

```mermaid
flowchart LR
    subgraph Untrusted[Not trusted by default]
        LAN[Local network]
        Internet[Internet]
        Phone[User device and browser]
    end
    subgraph Engineering[Engineering trust]
        Studio[STIx Studio]
    end
    subgraph Controller[Controller trust]
        Gateway[Core Gateway]
        Runtime[Core Runtime]
        Native[Native package code]
    end
    subgraph Services[Service trust]
        Cloud[STIx Cloud]
        Relay[STIx Link]
    end
    Phone -->|B1| Gateway
    Studio -->|B2| Gateway
    Gateway -->|B3| Runtime
    Runtime -->|B4| Native
    Gateway -.->|B5| Relay
    Gateway -.->|B6| Cloud
    Studio -->|B7 SSH| Controller
    LAN --- Studio
    Internet --- Relay
```

| Boundary | Main Risk | Control |
| --- | --- | --- |
| **B1** Browser to Core Gateway | Stolen session, forged request, malicious widget | HTTPS, login, short sessions, widget sandbox |
| **B2** Studio to Core | False controller, weak password | Encrypted channel, verified controller identity, account login |
| **B3** Gateway to Runtime | Malformed input reaches the execution process | Small, strictly checked local interface; only Core Gateway may connect |
| **B4** Runtime to native package | Harmful or faulty code | Signature check, restricted OS account, separate process from credentials |
| **B5** Core to Link | Relay reads or changes traffic | End-to-end encryption through the relay |
| **B6** Core to Cloud | False entitlement, false service | TLS with server verification, signed entitlement |
| **B7** Studio to SSH | Password theft, wrong host | Host key confirmation; the password is not stored or logged |
| **B8** Controller to controller | False controller, false command, overload | Trusted certificates, encryption, only shared variables, one direction for each; see [Controller Partners](controller-communication.md) |

**The local network is not trusted.** A discovery response proves nothing about a controller's identity.

## 3. Identities and Accounts

There are four separate identity groups. An account in one never grants rights in another.

| Identity | Kept By | Used For |
| --- | --- | --- |
| **Controller identity** | Controller: its own key and certificate | Proving which controller a client talks to |
| **Core account** | Controller | Maintenance and application use; works without internet access |
| **Cloud account** | STIx Cloud | Workspaces, Marketplace, registration and reaching a controller through Link |
| **SSH account** | Controller operating system | Installation, updates and the [terminal of Studio](../02-domains/P08-diagnostics-operations/bottom-panel.md), only on the local network |

### Roles on Core

| Right | System Owner | Installer | Application User |
| --- | --- | --- | --- |
| Use assigned View functions | Yes | Yes | Yes, only those assigned |
| Read signals and diagnostics | Yes | Yes | Only signals shown in their View |
| Deploy a project, modify signals in diagnostics | Yes | Yes | No |
| Install or remove packages | Yes | Yes | No |
| Manage application users | Yes, only from Studio | Only if the owner allows it | No |
| Manage installer accounts | Yes | No | No |
| Turn remote access on or off | Yes | No | No |

The role table is PROPOSED; NFR-006 confirms only the principle of least privilege and Studio-only administration of application users.

**Handover (SAQ-001):** the installer normally creates the first account during provisioning. The owner of STIx answered on 2026-12-26: **probably yes**, the installer keeps access. A registered controller stays with its first installer until it is removed from that account and added to another one; see [Registration and Paid Packages](registration-and-packages.md). **PROPOSED:** the handover also creates an Owner account whose password the installer does not know, so the owner of the building manages the local accounts. Another installer cannot deploy to a registered controller before it is released.

## 4. Pairing with a Controller

Each controller creates its own key and certificate. Studio must learn which certificate belongs to which controller before it sends a password. The local SSH provisioning flow gives a trusted moment to do this.

**PROPOSED:** at the end of Flash Runtime, Studio reads the new controller's certificate fingerprint over the SSH connection that is already open, and remembers it. The installer then does not have to compare fingerprints. When connecting to a controller that someone else provisioned, Studio shows the fingerprint and asks for confirmation.

A changed certificate is a hard error, and continuing requires explicit pairing again.

This makes the SSH host check important. Studio shows the SSH host fingerprint on first use and warns if it changes later.

## 5. Sessions and Channels

1. Passwords are sent only inside a protected channel. Core stores them as salted hashes made with a function designed for passwords.
2. Login returns a session with limited lifetime that can be revoked. Changing a password or a user's rights ends that user's sessions.
3. Repeated failed logins are slowed down for that account and source. This must not lock the owner out permanently.
4. Core checks the right for every request. Hiding a button in View is not a permission check.
5. Studio does not store passwords. It may keep a session token in the operating system's credential store.
6. Discovery responses contain no secrets, project names or user names.

### Browser Access (SAQ-002)

Browsers do not trust a certificate that a controller creates for itself, so users see a warning when they open View Web. Unencrypted HTTP is not acceptable under NFR-005.

| Option | Result |
| --- | --- |
| **A. Controller certificate, installed on user devices during handover** | Works fully offline. Each device needs a setup step. |
| **B. A name and a publicly trusted certificate for each controller, issued with help from Cloud** | No warnings. Needs a Cloud service, internet access for renewal, and local name resolution. |

**Recommended:** A for the local MVP, because it does not depend on Cloud. Offer B when Cloud exists.

The same question affects F10 in a browser. If the relay must not be able to read data, encryption has to run from the browser to the controller. A browser accepts that only if the controller has a name and certificate it trusts, so remote browser access depends on option B. Studio and native View do not have this limit, because they can remember the certificate themselves. **DEC-011 must take this into account.**

## 6. Remote Access (F09, F10)

**Answer to DEC-008:**

1. **STIx View (F10), CONFIRMED by the owner, 2026-12-26:** the user needs no Cloud account. The controller must be registered, and the user signs in with the user name and password of the controller. Core alone decides.
2. **Studio (F09), PROPOSED:** two checks. The Cloud account of the installer must be allowed to reach the controller, and the Core account must have the right to perform the operation.

Because the sign-in page can then be reached from the internet, the rules in [Remote Access](remote-access.md), Section 4, are part of the security of Core: strong passwords, growing pauses and no hint which controllers exist.

A Cloud identity is never converted into a Core permission. This also satisfies FR-032.

[Remote Access Through STIx Link](remote-access.md) describes the transport (DEC-011): a private relay that cannot read the data. Every transport must meet these rules:

- Remote access is off until the owner turns it on.
- The controller only opens outbound connections. It accepts no connection from the internet.
- Knowing a controller's MAC address, serial number or network address is not enough to register it. The person must also prove access to the controller itself.
- F09 accepts engineering roles and F10 accepts application users. Core enforces this difference; Link does not.
- Link cannot read or change application data.
- SSH is never carried over Link.

## 7. Packages and Extensions

### Native Packages

A loaded native package runs with the same rights as Core Runtime. **A signature shows who published a package and that it was not changed. It does not show that the code is safe.**

**PROPOSED controls:**

- Core checks a package's content hashes and compatibility before installing it (December document `05`).
- Marketplace packages are signed, and Core verifies the signature.
- Packages from outside the Marketplace may be installed, with a warning (CONFIRMED, 2026-12-26). The installer confirms each one, and the action is recorded (PROPOSED).
- Core Runtime runs without administrator rights and can access only the interfaces it needs.
- Credentials stay in Core Gateway, outside the process that loads packages.
- A published version can be withdrawn. Studio warns, and running systems are not stopped automatically.

### Widgets

A widget is a card made of a picture and a script (CONFIRMED, DEC-007). See [Cards](../02-domains/P06-visualization-experience/widgets.md). These rules apply:

- A widget receives one limited API for its own block. It cannot reach other blocks, the network, files or the login session.
- A widget can send only the commands that its descriptor lists and that the user may use.
- A widget failure leaves the rest of View and all automation running (NFR-012).
- A widget can send a command only after a touch by a person (PROPOSED).

## 8. Secrets

| Secret | Location | Never In |
| --- | --- | --- |
| Controller private key | Controller security store; hardware protection where available | Project, backup export, logs |
| Core password hashes | Controller security store | `project.xml` |
| Device and network passwords used by Drivers | Controller security store, referenced by name from the project | `project.xml`, View, logs |
| SSH password | Memory during provisioning | Any stored location |
| Studio session token | Operating system credential store | Project, My Controllers |
| Marketplace signing key | Protected signing service in Cloud | Any client or controller |

**Driver passwords need attention:** protocols such as MQTT often require a password, and NFR-001 does not allow it in the project. Studio must ask for these secrets when deploying to a controller and list those that are missing.

## 9. Audit

These actions are recorded with actor, time, target and result (NFR-010): login and failed login, project upload and rollback, package changes, forced signals, account and right changes, remote access changes, and clearing a fault.

Audit records contain no secrets. Application-user commands are not recorded by default, because they reveal private behavior; the owner can enable this for selected blocks, such as doors.

## 10. Update and Recovery

- Studio verifies the signature of a Core release before sending it over SSH, and checks the installed version afterwards.
- An update keeps the project, retentive values and security store.
- Losing the Owner password requires local access to the controller. There is no remote or Cloud reset.
- A security fix cannot be installed remotely, because Flash Runtime is local only. This is an accepted consequence of SCQ-002: known vulnerabilities stay until someone visits the site.

## 11. MVP Security Gate

The local MVP is not ready for a real installation until tests show that:

1. An unauthenticated client can read or change nothing, apart from discovery and login.
2. Each role is refused every right it does not have, when requests are sent directly to Core and not through the interface.
3. A changed controller certificate stops the connection.
4. A modified package is refused, and a package from an unknown source is installed only after a warning and a confirmation.
5. A project, a log and an exported diagnostic file contain no password, token or key.
6. A widget cannot reach another block, the network or the session.
7. A flood of requests or a slow client does not delay execution beyond the limits set under DEC-003.

## 12. Open Questions

| ID | Question | Recommendation |
| --- | --- | --- |
| **SAQ-001** | Does the installer keep access after handover? | Answered "probably yes" on 2026-12-26: the controller stays with the first installer until it is removed from that account. |
| **SAQ-002** | How do browsers trust a controller? | Certificate installed on user devices for the MVP; Cloud-assisted certificates later. |
| **SAQ-003** | May packages from outside the Marketplace be installed? | Answered on 2026-12-26: yes, with a warning. |
| **SAQ-004** | What if the first installer refuses to release the controller, or no longer exists? | Answered on 2026-12-26: a new installer asks for the release in Studio. The first installer accepts or refuses. Without an answer, the controller is released after 5 days. See [Registration and Paid Packages](registration-and-packages.md). |

## 13. Traceability

FR-022, FR-024…FR-028, FR-030…FR-037, FR-042, NFR-001, NFR-005…NFR-007, NFR-010, NFR-012, NFR-017, and DEC-007, DEC-008, DEC-011.

## 14. Review Focus

1. Decide how the owner of a building proves the ownership to STIx support (SAQ-005 is answered, the kind of proof is open).
2. Accept the browser certificate approach for the MVP (SAQ-002).
3. Accept that security updates to Core need a local visit (Section 10).
