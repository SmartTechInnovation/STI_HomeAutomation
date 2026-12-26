# Plan for the New Project Model

- **Document status:** PROPOSED FOR REVIEW. No code is written and no branch exists.
- **Stage:** 1 of the [Roadmap](roadmap.md), section 2, step 2
- **Based on:** [Project XML Tree](../02-domains/P01-project-definition/project-xml.md), [Descriptor](../02-domains/P05-libraries-extensibility/descriptor.md), [Device Template](../02-domains/P05-libraries-extensibility/device-template.md), [Connection Editor](../../superpowers/specs/2026-12-19-connection-editor-design.md)
- **Requirements:** FR-001, FR-002, FR-004…FR-007, FR-010, FR-045, FR-046, NFR-001, NFR-004, NFR-015, NFR-018

## 1. What It Is

The project model is the part of the program that holds an open project. It reads and writes `Project.xml`, changes it, undoes changes, and lists problems. It has **no screens**.

It is a C++17 library **without Qt**, so Studio and Core use the same code. They can then never judge the same project differently (risk R-008).

```mermaid
flowchart TD
    Screens[New screens, later] --> Qt[Thin Qt layer, later]
    Qt --> Model
    Tool[Command line tool stix-project] --> Model
    Core[Core Runtime, stage 2] --> Model
    subgraph Model[Project model library]
        Editor[Editor: add, connect, remove, undo]
        Check[Checker: list of problems]
        Types[Types: descriptors]
        Doc[Document: the XML tree]
        Editor --> Doc
        Editor --> Types
        Check --> Doc
        Check --> Types
    end
```

Core uses only Document, Types and Checker. It never changes a project ([ADR-008](../04-decisions/ADR-008-controller-does-not-change-the-project.md)).

## 2. Main Ideas

1. **One truth.** The document is the XML tree in memory. Lists for the tree, a page or the properties are always made from it. There is no second copy of the connections.
2. **Nothing is lost.** Unknown elements, unknown attributes, texts and comments stay in the tree and are saved again.
3. **Four small changes.** Every edit consists of insert, remove, move and set attribute. Undo works on these four, so a new function gets undo without extra work.
4. **All or nothing.** An action such as "delete block" removes the block and all connections to it in one step. If one part fails, nothing changes.
5. **The editor accepts, the checker reports.** A wrong value does not stop the work. It appears in the list of problems, and an error blocks only the deployment.

The idea of undo commands on an XML tree comes from the current Studio, and it is good. The new version repairs its faults and removes the dependency on Qt.

## 3. Classes

The names follow the style of the current code.

| Class | Task |
| --- | --- |
| `Node_class` | One element, text or comment, with its attributes in the original order |
| `Document_class` | The tree, a quick search by `IUuid`, and a quick search of all connections of an output |
| `XmlFile_class` | Reads and writes the XML. Saves safely, and knows if the file was changed by another program |
| `History_class` | Transactions, undo and redo |
| `TypeCatalog_class` | Loads the descriptors and finds a type by `Uuid`; says what fits where, with `Provides` and `Needs` |
| `Project_class` | All actions that Studio offers, see below |
| `Checker_class` | Compares the project with the rules and returns a list of problems |
| `DeviceTemplate_class` | Saves a device as a template and inserts it again |

