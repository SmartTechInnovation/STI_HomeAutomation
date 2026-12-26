# Project XML Tree

- **Document status:** AGREED IN REVIEW with the owner, 2026-12-26; all corrections are included, also the change for Modbus signals of the same day. `Partners` and `Shared` follow the owner's review of the same day. The format of `Modes` is waiting for review. Points marked PROPOSED can still change.
- **Contract:** CT-001 in the [contract register](../contracts.md)
- **Base:** the generic format that the owner wrote and sent on 2026-12-25
- **Files beside this document, in `example/`:** `Project.xml` (full example), `hotel/` (three projects that are partners), `project.xsd` (schema), `check_project.py` (rule check)

The format of the current Studio is no longer the base. The owner decided that the existing implementation needs a rework.

## 1. The Idea

**CONFIRMED, from the owner's format:**

- The element name says **what role** something has: `Platform`, `Interface`, `Protocol`, `Device`.
- `Uuid` says **which type** it is, and `Type` gives the same type a readable name.
- `IUuid` identifies **this one** element, and `Title` names it for people.
- `Settings` is **abstract**. Its content belongs to its parent, and the parent takes from it whatever it needs. Nobody else interprets it.

So a new protocol, interface or block needs a new descriptor, but no new element name. A new Modbus device needs only its signals. Studio, Core and the schema can read a project with types that they have never seen.

**PROPOSED:** the same pattern continues in signals, blocks and pages. The rest of this document describes that.

## 2. The Tree

**Owner** means that the element is in the owner's format. **Added** is proposed here.

```text
Project                              Owner   + FormatVers, Revision
├─ Settings                          Added   language, time zone, paper
├─ Packages / Package                Added   packages and versions in use
├─ Rooms / Room                      Added
├─ Categories / Category             Added
├─ UserGroups / UserGroup            Added
├─ Users / User                      Added   never a password
├─ Variables / Variable              Added
├─ Modes / Mode                      Added   Night, Vacation, …
│  └─ Period                         Added   dates that switch the mode
├─ PushNotifications / PushNotification   Added   a message to STIx View
├─ Platform                          Owner   the controller hardware
│  ├─ Settings                       Added
│  └─ Interface                      Owner   Serial, Gpio, Virtual, Network, GsmModule, …
│     ├─ Settings                    Owner
│     ├─ Interface                   Owner   an interface behind another one
│     ├─ Signal                      Added   a pin or a virtual value
│     └─ Protocol                    Owner   ModbusRtu, ModbusTcp, …
│        ├─ Settings                 Owner
│        └─ Device                   Owner   ModbusDevice, …
│           ├─ Settings              Owner
│           └─ Signal                Added   one input or output of the device
│              └─ Settings           Added   for Modbus: function, register, format, …
├─ Partners / Partner                Added   other controllers
│  ├─ Settings                       Added   address, update time
│  └─ Signal                         Added   one shared variable of the partner
└─ Program                           Added
   └─ Page                           Added
      ├─ Block                       Added
      │  ├─ Settings                 Added
      │  ├─ Input                    Added
      │  │  └─ Source                Added   the connection
      │  └─ Output                   Added
      ├─ SignalRef                   Added   a signal; an input signal only once
      │  └─ Input or Output          Added
      ├─ VariableRef                 Added   a variable on the page
      │  └─ Input or Output          Added
      ├─ ModeRef                     Added   a mode on the page
      │  └─ Input or Output          Added
      └─ PushNotificationRef         Added   a push notification on the page
         └─ Input or Output          Added
```

Everything above `Program` **declares** what exists. `Program` describes **how it works** and points to those declarations.

## 3. Rules

