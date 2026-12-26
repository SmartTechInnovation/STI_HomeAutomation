# STIx Automation — Retention Strategy

- **Document status:** the need, the two levels and saving at every change are CONFIRMED by the owner (2026-12-25 and 2026-12-26); the limit for NVM is CONFIRMED (2026-12-26); the technology is PROPOSED
- **Requirements:** FR-046, FR-013, NFR-011
- **Related documents:** [Data Architecture](data-architecture.md), [ADR-010](../04-decisions/ADR-010-two-levels-of-retention.md)
- **Purpose:** keep the right values after a restart or a power cut without wearing out the controller's storage

## 1. What the Owner Decided

1. A block marked to retain its value returns to its previous state after a restart. Any other block starts fresh.
2. Most restarts happen while the controller stays powered, so their values can be kept in memory outside Core Runtime.
3. Some values, such as user settings, must also survive a power cut.
4. Non-volatile memory must not be overused.
5. A retained value is saved to RAM or NVM **at every change**. By default, nothing is saved (2026-12-26).
6. The block keeps the value, not the variable. A user setting is a Switch or a special block with a card in STIx View (2026-12-26).

Redis was named as an example of memory outside Core Runtime, not as a fixed choice.

## 2. Two Levels

A restart and a power cut are different events, so a block gets one of these levels in Studio:

| Level | Core Runtime Restarts | Controller Loses Power or Reboots | Use For | Writes to Storage |
| --- | --- | --- | --- | --- |
| **None** (default) | Starts fresh | Starts fresh | Values that are calculated or measured again | None |
| **Retain RAM** | Restored | Starts fresh | Light on or off, running sequence, timer position | None |
| **Retain NVM** | Restored | Restored | User settings, operating hours, counters | At every change, see Section 4 |

The block author sets the default level, and the installer can change it. FR-046 requires survival of power cycles, so its acceptance test applies to the third level. In the project file the attribute is `Retain`, with `None`, `RAM` or `NVM`.

## 3. How It Works

```mermaid
flowchart LR
    Block[Block marked Retain RAM] -->|every change| Mem[(Memory file<br/>outside Core Runtime)]
    Setting[Block marked<br/>Retain NVM] -->|every change| Mem
    Mem -->|only this level, every change| Disk[(Storage)]
    Mem -->|after Runtime restart| Start[Core Runtime starts]
    Disk -->|after power cut| Start
```

- Every change of a retained value is copied to a memory file. Direct callbacks do not wait for storage.
- A separate task saves the third level to storage immediately after the change.
- At startup, Core Runtime uses the memory file if it is valid, and otherwise storage. A value found in neither place gets its initial value.
- Each value has two copies with a check value, so a crash in the middle of a write leaves one good copy.
- After a new deployment, the rules in Data Architecture, Section 4 apply to both levels.

**Protection against a crash loop:** a restored state could itself cause the crash. If Core Runtime fails several times in a short period, it starts once without the **Retain RAM** values, keeps the user settings, and reports this in Studio.

## 4. Protecting the Storage

| Rule | Proposed Start Value |
| --- | --- |
| Write only values that differ from the saved ones | Always |
| Save a changed value immediately (CONFIRMED) | Always |
| If a value changes more often than the save interval, save its latest value once per interval (CONFIRMED) | 1 second, changeable for each block |
| Save everything at a normal shutdown | Always |
| Warn in Studio about a block with Retain NVM that changes too often | Limit set for each platform base |

A setting that a person changes is therefore safe at once. Only a value that changes very fast can be older after a power cut, at most by the save interval.

**The save interval (CONFIRMED, 2026-12-26):** when the installer selects NVM for a block, the properties show the field **Save interval**. In the project it is `SaveInterval` in milliseconds. PROPOSED: the default is 1000, the smallest value is 100, and Studio warns below 1000, because more writing shortens the life of the memory. RAM has no interval.

**Measured effect of grouping:** 50 values with 10 changes per second in total, for one hour, written with SQLite:

| Save | Commits | Written in One Hour |
| --- | --- | --- |
| At every change | 36,000 | 148 MB |
| Every second | 3,600 | about 15 MB, calculated and not measured |
| Every 5 seconds | 720 | 3.0 MB |
| Every minute | 60 | 0.25 MB |
| Every 5 minutes | 12 | 0.05 MB |

This was a small test on a cloud computer. It counts only the database log. The file system and the flash memory add more, so the test must be repeated on the chosen controller.

## 5. Which Technology

### Memory outside Core Runtime

| Option | For | Against |
| --- | --- | --- |
| **Memory file (Linux `tmpfs`)** (recommended) | Part of Linux; no extra program; stays when Core Runtime stops | Core defines the small file format itself |
| Redis | Ready to use; easy to inspect | Another service to install, update, secure and monitor; each write goes through it; keeping data after a power cut still means writing to storage |
| Copy inside Core Gateway | No new file | A Gateway restart loses the values, and the two parts depend on each other more |

### Storage

| Option | For | Against |
| --- | --- | --- |
| **SQLite** (recommended) | One library and one file; each group is saved completely or not at all | A few more bytes than a custom format |
| Redis with its own log | One product for both levels | By default it saves to storage every second, so STIx would have to separate the levels anyway |
| Own file format | Smallest amount written | Recovery after a power cut must be built and proven by STIx |

Facts used, checked on 2026-12-25:

- Redis saves its log every second by default, and can then lose one second of data ([Redis persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/)). It can also run without saving.
- Redis 8 and later offers a choice of RSALv2, SSPLv1 or AGPLv3; 7.2 and earlier use BSD-3 ([Redis licenses](https://redis.io/legal/licenses/)). This matters if STIx ships it.
- In SQLite's WAL mode with `synchronous=FULL`, a completed save survives a power cut ([SQLite](https://www.sqlite.org/pragma.html)).
- `tmpfs` keeps files in memory and loses them when it is unmounted ([Linux kernel](https://docs.kernel.org/6.10/filesystems/tmpfs.html)). Swap should be disabled for this file, because swap could write it to storage.

Both choices stay behind the Retentive Store (P03.C07), so they can be replaced without changing blocks or projects.

## 6. Physical Outputs While Core Runtime Is Stopped

Retention defines the state **after** a restart. **During** the stop, physical outputs are off (CONFIRMED, [ADR-011](../04-decisions/ADR-011-outputs-off-when-runtime-stops.md)). After the restart, a retained light that was on is switched on again. A different setting for a single output remains PROPOSED.

## 7. Tests

1. Stop Core Runtime while values change: **Retain RAM** values return, others start fresh.
2. Cut the power at random moments many times: storage stays readable, and no value is older than its save interval.
3. Change a value 10 times per second for a day: it is saved at most once per save interval, and Studio warns.
4. Restore a state that causes a crash: Core Runtime starts without it and reports this.
5. Fill the storage: automation continues and Studio shows the problem.

## 8. Open Questions

| ID | Question | Recommendation |
| --- | --- | --- |
| **DAQ-001** | Answered on 2026-12-26: a retained value is saved at every change | For NVM at most once per save interval, which the installer can change |
