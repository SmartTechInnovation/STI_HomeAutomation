# STIx Studio — Problems, Debug Console, Terminal and Block Logs

- **Document status:** CONFIRMED by the owner on 2026-12-26: the bottom part of Studio has tabs as in Visual Studio Code: **Problems**, **Debug Console** with the output of Core, and **Terminal**. The **Diagnose** tab also shows the log of each block instance. The buffer for this data is on the installer's computer, not on the controller; the controller only sends the data. Details marked PROPOSED can still change.
- **Requirements:** FR-007, FR-022, FR-023, FR-060, FR-061, FR-062
- **Contracts:** CT-013 for faults, the console and block logs; CT-004 for messages written by a block; the terminal uses SSH
- **Screens:** shown in the clickable design of Studio, which is maintained separately

## 1. What Is Where

| Place | Shows | Needs a Controller |
| --- | --- | --- |
| **Problems** | What is wrong in the project, and faults that the controller reports | No; faults need a connection |
| **Debug Console** | The output of Core | Yes |
| **Terminal** | The command line of the controller | Yes, on the local network |
| **Diagnose tab: block log** | What one block instance did, step by step | Yes; a saved log can be read without it |

```mermaid
flowchart LR
    subgraph Controller
        RT[Core Runtime] -->|sends at once| GW[Core Gateway]
        SH[SSH service]
    end
    subgraph Computer[Computer of the installer]
        BUF[(Buffer)] --> DC[Debug Console]
        BUF --> BL[Block logs in Diagnose]
        T[Terminal]
    end
    GW -->|protected session| BUF
    SH -->|local network only| T
```

## 2. Problems

- It joins the errors and warnings of the project check with the faults of the connected controller. Each line says where it comes from (PROPOSED).
- Touching a line opens the block, connection or device.
- A number on the tab shows how many errors there are, also when the panel is closed (PROPOSED).

## 3. Block Logs in the Diagnose Tab

Each block **instance** has its own log. Two And blocks on one page have two logs, because each has its own `IUuid`.

| Time | Event | Example |
| --- | --- | --- |
| 21:04:10.120 | Input changed | `I1` = true, from "Wall button" |
| 21:04:10.120 | Output changed | `O` = true |
| 21:04:12.500 | Message of the block's author | "Waiting for the end position" |
| 21:04:42.500 | Warning | "The gate did not reach its end position" |

**Where the data is kept (CONFIRMED):** Core sends the events and forgets them. Studio writes them to a buffer on the installer's computer. So a long search for a fault uses neither the memory nor the storage of the controller.

This has one consequence: **what happens while Studio is not connected is not in the block log.** For values over a long time there is [Saved History](../../01-system-design/history.md) after the MVP.

Details (PROPOSED):

- The installer chooses the blocks to follow: one block, several, or a page. Core sends only their events. Blocks that nobody follows cost almost nothing.
- Every event has a time from the controller and a number that counts up. If the connection is too slow, events are skipped, and the log shows how many are missing. Core never waits for Studio ([NFR-008](../../00-product/vision-and-requirements.md)).
- The buffer has a size limit in the settings of Studio, at first 200 MB for each project. The oldest events are removed first.
- The log can be filtered, paused, cleared and saved to a file. All this happens only on the computer.
- Two blocks can be shown in one common list, to see which one reacted first.
- After the end of the session, Studio asks Core to stop sending. If Studio disappears, Core stops by itself.

## 4. Debug Console

It shows the output of the Core application: start and stop, loading of the project, packages, drivers, protocols and errors. It uses the same buffer on the computer.

- Each message has a time, a level (Error, Warning, Info, Debug), its source and a text. Touching a line opens the block or device, if it has one.
- **One console for Core.** Core consists of two programs, Core Runtime and Core Gateway ([ADR-007](../../04-decisions/ADR-007-two-core-processes.md)). PROPOSED: each line names its program, and a filter shows only one of them.
- The Debug level is turned on by the installer and ends with the session (PROPOSED).
- If Core Runtime crashes, Core Gateway still sends the last cause. For this case only, Core keeps a small error log on the controller, with a size limit (PROPOSED). Without it, nobody could find a fault that happened at night.
- Passwords, keys and telephone numbers are removed before a message is sent.

## 5. Terminal (PROPOSED Details)

The terminal is a real command line over SSH, as in Visual Studio Code.

**It extends an earlier rule.** Until now SSH was only for the first installation and updates ([ADR-006](../../04-decisions/ADR-006-local-user-administration-and-ssh.md)). The owner's request adds a second use. These parts of the rule stay:

| Rule | Reason |
| --- | --- |
| Only on the local network, never through STIx Link | A command line gives full control over the controller. It must not become a door from the internet |
| The SSH password is asked for and never saved | It is the key to the whole controller |
| It uses the SSH account, not the STIx account | A STIx user gets no access to the operating system |
| Studio shows the fingerprint of the controller at the first connection and warns if it changes | Protection against a false controller |

- If SSH is turned off on the controller, the tab says so and explains how to turn it on.
- Changes made in the terminal are outside STIx. The next Core update can replace changed files.
- Problems, the console and block logs use the normal protected session, so they later also work from outside the building.

## 6. Acceptance

- Each error in the project is listed, and touching it opens the right element.
- Two instances of the same block have separate logs, in the right order.
- One hour of block logs changes neither the storage of the controller nor its memory use, apart from a small fixed amount for sending.
- A Studio that stops reading does not change the execution time of the program, and the log shows the gap.
- After Core Runtime is stopped by force, the console shows the cause.
- The terminal opens on the local network and is not offered through a remote connection.
- A search through the console, block logs and saved files finds no password.

Nothing has been built yet.
