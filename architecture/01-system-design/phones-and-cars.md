# STIx Automation — Phones and Cars

- **Document status:** CONFIRMED by the owner on 2026-12-26: STIx View must work with Android Auto and CarPlay, offer phone widgets and shortcuts for buttons and commands, and be usable in automations made with SmartThings, Google or Apple. Android and iOS get their own applications, installed on the phone, which work like STIx View in the browser. The technology may change if the result is the same. The way described here is PROPOSED.
- **Requirements:** FR-055, FR-056, FR-057
- **Decision record:** [ADR-016](../04-decisions/ADR-016-one-list-of-quick-actions.md)
- **Contract:** CT-022 in the [contract register](../02-domains/contracts.md)
- **Outside sources** were read on 2026-12-26. Apple, Google and Samsung can change their rules.

## 1. The Idea: Quick Actions

Widgets, shortcuts, cars and voice cannot show an author's card. Each system draws its own simple buttons. So STIx offers all of them the same short list, called **quick actions**:

> Front gate · closed · Open, Close

A quick action has a name, an icon, a state, and one or two commands that the block already has. Everything else is built from this list.

```mermaid
flowchart LR
    Block[Blocks with commands] --> List[Quick actions<br/>in Core Gateway]
    List --> App[STIx View<br/>on Android and iOS]
    App --> W[Widgets and shortcuts]
    App --> A[Phone automations]
    App --> C[CarPlay and Android Auto]
    List --> M[Matter bridge<br/>on the controller]
    M --> H[Apple Home, Google Home,<br/>SmartThings]
```

- The author marks which commands of the block are suitable, for example `Quick="true"` on `<Command Name="Open" …/>`.
- The user chooses their own actions in STIx View. The list shows only what this user may control.
- Core checks the right again at every command, exactly as for a touch in STIx View.

## 2. Widgets and Shortcuts