| Rule | Reason |
| --- | --- |
| `Settings` may contain any attributes and child elements. Core passes it to the parent's type without reading it. | CONFIRMED by the owner, 2026-12-25; a new type never needs a change in Core |
| What Core, Studio or View must understand for every type is on the element: identity, `Title`, `Room`, `Category`, `ShowInView`, `Retain` for blocks, position | They work without knowing the type |
| `Uuid` decides the type. `Type` is only for reading, and Studio corrects it if they differ. | One source of truth |
| Only elements with a type have a `Uuid`: Platform, Interface, Protocol, Device, Signal, Block, and Package for its own identity | A room or a page has no type |
| A reference always contains an `IUuid` | It survives renaming and moving |
| `Settings` comes first in its parent | The parent is configured before its children |
| The type checks its own `Settings`, using its descriptor | For example, only the serial type knows that two interfaces cannot share a port |
| A changed setting is written back into `Settings`, never onto the parent element | Otherwise two values exist, and the old one wins after the next start |
| An invalid value stops only the element that owns it, and is reported | One typing error must not stop the whole controller |
| A name in `Settings` that the descriptor does not have is reported as a warning | It is probably a typing error, and the default would be used silently |
| A `Uuid` belongs to one type only, across all roles | Packages from different authors must not collide |
| An element of an unknown type is kept and reported, and its branch does not start | Nothing is lost, and the cause is visible |
| `true` and `false`; a point in decimals; dates such as `2026-12-25T22:00:00` | The same meaning in every country |
| Unknown attributes and comments are kept when Studio saves | Newer files, and comments such as those in the owner's example, stay safe |
| No password, key or license | NFR-001, NFR-007 |
| One `Platform` in a project | CONFIRMED by the owner, 2026-12-26: one project contains one main controller with its extensions |

`FormatVers` is the version of this tree. A program refuses to save a newer version than it knows. `Revision` changes at every save, so that Studio and Core can see whether they have the same project.

## 4. Hardware

```xml
<Interface Uuid="…" IUuid="…" Title="RS485-1" Type="Serial">
    <Settings Interface="/dev/rs485-1" Baud="9600" DataBits="8" Parity="None" StopBits="1" Mode="RS485" />
    <Protocol Uuid="…" IUuid="…" Title="Modbus RTU Master" Type="ModbusRtu">
        <Settings ResponseTimeout="1000" Retries="3" InterFrameDelay="5" />
        <Device Uuid="…" IUuid="…" Title="Growatt MAX 100KTL3" Type="ModbusDevice" Template="…" TemplateVers="1.0.0">
            <Settings Label="INV-01" Enabled="true" UnitId="1" PollInterval="1000" MinRequestInterval="850" />
            <Signal Uuid="…" IUuid="…" Title="Active power" Type="ModbusInput" IoType="In" DataType="Float">
                <Settings Function="4" Register="35" Format="U32" Scale="0.1" Unit="W" />
            </Signal>
            <Signal Uuid="…" IUuid="…" Title="Active power limit" Type="ModbusOutput" IoType="Out" DataType="Int">
                <Settings Function="6" Register="3" Format="U16" Unit="%" Min="0" Max="100" />
            </Signal>
        </Device>
    </Protocol>
</Interface>
```

**Signals of a Modbus device (CONFIRMED by the owner, 2026-12-26).** Each signal is described in the project, for Modbus RTU and Modbus TCP: `IoType` says whether it is an input or an output, and `Settings` contains its function, register, format, scale and unit. The installer can add a signal from the specification of the device at any time. All registers are therefore in the project, and Core needs no separate register list. This replaces the earlier answer to XTQ-004.

**Device templates (CONFIRMED by the owner, 2026-12-26).** The installer can save a configured device as a template and insert it again. Templates are a sub-item of each protocol in the library and can be downloaded. `Template` and `TemplateVers` only remember the origin (PROPOSED). See [Device Template](../P05-libraries-extensibility/device-template.md).

**Network devices** use an interface behind another one. The first is the network port, and the second is one connection with its address:

```xml
<Interface Uuid="…" IUuid="…" Title="Lan1" Type="Network">
    <Settings Interface="lan1" />
    <Interface Uuid="…" IUuid="…" Title="TCP IP" Type="TcpIp">
        <Settings Address="192.168.1.50" Port="502" Timeout="1000" />
        <Protocol Uuid="…" IUuid="…" Title="Modbus Tcp" Type="ModbusTcp">
            <Device Uuid="…" IUuid="…" Title="Relay module" Type="ModbusDevice">
                <Settings Label="Relay 1" Enabled="true" UnitId="1" />
                <Signal Uuid="…" IUuid="…" Title="Relay 1" Type="ModbusOutput" IoType="Out" DataType="Bool">
                    <Settings Function="5" Register="0" Format="Bit" />
                </Signal>
            </Device>
        </Protocol>
    </Interface>
</Interface>
```

