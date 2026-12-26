# STIx Automation — Push Notifications and the GSM Module

- **Document status:** CONFIRMED by the owner on 2026-12-26: the project tree contains only **push notifications**. **SMS and call notifications belong to a GSM Module under Controller.** The module also has inputs and outputs, such as operator, antenna strength, technology, data speed and the account balance. A push notification is part of Core and of the project, like a variable, and not a block. Points marked PROPOSED can still change.
- **Requirements:** FR-052 (push), FR-058 (GSM Module)
- **Contracts:** CT-020 for push, CT-005 for the module, in the [contract register](../02-domains/contracts.md)
- **Outside sources** were read on 2026-12-26.

## 1. The Idea

A message goes out when its input changes from false to true. The installer connects the same output of a block to one message or to several.

```mermaid
flowchart LR
    Logic[Program: water leak] --> Push[Push notification<br/>in the project]
    Logic --> Sms[SMS notification]
    Logic --> Call[Call notification]
    subgraph Module[Controller: GSM Module]
        Sms
        Call
    end
    Push --> Cloud[STIx Cloud] --> Stores[Apple and Google] --> View[STIx View on the phone]
    Sms --> Net[Mobile network]
    Call --> Net
```

| Message | Where in the Tree | Needs | Works Without Internet |
| --- | --- | --- | --- |
| **Push** | Push Notifications | A registered controller, internet, and STIx View on the phone. Nothing in the hardware | No |
| **SMS** | Controller → GSM Module | The module and a SIM card | Yes |
| **Call** | Controller → GSM Module | The same; the module must support speech | Yes |

## 2. Push Notification in the Project (PROPOSED Format)

```xml
<PushNotifications>
    <PushNotification IUuid="N1" Title="Water leak" Room="…" Importance="Alarm"
                      Text="Water leak in {Room}" To="IUuid of a user or user group" />
</PushNotifications>
```

On a page:

```xml
<PushNotificationRef IUuid="…" Ref="N1" Px="640" Py="80">
    <Input IUuid="…" ShortName="Val">
        <Source Ref="…" />
    </Input>
</PushNotificationRef>
```

- `Importance` is `Info`, `Warning` or `Alarm`.
- `{Room}`, `{Category}` and `{Time}` in the text are replaced by Core. Values of the program in the text come later.
- The same notification can be started from several places, like an output signal.
- A `PushNotificationRef` with an `Output` instead of an `Input` reads whether a person has confirmed the message in STIx View. The program can use it, for example to send an SMS only if nobody confirms within two minutes.

## 3. The GSM Module

The module is one item under Controller, as in the owner's existing Studio template `GSM modem`. That template already has the types for SMS, call, USSD request with pattern, and signal quality. The new format keeps their identities and adds what is missing.

### Inputs and Outputs

| Signal | Direction | Value | Status |
| --- | --- | --- | --- |
| **SMS notification** | Output | Sends its text when it becomes true | CONFIRMED |
| **Call notification** | Output | Calls when it becomes true | CONFIRMED |
| **Operator** | Input | Name of the mobile operator | CONFIRMED |
| **Antenna strength** | Input | In dBm. About -60 is very good, below -100 is weak | CONFIRMED |
| **Technology** | Input | 2G, 3G, 4G or 5G | CONFIRMED |
| **Data speed, received and sent** | 2 inputs | Current data traffic of the module | CONFIRMED; meaning PROPOSED |
| **Account information** | Input, as many as needed | A value read from the operator, such as remaining data or minutes | CONFIRMED |
| **Ask for account information now** | Output | Sends the code at once | In the existing template |
| **Received SMS** | Input | Text of the last SMS from an allowed sender | In the existing template |
| **Network connected** | Input | True while the module is in the network | PROPOSED |

They are ordinary signals. The installer drags them to a page, shows them in STIx View, or uses them in the program, for example "warn me if fewer than 500 MB remain".

### Account Information

Operators answer to short codes such as `*133*1#` with a text. The module sends the code regularly, and a **pattern** takes one value out of the answer.

