# Current Implementation

- **Document status:** checked against source code
- **Evidence:** `STIx_Config`, branch `main`, commit `bae1d66` of 2026-12-19, about 9,200 lines
- **Method:** source code was read; the application was not started for this check
- **Rule:** this document describes what exists. The target is described in the domain documents.

**CONFIRMED by the owner, 2026-12-25:** this implementation is not good enough and needs a rework. The findings below are lessons for the new version, not a list of repairs. See the [Roadmap](../05-delivery/roadmap.md).

## 1. Summary

A desktop editor exists. Core, View, Cloud and Link have no source code in this repository. Studio can create a project with pages, blocks, signals and interfaces, and save it. It cannot yet create connections or communicate with a controller.

## 2. What Exists

| Module | Function | Component |
| --- | --- | --- |
| `Application`, `ProjectManager` | Program start, open tabs, recent projects | P02.C01 |
| `Project_class` | Project changes with undo: pages, place, move, rename, remove, set property | P01.C01, P02.C07 |
| `XmlNode_class` | XML tree for every document | P01.C01 |
| `SchemaManager` | Creates structure and identities | P01.C02 |
| `Page_class`, `Page.qml` | Page content and display | P02.C02 |
| `ProjectTree` | Project and interface tree | P02.C05 |
| `BlockManager` | Loads block descriptors from the templates | P05.C01 |
| `DataTypes` | Signal data types | P02.C03 |
| `Logger` | Messages in Studio | P08.C06 |
| `ControllerConnection.qml` | Visual shell only; the Connect button writes a log line | P07.C01, P07.C02 |

Templates exist for the blocks Garage_Gate, Calendar, DayPeriod, System, Clock, OperatingTime, And, Or, Substract and Add. Interface templates exist for CAN, DMX, I2C, SPI, OneWire, MQTT, Modbus, Serial, GSM, Digital, Virtual and Messages.

**Good foundations:** saving replaces the file safely and keeps a `.bak` copy. Every port gets its own identity, including hidden ports. Most changes go through undo commands; moving a page does not.

## 3. Findings

| ID | Finding | Evidence | Effect | Requirement |
| --- | --- | --- | --- | --- |
| **CI-01** | Passwords are stored as plain project attributes. This affects MQTT and Virtual interfaces and the user attribute `PswH`, which has the default "Admin". | Descriptors; `Project_class::cmdSetProperty` | Anyone with the project file can read them | NFR-001, NFR-007 |
| **CI-02** | Text and comments inside XML are lost after open and save | `XmlNode_class::read` in `xmlnode.cpp` | Silent loss of content | NFR-018 |
| **CI-03** | Connections are not shown or created | `page.cpp:325`; `Page.qml:388-390, 427-429` | No working program can be drawn | FR-005 |
| **CI-04** | Port events pass a list position instead of the port identity | `Page.qml`, same lines | A hidden port would shift the target | FR-002, FR-005 |
| **CI-05** | The reader and the descriptors use different port attributes: 57 ports have `Type` and none has `DataType` | `blockmanager.cpp:97-99` | Data types are empty in the editor | FR-004 |
| **CI-06** | Removing an element does not remove references to it | `project.cpp:785` | References to missing elements | FR-007 |
| **CI-07** | Interfaces contain protocols directly; no Driver level is visible | Interface templates | Differs from the approved integration model | FR-003, FR-017 |
| **CI-08** | There are no automated tests | Repository | Errors in saving and undo are found late | NFR-015 |
| **CI-09** | The Garage_Gate descriptor is not valid XML, because of a stray `T` in line 24 | XML check of all templates; only this file fails | Studio cannot load the Garage / Gate block | NFR-004 |
| **CI-10** | An attribute removed by Undo stays in the saved list. Redo then adds it a second time. | `XmlNode_class::removeAttr` in `xmlnode.cpp:135`; reproduced with Studio's own class: "Attribute 'Room' redefined" | The saved project cannot be opened again. Only attributes that the element did not have before are affected. This is rare today, but new attributes such as `Retain` would make it common. The `.bak` file is the way back until the next save. | NFR-018 |
| **CI-11** | A placed signal gets no port, because no signal type in the templates defines one | `Project_class::cmdPlaceSignal`; all interface templates | Signals cannot be connected | FR-005 |
| **CI-12** | Block properties are created without a value, and the page shows the defaults of the block type | `Project_class::cmdPlaceBlock`; `Page_class::getBlocks` | Entered settings of a block are not stored | FR-004 |
| **CI-13** | A variable stores its data type in `Type`, but the page reads `DataType` | `Project_EN.xml`; `page.cpp:190` | Wrong type color for variables | FR-004 |

`DataTypes::canConnect` exists but is not called. This matches the approved design, in which the editor does not reject connections by type.

## 4. Architecture and Code Compared

| Domain | State in Code |
| --- | --- |
| P01 | Project document and identities exist. Rules, format version and migration are missing. |
| P02 | Editor, properties, tree and undo exist. Connections are started. Templates for whole projects and the problem list are missing. |
| P05 | The catalog of built-in templates exists. Packages are missing. |
| P08 | Only the Studio log exists. |
| P03, P04, P06, P07, P09 | No implementation. The controller panel has no function. |

## 5. Keeping This Document Current

Update it when a component changes its delivery status, and name the commit. **EXISTENT** needs proof in code. A visual shell without function does not count.