The same pattern fits a bus module on a controller, and later the STIx interface hardware with its extensions.

**Pins and virtual values** need no protocol, so their `Signal` is directly in the `Interface`.

**The Driver** has no level of its own. Its settings are the `Settings` of the interface.

**The controller's address and serial number** are not in the project. They belong to My Controllers.

## 5. Program

```xml
<Page IUuid="…" Title="Lighting">
    <SignalRef IUuid="…" Ref="IUuid of the button" Px="40" Py="80">
        <Output IUuid="A" ShortName="Val" />
    </SignalRef>
    <Block Uuid="…" IUuid="…" Title="Lamp allowed" Type="And" Px="320" Py="100" Retain="RAM" ShowInView="true">
        <Input IUuid="…" ShortName="I1">
            <Source Ref="A" />
        </Input>
        <Output IUuid="…" ShortName="O" />
    </Block>
</Page>
```

- The connection is stored only in the `Input`, as in the approved [Connection Editor design](../../../superpowers/specs/2026-12-19-connection-editor-design.md). While loading, Core turns each `Source` into a callback on that output (DEC-009).
- **CONFIRMED by the owner, 2026-12-25: an input signal exists in only one instance**, because the program needs one source of truth. So the whole program contains at most one `SignalRef` for it.
- **CONFIRMED, 2026-12-26: an output signal may be written in several places.** That is the decision of the developer. The output receives every written value with its source, and **the output decides** which value it uses. PROPOSED: its descriptor offers the rules, and the installer chooses one in `Settings`. The default is `WriteRule="Last"`: the last written value wins. A digital output can also offer `AnyOn` and `AllOn`.
- To use a signal in several places, connect its one `Output` to several inputs on the same page. For other pages, write it to a variable, and read the variable there with a `VariableRef`.
- A `VariableRef` may appear many times to read. CONFIRMED, 2026-12-26: only one of them may write, because a variable also has one source of truth.
- `SignalRef` and `VariableRef` have one `Output` when the program reads the value, and one `Input` when the program writes it.
- **CONFIRMED: a signal that is not connected in the program becomes 0 or false.** For text and dates it becomes empty (PROPOSED).
- **An output that is on no page is not written at all** (PROPOSED, question XTQ-014). A template can add outputs that the program never uses. Writing 0 to the unused output `Active power limit` would stop the inverter from producing.
- **CONFIRMED, 2026-12-26: when a device does not answer, its signals keep the last value and are marked invalid with "!".** Blocks receive the value together with this mark, so a heating block can react. PROPOSED: before the first answer after a start, the value is 0 or false, also with "!".
- An input of a block that is not connected can have a fixed `Value`.
- A `ModeRef` works like a `VariableRef`, see section 8.
- A connection stays on its page.
- `Room`, `Category` and `ShowInView` give STIx View what it needs.

## 6. Retain

**CONFIRMED by the owner, 2026-12-26:** the **block** keeps the value, not the variable. So `Retain` is an attribute of `Block` only. A variable, a mode or a signal cannot have it. This replaces the answer of 2026-12-25, which also allowed variables. By default nothing is saved.

| Value | After a Runtime Restart | After a Power Cut |
| --- | --- | --- |
| `None`, or no attribute | Starts fresh | Starts fresh |
| `RAM` | Restored | Starts fresh |
| `NVM` | Restored | Restored |

**User settings (CONFIRMED, 2026-12-26):** a value that a person sets comes from a `Switch` or another special block with a card in STIx View. The block keeps the value and writes it to a variable or a mode:

```xml
<Block Uuid="…" IUuid="…" Title="Night mode" Type="Switch" Px="40" Py="360" Retain="NVM" ShowInView="true">
    <Input IUuid="…" ShortName="Tgl" />
    <Output IUuid="B" ShortName="O" />
</Block>
<ModeRef IUuid="…" Ref="IUuid of the mode" Px="560" Py="360">
    <Input IUuid="…" ShortName="Val">
        <Source Ref="B" />
    </Input>
</ModeRef>
```

