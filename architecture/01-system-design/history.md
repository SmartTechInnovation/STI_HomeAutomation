# STIx Automation — Saved History

- **Document status:** CONFIRMED by the owner on 2026-12-26: a block that wants to save data gets its own SQLite database, in one folder with a file for each block, named by its `IUuid`. The other points are PROPOSED.
- **Requirement:** FR-051
- **Decision record:** [ADR-015](../04-decisions/ADR-015-one-database-for-each-block.md)
- **Related:** [Retention Strategy](retention-strategy.md), charts in [Cards, section 6](../02-domains/P06-visualization-experience/widgets.md)

## 1. The Idea

Only the block knows what is worth saving. So each block decides for itself, and its data stays apart from the data of all others.

```text
history/
  <IUuid of the block>.db
  <IUuid of the block>.db
```

- **All files are in one folder.** An `IUuid` exists only once, so the page does not matter. A block can move to another page, and nothing has to be done with its file.
- A block that saves nothing has no file.
- Studio shows the title and the page of each block beside its file, so nobody has to read an `IUuid`.
- History is not retention. A retained value is the last state of a block (FR-046). History is the past, for charts and reports.

## 2. When a Project Is Loaded

1. Core reads which blocks want to save data.
2. It creates the folder and the missing files.
3. If a block was removed, its file is **kept**. Studio shows it as unused, with its size, and the installer can delete it.
4. If a file is damaged, it is renamed and reported, and a new one is created. The program starts normally.

Returning to the previous project therefore finds the old data again.

## 3. What the Author Writes

**Ready history for charts.** The author marks an output in the descriptor, and Core does the rest:

```xml
<Output Name="Power" DataType="Float" Unit="kW" History="Average" />
```

| Mark | What Is Saved | Use For |
| --- | --- | --- |
| `Average` | The average of each interval | Temperature, power |
| `Counter` | How much the counter grew in each interval | Energy, water, gas |
| `State` | The time of every change | On and off |

**Own tables.** A block can also ask Core for its database and use its own tables, for example for an access log. STIx View can draw ready charts only from the ready history.

## 4. Writing Must Not Delay the Program

- Blocks do not wait for storage. Core collects the records and writes them in a separate task.
- A block that reads or writes its own tables does it in that task or in its own thread.
- Records waiting to be written are kept in the memory file outside Core Runtime. A restart of Core Runtime loses nothing. A power cut loses at most the time since the last write.
- STIx View gets history through Core Gateway. Core Runtime reads it in the same storage task, so no other program opens the files.

| Setting | Proposed Start Value |
| --- | --- |
| Interval for `Average` and `Counter` | 5 minutes, kept for 30 days |
| Hourly values, for months and years | Kept without a time limit |
| Write to storage | Once an hour, and at a normal shutdown |
| Space for all history | Limit for each controller; Studio warns at 80 percent |
| Storage full | The oldest 5-minute values are removed first; the program continues |

## 5. What Was Measured

A small test with SQLite on a cloud computer, not on a real controller:

| Test | Result |
| --- | --- |
| Create and open 200 files | 0.2 seconds |
| One value: 30 days of 5-minute values and one year of hourly values | 372 KB |
| Read 8,640 points for a chart | 3 ms |
| Program stopped by force during writing, 30 times | No damaged file and no half-written group |

The size and reading rows were measured with the records sorted by name. The write amounts below use records sorted by time, which writes less.

**Many files write more than one file.** For 1,000 values in 200 blocks, one day of 5-minute values:

| Files | Written Every 5 Minutes | Written Once an Hour |
| --- | --- | --- |
| 200 files, one for each block | 322 MB per day | 63 MB per day |
| One file for everything | 13 MB per day | 7 MB per day |

Separate files stay the right choice, because moving, deleting and repairing one block is simple. This is why Core writes once an hour and not at every value.

SQLite needs up to three open files for each database. Core therefore opens a file only while it is used, or the limit of the operating system is raised.

## 6. Backup and Replacement

History exists only on the controller. The installer can export it from Studio, and import it on a new controller. Whether STIx Cloud also keeps a copy is a later decision.

## 7. Acceptance

- A block that is moved to another page keeps its chart.
- A power cut during writing damages no file, and at most the last hour is missing.
- A full or slow storage does not change the measured reaction time of the automation.
- A removed block leaves its file until the installer deletes it.
