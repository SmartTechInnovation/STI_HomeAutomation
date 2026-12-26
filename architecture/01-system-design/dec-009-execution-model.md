# STIx Automation — DEC-009: Block Execution Model

- **Document status:** execution model CONFIRMED by the owner on 2026-12-25 (Section 1), including that an endless loop stops only its own blocks (Section 6); the other supporting rules in Sections 3 to 7 are PROPOSED; EXQ-002 is open
- **Primary sources:** owner's description of 2026-12-25, [Product Vision and Requirements](../00-product/vision-and-requirements.md), [Runtime](../03-runtime.md), [Decisions and Risks](../07-decisions-risks.md)
- **Related document:** [Container Architecture](containers.md)
- **Evidence boundary:** target design; Section 8 describes a small prototype, not a Core implementation

## 1. Confirmed Model

1. Every block has inputs and outputs.
2. Each input is a callback.
3. Each output keeps a list of callbacks, one for each connected input.
4. When a value changes, the output calls those callbacks directly. This gives the fastest possible response.
5. A block does not have to react every time. It can save the value and wait for another external event or for a cyclic event.
6. If needed, a block can have its own thread, so that a block that waits or takes long does not hold up other blocks.

This agrees with D-003, D-005, FR-013 and FR-015.

```mermaid
flowchart LR
    D[Driver receives a value] -->|direct callback| A[Block A]
    A -->|direct callback| B[Block B<br/>saves the value and waits]
    T[Cyclic event] -->|callback| B
    A -->|callback only stores the value| C[Block C<br/>own thread]
    C -->|direct callback, later| E[Block E]
```

## 2. What Follows from This Model

**INFERRED:** "called directly" means that the callback runs on the thread that produced the value. For a Driver value, that is the Driver's thread.

| Consequence | Meaning |
| --- | --- |
| Fast response | No queue or thread change between a Driver and a normal block. |
| Several threads run blocks | Two Drivers, a cyclic event and a block with its own thread can reach the same block at the same moment. Section 3 is therefore required. |
| A slow normal block holds up its caller | It delays the Driver and every block after it in the chain. Such a block needs its own thread. |
| Order between Drivers can vary | Two values that arrive almost together can be processed in either order. A block must not depend on the order of values from different sources. |

## 3. Safe Hand-Over Between Threads

**Rule: only one thread is ever inside a given block instance.** Core guarantees this, so block authors do not have to.

| Situation | What Core Does |
| --- | --- |
| The block is free | Calls it immediately on the current thread. |
| Another thread is inside the block | Stores the value for that block and returns at once. The thread already inside processes it before leaving. |
| The value comes back to a block that is still being processed | The same: it is stored and processed next, not called inside itself. |
| The block has its own thread | The callback stores the value and wakes the block's thread. The caller continues immediately. |

No thread waits for another block to finish. Two chains that cross each other therefore cannot block each other forever.

**Stored values** keep their order. Core may keep only the latest value for polled measurements, but it never drops events, such as a button press, without reporting it. The storage has a limit, and reaching it is reported as an error.

## 4. Blocks with Their Own Thread

| Topic | Proposed Rule |
| --- | --- |
| **Who decides** | Only the block author, in the descriptor (CONFIRMED by the owner, 2026-12-26). For the installer, a block is a black box with predictable behavior. |
| **When it is needed** | When the block waits for something, such as a network answer, a file or a long calculation. |
| **When it is not needed** | For a delay or a repeated action. A cyclic or timed event does this without a thread. |
| **Outputs** | The block sends values from its own thread, and the connected blocks are called directly on it. |
| **Stopping** | Every wait must have a time limit or react to a stop request. A thread that never returns cannot be ended safely without restarting Core Runtime. |
| **Number of threads** | Limited for each platform base, together with DEC-004. |
| **What it does not solve** | A crash in the block still stops Core Runtime. A thread separates waiting, not faults. |

## 5. Cyclic and Timed Events

- A block asks for a call at an interval or at a given time. Core keeps the timers, so blocks do not need a thread for this.
- A late cyclic call is made once and is not repeated for each missed interval. The delay is visible in diagnostics.
- Timer calls follow the same rule as every other callback: one thread inside a block at a time.

## 6. Loops

FR-016 allows loops and requires that propagation ends.

**PROPOSED rule:**

1. A value that comes back to a block in progress is stored first (Section 3). The program therefore does not call itself without end and crash.
2. Every value carries a step count. The count grows with each block and continues across threads. A new Driver value or cyclic event starts again at zero.
3. A chain without a loop can never have more steps than the project has blocks. A chain that goes clearly beyond this number is an endless loop.
4. A second limit covers the total number of calls caused by one event, because loops that share a block can multiply.
5. At either limit, Core stops that chain and reports the blocks to Studio.
6. A useful feedback loop, such as a latch, ends by itself because its values stop changing.
7. Studio warns about loops during editing, but does not forbid them.

**CONFIRMED (2026-12-25):** an endless loop stops only the blocks in the loop. They are shown as faulty in Studio, and the rest of the program keeps running in Degraded state. FR-047 now says this.

**PROPOSED details:** values from the stopped blocks are marked as faulty. Physical outputs that depend on them go off, like the outputs in CNQ-002. The blocks start again when the installer clears the fault or deploys a corrected project.

## 7. Block Interface

| Operation | Direction |
| --- | --- |
| Create and destroy an instance, with its properties | Core → block |
| Receive a value: input, source, value, type, quality, time | Core → block |
| Receive a cyclic or timed call | Core → block |
| Stop request, for blocks with their own thread | Core → block |
| Send an output value | Block → Core |
| Request or cancel a cyclic or timed call | Block → Core |
| Report an error | Block → Core |

The source is included so that a block with several connections on one input can combine them. Quality marks old or faulty values.

If one event reaches a block by two paths, the block is called twice, and the first call can still see the old value from the other path. Block authors must be told this.

Core measures how long each call takes and reports normal blocks that are too slow. Studio can then suggest an own thread for them.

## 8. Prototype Result

A small C++ program tested the hand-over and step-count rules. It was also run with a tool that detects unsafe access between threads, which reported nothing.

| Test | Result |
| --- | --- |
| Four threads send 800,000 values through two blocks connected to each other | All expected results arrived; no block was entered twice at once; nothing locked up |
| Endless loop of three blocks, one with its own thread | Stopped at the configured limit |
| Block that waits 50 ms, without its own thread | The caller was held for about 50 ms |
| The same block with its own thread | The caller was held for well under 1 ms |

**Not tested:** the total-call limit, full storage, timers, and speed on a real controller. Response time under DEC-003 still has to be measured there.

## 9. Answered Question

| ID | Question | Answer of the Owner, 2026-12-26 |
| --- | --- | --- |
| **EXQ-002** | May the installer give a block its own thread, or only the block author? | Only the author. |
