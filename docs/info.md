## How it works

This design implements a 4-bit synchronous binary
up-counter using Verilog.

The counter increments on each rising clock edge
when the enable input is high. When enable is low,
the counter retains its current value.

The active-low synchronous reset clears the counter
to zero on a rising clock edge.

The counter counts from 0 to 15 before returning
to zero and repeating the counting sequence.

Digital counters are commonly used for event counting,
frequency division, digital clocks, timing circuits,
and control systems.

## How to test

1. Assert rst_n low and apply a rising clock edge.
   Verify that the counter output is zero.
2. Release reset and set enable high.
3. Apply clock pulses and verify that the output
   increments from 0 to 15.
4. Verify that the counter returns to zero after 15.
5. Set enable low and verify that the current
   counter value remains unchanged.
6. Re-enable counting and verify normal operation.
7. Assert reset again and verify that the counter
   returns to zero.

| rst_n | Enable | Next counter state |
|-------|--------|--------------------|
| 0     | X      | 0                  |
| 1     | 0      | Present state      |
| 1     | 1      | (Count + 1) mod 16  |

## External hardware

None.
