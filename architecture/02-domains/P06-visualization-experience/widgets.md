# Cards

- **Document status:** the strategy is CONFIRMED by the owner, 2026-12-26 (DEC-007). Parts marked PROPOSED are details that still need review.
- **Decision record:** [ADR-013](../../04-decisions/ADR-013-cards-as-picture-and-script.md)
- **Contract:** CT-010 in the [contract register](../contracts.md)
- **Requirements:** FR-018, FR-019, FR-021, NFR-012
- **Partner of:** [Descriptor](../P05-libraries-extensibility/descriptor.md)
- **Files beside this document, in `example/`:** the cards of a Switch, a gauge and a gate, `Cards.descriptor.xml` (their blocks), `check_card.py` (rule check)

A card is what a person sees and touches for one block in STIx View. The Vision calls it a widget.

## 1. The Strategy

**A card is two files:**

| File | What It Is | Who Makes It |
| --- | --- | --- |
| `Gate.svg` | The picture. Every part that moves or changes has a name (`id`). | Drawn in Figma, Inkscape or another drawing program |
| `Gate.js` | The script. It says how the named parts follow the values of the block, and which command a touch sends. | Written by the author of the block |

The descriptor of the block names both files:

```xml
<Block Type="Gate" Title="Gate" …>
    <Output ShortName="Position" Title="Position" DataType="Float" Unit="%" />
    <Output ShortName="State" Title="State" DataType="String" />
    <Command Name="Open" Title="Open" DataType="Void" />
    <Command Name="Stop" Title="Stop" DataType="Void" />
    <Command Name="Close" Title="Close" DataType="Void" />
    <View Picture="Gate.svg" Script="Gate.js" />
</Block>
```

STIx's own cards are made in the same way as those of every other author (PROPOSED).

```mermaid
flowchart LR
    Block[Block in Core] -->|values| View[STIx View]
    View -->|values| Script[Script]
    Script -->|what to change| View
    View -->|changes the named parts| Picture[Picture]
    Picture -->|touch| View
    View -->|name of the part| Script
    Script -->|command| View
    View -->|command, after the right is checked in Core| Block
```

The script never touches the page. It only asks STIx View to change a part of its own picture.

## 2. The Script

A shorter form of the gate from `example/`:

```javascript
function update(block, part) {
  const moving = block.State == "Opening" || block.State == "Closing";

  part.gate.move(1.7 * block.Position, 0);
  part.lamp.blink(moving);
  part.state.text(block.State);
}

function tap(name, block) {
  if (name == "open")  return "Open";
  if (name == "stop")  return "Stop";
  if (name == "close") return "Close";
}
```

| Function | When It Runs | What It Does |
| --- | --- | --- |
| `update(block, part)` | At the start and after every change of a value | Changes the parts |
| `tap(name, block)` | When a person touches a named part | Returns the name of a command, or nothing |

- `block` holds the ports by `ShortName` and the settings by `Name`, so these names must be different inside one block.
- A script cannot write to a port. It sends a command, and the block decides. The block also keeps the value if it is marked with `Retain`.
- The picture moves when the block confirms the new state, not at the touch. It therefore always shows the real state.

**What a script can do with a part, version 1 (PROPOSED):**

| Action | Result |
| --- | --- |
| `move(x, y)` | Moves the part from its place in the picture |
| `rotate(angle, x, y)` | Turns the part around a point |
| `progress(percent)` | Shows only the first part of a line, for a gauge arc or a level |
| `color(value)`, `text(value)` | Changes the color or the text |
| `show(yes)`, `dim(yes)`, `blink(yes)` | Shows, dims or blinks the part |
| `line(x1, y1, x2, y2)`, `label(x, y, text)`, `clear()` | Draws new lines and texts inside the part, such as the scale of a gauge |

STIx offers its colors to pictures and scripts, so that a card fits the light and the dark theme: `var(--text)`, `var(--soft)`, `var(--line)`, `var(--button)`, `var(--accent)` and `var(--alarm)` (names PROPOSED).

## 3. What STIx View Does for the Author

