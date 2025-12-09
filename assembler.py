# assembler.py
# Assembles instructions for The Mona Lisa CPU (bit7 = arithmetic)

import sys


def assemble(input_file, output_file=None):
    with open(input_file, 'r') as f:
        lines = f.readlines()

    # Collect output lines
    output_lines = []
    output_lines.append("v2.0 raw")  # Required header for Logisim image files

    def reg_to_bin(reg_str):
        num = int(reg_str.replace('R', '').replace(',', '').strip())
        return f"{num:02b}"

    def imm_to_bin(imm_str):
        clean = imm_str.strip().replace(')', '')
        num = int(clean)
        return f"{num:02b}"

    hex_values = []
    for line in lines:
        line = line.split('#')[0].strip()
        if not line:
            continue

        parts = line.upper().split()
        cmd = parts[0]
        machine_code = ""

        if cmd in ["ADD", "MUL"]:
            # Bit 7 = 1 → Arithmetic
            bit7 = "1"
            op = "1" if cmd == "ADD" else "0"
            rd = reg_to_bin(parts[1])
            rs = reg_to_bin(parts[2])
            rt = reg_to_bin(parts[3])
            machine_code = bit7 + op + rd + rs + rt

        elif cmd in ["LOAD", "STORE"]:
            # Bit 7 = 0 → Memory
            # Syntax: LOAD Rd, (Rbase, offset)
            bit7 = "0"
            op = "0" if cmd == "LOAD" else "1"
            data_reg = reg_to_bin(parts[1])
            # Parse (Rn, X) format
            addr_part = parts[2].replace('(', '')  # Remove leading (
            base_reg = addr_part.replace(',', '')  # Rn
            offset_val = parts[3]                   # X)
            base_reg_bits = reg_to_bin(base_reg)
            offset_bits = imm_to_bin(offset_val)
            machine_code = bit7 + op + data_reg + base_reg_bits + offset_bits

        else:
            raise ValueError(f"Unknown instruction: {cmd}")

        hex_val = hex(int(machine_code, 2))[2:].lower()
        if len(hex_val) == 1:
            hex_val = "0" + hex_val
        hex_values.append(hex_val)

    output_lines.append(" ".join(hex_values))

    # Write to file or stdout
    if output_file:
        with open(output_file, 'w', newline='\n') as f:
            f.write('\n'.join(output_lines) + '\n')
        print(f"Output written to {output_file}")
    else:
        for line in output_lines:
            print(line)

# Run from terminal:
# python assembler.py demo.txt output.img
# Or: python assembler.py demo.txt (prints to stdout)
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python assembler.py <input_file> [output_file]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    assemble(input_file, output_file)
