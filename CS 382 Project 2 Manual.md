# The Mona Lisa - CPU User Manual

**CS 382 - Computer Architecture and Organization**
**Fall 2025 - Project 2**

---

## Pledge

I pledge my honor that I have abided by the Stevens Honor System.

---

## Team Members & Job Descriptions

Pranav Goyal - Instruction set design, Hardware (ALU, control logic), Assembler program, Manual & Demo

Rais Hills-Mahmood - Hardware (PC, instruction memory, splitters/decoding, register file, data memory, write-back MUX)

---

## Architecture Description

The Mona Lisa is an 8-bit single-cycle CPU implemented in Logisim-Evolution. It was named the "Mona Lisa" because of its simplicity and elegance in design.

### Key Specifications

| Feature           | Description                            |
| ----------------- | -------------------------------------- |
| Clock             | Single-cycle (sequential) datapath     |
| Instruction Width | 8 bits                                 |
| Data Width        | 8 bits                                 |
| Registers         | 4 registers (R0, R1, R2, R3)           |
| Memory            | Separate instruction and data memory   |
| Addressing        | Base register + 2-bit immediate offset |

### Register File

The CPU has 4 8-bit registers:

| Register | Encoding | Description                |
| -------- | -------- | -------------------------- |
| R0       | `00`     | General purpose register 0 |
| R1       | `01`     | General purpose register 1 |
| R2       | `10`     | General purpose register 2 |
| R3       | `11`     | General purpose register 3 |

All registers are initialized to 0 on reset.

### Supported Operations

| Operation          | Mnemonic | Description                                                           |
| ------------------ | -------- | --------------------------------------------------------------------- |
| **Addition**       | `ADD`    | Adds two register values, stores result in destination register       |
| **Multiplication** | `MUL`    | Multiplies two register values, stores result in destination register |
| **Load**           | `LOAD`   | Loads a value from data memory into a register                        |
| **Store**          | `STORE`  | Stores a register value to data memory                                |

---

## Instruction Set Architecture

### Instruction Format Overview

All instructions are **8 bits** wide. Bit 7 (MSB) determines the instruction category:

| Bit 7 | Category                        |
| ----- | ------------------------------- |
| `0`   | Memory operations (LOAD/STORE)  |
| `1`   | Arithmetic operations (ADD/MUL) |

---

### Arithmetic Instructions (Bit 7 = 1)

**Format:** `ADD Rd, Rs, Rt` or `MUL Rd, Rs, Rt`

| Bit 7  | Bit 6        | Bits 5-4    | Bits 3-2 | Bits 1-0 |
| ------ | ------------ | ----------- | -------- | -------- |
| OpCode | OpFunc       | Rd          | Rs       | Rt       |
| 1      | 0=MUL, 1=ADD | Destination | Source A | Source B |

**Bit Field Explanation:**

-   **Bit 7 (OpCode):** `1` indicates arithmetic instruction
-   **Bit 6 (OpFunc):** `0` = Multiply, `1` = Add
-   **Bits 5-4 (Rd):** 2 bits to select 1 of 4 destination registers
-   **Bits 3-2 (Rs):** 2 bits to select 1 of 4 source registers (first operand)
-   **Bits 1-0 (Rt):** 2 bits to select 1 of 4 source registers (second operand)

#### ADD - Addition

```bash
ADD Rd, Rs, Rt      # Rd = Rs + Rt
```

**Example:** `ADD R2, R0, R1` → R2 = R0 + R1

-   Binary: `1 1 10 00 01` = `11100001` = `0xE1`

#### MUL - Multiplication

```bash
MUL Rd, Rs, Rt      # Rd = Rs × Rt
```

**Example:** `MUL R1, R2, R3` → R1 = R2 × R3

-   Binary: `1 0 01 10 11` = `10011011` = `0x9B`

---

### Memory Instructions (Bit 7 = 0)

**Format:** `LOAD Rd, (Rbase, offset)` or `STORE Rs, (Rbase, offset)`

| Bit 7  | Bit 6           | Bits 5-4 | Bits 3-2     | Bits 1-0  |
| ------ | --------------- | -------- | ------------ | --------- |
| OpCode | OpFunc          | Data Reg | Base Reg     | Offset    |
| 0      | 0=LOAD, 1=STORE | Register | Base Address | Immediate |

**Bit Field Explanation:**

