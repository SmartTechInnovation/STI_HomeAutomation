# Device Template

- **Document status:** PROPOSED FOR REVIEW. The need is CONFIRMED by the owner, 2026-12-26 (XTQ-012, XTQ-013).
- **Contract:** CT-017 in the [contract register](../contracts.md)
- **Partners:** [Project XML Tree](../P01-project-definition/project-xml.md) and [Descriptor](descriptor.md)
- **Files beside this document, in `example/`:** `Growatt_MAX.template.xml`, `device-template.xsd` (schema). `check_descriptors.py` checks a template too.

A device template is not a project template. A project template (FR-045) starts a whole project, and a device template adds one configured device to it.

## 1. What the Owner Decided

- Each signal of a Modbus device is described in the project XML, as an input or an output.
- The installer can add a signal from the Modbus specification of the device.
- The installer can save the device as a template and use it again.
- In the library, each protocol has a sub-item with its templates. A user can download the one they need.

## 2. How the Installer Works

1. Add a **Modbus device** under Modbus RTU or Modbus TCP, or insert a template.
2. Choose **Add input** or **Add output**, and copy the values from the manual: function, register, format, scale and unit.
3. Test the signal on the real device, if the controller is connected.
4. Choose **Save as template**, and enter the title, manufacturer, model and version.
5. The template appears in the library under its protocol. On the next site, insert it and enter the Modbus address.

## 3. In the Library

```text
Library
└─ Protocols
   ├─ Modbus RTU
   │  └─ Templates
   │     ├─ My templates      saved on this computer
   │     └─ STIx Library      can be downloaded
   └─ Modbus TCP
      └─ Templates
```

`Needs` decides where a template appears. `Needs="Modbus"` shows it under both protocols, because the registers are the same. `ModbusRtu` or `ModbusTcp` shows it under one.

## 4. The File

A template is **one XML file with a normal `Device`**, exactly as in a project. There is no second format for registers.

```xml
<Template FormatVers="1" Uuid="…" Title="Growatt MAX 100KTL3" Vers="1.0.0" Needs="Modbus"
          Manufacturer="Growatt" Model="MAX 100KTL3" Source="Growatt Inverter Modbus RTU Protocol II, V1.39">
    <Device Uuid="…" Title="Growatt MAX 100KTL3" Type="ModbusDevice">
        <Settings MinRequestInterval="850" PollInterval="1000" MaxRegsPerRead="125" WordOrder="HighFirst" />
        <Signal Uuid="…" Title="Active power" Type="ModbusInput" IoType="In" DataType="Float">
            <Settings Function="4" Register="35" Format="U32" Scale="0.1" Unit="W" />
        </Signal>
        <Signal Uuid="…" Title="Active power limit" Type="ModbusOutput" IoType="Out" DataType="Int">
            <Settings Function="6" Register="3" Format="U16" Unit="%" Min="0" Max="100" />
        </Signal>
    </Device>
</Template>
```

**Not saved in a template**, because it belongs to one site: `IUuid`, `Label`, `Enabled`, `Room`, `Category`, `ShowInView`, and each setting that the descriptor marks with `Site="true"`, such as the Modbus address `UnitId`. The network address and the serial port belong to the interface, so they are never in the template. A template also contains no password (NFR-001).

It contains no program code. One file therefore works on every controller.

## 5. Rules

| Rule | Status |
| --- | --- |
| Inserting a template **copies** it into the project, with new `IUuid` values. Core needs only the project. | PROPOSED |
| The device remembers its origin in `Template` and `TemplateVers`. Studio can then say that a newer version exists. | PROPOSED |
| A changed template never changes an existing project. A running site stays as it was tested. | PROPOSED |
| The installer can change, add and remove signals after inserting. | Follows from XTQ-012 |
| Saving again under the same `Uuid` needs a higher `Vers`. | PROPOSED |
| Core reads only the signals that the program, View or diagnostics uses. A long template does not slow down the bus. | PROPOSED |
| A template of an unknown newer format, or one that does not match the descriptors, is refused with the name of the faulty element. | PROPOSED |

The same idea works for any later protocol whose devices are lists of signals, because the template contains only a `Device`.

## 6. What Was Tested

| Test | Result |
| --- | --- |
| The Growatt template against the schema and the descriptors | Passed |
| The device in the example project, saved as a template | Equal to the template file |
| The template inserted twice, under Modbus RTU and Modbus TCP | Accepted |
| A relay module made by hand, saved as a template | Accepted |
| `IUuid`, `Room`, `Label` or `UnitId` in a template | Refused |

These tests used small scripts. Studio cannot save or insert templates yet. No real inverter was used, and the manual calls every register unsigned, so negative temperatures must be checked on a device.

## 7. Question

| ID | Question | Recommendation |
| --- | --- | --- |
| **LIQ-004** | Who may put a template into the shared STIx Library? | In the first version only STIx, after checking it. Installers can give each other the file. Publishing by others comes with the Marketplace ([F11](../../03-flows/F11-library-marketplace-and-publishing.md)). |
