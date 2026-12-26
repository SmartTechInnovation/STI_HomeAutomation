# STIx Automation — Block Library

- **Document status:** PROPOSED FOR REVIEW. The owner has not chosen the blocks yet (BLK-001).
- **Requirements:** FR-008, FR-010, FR-040, FR-053, FR-054
- **Purpose:** say which blocks exist in which release, so that everybody knows when a release is complete

**Legacy blocks** are built into Core. All others are packages. Both look the same to the installer.

## 1. Release 1: the MVP

Small, general blocks. With them, every program can be drawn, even if it takes more blocks than later.

| Group | Blocks | Number |
| --- | --- | --- |
| **Logic** | And, Or, Not, Exclusive or, Memory (set and reset), Edge detection | 6 |
| **Compare** | Greater, Less, Equal, Threshold with two limits | 4 |
| **Calculate** | Add, Subtract, Multiply, Divide, Scale, Minimum and maximum, Average, Choose a value | 8 |
| **Time** | On delay, Off delay, Pulse, Blinker, Operating time, Operating hours | 6 |
| **Settings and display with a card** | Switch, Push button, Number setting, Choice, Value display | 5 |
| **Control** | Counter, Two-point controller, Gate | 3 |

**32 blocks.** Greater, Operating time, Switch, And, Or already have example descriptors. The current Studio templates contain And, Or, Add, Subtract, Operating time, Garage gate, Calendar, Day period, Clock and System; the last four join Operating time or the Sun block (PROPOSED).

Release 1 connects devices through Modbus and the pins of the controller.

## 2. Release 2: the Complete House

| Group | Blocks |
| --- | --- |
| **Light** | Dimmer, colored light, light scenes, stairs light, presence |
| **Shading** | Blind, automatic shading with sun and wind |
| **Climate** | Room temperature, heating circuit, ventilation, fine controller (PID) |
| **Safety** | Burglar alarm, water leak, smoke message, open windows and doors |
| **Energy** | Meter with history, use of solar power, limit of the total power |
| **Garden** | Irrigation |
| **Sun and weather** | Sun, Weather |

Messages are not blocks. Push notifications belong to the project, and SMS and calls to the GSM Module, see [Push Notifications and the GSM Module](../../01-system-design/notifications.md).

## 3. Release 5 and Packages

| Group | Contents |
| --- | --- |
| **Media** | Music player for each room, CCTV, Interphone |
| **Energy** | Car charger, changing electricity prices, battery |
| **Hotel** | Room card, guest state, service calls |
| **Industry** | Pump change, step sequence, recipes, alarm list |

Authors can make any of these earlier as packages.

## 4. Protocols and Drivers

| Order | Protocol | Reason |
| --- | --- | --- |
| **Release 1** | Modbus RTU, Modbus TCP | Agreed as the probable first ones |
| **Release 2** | GSM Module, MQTT, 1-Wire | SMS and calls; many small devices; simple temperature sensors |
| **Then** | KNX, DALI, BACnet, M-Bus | Larger buildings, light, meters |
| **Release 5** | Audio players, cameras, Matter | With their services |

The order after release 1 is a proposal. The devices that installers really use should decide it.

## 5. Compared With Loxone

Loxone lists [about 85 function blocks](https://www.loxone.com/enen/kb-cat/config-functionblock/), among them many variants of one function, such as adding two or four values. Releases 1 and 2 cover light, shading, climate, alarm, energy and irrigation. Not planned as own blocks are, for example, saunas, parcel boxes and connections to single brands.

## 6. A Block Is Finished When

- its descriptor passes the check, and its card works on a phone, light and dark;
- its behavior at the start, without a connection and with an invalid value "!" is written down and tested;
- it has a test that runs without hardware, and a short page with one example;
- its texts can be translated.
