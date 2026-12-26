# STIx Automation — Controller Partners

- **Document status:** the model is CONFIRMED after the owner's review of 2026-12-26 (XTQ-015, XTQ-016, XTQ-018). Points marked PROPOSED can still change.
- **Decision record:** [ADR-012](../04-decisions/ADR-012-opc-ua-between-controllers.md)
- **Contract:** CT-018 in the [contract register](../02-domains/contracts.md)
- **Project format:** [Project XML Tree](../02-domains/P01-project-definition/project-xml.md), examples `hotel/PlantRoom.xml`, `hotel/Room101.xml` and `hotel/Room102.xml`

## 1. The Need

A hotel has one controller in the plant room and one in each of ten guest rooms. They exchange a few values, and each one keeps working if another one stops.

**One project contains one main controller**, with its hardware and extensions. The project can also have **partners**: other controllers, of which it knows only the shared variables.

- Each guest room has its own project and its own program, because rooms can differ.
- Every controller is the main controller, or master, of its own project. "Partner", or client, is only how another project sees it. The installer decides which project adds which partners.

## 2. The Idea

1. Each controller first chooses which of its own variables and modes it shares. Everything else is invisible to the others.
2. Each shared variable has a direction, seen from the controller that owns it:

| In the Project of the Room | Meaning | In the Project of the Plant Room |
| --- | --- | --- |
| `Shared="Out"` | The room gives the value. Others can only read it. | Input signal of the partner |
| `Shared="In"` | The room receives the value. One other controller writes it. | Output signal of the partner |

3. In the plant room, the installer adds the room as a partner. A scan finds its shared variables and creates the input and output signals.

A value from a partner is then a normal signal, so the agreed rules need no exception: an input signal exists once, an output may be written in several places, and a partner that does not answer leaves the last value, marked invalid with "!".

```mermaid
flowchart LR
    subgraph Room[Project of Room 101]
        A[Heat request<br/>Shared Out]
        B[Heating available<br/>Shared In]
    end
    subgraph Plant[Project of the plant room]
        subgraph Partner[Partner: Room 101]
            C[Input signal<br/>Heat request]
            D[Output signal<br/>Heating available]
        end
    end
    A -->|OPC UA| C
    D -->|OPC UA| B
```

## 3. How the Installer Works

1. Open the project of the room, mark the variables to share as input or output, and deploy it.
2. Open the project of the plant room, choose **Add partner**, and search the network or type an address.
3. Sign in to the partner once. This makes the two controllers trust each other (CONFIRMED, XTQ-020).
4. Choose **Scan**. The shared variables appear under the partner as inputs and outputs.
5. Drag them onto a page like any other signal.

A later scan shows what is new, changed or missing. A missing variable that the program uses is kept and marked, never removed silently (NFR-018).

## 4. Why OPC UA

The owner proposed OPC UA and asked for a better option if there is one. Among the options compared there is none, and the owner had no objection in the review:

| Option | For | Against |
| --- | --- | --- |
| **OPC UA, client and server** (chosen) | A scan can list variables with type and access right. Each variable can be read-only or writable. Certificates and encryption are part of the standard. No central server. Other manufacturers' PLCs and SCADA systems also understand it. | Certificates are difficult to manage by hand, so Studio must do it. More work than Modbus. |
| MQTT, with Sparkplug | Light; good for Cloud and for many receivers | Needs a broker. If the broker stops, no controller hears another. |
| OPC UA PubSub | Fast, for many receivers | More complex to set up and to secure. Can be added later. |
| Modbus TCP between controllers | Simple | No list of variables, no names, no encryption |
| Own STIx protocol | Fits exactly | Everything must be built and secured by STIx, and nobody else understands it |

**PROPOSED library:** open62541. It is written in C, contains server and client, and its MPL 2.0 license allows use inside a closed product; only changes to the library itself must be published. The OPC Foundation certified an example server built with version 1.4. Studio can scan with Qt OPC UA, which uses the same library.

