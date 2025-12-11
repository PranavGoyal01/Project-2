# The Mona Lisa - CPU User Manual

CS 382 - Fall 2025 - Project 2

I pledge my honor that I have abided by the Stevens Honor System.

## Team

| Member             | Responsibilities                                                              |
| ------------------ | ----------------------------------------------------------------------------- |
| Pranav Goyal       | ISA design, ALU, control logic, assembler, manual                             |
| Rais Hills-Mahmood | PC, instruction memory, splitters, register file, data memory, write-back MUX |

## Architecture Overview

**The Mona Lisa** - An 8-bit single-cycle CPU in Logisim-Evolution, named for its simplicity and elegance.

| Feature                | Specification                      |
| ---------------------- | ---------------------------------- |
| Instruction/Data Width | 8 bits                             |
| Registers              | R0-R3 (2-bit encoding: `00`-`11`)  |
| Memory                 | Separate instruction & data memory |
| Operations             | ADD, MUL, LOAD, STORE              |
| Addressing             | Base register + 2-bit offset       |

## Instruction Set

All instructions are **8 bits**. Bit 7 selects category: `1` = Arithmetic, `0` = Memory.

### Arithmetic: `ADD Rd, Rs, Rt` / `MUL Rd, Rs, Rt`

| Bit 7 | Bit 6        | Bits 5-4  | Bits 3-2  | Bits 1-0  |
| ----- | ------------ | --------- | --------- | --------- |
| 1     | 1=ADD, 0=MUL | Rd (dest) | Rs (src1) | Rt (src2) |

-   **ADD R2, R0, R1** → `11100001` = `0xE1` (R2 = R0 + R1)
-   **MUL R1, R2, R3** → `10011011` = `0x9B` (R1 = R2 × R3)

### Memory: `LOAD Rd, (Rbase, offset)` / `STORE Rs, (Rbase, offset)`

| Bit 7 | Bit 6           | Bits 5-4 | Bits 3-2 | Bits 1-0     |
| ----- | --------------- | -------- | -------- | ------------ |
| 0     | 0=LOAD, 1=STORE | Data Reg | Base Reg | Offset (0-3) |

Address = Rbase + offset

-   **LOAD R1, (R3, 1)** → `00011101` = `0x1D` (R1 = mem[R3+1])
-   **STORE R2, (R3, 2)** → `01101110` = `0x6E` (mem[R3+2] = R2)

## Assembler Usage

```bash
python assembler.py <input_file.txt>
# Generates: <name>_instructions.img, <name>_data.img
```

### Assembly File Format

```asm
.data
2 5 3 4             # Initial memory values at addresses 0-3

.text
LOAD R0, (R3, 0)    # Comments start with #
ADD R1, R0, R2
STORE R1, (R3, 1)
```

## Loading into Logisim

1. Run `python assembler.py demo.txt`
2. In Logisim, right-click **Instruction Memory RAM** → **Load Image** → select `demo_instructions.img`
3. Right-click **Data Memory RAM** → **Load Image** → select `demo_data.img`
4. Reset PC to 0, use Ctrl+K for auto-tick

## Demo Program (`demo.txt`)

**Initial Data:** mem[0]=2, mem[1]=5, mem[2]=3, mem[3]=4

**Expected Results:**

| Register | Final Value | Data Memory | Final Value |
|----------|-------------|-------------|-------------|
| R0 | 7 | mem[4] | 7 |
| R1 | 12 | mem[5] | 12 |
| R2 | 19 | mem[6] | 19 |
| R3 | 133 | mem[10] | 133 |