-   **Bit 7 (OpCode):** `0` indicates memory instruction
-   **Bit 6 (OpFunc):** `0` = Load, `1` = Store
-   **Bits 5-4 (Data Reg):** 2 bits to select register for data transfer
-   **Bits 3-2 (Base Reg):** 2 bits to select register containing base address
-   **Bits 1-0 (Offset):** 2-bit immediate offset (0-3), added to base address

**Memory Address Calculation:** `Address = Rbase + offset`

#### LOAD - Load from Memory

```bash
LOAD Rd, (Rbase, offset)    # Rd = Memory[Rbase + offset]
```

| Field | OpCode | OpFunc | Rd  | Rbase | Offset |
| ----- | ------ | ------ | --- | ----- | ------ |
| Bits  | 7      | 6      | 5-4 | 3-2   | 1-0    |
| Value | 0      | 0      | xx  | xx    | xx     |

**Example:** `LOAD R1, (R3, 1)` → R1 = Memory[R3 + 1]

-   Binary: `0 0 01 11 01` = `00011101` = `0x1D`

#### STORE - Store to Memory

```bash
STORE Rs, (Rbase, offset)   # Memory[Rbase + offset] = Rs
```

| Field | OpCode | OpFunc | Rs  | Rbase | Offset |
| ----- | ------ | ------ | --- | ----- | ------ |
| Bits  | 7      | 6      | 5-4 | 3-2   | 1-0    |
| Value | 0      | 1      | xx  | xx    | xx     |

**Example:** `STORE R2, (R3, 2)` → Memory[R3 + 2] = R2

-   Binary: `0 1 10 11 10` = `01101110` = `0x6E`

---

## Assembler Usage

The assembler (`assembler.py`) translates assembly source files into Logisim-compatible image files.

### Command Syntax

```bash
python assembler.py <input_file> [output_file]
```

| Argument        | Description                                                             |
| --------------- | ----------------------------------------------------------------------- |
| `<input_file>`  | Assembly source file (e.g., `demo.txt`)                                 |
| `[output_file]` | Optional output file (e.g., `test.img`). If omitted, prints to terminal |

### Example Usage

```bash
# Assemble to a file
python assembler.py demo.txt test.img

# Assemble to terminal
python assembler.py demo.txt
```

### Assembly Syntax

#### Comments

Use `#` for comments. Everything after `#` on a line is ignored.

```asm
ADD R0, R0, R1    # This is a comment
```

#### Arithmetic Instructions

```asm
ADD Rd, Rs, Rt    # Rd = Rs + Rt
MUL Rd, Rs, Rt    # Rd = Rs × Rt
```

#### Memory Instructions

```asm
LOAD Rd, (Rbase, offset)    # Rd = Memory[Rbase + offset]
STORE Rs, (Rbase, offset)   # Memory[Rbase + offset] = Rs
```

-   `offset` is a 2-bit immediate value (0, 1, 2, or 3)
-   Registers are written as R0, R1, R2, or R3

---

## Loading Programs into Logisim

### Step 1: Assemble Your Program

```bash
python assembler.py demo.txt test.img
```

### Step 2: Load Instruction Memory

1. Open `CPU.circ` in Logisim-Evolution
2. Right-click on the Instruction Memory RAM
3. Select Load Image...
4. Choose your assembled `.img` file (e.g., `test.img`)

### Step 3: Initialize Data Memory

1. Right-click on the
   Data Memory RAM
2. Select Load Image... or Edit Contents...
3. Set initial values as required by your program

### Step 4: Run the Simulation

1. Reset the CPU (set PC to 0)
2. Use Ctrl+K to enable auto-tick
3. Observe changes in Data Memory and Registers

---

## Demo Program

The file `demo.txt` contains a comprehensive test that exercises all four instructions.

### Initial Data Memory Setup

| Address | Value (Hex) |
| ------- | ----------- |
| 0       | 0x02        |
| 1       | 0x05        |
| 2       | 0x03        |
| 3       | 0x04        |

### Expected Results

**Final Register Values:**

| Register | Value (Hex) | Value (Dec) |
| -------- | ----------- | ----------- |
| R0       | 0x07        | 7           |
| R1       | 0x0C        | 12          |
| R2       | 0x13        | 19          |
| R3       | 0x85        | 133         |

**Final Data Memory Changes:**

| Address | Value (Hex) | Value (Dec) | Source   |
| ------- | ----------- | ----------- | -------- |
| 4       | 0x07        | 7           | STORE R0 |
| 5       | 0x0C        | 12          | STORE R1 |
| 6       | 0x13        | 19          | STORE R2 |
| 10      | 0x85        | 133         | STORE R3 |
