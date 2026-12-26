# STIx Studio — Working With Touch

- **Document status:** CONFIRMED by the owner on 2026-12-26: Studio must be touch friendly, for example on a laptop with a touch screen or on an iPad. The rules below are PROPOSED.
- **Requirement:** FR-059
- **Screens:** shown in the clickable design of Studio, which is maintained separately

## 1. The Rule

**Every function works with a finger alone.** Mouse, pen and keyboard make some things faster, but nothing depends on a right click, a hover or a key.

| Action | Mouse | Finger |
| --- | --- | --- |
| Move the page | Drag the background or use the wheel | Drag with one or two fingers |
| Zoom | Wheel with a key | Two fingers |
| Place a block or signal | Drag | Drag, or touch the item and then the place |
| Connect | Drag from output to input | The same, or touch the output and then the input |
| Commands of an element | Right click | Hold, or a small bar beside the selected element |
| Select several | Frame, or click with a key | A button for selecting several |
| Explanation | Hover | Hold, or the properties |
| Undo | Key | Always visible button |

- Targets are at least 7.5 mm wide, as [Microsoft recommends](https://learn.microsoft.com/en-us/windows/uwp/design/input/guidelines-for-targeting). A port may look smaller, but its touch area is this large.
- Dragging a small port shows a magnified place beside the finger, so the hand does not cover it.
- Deleting and deploying are never started by one accidental touch.
- The panels at the left and right can be closed, so the page keeps enough space on a small screen.

## 2. Which Devices

| Device | What Is Needed | Release |
| --- | --- | --- |
| **Windows laptop with a touch screen** | Studio for Windows with the rules above | MVP, if DPQ-001 includes Windows (PROPOSED) |
| **iPad** | A separate application for iPadOS | After the MVP (PROPOSED) |

The touch rules are part of the screens from the beginning, because changing them later would be expensive. The iPad application is more work than touch alone:

- Studio is a desktop program today. On an iPad, files, windows and the search for controllers work differently.
- The iPad has no normal USB or serial connection to a controller, so it needs the network.
- Qt says that [some application stores may conflict with the LGPL](https://www.qt.io/development/open-source-lgpl-obligations). STIx may need a commercial Qt licence for the App Store. This must be checked before the work starts.

## 3. Acceptance

- One person creates, connects, saves and deploys the example project with a finger only, without a mouse or keyboard. The keyboard on the screen is used for names.
- The same project can be made with only the mouse and keyboard.