Sources, read on 2026-12-26: [open62541](https://github.com/open62541/open62541), [Qt OPC UA](https://doc.qt.io/qt-6/qtopcua-index.html), [OPC UA security rules](https://reference.opcfoundation.org/specs/OPC-10000-4/6.1), [comparison with MQTT Sparkplug](https://hivemq.com/iiot-protocols-opc-ua-mqtt-sparkplug-comparison), written by a company that sells an MQTT broker.

## 5. Security

CONFIRMED by the owner, 2026-12-26: the installer signs in to a partner once (XTQ-020). The certificates and the other rules are PROPOSED.

- Only shared variables and modes exist in the OPC UA server. Pins, devices, blocks and settings are not visible.
- A variable shared as `Out` refuses every write.
- Every connection is signed and encrypted. An unprotected connection is refused.
- Each controller accepts only controllers that it trusts. When the installer adds a partner and signs in to it, Studio exchanges the certificates. The installer does not handle them.
- A SCADA system is accepted only after the installer allows it.
- A `Shared="In"` variable accepts one writer. The projects do not know each other, so the owning controller checks this: a second writer is refused and reported while the first one is connected.
- The OPC UA server is off until something is shared.
- Fast safety functions, such as switching off a burner, stay inside one controller and never depend on the network.

### Certificates

| Moment | What Happens |
| --- | --- |
| Core is installed | The controller creates its own private key and certificate. The key stays in its security area and never leaves it. |
| A partner is added | The installer signs in to the partner once. Studio gives each controller the certificate of the other. |
| Normal operation | The controllers connect by themselves. No password is stored for this. |
| A partner is removed | Both controllers stop trusting each other. If the partner is offline, Studio reports that it still has to be done there. |
| A controller is replaced | The new one has a new certificate, so the installer signs in once again. |
| A certificate changes without a sign-in | The connection is refused and reported. |

It is the same controller certificate that Studio already checks; see [Security Architecture](security-architecture.md), Section 4. No Cloud or internet is needed.

**To solve before building:** a certificate has a validity period, and a controller without a battery clock can start with a wrong time. Neither may silently stop the exchange. PROPOSED: long validity, renewal between trusted partners before the end, and a clear message in diagnostics.

## 6. No Effect on the Other Controllers

- OPC UA server and client run in **Core Gateway**, not in Core Runtime. This keeps [ADR-007](../04-decisions/ADR-007-two-core-processes.md): Core Gateway is the only network entry, and package code cannot read the certificate keys. Core Runtime sends and receives the values through the local channel CT-008.
- A slow or broken connection therefore cannot hold up a block.
- Adding a partner does not change the program or the project of that partner.
- Values are sent only when they change, and at most once in each interval, by default 200 ms. A loop across two controllers cannot overload them.
- The number of connections is limited.

| Event | What Happens |
| --- | --- |
| A partner does not answer | After 5 seconds its inputs keep the last value with "!", and the program continues |
| It answers again | Its present values are read, and the "!" disappears. Outputs are written again with their present value. |
| The controller that writes a `Shared="In"` variable is gone | The variable keeps the last value with "!". The program can react to the mark. |
| The room controller restarts | The variable starts with its `Default` until the plant room writes it again |
| A shared variable was removed or its type changed | The signal is marked faulty, and the other signals continue |

## 7. Deployment

**CONFIRMED by the owner, 2026-12-26:**

- A project is deployed to its one main controller, complete, as in [F02](../03-flows/F02-prepare-deployment.md). There are no parts of a project for a client or a master.
- The project of a partner is never sent, changed or needed.

PROPOSED: partners find each other again by their identity if an address changes. A fixed address is still better, because a broadcast normally does not leave its network segment.

## 8. What Was Tested

| Test | Result |
| --- | --- |
| Eleven separate projects, a plant room and ten rooms, against the schema and both checks | Passed |
| Partner stops sharing a variable, changes its direction or type, or is added twice; a project as its own partner; a room writing the variable that it receives; a second `Platform` | All refused |
| Two rooms with different programs and the same partner | Accepted |
| Ten OPC UA servers and one client, all encrypted, with the variables of the example | The scan found all 30 shared variables with the right direction in about half a second |
| A change in a room | Arrived after 179 ms on average and 201 ms at most, with an interval of 200 ms |
| Writing a variable shared as `Out`, an unknown controller, an unprotected connection | All refused |

The connection test ran on one computer, with the Python library asyncua. It shows that the model works, but says nothing about the speed of a real controller or network. open62541, lost connections, a second writer and real controllers are not tested yet.

## 9. Requirements

Added to the [Vision](../00-product/vision-and-requirements.md) in the wording of the owner:

- **FR-048:** one project contains one main controller with its hardware and extensions. It can have controller partners, or clients, with shared variables.
- **FR-049:** controllers exchange only shared variables, divided into inputs and outputs, and found by a scan.

**Extensions** (CONFIRMED, XTQ-019) are modules connected to the main controller, such as extra inputs and outputs. They are child interfaces in `Platform`, not partners.

## 10. Answered Question

**XTQ-018:** the ten rooms have ten separate programs, because every room can have its own differences. One program for several controllers is not planned.
