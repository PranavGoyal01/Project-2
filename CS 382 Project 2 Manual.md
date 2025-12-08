# CS 382 Project 2 Manual

Date: 12/7/2025

Pledge: We pledge our honor that we have abided by the Stevens Honor System

Names

-   Pranav Goyal
    -   Instruction design, Hardware (ALU), Assembler, Manual/Demo
-   Rais Hills-Mahmood
    -   Hardware (PC, instruction memory, splitters - decoding the bits, register file, data memory, write-back)

8-Bit CPU

Bit 7 for arithmetic vs memory operation

If bit 7 is 1 (memory)

-   Bit 6 for operation type (0=load/1=store)
-   Bit 5-4 for data registry
    -   If Loading: Put the retrieved memory data INTO this register
    -   If Storing: Take the data FROM this register
-   Bit 3-2 for address registry (base address)
-   Bit 1-0 for offset (add to base address)

If bit 7 is 0 (arithmetic)

-   Bit 6 for operation type (0=subtract/1=add)
-   Bits 5-4 for destination registry
-   Bits 3-2 for source A registry
-   Bits 1-0 for source B registry
