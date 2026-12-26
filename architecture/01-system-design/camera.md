# STIx Automation — Live Video

- **Document status:** CONFIRMED by the owner on 2026-12-26: a CCTV block and an interphone block, built into Core, with live video in the card and in the details. When a project with such a block is loaded, Core asks Core Gateway to create a stream from the camera to STIx View, if it is needed. Live video is "nice to have". Other details are PROPOSED.
- **Requirement:** FR-054
- **Contract:** CT-021 in the [contract register](../02-domains/contracts.md)

## 1. The Idea

An author's script cannot show video. So the camera card is a fixed part of STIx View, and the two blocks are built into Core:

| Block | Offers |
| --- | --- |
| **CCTV** | Live video of one camera |
| **Interphone** | Live video, speech in both directions, the bell, and a command to open the door |

```mermaid
sequenceDiagram
    participant R as Core Runtime
    participant G as Core Gateway
    participant S as Stream service
    participant V as STIx View
    R->>G: Project loaded: these blocks need a camera
    G->>S: Start, with the list of cameras
    V->>G: Open the card or the details
    G->>G: Check the right of the user
    G->>S: Open the stream of this camera
    S-->>V: Live video, through Core Gateway
    V->>G: Card closed
    G->>S: Last viewer left: close the stream
```

- **Only if needed:** without a CCTV or interphone block, the stream service is not started. Without a viewer, no video is taken from the camera.
- Most cameras send a kind of video (RTSP) that a browser cannot open. The stream service changes only its packing, so it needs little computing power.
- The stream service is a separate process that Core Gateway starts, watches and stops. A fault in the video cannot stop Core Gateway (PROPOSED).
- **Video never goes through Core Runtime**, so it cannot delay the program.
- The address and the password of the camera never reach the phone.

## 2. Card and Details

| Place | Shows |
| --- | --- |
| Card | A picture, renewed every few seconds. Live video is a setting of the card |
| Details | Live video, full screen, and a button to save a picture; for an interphone also speech and opening the door |

Live video in every card of a page would load the network and the phone. This is why the card starts with a picture, and at most a few cards are live together. A card that is not visible receives nothing.

The descriptor of the block names the built-in card:

```xml
<View Builtin="Camera" />
```

An interphone uses `Builtin="Interphone"`. Only blocks built into Core may use `Builtin`. The [descriptor schema](../02-domains/P05-libraries-extensibility/descriptor.md) receives this attribute when CT-021 is written.

## 3. In the Project

A camera is a device in the hardware tree. The identities are left out here.

```xml
<Interface Title="Cameras" Type="IpCameras">
    <Protocol Title="IP cameras" Type="Rtsp">
        <Device Title="Front door" Type="Camera">
            <Settings Address="192.168.1.60" Stream="/stream2" />
        </Device>
    </Protocol>
</Interface>
```

The CCTV or interphone block names its camera. The bell of an interphone is a signal of the device.

The user name and password are entered in Studio and kept in the controller's security area.

## 4. Technology

**PROPOSED:** test [go2rtc](https://github.com/AlexxIT/go2rtc) as the stream service. It is one small program for Linux with the MIT licence. It reads RTSP cameras, gives browsers live video and single pictures, and supports speech with some cameras.

- The camera should send H.264, which browsers can show. Another format, such as H.265, may have to be converted, and that needs much more computing power.
- Studio should choose the smaller second stream of the camera for the phone.

The microphone of a browser works only on a page with a trusted certificate (SAQ-002). The phone application does not have this limit.

## 5. From Outside the House

- The picture and the live video use the same private connection as STIx View (F10), and the relay cannot read them.
- Video needs far more traffic than values. Through the relay, live video starts only after a touch and stops after a set time. The cost for STIx must be calculated before the feature is offered.

## 6. Limits

- No recording. A recorder or the camera itself does that better.
- No recognition of faces or number plates.
- The camera may show only what the owner is allowed to film. The installer sets who can see each camera.

## 7. Acceptance

- Two cameras are live in the details on a phone and a computer, with less than one second delay in the house.
- The stream service is stopped by force: automation continues, and the card shows "!".
- A project without a CCTV or interphone block starts no stream service.
- Speech works in both directions with one interphone model, chosen before the test.
- A user without the right for a camera receives no picture, even with a direct request.
- The processor load is measured on the real controller with four cameras.

None of this has been built or tested yet.