After a restart, the block sends its saved value again, and so the variable or mode returns too. **Save interval (CONFIRMED, 2026-12-26):** a retained value is saved at every change. With `Retain="NVM"`, a block can also have `SaveInterval`, the shortest time between two saves in milliseconds. Studio shows it in the properties only when NVM is selected. Without it, the value is 1000. See section 4 of the Retention Strategy.

The saved value is never in the project. See [Retention Strategy](../../01-system-design/retention-strategy.md).

## 7. Partners

**CONFIRMED by the owner, 2026-12-26:** one project contains one main controller, and can have controller partners with shared variables, divided into inputs and outputs. Every partner has its own project. The element names are PROPOSED. The whole design is in [Controller Partners](../../01-system-design/controller-communication.md).

In the project of Room 101:

```xml
<Variables>
    <Variable IUuid="V1" Title="Heat request" DataType="Bool" Shared="Out" />
    <Variable IUuid="V2" Title="Heating available" DataType="Bool" Shared="In" />
</Variables>
```

In the project of the plant room, after a scan:

```xml
<Partners>
    <Partner Uuid="…" IUuid="…" Title="Room 101" Type="StixController" Ref="IUuid of the project of Room 101">
        <Settings Address="192.168.1.101" PublishInterval="200" LostAfter="5000" />
        <Signal Uuid="…" IUuid="…" Title="Heat request" Type="SharedInput" IoType="In" DataType="Bool" Ref="V1" />
        <Signal Uuid="…" IUuid="…" Title="Heating available" Type="SharedOutput" IoType="Out" DataType="Bool" Ref="V2" />
    </Partner>
</Partners>
```

- `Shared` is seen from the controller that owns the variable: `Out` gives the value, `In` receives it. Without `Shared`, nobody else sees the variable.
- `Ref` on the partner names its project, and `Ref` on the signal names its variable or mode. So a renamed variable is still found.
- The rule of one source of truth stays: a variable with `Shared="In"` is written by exactly one other controller, and its own program can only read it.
- The address of a partner is in `Settings`, because this controller must reach it. The address of the main controller is not in the project.

## 8. Rooms and Modes

**CONFIRMED by the owner, 2026-12-26:** rooms, variables and modes are shown and controlled in the tree of Studio, as in Loxone. The format of modes is PROPOSED.

```xml
<Modes>
    <Mode IUuid="…" Title="Night mode" />
    <Mode IUuid="…" Title="Christmas" ShowInView="true">
        <Period From="2026-12-20" To="2027-01-10" EveryYear="true" />
    </Mode>
</Modes>
```

- A mode is on or off, and applies to the whole project. Several modes can be on at the same time.
- A `ModeRef` with an `Output` reads the mode on any page. A `ModeRef` with an `Input` switches it, in only one place.
- A mode that a person switches gets its value from a `Switch` block, which also keeps it. The mode itself is not retained.
- A mode with a `Period` is switched by its dates, so the program can only read it.
- `Shared` works as on a variable. In the hotel example, Vacation in the plant room switches Vacation in every room.
- A block that must work only in one mode has an input for it, such as `En` of Operating time. No block needs to know about modes.
- A room has no content of its own. `Room` on a signal, variable, block or partner names it. If a room is removed, the elements stay without a room.

**Push notifications (CONFIRMED by the owner, 2026-12-26):** a push notification is declared in the project, like a variable, a room or a category. The format is PROPOSED and described in [Push Notifications and the GSM Module](../../01-system-design/notifications.md):

```xml
<PushNotifications>
    <PushNotification IUuid="…" Title="Boiler started" Importance="Info" Text="The boiler in {Room} has started" To="…" Room="…" />
</PushNotifications>
```

- `To` names a user or a user group. Telephone numbers are never in the project.
- A `PushNotificationRef` with an `Input` sends the message. It may be on several pages.

**SMS and calls (CONFIRMED by the owner, 2026-12-26)** belong to a **GSM Module** under `Platform`. The module is an `Interface` with ordinary signals, so the program uses them with `SignalRef`, like a lamp:

