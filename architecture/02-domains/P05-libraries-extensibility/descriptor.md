# Descriptor

- **Document status:** PROPOSED FOR REVIEW
- **Contract:** CT-002 in the [contract register](../contracts.md)
- **Partner of:** [Project XML Tree](../P01-project-definition/project-xml.md), agreed on 2026-12-26
- **See also:** [Device Template](device-template.md), for configured devices that are used again
- **Files beside this document, in `example/`:** `Standard.xml` (all types of the example project), `descriptor.xsd` (schema), `check_descriptors.py` (checks a project or a template against its descriptors)

## 1. The Idea

The **project** says what exists on one site. The **descriptor** says what a type can do. Both use the same element names, and `Uuid` connects them.

| In the Project | In the Descriptor |
| --- | --- |
| `<Device Uuid="…" IUuid="…">` is one Modbus device | `<Device Uuid="…">` is the type "Modbus device" |
| `Settings` contains the entered values | `Setting` describes each value: type, default, limits |
| `Signal` is one input or output, with its register in `Settings` | `Signal` is the type "Modbus input" or "Modbus output", and its `Setting` entries describe a register |
| `Input` and `Output` have connections | `Input` and `Output` define the ports |

The descriptor has three readers:

- **Studio** builds the settings form, the ports and the list of signals, and checks what the installer enters.
- **Core** checks the project before it starts.
- **View** gets titles, units and options.

A descriptor never contains the registers of an inverter. They are in the project, and they are shared as a [Device Template](device-template.md).

`Settings` stays abstract, as decided. The type describes its own content, and Core only compares the project with this description. Core never uses a value itself.

## 2. Example

```xml
<Descriptor FormatVers="1">
    <Device Uuid="…300" Type="ModbusDevice" Title="Modbus device" Vers="1.0.0" Needs="Modbus" Provides="ModbusSignal">
        <Setting Name="UnitId" Title="Modbus address" DataType="Int" Default="1" Min="1" Max="254" Site="true" />
        <Setting Name="PollInterval" Title="Time between readings" DataType="Int" Default="1000" Min="10" Unit="ms" />
    </Device>
    <Signal Uuid="…404" Type="ModbusInput" Title="Modbus input" Vers="1.0.0" Needs="ModbusSignal"
            IoType="In" DataType="Bool Int Float Enum">
        <Setting Name="Function" Title="Read with" DataType="Enum" Required="true">
            <Option Value="3" Title="3: holding register" />
            <Option Value="4" Title="4: input register" />
        </Setting>
        <Setting Name="Register" Title="Register" DataType="Int" Required="true" Min="0" Max="65535" />
    </Signal>
</Descriptor>
```

Studio builds the form **Add input** from this `Signal`.

## 3. Elements

| Element or Attribute | Meaning |
| --- | --- |
| `Platform`, `Interface`, `Protocol`, `Device`, `Partner`, `Signal`, `Block` | One type, with the role that it has in the project. A file can contain several types. |
| `Uuid`, `Type`, `Title`, `Vers`, `Icon`, `Docs` | Identity, readable name, name in Studio, version, picture and help |
| `Provides`, `Needs` | What fits together, see section 4 |
| `Setting` | One value in `Settings`: `Name`, `Title`, `DataType`, `Default`, `Required`, `Min`, `Max`, `Unit` |
| `Setting Unique` | `Project` or `Parent`: no two elements may use the same value there, such as a port or a pin |
| `Setting Site` | The value belongs to one site and is not saved in a device template |
| `Setting Secret` | A password. It goes to the Secret Store and never into the project (NFR-001). |
| `Option` | One allowed value with its title |
| `Signal` | One kind of input or output. `DataType` may list several types, and the project chooses one. |
| `Signal` inside a `Device` | A value that a device with its own code always has |
| `Input`, `Output` in a block | The ports, with `ShortName`, `Title`, `DataType` and `Default` |
| `Command` in a block | What a person may ask the block to do in STIx View, see [Cards](../P06-visualization-experience/widgets.md) |
| `View` in a block | The card for STIx View: `Picture` names the `.svg` file and `Script` the `.js` file (CONFIRMED, DEC-007) |
| `Retain` on a block | The default suggested by the author. Without it, nothing is saved. The installer chooses for each block in the project. |
| `OwnThread` on a block | Only the author decides it (CONFIRMED, EXQ-002). The installer does not see it, because a block is a black box with predictable behavior. |

