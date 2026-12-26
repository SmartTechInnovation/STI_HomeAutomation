# Registration and Paid Packages

- **Document status:** the owner's rules of 2026-12-26 are CONFIRMED; the points marked PROPOSED complete them
- **Requirements:** FR-037, FR-040…FR-043
- **Related documents:** [F11](../03-flows/F11-library-marketplace-and-publishing.md), [F12](../03-flows/F12-hardware-registration-and-license-transfer.md), [Security Architecture](security-architecture.md)

## 1. The Owner's Rules

| Subject | Rule |
| --- | --- |
| **Registered controller** | Stays with the first installer until it is removed from that account and added to another one |
| **Unregistered controller** | Works only locally, with Studio. It has no access to other internet products, such as Cloud, Link or Library Manager |
| **Purchase** | The installer buys a package in the Marketplace and assigns it to a registered controller |
| **Signature** | A paid package has a signature, and only one controller can have it |
| **Controller replaced** | All paid packages move to the new controller |
| **Controller deleted** | Its packages stay in the system, mapped to this controller. An installer who takes over the controller becomes responsible for them |
| **Refund** | Only the installer who paid can ask for it and receive the money, within 14 days. Not after another installer took over the controller |
| **Release** | A new installer can ask for it locally in Studio. The first installer accepts or refuses. Without an answer, the controller is released after 5 days |

The owner answered "probably yes" to installer access after handover (SAQ-001), so that point can still change.

## 2. What an Unregistered Controller Can Do

**Reading used here:** everything in the building works, including automation, local STIx View, and packages that Studio installs from a file. Only the **online** library and other internet services need a registration. Otherwise the MVP, which works without Cloud, could not install any package.

## 3. How the Signature Works

**PROPOSED:** two signatures with different purposes:

1. The **package** is signed by its publisher. This proves its origin.
2. The **right to use it** is a small file signed by Cloud. It contains the pay ID, the package and the identity of one controller.

Core checks both by itself, without the internet. A copy on another controller is refused, because the identity differs. The right does not expire, so a paid package keeps running when Cloud cannot be reached. This is the recommended answer to CNQ-003.

## 4. Life of a Right

```mermaid
stateDiagram-v2
    [*] --> Bought: installer pays
    Bought --> Assigned: to a registered controller
    Assigned --> Assigned: controller replaced, moves to the new one
    Assigned --> Kept: controller removed from the account
    Kept --> Assigned: a new installer takes over the controller
    Bought --> Refunded: within 14 days
    Assigned --> Refunded: within 14 days
    Refunded --> [*]
```

**Replacement (PROPOSED):** Cloud first marks the old right as ended and then signs the new one. A broken controller cannot confirm this, so the installer declares it as replaced. If it ever contacts Cloud again, it learns that its rights have ended.

A controller that stays offline cannot learn this, so an old and a new controller could both run the package. A stricter rule would stop honest customers during an internet outage. The number of replacements is therefore visible in Cloud, and unusual cases can be checked.

**Refund (PROPOSED):** the package does not stop in the middle of operation. Cloud ends the right, Studio warns, and the next deployment without a valid right is refused.

## 5. Release to Another Installer

**CONFIRMED by the owner, 2026-12-26.** The reason: a building owner changes the installer, the new one makes a mistake, and then the old one is called to repair it. Everyone must know who is responsible for the controller. It is also a security rule.

```mermaid
flowchart TD
    A[New installer connects locally with Studio] --> B[Studio shows: this controller belongs to installer X]
    B --> C[Ask installer X to solve the problem]
    B --> D[Ask for the release]
    D --> E[Installer X gets an email]
    E -->|accepts| F[Released]
    E -->|refuses| G[Stays with installer X]
    G -->|building owner proves ownership to STIx support| F
    E -->|no answer for 5 days| F
    F --> H[New installer registers it and becomes responsible, also for its paid packages]
```

Details, PROPOSED:

- The controller signs the request. This proves that the new installer is really connected to it, and not only knows its number.
- Until the release, Studio does not deploy a project or change packages on this controller. The building keeps working as before.
- The 5 days start when Cloud sends the email. After 3 days it sends a second one. The request is also visible in the Cloud account and in Studio of installer X.
- Installer X can take the controller back only with the same procedure.
- After the release, the remote access and the Core account of installer X end. The new installer does not see the Cloud projects of installer X.
- Cloud signs the new registration, and Studio brings it to the controller. The controller itself needs no internet for this.
- Installing Core again does not release a controller, because Cloud knows its identity. Only replaced storage creates a new identity, and then the paid packages are not on it.
- Every request and answer is recorded.

## 6. When Installer X Refuses

**CONFIRMED by the owner, 2026-12-26 (SAQ-005):** the owner of the building can call STIx support or write an email, and must prove the ownership. STIx support can then release the controller.

Still to define before Cloud R1: which documents are a valid proof, and how long STIx keeps them.

Before selling, the refund rules need a legal check for each country. Rules for private buyers can differ from rules for companies.

## 7. Tests

1. Copy a paid package with its right to another controller: refused.
2. Disconnect the internet for a month: paid packages keep running.
3. Replace a controller: all rights move, and none is active twice in Cloud.
4. Remove a controller and add it to another account: its packages are still there.
5. Ask for a refund from another account, or after 14 days: refused.
6. Ask for a release and accept, refuse, and wait 5 days: the result is as in section 5.
7. Ask for a release with only the number of a controller, without a connection to it: refused.
8. Deploy to a controller of another installer during the 5 days: refused.