```xml
<Interface Uuid="…" IUuid="…" Title="GSM Module" Type="GsmModule">
    <Settings Port="/dev/ttyUSB2" DataInterface="wwan0" Apn="internet" DataFallback="true" MaxPerHour="20" />
    <Signal … Title="Boiler SMS" Type="GsmSendSms" IoType="Out" DataType="Bool">
        <Settings Text="The boiler in {Room} has started" To="…" />
    </Signal>
    <Signal … Title="Operator" Type="GsmOperator" IoType="In" DataType="String" />
    <Signal … Title="Remaining data" Type="GsmAccount" IoType="In" DataType="Float">
        <Settings Code="*133*1#" Pattern="Internet: *([0-9.,]+) *MB" PollInterval="360" Timeout="30" Unit="MB" />
    </Signal>
</Interface>
```

## 9. Addition to the Owner's Format

`Project` gets `FormatVers` and `Revision` (PROPOSED), so that later changes of the format can be recognized. Everything else in the owner's format stays as written. `Enabled`, `Label` and `Timeout` stay in `Settings`, because they belong to the parent.

The common part of every device reads `Enabled`. A device type does not have to repeat it.

## 10. What Was Tested

| Test | Result |
| --- | --- |
| The full example against the schema and the rule check | Passed |
| A new interface, protocol and device type | Accepted without changing the schema |
| Missing source, source on another page, same source twice, same `IUuid` twice, signal not declared, wrong direction, two ports, unknown room, wrong `Retain`, no `FormatVers`, unknown element name, password, an input signal placed twice, a variable written twice, `Retain` on a signal, a variable or a mode, `SaveInterval` without NVM or below 100, fixed value on an unconnected signal | All refused |
| An output signal written twice, a variable read twice | Accepted |
| Eleven projects of a hotel, a plant room and ten rooms | Passed |
| The program writes a mode that has dates, or a variable that another controller writes | Refused |
| Attributes and child elements in `Settings` that nobody knows | Accepted by the schema; the descriptor check reports them |
| Push notification without or with an unknown recipient, unknown push notification on a page, SMS inside `PushNotifications`, SMS to an unknown user, telephone number or SIM PIN in the project, account information without a code or pattern | Refused |
| One push notification or one SMS started from two pages, several values from one operator code | Accepted |

No program reads this format yet, and the current Studio cannot open these files.

## 11. Answers

| ID | Answer of the Owner, 2026-12-25 and 2026-12-26 |
| --- | --- |
| **XTQ-004** | Replaced by XTQ-012 |
| **XTQ-006** | STIx is a generic PLC program with custom and scalable functions |
| **XTQ-007** | An input signal exists in only one instance |
| **XTQ-008** | `Retain` only on blocks (changed on 2026-12-26; before, also on variables); a signal that is not connected becomes 0 or false |
| **XTQ-005** | Probably yes to a new project model, saving, undo and descriptors. The screens are also upgraded, to follow the requirements and to look modern. See the [Roadmap](../../05-delivery/roadmap.md). |
| **XTQ-009** | A device that does not answer: the last value stays, marked invalid with "!" |
| **XTQ-010** | A variable is written in only one place |
| **XTQ-011** | An output signal may be written in several places; the output decides which value it uses |
| **XTQ-012** | Modbus RTU and Modbus TCP: each signal is described in the project XML, as an input or an output |
| **XTQ-013** | A device can be saved as a template. Templates are a sub-item of each protocol in the library and can be downloaded |
| **XTQ-015** | One project contains one main controller with its hardware and extensions. It can have partners, or clients, with shared variables |
| **XTQ-016** | Controllers exchange shared variables, divided into inputs and outputs and found by a scan |
| **XTQ-017** | Rooms, variables and modes are shown and controlled in the tree |
| **XTQ-018** | Every room has its own program |
| **XTQ-019** | Extensions are modules connected to the main controller, and stand in its hardware tree as child interfaces |

**Open:** XTQ-014. Is an output that is on no page left alone, or does it become 0? Recommendation: leave it alone.
