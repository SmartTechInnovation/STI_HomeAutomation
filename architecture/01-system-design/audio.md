# STIx Automation — Multiroom Audio and External Players

- **Document status:** CONFIRMED by the owner on 2026-12-26: the sound comes from a separate audio service, there is one music player block for each room, multiroom audio is the final goal, and external players must be connected. Everything else is PROPOSED.
- **Decision record:** [ADR-014](../04-decisions/ADR-014-separate-audio-service.md)
- **Contract:** CT-019 in the [contract register](../02-domains/contracts.md)
- **Related:** the card and its screen are in [Cards, section 7](../02-domains/P06-visualization-experience/widgets.md)
- **Outside sources** were read on 2026-12-26. Licences and terms need a legal check before a product uses them.

## 1. The Need

A house can have speakers that STIx drives itself, and players that the owner already has, such as Sonos or Denon HEOS. The user wants the same card for both. The installer wants the same block for both.

## 2. The Idea

```mermaid
flowchart LR
    Card[Card in STIx View] --> Block[Music player block<br/>one for each room]
    Logic[Wall button, doorbell, alarm] --> Block
    Block --> Service[Audio service]
    Service --> Own[STIx rooms<br/>played by STIx, in step]
    Service --> Ext[External players<br/>controlled by STIx]
    Own --> S1[Speakers]
    Ext --> S2[Sonos, HEOS and others]
```

The audio service handles two kinds of rooms:

| | STIx Room | External Player |
| --- | --- | --- |
| Who plays the sound | The audio service sends it to amplifiers or small players in the network | The player itself |
| What STIx does | Plays, mixes, keeps rooms in step | Sends commands and reads the state |
| Where the music comes from | Radio, files, line-in, and services with a contract | Whatever is set up in the player's own app |
| Rooms play in step | Yes, among STIx rooms | Yes, among players of the same system, done by that system |

A **connector** is the part of the service that knows one system, for example HEOS. A new system means a new connector. The block, the card and the project stay the same.

## 3. What the Block Can Ask

| Command | STIx Room | External Player |
| --- | --- | --- |
| Play, pause, next, previous, volume, mute | Yes | Yes |
| Song, artist, cover, state | Yes | If the system reports it |
| Favorites, playlists, search | Yes | If the system offers it |
| Play an address, such as a radio station | Yes | If the system offers it |
| Join and leave a group | With other STIx rooms | With players of the same system |
| Doorbell, alarm, spoken message with its own volume, then the music continues | Yes | If the system offers it; must be tested for each one |

Each connector tells the block what it can do. The card hides what is not available, so a button never does nothing.

## 4. Groups