```mermaid
sequenceDiagram
    participant M as GSM Module
    participant O as Operator
    M->>O: *133*1#
    O-->>M: "Internet: 3250 MB. Valid until 31.12"
    Note over M: Pattern takes 3250
    M->>M: Signal "Remaining data" = 3250 MB
```

```xml
<Signal … Title="Remaining data" Type="GsmAccount" IoType="In" DataType="Float">
    <Settings Code="*133*1#" Pattern="Internet: *([0-9.,]+) *MB" PollInterval="360" Timeout="30" Unit="MB" />
</Signal>
<Signal … Title="Remaining minutes" Type="GsmAccount" IoType="In" DataType="Int">
    <Settings Code="*133*1#" Pattern="([0-9]+) *min" PollInterval="360" Timeout="30" Unit="min" />
</Signal>
```

| Setting | Meaning |
| --- | --- |
| `Code` | The code of the operator. If several signals use the same code, the module sends it only once |
| `Pattern` | What to look for. The part in round brackets is the value |
| `PollInterval` | Minutes between two requests. Proposed: 360, which is four times a day |
| `Timeout` | Seconds to wait for the answer. Proposed: 30 |

- If no answer comes, or the pattern does not fit, the last value stays and is marked "!".
- **Test in Studio (PROPOSED):** the installer presses **Ask now**, sees the real answer, and marks the number. Studio writes the pattern.
- **Limit:** these codes are not guaranteed on every 4G connection. In a [report about the Quectel EC25](https://forums.quectel.com/t/ec25-to-fall-back-to-wcdma-gsm-when-in-4g-for-ussd-sending-no-volte/54282) they worked only in 2G or 3G. The module and the operator must be tested together before STIx recommends a modem. Some operators offer the balance by SMS instead; Received SMS prepares for it.

### Settings of the Module

`Port`, `DataInterface`, `Apn` and `DataFallback` (use the module when the normal internet fails) come from the existing template. New and PROPOSED is `MaxPerHour`, a limit for SMS and calls, because they cost money.

Two settings of the template change (PROPOSED):

- The **SIM PIN** does not go into the project. It is stored in the security area of the controller.
- The **telephone number** is replaced by `To`, a user or user group. The numbers are stored with the users, so a changed number does not need a new project.

### Driver

PROPOSED: on Linux, the driver uses [ModemManager](https://freedesktop.org/software/ModemManager/api/latest/gdbus-org.freedesktop.ModemManager1.Modem.Modem3gpp.Ussd.html), a separate system service. It can send a code to the operator and returns the answer. A direct connection with modem commands stays possible for simple modules. How a call speaks is open; ringing for a set time is enough for the first version, as in the template.

## 4. How a Push Notification Reaches the Phone

A sleeping phone can be reached only through Apple or Google. The key for this belongs to the publisher of the application and must not be on every controller. So Core Gateway sends the message to STIx Cloud, and STIx Cloud passes it on. Nothing has to be set up in the project. STIx Link is not used, because it stores nothing.

- The controller must be registered. An unregistered controller works only locally.
- If the internet fails, Core keeps the message and tries again for a limited time.
- STIx View keeps a list of the last messages, also when the phone was off.

## 5. Limits and Privacy

- Core limits the number of push messages in each hour. An alarm has its own higher limit.
- The user chooses in STIx View which information and warnings they want to receive. An alarm cannot be switched off without the right for it.
- Telephone numbers are personal data and never in `project.xml`.
- A message can be read on a locked phone. The text must not contain codes or passwords.
- An answer of the operator can contain a telephone number. Diagnostics show it only to a person with the right for telegrams.
- This is not a certified alarm system. It does not replace a fire or burglar alarm that calls a control center.

## 6. Acceptance

- A test event reaches a locked iPhone and Android phone as a push notification.
- Without internet, the module sends the SMS and calls.
- The balance appears as a number and is marked "!" when the operator does not answer.
- A pulled SIM card does not stop the program.
- A thousand events in a minute do not create a thousand messages.

Nothing has been built yet. Only the format was checked, see [Project XML Tree](../02-domains/P01-project-definition/project-xml.md).