| Place | iPhone | Android |
| --- | --- | --- |
| Widget on the screen, with state and buttons | Yes | Yes |
| Button in the quick settings of the phone | Yes, as a control | Yes, as a tile |
| Shortcut on the screen for one command | Yes | Yes, [without a limit](https://developer.android.com/preview/shortcuts.html) for the ones that the user pins |
| Voice | Siri | Through Google Home, see Section 3 |

On the iPhone, one description of the actions ([App Intents](https://developer.apple.com/documentation/appintents.md)) serves Siri, Shortcuts, widgets, controls and the Action button.

**Limit:** the phone decides how often a widget is renewed. A widget is not a live display. It shows the time of its last value, and gets a new one after a command. If the value is old, it shows "!".

## 3. Automations

There are two ways, and both are useful:

| | Actions of the STIx Application | Matter Bridge on the Controller |
| --- | --- | --- |
| Works with | Shortcuts on the iPhone | Apple Home, Google Home and SmartThings |
| Example | "When I arrive home, open the gate" | "When the Samsung TV starts, dim the STIx lamp" |
| What the other system sees | Commands with names | STIx lamps, blinds and sensors as ordinary devices |
| Needs in the house | Nothing | Usually a hub of that system. [Google requires one](https://support.google.com/googlehome/answer/13127223); [Apple recommends one](https://support.apple.com/en-us/HT213441) |
| Needs from STIx | The native application | A certified product |

**Matter** is a common standard for smart homes, and works inside the house. One bridge serves all three systems, so STIx does not need a separate connection for each. Apple names bridges among the supported devices, and [SmartThings](https://blog.smartthings.com/matter/unlocking-seamless-connectivity-smartthings-offers-support-for-third-party-matter-bridges/) adds all devices of a bridge.

- The bridge is a separate process and uses only quick actions and chosen values. The installer decides what it shows. By default it shows nothing.
- The [official Matter software](https://github.com/project-chip/connectedhomeip) is in C++, has the Apache 2.0 licence and is built for Linux on ARM.
- To sell it, STIx must certify it. Members who can certify pay from [7,500 US dollars a year, plus from 3,000 for each product](https://csa-iot.org/become-member/). Test laboratories cost extra.

Android has no own application like Shortcuts. The way there is Google Home or SmartThings through Matter. Whether Samsung's Modes and Routines can start a STIx shortcut directly must be tried on a phone.

## 4. Cars

| | Android Auto | CarPlay |
| --- | --- | --- |
| Smart home applications | Have their [own category](https://developer.android.com/training/cars/apps/iot): garage door, lights, security | **No such category.** The nearest is "driving task" |
| Allowed while driving | State, one-touch on and off or open and close, start a scene, and notifications about events ([rules](https://developer.android.com/docs/quality-guidelines/car-app-quality.md)) | [Tasks that help with the drive](https://Developer.apple.com/carplay/documentation/CarPlay-App-Programming-Guide.pdf). "Use cases outside of the vehicle environment are not permitted" |
| Not allowed | Setup, changing scenes, exact values such as temperature or brightness | Video, own design, setup |
| Permission | Google checks the application in the store | Apple must first grant a permission |

**CarPlay is a risk, but has a second way.** Apple decides whether the gate and the garage door count as a driving task. Loxone offers one-button gate opening in [CarPlay and Android Auto](https://www.loxone.com/int/blog/config-app-17/), so it is possible for a similar product. Independently of this, since iOS 26 CarPlay shows small widgets of an iPhone application, even if it is not a CarPlay application.

In the car, the first screen shows at most 6 actions, chosen before on the phone. Gate and garage door come first. An author's card is never shown in the car.

## 5. Safety

- **Doors, gates and alarm** need the unlocked phone when started from a widget, a shortcut or by voice. The installer can require this for other actions too.
- Such actions are not offered to Matter by default. Another company's account could otherwise open the house.
- A command must arrive within a few seconds or it is cancelled. A gate must not open ten minutes later, when the phone has a connection again.
- The result comes from Core. "Open" is shown only after the gate reports it.
- A lost phone is removed in STIx View or Studio, and all its actions stop at once.
- Moving gates need their own safety devices, such as light barriers, whoever sends the command.

## 6. The Phone Applications

**CONFIRMED by the owner, 2026-12-26:** Android and iOS have their own installed applications. They work like STIx View in the browser. The technology can change, but the result must be the same.

**PROPOSED:** one set of screens for all three.

| Part | Browser | Android and iOS |
| --- | --- | --- |
| Pages, cards, details, login, live values | The same screens | The same screens, stored inside the application |
| Widgets, shortcuts, automations, car, push notifications | Not possible, or only partly | Small parts written with the tools of Apple and Google |
| Finding the controller, storing the login | The browser | The application |

- Both use the same UI protocol (CT-009), so a card of an author looks and works the same everywhere.
- The screens are inside the application and not loaded from the controller. The application therefore opens without a connection and then shows that it is not connected.
- If the shared screens are too slow on a phone, they can be replaced by native ones. The protocol, the cards and Core stay the same.

**Two rules of the [App Store](https://developer.apple.com/app-store/review/guidelines/) must be checked early:**

- An application must offer more than "a repackaged website" (4.2). Widgets, notifications and the car are such additions.
- An application may not download code that changes its functions (2.5.2). The cards of authors are pictures with small scripts that come from the controller. Apple has rules for small JavaScript programs (4.7), but whether our cards fit them is **not certain**. A test application should be sent to Apple before many cards exist.

Away from home, a command uses the private remote connection (F10). It must open fast enough: Android Auto allows two seconds until a button reacts.

## 7. Order of Work

1. Native application with quick actions, notifications, widgets and shortcuts.
2. Shortcuts and Siri on the iPhone. Android Auto.
3. Ask Apple for the CarPlay permission, **as early as possible**, because the answer is outside our control.
4. Matter bridge: first a test with uncertified software in our own house, then membership and certification.

## 8. Open Questions

- **PHQ-001:** may the Matter bridge cost be planned (membership, certification, laboratory)? It is needed only before selling, not for a prototype.
- **PHQ-002:** which kinds of blocks go through the bridge first? PROPOSED: lamps, blinds, temperature and motion sensors.

## 9. Acceptance

- One action, marked once, appears in a widget, a shortcut, an iPhone automation and the car.
- A user without the right for the gate finds it in none of these places.
- With no connection, the command fails visibly and is not carried out later.
- A STIx lamp is switched from Apple Home, Google Home and SmartThings, and all show the same state.

None of this has been built or tested yet.
