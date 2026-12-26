# F05 — Signal Propagation

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** MVP
- **Domains:** [P03](../02-domains/P03-automation-execution/README.md), [P04](../02-domains/P04-device-integration/README.md), [P06](../02-domains/P06-visualization-experience/README.md)
- **Contracts:** CT-004, CT-005, CT-009; see the [contract register](../02-domains/contracts.md)

## Purpose

A value travels from a device through blocks to its consumers by direct callbacks.

- **Actors:** Device, Core Runtime
- **Before the flow:** F04 ended in Running or Degraded.
- **After the flow:** All connected consumers have received the value, or a fault is visible.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F05.S01 | P04.C04 Polling Planner | Requests a periodic read, or an event arrives | CT-005 |
| F05.S02 | P04.C03 Protocol Host | Turns the device answer into a value | CT-005 |
| F05.S03 | P04.C05 IO Mapping | Passes a changed value or an event to its signal | — |
| F05.S04 | P03.C02 Signal Store | Stores the current value of the reference signal | — |
| F05.S05 | P03.C03 Block Host | Calls the connected inputs directly on the current thread | CT-004 |
| F05.S06 | P03.C03 Block Host | If a block is busy or has its own thread, stores the value for it and continues | CT-004 |
| F05.S07 | P03.C03 Block Host | The block processes the value, keeps it, or sends outputs; step 5 repeats | CT-004 |
| F05.S08 | P03.C04 Timer Service | Calls blocks that asked for a cyclic or timed event | CT-004 |
| F05.S09 | P04.C05 IO Mapping | Passes output values to the Driver without waiting | CT-005 |
| F05.S10 | P06.C02 UI Publisher | Sends copies to clients at a limited rate | CT-009 |

## Data and Visible States

- **Data:** Live values with quality and time.
- **States the user can see:** Value, quality, Not current, Faulty

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| Endless loop | P03.C05 stops only its blocks; the state becomes Degraded |
| Block is slow | Reported; an own thread is suggested |
| Too many values | Polled values are reduced to the latest; lost events are reported |
| Device stops answering | Its signals keep the last value and are marked invalid with "!" (XTQ-009) |

## Diagnostics

Path of a value, call duration, number of skipped values.

## Tests

- **F05.T01:** One output to several inputs.
- **F05.T02:** Several outputs to one input: the block can tell them apart.
- **F05.T03:** Latch and inverter loops.
- **F05.T04:** Two devices at the same moment: nothing is lost.
- **F05.T05:** Block with its own thread does not hold up others.
