# Remote Access Through STIx Link

- **Document status:** CONFIRMED by the owner on 2026-12-26: a relay on port 443, on the condition that it gives the same result as Loxone (DEC-011); reconnection (DEC-012); users need **no Cloud account** and sign in with the user name and password of the controller; the address with the MAC address of the controller; only registered controllers can be reached remotely (DEC-008). Points marked PROPOSED can still change.
- **Requirements:** FR-030…FR-037, NFR-005, NFR-006, NFR-019
- **Related documents:** [Security Architecture](security-architecture.md), [ADR-005](../04-decisions/ADR-005-separate-remote-paths.md), [ADR-009](../04-decisions/ADR-009-two-checks-for-remote-access.md), [F09](../03-flows/F09-remote-engineering-access.md), [F10](../03-flows/F10-remote-visualization-access.md)
- **Purpose:** choose how Studio and View reach a controller from outside the building

## 1. How Loxone Does It

Loxone calls its service Remote Connect. Checked on 2026-12-26 in Loxone's own documents:

| Point | Loxone |
| --- | --- |
| Router | No port forwarding is needed ([Remote Connect](https://www.loxone.com/enen/kb/remote-connect/)) |
| Before use | The controller is registered on the Loxone website, and a safe password is set |
| Direction | The Miniserver opens the connection **outward**: an SSH tunnel on TCP port 22 to Loxone's relay servers ([ports and domains](https://updatefiles.loxone.com/KnowledgeBase/Online/Common/Documents/Loxone-Required-Ports-Domains.pdf)) |
| App, browser and Loxone Config | They connect to the same relay, on a port between 20000 and 49000 |
| Finding the controller | The Miniserver keeps in contact with the service. The service works like a phone book and helps the app to connect ([blog](https://www.loxone.com/int/blog/remote-connect-up-to-date-software/)) |
| Address | `dns.loxonecloud.com/` and the serial number of the Miniserver, for browser and app ([Remote Connect](https://www.loxone.com/enen/kb/remote-connect/)) |
| Login | User names and passwords stay on the Miniserver |
| Encryption | Encrypted, with a certificate that Loxone provides for the Miniserver |
| Other ways | Port forwarding, or an own VPN ([External Access](https://www.loxone.com/enen/kb/remote-access/)) |

These documents do not say whether Loxone's relay could read the data.

Home Assistant uses the same idea. Its relay forwards the encrypted connection without opening it, because encryption ends in the house ([Nabu Casa](https://support.nabucasa.com/hc/en-us/articles/25619268678557/)).

## 2. Recommendation

**Accepted for DEC-011:** a private relay, as with Loxone, but with **one normal port (443) for everything**, and with encryption that ends only on the controller.

```mermaid
flowchart LR
    Studio[STIx Studio] -->|443, F09| Link[STIx Link]
    View[STIx View] -->|443, F10| Link
    Core[Core Gateway] ==>|443, always outward| Link
    Studio -.->|encrypted from end to end| Core
    View -.->|encrypted from end to end| Core
```

1. Core Gateway opens one protected connection to Link and keeps it open. It carries the heartbeat (FR-035).
2. Studio or View asks for a controller. For View, the controller must be registered and allow remote access; the person needs no Cloud account. For Studio, see Section 6.
3. Link asks Core Gateway for a new channel in the existing connection, and joins the two sides.
4. Inside this channel, Studio or View opens the **same encrypted session as in the local network**. It checks the controller's certificate and signs in on Core.
5. Link passes encrypted data on. It has no key, no queue and no copy.

Nothing else in Studio, View or Core changes between local and remote use, as FR-031 requires.

## 3. Alternatives

| Alternative | Why It Is Not Recommended |
| --- | --- |
| VPN into the building | The user's computer enters the whole network, not only STIx. It needs setup on every phone. |
| Port forwarding | The controller is visible to the whole internet. It fails with many mobile and shared internet connections. |
| SSH tunnel, as Loxone | Works, but hotels and companies often block port 22 and high ports. STIx also keeps SSH local ([ADR-006](../04-decisions/ADR-006-local-user-administration-and-ssh.md)). |
| Direct connection between both sides (WebRTC) | Less traffic on Link, but more complex, and a relay is still needed when it fails. It can be added later for video. |
| Link opens the encryption | Simplest for browsers, but Link could read and change everything. |

## 4. How a User Connects

### In the Browser (CONFIRMED)

```mermaid
sequenceDiagram
    participant B as Browser
    participant W as STIx website
    participant L as STIx Link
    participant C as Controller
    B->>W: https://www.smartinnovation.md/link/023456789ABC
    W->>W: Registered, remote access on, online?
    W-->>B: Redirect to the generated address
    B->>L: Generated address
    L->>C: Joins both sides, cannot read the content
    C-->>B: STIx View, as in the local network
    B->>C: User name and password of the controller
```

1. The user opens the address with the MAC address of the controller. A QR code from Studio can contain it, so nobody has to type it (PROPOSED).
2. The website redirects to the generated address of this controller.
3. The browser receives STIx View **from the controller**, exactly as in the local network.
4. The user signs in with the user name and password that the owner created in Studio.

### In the Application (CONFIRMED)

1. The user adds the controller with its MAC address. In the local network, the application can also find it by itself (PROPOSED).
2. The user enters the user name and password, and the application opens.
3. The application uses the local network when the controller is there, and STIx Link otherwise (PROPOSED). An unregistered controller works only locally.

### The MAC Address Is a Name, Not a Proof

A MAC address can be guessed, and it is printed on devices. So the sign-in page of a registered controller can be found by strangers. The password on the controller is then the only protection. These rules make this safe (PROPOSED):

- Remote access is off until the owner turns it on in Studio.
- Core refuses weak passwords for users who may connect remotely.
- Wrong passwords cause growing pauses, for each account and each source. The website and Link also limit how many controllers one source can ask for.
- The website gives the same answer for a controller that does not exist, is not registered or has remote access turned off. For an offline controller, it says so only in the application of a user who signed in before.
- The controller proves its identity with its own key, never with the MAC address. A device with a copied MAC address is refused.
- A controller has several network ports. The MAC address of the first one is used, saved at the registration, and shown in Studio.
- A second step at the sign-in, such as a confirmation on the phone, can be added later.

### Certificates for the Browser

Studio and the application remember the controller's certificate themselves. A browser cannot: it needs a name and a publicly trusted certificate. The generated address solves this.

PROPOSED:

- Every registered controller gets one fixed generated name, such as `<random>.<link domain>`. It creates its own key, and Cloud helps it to get a public certificate for this name. Link reads only the name at the start of the connection to find the controller.
- **The link domain is not the domain of the website** (another domain ACCEPTED by the owner, 2026-12-26). The pages come from many controllers. On a separate domain, a page from a manipulated controller cannot touch the sign-in of the STIx website or of another controller.
- **Limit of the certificate provider:** Let's Encrypt gives [50 new certificates for one domain in 7 days](https://letsencrypt.org/docs/rate-limits/). That is enough for a start, not for many installations. A higher limit must be requested early, and takes some weeks. Renewals made in the recommended way do not count.
- **Why not one certificate for all controllers** (the owner's question, 2026-12-26). It is possible, but not recommended:

| Way | Result |
| --- | --- |
| One certificate `*.<link domain>` copied to every controller | The same secret key is in every house. If one controller is opened and the key copied, someone can pretend to be any controller. The provider must then [withdraw the certificate within 24 hours](https://knowledge.digicert.com/solution/triggers-timelines-for-revocation-of-tls-certificates), and browser access stops everywhere |
| The same certificate only on the STIx Link server | Simple, and the key stays with STIx. But Link must open the encryption, so it can read values, commands and passwords. This breaks the rule that Link cannot read anything |
| **One certificate for each controller (recommended)** | Created and renewed automatically. Nobody has to do anything by hand, and it costs nothing with Let's Encrypt. One stolen key affects one house |

- Whoever controls the domain could obtain another certificate for a name. So STIx must protect the domain, and watch the public list of issued certificates. Studio and the application do not have this limit.

This is also option B of SAQ-002 for the local network later.

## 5. Connection Lost

**CONFIRMED by the owner, 2026-12-26 (DEC-012):**

- Core Gateway connects again after 1 second, then after growing pauses up to 60 seconds. The pauses are partly random, so that thousands of controllers do not return at the same moment.
- Link shows a controller as online again after its first valid heartbeat.
- An open session is not continued. Studio or View opens a new one, signs in with its session token, and loads all current values.
- A command that was not confirmed is not repeated automatically. The user sees that the result is unknown.
- Automation never waits for Link.

## 6. Who May Use It

| Person | Needs | Status |
| --- | --- | --- |
| **User of STIx View** | User name and password on the controller. No Cloud account | CONFIRMED |
| **Installer with Studio** | An account on the controller with installer rights, **and** the Cloud account to which the controller is registered | PROPOSED |

- The controller must be registered. An unregistered controller works only locally (CONFIRMED, see [Registration and Paid Packages](registration-and-packages.md)).
- Core decides what a person may do ([ADR-009](../04-decisions/ADR-009-two-checks-for-remote-access.md)). Neither the website nor Link knows the users or their passwords.
- The second check for Studio is useful because Studio can change the whole program. The installer has a Cloud account anyway, for the registration.

## 7. Tests

1. Only port 443 is allowed outward: F09 and F10 work.
2. Record all traffic on Link: no value, name or password can be read.
3. Link presents a false certificate: Studio, native View and the browser refuse.
4. Switch off the internet for an hour: automation is not affected, and the controller returns by itself.
5. Return 10,000 simulated controllers at the same moment.

6. Ask the website for 1,000 invented MAC addresses: the answers do not show which ones exist, and the source is slowed down.
7. Try many passwords from the internet: the pauses grow, and the owner can still sign in locally.
8. A device with a copied MAC address connects to Link: refused.

## 8. The Same Result as Loxone

This was the owner's condition. A small prototype was tested on one computer on 2026-12-26:

| What Loxone Offers | In the Prototype |
| --- | --- |
| No port forwarding | Yes. The controller side only opened connections outward |
| Connection from a program such as Loxone Config | Yes |
| Connection from a browser | Yes, on the same port |
| Passwords and data stay between user and controller | Yes. The relay had no key. A value that was read could not be found in the 64 KB that passed through it |
| A false controller is noticed | Yes, the connection was refused |

The relay added about 0.1 ms on the same computer. Over the internet, the distance to the relay decides the delay.

Not tested: a real internet connection, mobile networks, many controllers, a lost connection, and the check of the accounts. The cost of the relay traffic is unknown.