```cpp
class Document_class {
public:
    const Node_class *root() const;
    const Node_class *find(const Uuid_s &iUuid) const;
    std::vector<const Node_class *> targetsOf(const Uuid_s &outputIUuid) const;

    void subscribe(DocumentListener_class *listener);   // used later by the screens
private:
    friend class History_class;                         // nobody else can change the tree
};

class Project_class {
public:
    static Result_s<std::unique_ptr<Project_class>> create(const std::string &title, const TypeCatalog_class &types);
    static Result_s<std::unique_ptr<Project_class>> open(const std::filesystem::path &file, const TypeCatalog_class &types);
    Result_s<void> save();
    Result_s<void> saveAs(const std::filesystem::path &file);

    // Hardware, rooms, variables, modes
    Result_s<Uuid_s> addElement(const Uuid_s &parent, const Uuid_s &type);
    Result_s<Uuid_s> addVariable(const std::string &title, DataType_e dataType);
    Result_s<void>   setAttribute(const Uuid_s &item, const std::string &name, const std::string &value);
    Result_s<void>   setSetting(const Uuid_s &item, const std::string &name, const std::string &value);
    Result_s<void>   move(const Uuid_s &item, const Uuid_s &newParent, int row);
    Result_s<void>   remove(const Uuid_s &item);        // with all references to it, in one step

    // Program
    Result_s<Uuid_s> addPage(const std::string &title);
    Result_s<Uuid_s> placeBlock(const Uuid_s &page, const Uuid_s &type, Position_s position);
    Result_s<Uuid_s> placeReference(const Uuid_s &page, const Uuid_s &target, Direction_e direction, Position_s position);
    Result_s<bool>   connect(const Uuid_s &output, const Uuid_s &input);      // false: it already existed
    Result_s<bool>   disconnect(const Uuid_s &output, const Uuid_s &input);

    bool undo();
    bool redo();
    std::vector<Problem_s> check() const;
};

struct Problem_s {
    Severity_e  severity;    // Error blocks the deployment, Warning does not
    std::string rule;        // stable name, for example "signal-placed-twice"
    Uuid_s      item;        // Studio can jump to it
    std::string text;
};
```

`Result_s` contains either the value or the reason. The library reports no error through exceptions, and never opens a window.

**One thread:** a document is used by one thread. Core loads the project completely before it starts the program, and afterwards only reads it.

## 4. Rules for Files

- **Saving is safe:** the new file is written beside the old one, checked, and then takes its place. The old one stays as `.bak`.
- `Revision` and `MDate` change at every save. Nothing else changes by itself.
- If another program changed the file since it was opened, saving stops and Studio asks.
- A project with a newer `FormatVers` opens only for reading.
- A file with broken XML is not opened. The message names the line.
- The layout is always the same: four spaces, one element per line. **Empty lines and own indentation in a file written by hand are lost at the first save; comments stay.** After this, a save changes only the lines that were really edited. This keeps Git comparisons readable.
- A name that is known as a password, or a setting marked as `Secret`, is refused and never written.

## 5. Problems That the Checker Finds

All rules of `check_project.py` and `check_descriptors.py`, among them:

| Group | Examples | Severity |
| --- | --- | --- |
| Identity | Two elements with the same `IUuid` | Error |
| References | Room, category, signal, variable, mode or source is missing | Error |
| Program | Input signal placed twice, variable written twice, writing a mode with dates | Error |
| Types | Element in the wrong place, value outside its limits, required setting missing | Error |
| Types | Type unknown because its package is missing | Error; the element is kept |
| Types | Setting that the descriptor does not know | Warning |
| Retain | `Retain` on something other than a block, `SaveInterval` without NVM | Error |
| Program | Output signal on no page | Warning, until XTQ-014 is decided |

The Python scripts stay as an independent second opinion. Both must find the same problems in the same test projects.

## 6. Order of Work

Each step ends with passing tests and can be reviewed alone.

| Step | Build | Finished When |
| --- | --- | --- |
| **1** | Library, test program, `Node_class`, `Document_class`, reading and writing | All example projects survive open and save |
| **2** | `XmlFile_class`: safe saving, `Revision`, changes from outside, newer format | An interrupted save never damages the project |
| **3** | `History_class`: the four changes, transactions, undo and redo | Thousands of random edits can be undone and repeated exactly |
| **4** | `TypeCatalog_class` with the example descriptors | It answers what can be added where |
| **5** | `Project_class` for hardware, Modbus signals, rooms, variables and modes | The hardware of the example house can be built only with these actions |
| **6** | `Project_class` for pages, blocks, references and connections | The twelve tests of the Connection Editor pass |
| **7** | `Checker_class` and the command line tool `stix-project check` | It finds the same problems as the Python scripts |
| **8** | `DeviceTemplate_class` | The inverter can be saved as a template and inserted twice |