Every device also has `Label` and `Enabled`. The common part of a device reads them, so a descriptor does not repeat them.

## 4. What Fits Together

An element fits into its parent if the parent **provides** the word that the element **needs**:

```text
Platform   provides Platform
Interface  needs Platform      provides Serial
Protocol   needs Serial        provides Modbus, ModbusRtu
Device     needs Modbus        provides ModbusSignal
Signal     needs ModbusSignal
```

A list of allowed `Uuid` values, as in the current templates, would need a change in the old package for every new one. With words, a new RS485 module from another author provides `Serial`, and the existing Modbus protocol works on it at once. STIx publishes the list of standard words. Authors can add their own words with a prefix.

## 5. Modbus Settings

One general type, `ModbusDevice`, runs every Modbus device. A new inverter therefore needs **no code and no descriptor**, only its signals.

| Element | Settings |
| --- | --- |
| Device | `UnitId`, `PollInterval`, `MinRequestInterval`, `MaxRegsPerRead`, `WordOrder` |
| Input | `Function` (1 to 4), `Register`, `Format`, `Bit`, `Scale`, `Offset`, `Unit`, own `PollInterval` |
| Output | `Function` (5, 6, 15, 16), `Register`, `Format`, `Bit`, `Scale`, `Offset`, `Unit`, `Min`, `Max`, `WriteRule` |

- `Register` is the address that is sent on the line, counted from 0. Many manuals write 40001 for register 0 of the holding registers, so Studio must explain this in the form.
- The names of the values of an `Enum` signal are `Option` elements inside its `Settings`.
- The type itself checks combinations, for example that functions 1, 2, 5 and 15 use `Format="Bit"`. The example checker does not do this yet.
- Neighboring registers are joined into one request. Some manuals state a shortest time between requests, and `MinRequestInterval` keeps to it.

A device that needs more, such as a calculation or a special sequence, is a type with its own code.

## 6. From the Current Templates

| Today | New |
| --- | --- |
| `NodeType` with `TagName` | The role is the element name |
| `Child` list in the parent | `Provides` and `Needs` |
| `Property` | `Setting` |
| `ExtName`, or `Title` with `ShortTitle` | `Title` with `ShortName` |
| `Type` for a data type | `DataType` |
| `Docs Text="…"` with `\n` | Text inside `Docs` |
| `Variant Data Text` | `Option Value Title` |
| Property `Rem` | `Retain` |

One name for each thing removes the finding CI-05.

## 7. What Was Tested

| Test | Result |
| --- | --- |
| The descriptor file against the schema | Passed |
| The example project against its descriptors | Passed |
| Missing or wrong register, unknown format, misspelled setting, reading with a write function, value out of limits, a Modbus signal on a pin | All reported with the name of the element |
| A signal added by the installer to an existing device | Accepted |
| Reading plan made from the project alone | One request for registers 0 to 105; simulated values were converted correctly |

## 8. Questions

| ID | Question | Recommendation |
| --- | --- | --- |
| **LIQ-003** | Do `Provides` and `Needs` decide what fits together? | Yes; a new package then works with existing ones without changing them |
| **LIQ-001** | One descriptor file or two? | Two: `Manifest.xml` for the package (version, platforms, hashes) and `Descriptor.xml` for its types |

LIQ-002 is answered: a Modbus device needs no code, because its signals are in the project (XTQ-012).