- It moves parts smoothly between two values.
- It shows "!" when a value is not valid. The card keeps the last picture.
- It makes touchable parts usable with a keyboard and a screen reader.
- It stops a script that takes too long. The other cards continue.

## 4. Safety

| Rule | Status |
| --- | --- |
| A script sees only its own block, and has no page, network, storage or login | PROPOSED |
| A command is sent only after a touch by a person. A card can never open a door by itself. | PROPOSED |
| Core checks the right of the user for every command | CONFIRMED, FR-020 and NFR-006 |
| A picture may only draw. Scripts, links, styles, animations and other files inside it are refused. | PROPOSED |
| A script that fails or takes too long is stopped and reported in diagnostics, with its line | PROPOSED |

Some drawing programs add styles to the file. Studio should turn them into plain attributes when the author adds the picture, instead of only refusing the file.

**Where the script runs (PROPOSED):** in QuickJS, a small JavaScript engine in C with a free license and its own limits for time and memory ([QuickJS](https://bellard.org/quickjs/quickjs.html)). In the browser it runs as WebAssembly in a background thread. The later Android and iOS applications can include the same engine, so a card behaves the same everywhere. Authors do not notice this choice.

## 5. What a Card Cannot Do

- Video, 3D, maps and ready web pages are not possible. Live video has its own [camera block with a card built into STIx View](../../01-system-design/camera.md).
- **Not designed yet:** dragging a part of the author's own picture. A ready slider is proposed in Section 7.

## 6. The Details Screen

The owner confirmed this way of drawing on 2026-12-26. The names of the elements and the saving of history are PROPOSED.

Touching a card outside its named buttons opens a screen with more details. **It needs no new file:** the same script gets a third function, `details`. It lists what the screen shows, from top to bottom, and STIx View draws it.

```javascript
function details(page, block) {
  page.periods("Day", "Week", "Month", "Year", "All");
  page.picture();
  page.total("Meter", "Day");
  page.total("Meter", "Month");
  page.chart("Gas used", "bars", "Meter");
  page.chart("Water temperature", "line", "Supply", "Return");
  page.chart("Burner", "state", "Burner");
  page.row("Meter reading", "Meter");
  page.button("Heat water now", "Boost");
}
```

| Element | What It Shows |
| --- | --- |
| `periods(…)` | Buttons for the period, with a date and arrows. All charts follow them. |
| `picture()` | The picture of the card, with live values |
| `picture(file, function)` | A drawing of the author, such as a round chart |
| `total(value, period)` | The amount in the day, month or year of the chosen date |
| `chart(title, "line" or "area", values…)` | One or more curves with the same unit |
| `chart(title, "bars", value)` | Amounts for each hour, day, month or year |
| `chart(title, "state", value)` | When something was on; for longer periods, the hours on |
| `row(title, value)`, `heading(text)` | A live value in a line, and a title above a group |
| `button(title, command)` | Sends a command of the block |

An author can use several charts of different kinds. Units, colors, touch, dates and languages come from STIx View, so the charts of all blocks look and work in the same way. Without `details`, the card does not open.

**Own charts.** The four kinds of `chart` are ready charts from STIx View, not a limit. For any other chart, the author draws one more picture and moves its parts with a function in the same script. This example shows a round chart:

```javascript
page.picture("Round.svg", round);          // inside details

function round(part, history) {
  const heating = history.total("Heating");
  const water = history.total("Water");
  const percent = 100 * heating / (heating + water);

  part.heating.progress(percent);
  part.water.rotate(3.6 * percent, 86, 85);
  part.water.progress(100 - percent);
}
```

`history.total(name)` gives the amount in the chosen period, and `history.values(name)` gives the single values for lines and bars. The function runs again when the person chooses another period. An own chart does not get the touch, the table and the units of a ready chart, so the author has to show these values in the picture.

**History.** A chart needs saved values. The author marks them in the descriptor, and only they are saved and can be on a chart:

| Mark on the Output | What Core Saves | Use For |
| --- | --- | --- |
| `History="Average"` | The average of each short interval | Temperature, power |
| `History="Counter"` | How much the counter grew in each interval | Energy, water, gas |
| `History="State"` | The time of every change | On and off |

**Saving (CONFIRMED by the owner, 2026-12-26):** a block that wants to save data gets its own SQLite database, see [Saved History](../../01-system-design/history.md) (FR-051). A power cut can lose the records since the last write.

A working demo exists with simulated values: periods, dates, all four kinds of charts and an own round chart. Mistakes such as two units in one chart are reported.

## 7. Photos, Lists and Values (PROPOSED)

A music player shows what a drawing alone cannot do: the cover is a photo from the internet, and a person must search and choose. The strategy stays the same, a picture and a script. These elements are added:

| Element | What It Does |
| --- | --- |
| `part.cover.photo(block.Cover)` | Shows a photo in an `<image>` with a name in the picture |
| `part.song.text(value, width)` | Cuts a long text with "…" |
| `page.photo(value)` | A large photo |
| `page.slider(title, value, command)` | Sends a command with a number, also for a dimmer or blinds |
| `page.list(list, command, of)` | A list with photo, title and text. A touch sends the command with the `Id` of the line. |
| `page.list(list, function)` | A touch opens one more screen, such as the songs of a playlist |
| `page.search(text, list, command)` | A search field, answered with a list |

```javascript
function details(page, block) {
  page.photo("Cover");
  page.picture();
  page.slider("Volume", "Volume", "SetVolume");
  page.search("Search for a song", "Search", "PlaySong");
  page.list("Playlists", playlist);
}

function playlist(page, block, chosen) {
  page.heading(chosen.Title);
  page.list("Songs", "PlaySong", chosen.Id);
}
```

The descriptor gets one new data type and one new element:

```xml
<Output ShortName="Cover" Title="Cover" DataType="Image" />
<Command Name="PlaySong" Title="Play a song" DataType="String" />
<List Name="Songs" Title="Songs of a playlist" Of="String" />
```

- **The block talks to the music service, never the card.** It signs in, asks for songs and covers, and sends the commands. It waits for the internet, so its author gives it an own thread. The login is in the Secret Store.
- **A photo comes through Core.** The block loads it, and STIx View gets it from Core Gateway, with a limit for the size. The script gets only a mark for the photo, not its content, so photos also work on a phone without a way to the internet.
- **A list is not an output.** STIx View asks for it, and Core answers only this person. Two people can therefore look for music at the same time. Long lists are sent in pages.
- Core checks a value that comes with a command against the descriptor, before the block gets it.

**Spotify has its own rules**, read on 2026-12-26. They limit what an author may offer, not what STIx can do:

| Rule | Source |
| --- | --- |
| Playback can be controlled only for people with Spotify Premium | [Web API](https://developer.spotify.com/documentation/web-api/reference/start-a-users-playback) |
| Personal access can be shared with up to 5 users | [Personal access](https://developer.spotify.com/personal) |
| Applications that play music may not be commercial, and Spotify may not be played publicly in a business | [Developer policy](https://developer.spotify.com/policy) |
| A cover must not be cropped or covered, and must link back to Spotify | [Design guidelines](https://developer.spotify.com/personal/documentation/design) |

A paid Spotify package in the Marketplace, or music in a hotel lobby, therefore needs an agreement with Spotify first. The same card works for any other player that a block can control. A demo with invented songs works; it has no sound and no connection to Spotify.

### Comparison With the Loxone Audio Player

Read on 2026-12-26 in Loxone's documentation of the [Audio Player](https://www.loxone.com/enus/kb/audio-player/), the [Audioserver](https://www.loxone.com/enus/kb/audioserver/) and the [Structure File](https://www.loxone.com/wp-content/uploads/datasheets/StructureFile.pdf).

**Loxone uses two devices.** The block runs in the Miniserver and handles logic: play, volume, favorite, doorbell, alarm. The Audioserver plays the sound and knows songs, playlists and services. The app connects directly to the Audioserver, and through a proxy in the Miniserver when it is remote. The interface for browsing music and services is not public.

| Loxone Function | With STIx Cards |
| --- | --- |
| Play, pause, next, previous, volume, start volume, limits | Yes: ports, settings and commands of the block |
| Cover, song, favorites, playlists, library, web radio, search | Yes, with the photo, list and search of this section |
| Doorbell, alarm, fire alarm and alarm clock louder than the music | Yes: inputs of the block; the card does not matter |
| Text that is spoken | Yes for an input of the block. In the card, it needs a text field, which works like the search field. |
| Rooms played together (dynamic groups) | **Missing:** a list where a person chooses several lines, and a block that works with other players |
| Add, rename and sort favorites | **Missing:** actions on a line of a list, such as move and remove |
| Speaking an announcement into the phone | **Missing:** the microphone must be an element of STIx View. A script never gets it. |
| Playing the sound, AirPlay, Spotify Connect, Bluetooth | **Not a matter of cards:** it needs an audio service |

Proposed for the missing elements: `page.choose(list, command)` for several lines, `page.edit(list, …)` for sorting and removing, `page.input(text, command)` for a text, and `page.talk(command)` for the microphone.

**The audio service.** The sound is made by a separate service, not by Core Runtime (CONFIRMED by the owner, 2026-12-26), because decoding and speakers must not delay automation. How the block uses it is PROPOSED:

```mermaid
flowchart LR
    Card[Card in STIx View] -->|command| Block[Music player block]
    Block -->|play, volume, search| Service[Audio service]
    Service -->|song, cover, lists, state| Block
    Block -->|values and lists| Card
    Button[Wall button, doorbell, alarm] --> Block
    Service -->|sound| Speakers[Speakers]
```

- The card talks only to its block, and the sound never goes through the block.
- The block holds the logic of one room. The service signs in to the music services, plays, and joins rooms together.
- The service is one device in the hardware tree of the project, with its rooms below it. Each music player block names the room that it controls.
- The block has its own thread, because it waits for the service.
- If the service stops, only the music stops. The automation continues, and the card shows "!".

The service plays STIx rooms itself and also controls external players, with the same commands for both. The design is in [Multiroom Audio](../../01-system-design/audio.md).

## 8. What Was Tested

**Demo page**, 2026-12-26, with a switch, a gauge and a gate that run from their two files, in Chrome on a computer, in light, dark and phone size:

| Test | Result |
| --- | --- |
| Switch on and off, gate opens, stops, closes | Passed, by touch and by keyboard |
| Gauge above its limit, with a changed scale | Color and scale follow |
| Value not valid | Last picture with "!" |
| Endless loop in a script | Stopped; the other cards continued |
| Wrong part name, syntax error | Reported with the name or the line |

The demo ran the scripts in a background thread of the browser, not in QuickJS. An earlier prototype tested QuickJS in Chrome with a similar script: start in 17 ms, about 250 KB to download once, and an endless loop stopped after 21 ms.

**Checker:** the three example cards pass, and 15 mistakes, such as a wrong part name, an unknown command or a script inside a picture, are found.

**Not tested:** Safari, Firefox, real phones, a real block in Core, and pictures exported from Figma or Inkscape.

## 9. Making a Card

1. The author draws the picture, names the parts and saves it as SVG.
2. The author writes `update`, and `tap` if the card can be touched.
3. Studio shows the card with simulated values: normal, not valid, every limit, light and dark (PROPOSED).
4. Studio runs the same checks as `check_card.py` (PROPOSED).
5. Both files are part of the package of the block. After a new package version, STIx View loads the new card without an update of the application (FR-019).

For a block without a card, STIx View shows its outputs in a simple standard form (PROPOSED).

## 10. Alternatives

| Alternative | Why Not |
| --- | --- |
| A web page in a closed frame (`iframe`) for each card | Refused by the owner. Native applications would need a browser for each card. |
| An XML card with ready elements, plus picture and script | Refused by the owner. A third file and one more format to learn. |
| JavaScript directly in the page | A card could read the login and control every block |
| Qt/QML | No protection against the code of others, and a much larger web page |