Rooms play in step only if they share one way of sending the sound. This is also how other products work: [Music Assistant](https://music-assistant.io/faq/groups/?h=sync) lets a DLNA speaker and a Sonos speaker play the same music, but "not … in sync".

- STIx offers only rooms that can play together in step.
- A STIx room and an external player are not put in one group. In one open space this would sound like an echo.
- An external player with a line input can still join: it is connected by cable to the output of a STIx room. Its delay must be measured first.

## 5. External Players

| System | Control | What Its Owner Allows | Conclusion |
| --- | --- | --- | --- |
| **Denon and Marantz HEOS** | In the house, by a [published protocol](https://cdn.hackaday.io/files/1869467998297664/HEOS_CLI_ProtocolSpecification.pdf): groups, volume, browse, search, play an address, events | "Solely intended for professional use", without support | Best first connector |
| **WiiM** | In the house, by a [published interface](https://www.wiimhome.com/pdf/HTTP%20API%20for%20WiiM%20Products.pdf): play an address, volume, state, presets | No terms stated. It has no command to make a group | Good second connector; groups are made in the WiiM app |
| **UPnP/DLNA** | In the house, by an [open standard](https://openconnectivity.org/wp-content/uploads/2015/11/UPnP-av-MediaRenderer-v1-Device.pdf) | Open standard | One connector for many brands, with basic functions and no groups |
| **Sonos** | Through the [Sonos cloud](https://docs.sonos.com/reference/about-control-api): groups, volume, favorites, playlists, short sounds | [Terms](https://docs.sonos.com/docs/terms-of-service): an app or product may use the cloud interface; commercial use may need a further licence. Control inside the house needs a separate agreement. Sonos does not license UPnP control | Possible, but it stops without internet. Ask Sonos for the local agreement early |
| **AirPlay** | Apple devices send to a STIx room | AirPlay audio is part of [Apple's MFi program](https://mfi.apple.com/faqs) | Only after joining the program |
| **Spotify Connect** | The Spotify app sends to a STIx room | [Only for approved organizations](https://developer.spotify.com/documentation/commercial-hardware) | Only after an agreement |

An external player that already has Spotify or AirPlay keeps it. The user starts music in the usual app, and the STIx card shows the song and controls the volume, as far as the system reports it. This gives Spotify in the house without a STIx agreement with Spotify.

## 6. STIx Rooms

The service sends each piece of sound with the time at which it must be played. Every room follows the same clock and corrects small differences.

| Way | For | Against |
| --- | --- | --- |
| **[Snapcast](https://github.com/badaix/snapcast)** as a separate program | Works today on Linux; its authors state a deviation typically below 0.2 ms; it can be controlled by other programs; it also runs on small ESP32 players | GPL 3 licence: it must stay a separate program, and its duties need a legal check |
| **[Sendspin](https://github.com/Sendspin/spec)** | Open and free to implement, with sound, cover and control in one protocol | Very new: called ["very much a tech preview"](https://www.home-assistant.io/blog/2025/12/17/music-assistant-2-7) in December 2025 |
| **Own protocol** | Full control | The most work, and hard to make reliable on Wi-Fi |
| **[Music Assistant](https://github.com/music-assistant/server)** as the whole service | Many systems and groups are ready; Apache 2.0 licence | A large Python program, supported only as a container or Home Assistant app. Its built-in access to music services is licensed only for its own official builds |

**PROPOSED:** build a prototype with Snapcast, measure it with two rooms, and decide after that. Keep Sendspin in view. Our service hides the choice, so it can change later.

## 7. Where It Runs

- The audio service is a separate process. It runs on the main controller or on its own small computer.
- With external players only, it sends commands and needs little power. The main controller is enough.
- With STIx rooms, the number of rooms for one controller must be measured. A larger house gets a separate audio computer.
- The block reaches the service through Core Runtime. Its calls never hold up other blocks, because the block has its own thread.

## 8. In the Project

The existing tree is enough: the service is an interface, the system is a protocol, and the room is a device. The identities are left out here.

```xml
<Interface Title="Audio" Type="AudioService">
    <Protocol Title="STIx rooms" Type="StixAudio">
        <Device Title="Kitchen" Type="AudioRoom">
            <Settings Output="hw:1" MaxVolume="80" />
        </Device>
    </Protocol>
    <Protocol Title="HEOS" Type="Heos">
        <Device Title="Living room" Type="AudioRoom">
            <Settings Address="192.168.1.40" />
        </Device>
    </Protocol>
</Interface>
```

Studio finds external players by a scan. The music player block names its device. If the owner replaces a HEOS player with a STIx room, the installer selects another device, and the program stays the same.

## 9. If Something Fails

| Failure | Result |
| --- | --- |
| The audio service stops | The music of the STIx rooms stops. External players may continue, but cannot be controlled. Automation continues, and the cards show "!" |
| An external player is off | Its card shows the last state with "!". Other rooms continue |
| A room loses the network | It stops, and joins its group again when it returns |
| No internet | Files, line-in and local control continue. Radio, music services and Sonos cloud control stop |

**A fire alarm must not depend on this service.** Sound here is an addition to a certified alarm system, never a replacement.

## 10. Security

- Logins for music services and players are kept in the controller's security area, not in the project.
- The service accepts commands only from Core.
- Covers and lists reach STIx View through Core Gateway, so a card does not contact a player or a music service directly.

## 11. Order of Work

1. **External players:** the audio service, the music player block and card, and the HEOS connector. This brings a useful result without building a sound system.
2. **More external players:** WiiM, UPnP/DLNA, and Sonos when its terms are clear.
3. **STIx rooms:** prototype and measurement with two rooms, then radio, files, doorbell and spoken messages.
4. **Multiroom:** groups of STIx rooms, chosen in the card.
5. **Agreements:** AirPlay and Spotify Connect.

All of this comes after the MVP. The contract CT-019 is written for both kinds of rooms from the beginning, so step 3 does not change the block.

## 12. Open Questions

- **AUQ-001:** which external players come first? HEOS is proposed for technical reasons. The brands that the installers really use matter more.
- **AUQ-002:** does STIx make its own audio hardware, or only software for existing computers and amplifiers?
- **AUQ-003:** may other authors write connectors as packages? They would run in the audio service, not in Core Runtime.

## 13. Acceptance

- One block and one card control a HEOS player and a STIx room without a change in the program.
- Two STIx rooms play without an audible echo for 24 hours. The deviation is measured.
- Music and a doorbell sound do not change the measured reaction time of the automation.
- The service is stopped by force: automation continues, and the cards show "!".

None of this has been built or tested yet.