**What you can see before the screens exist:** the tool checks a project file and prints its problems, for example `stix-project check Project.xml`.

Not part of this plan: screens, the Qt layer, sending a project to a controller, scanning partners, and converting old projects. Partners in a file are already read, kept and checked.

## 7. Tests

| ID | Test | Finding It Prevents |
| --- | --- | --- |
| **PM-01** | Open and save every example: same content, and the second save is identical | CI-02 |
| **PM-02** | Unknown elements, attributes, texts and comments survive edit and save | CI-02 |
| **PM-03** | Special characters, Romanian letters and line breaks in values | |
| **PM-04** | Broken files, empty files, very deep files, 100,000 random damaged files: a clear message, never a crash | |
| **PM-05** | Stop the program at every point of a save: the old or the new project is complete | |
| **PM-06** | 3,000 random edits, undo all and redo all: identical after every step | CI-10 |
| **PM-07** | Set a new attribute, undo, redo, save, open again | CI-10 |
| **PM-08** | Move and rename a page, undo | Moving a page has no undo today |
| **PM-09** | Delete a block, a signal, a variable, a room and a whole device: no reference to them stays, and one undo brings all back | CI-06 |
| **PM-10** | The twelve tests of the Connection Editor | CI-03, CI-04 |
| **PM-11** | A placed signal has a port, and a placed block has its ports and settings in the file | CI-11, CI-12 |
| **PM-12** | Every wrong project of the Python tests: the same problems in C++ and in Python | |
| **PM-13** | A password in any form is refused | CI-01 |
| **PM-14** | A template has no values of the first site; inserting it twice gives new identities | |
| **PM-15** | 5,000 blocks: open, save, check and undo stay within the limits of section 8 | |

All tests run on Linux with memory checking. The library is also built and tested on macOS and Windows, because Studio must run there (DPQ-001, PROPOSED).

## 8. What a Prototype Already Showed

A small prototype, not part of the product, on a cloud computer on 2026-12-26:

| Question | Result |
| --- | --- |
| Do the example files survive? | Yes. Content and comments stayed. Only empty lines and the form of empty elements changed, and the second save was identical |
| Does undo work exactly? | Yes. 3,000 random edits (set, clear, insert, remove; not yet move), all undone and repeated, identical after every step, without memory errors |
| Project with 5,000 blocks, 5 MB | Open 22 ms, save 13 ms, 63 MB of memory at most |
| Delete one of these blocks with its connections | Under 0.1 ms |

Not measured: the checker, the descriptors, and a real controller. Proposed limits for PM-15 on a normal computer: open and check in 200 ms, save in 100 ms, one action in 1 ms.

## 9. Libraries and Place

| Choice | Proposal | Reason |
| --- | --- | --- |
| Reading XML | pugixml, MIT license | Small, fast, no dependencies. Only `XmlFile_class` knows it, so it can be replaced |
| Tests | doctest, MIT license | One file, and no Qt needed |
| Undo | Own code | `QUndoStack` needs Qt |
| Schema `project.xsd` | Used in tests only | Checking it in the program needs another large library. The checker covers its rules |
| Place | `libs/project-model/` in the Studio repository, buildable alone | Core can use it from there, or it moves to its own repository later |
| Current code | Stays and still works until the new screens replace it | Nothing breaks in between |

Both libraries are copied into the repository, so a build needs no internet.

## 10. For Your Review

1. Is the library without Qt right for you, so that Core can use the same code?
2. Is it acceptable that empty lines of a file written by hand are lost at the first save?
3. Is anything missing in the actions of section 3?

After your approval, the work starts with step 1 on its own branch, and you review it before the next steps.
