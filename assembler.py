import sys
import os


def assemble_instructions(lines):
    def reg_to_bin(reg_str):
        num = int(reg_str.replace('R', '').replace(',', '').strip())
        return f"{num:02b}"

    def imm_to_bin(imm_str):
        clean = imm_str.strip().replace(')', '')
        num = int(clean)
        return f"{num:02b}"

    hex_values = []
    for line in lines:
        parts = line.upper().split()
        cmd = parts[0]
        machine_code = ""

        if cmd in ["ADD", "MUL"]:
            bit7 = "1"
            op = "1" if cmd == "ADD" else "0"
            rd = reg_to_bin(parts[1])
            rs = reg_to_bin(parts[2])
            rt = reg_to_bin(parts[3])
            machine_code = bit7 + op + rd + rs + rt

        elif cmd in ["LOAD", "STORE"]:
            bit7 = "0"
            op = "0" if cmd == "LOAD" else "1"
            data_reg = reg_to_bin(parts[1])
            addr_part = parts[2].replace('(', '')
            base_reg = addr_part.replace(',', '')
            offset_val = parts[3]
            base_reg_bits = reg_to_bin(base_reg)
            offset_bits = imm_to_bin(offset_val)
            machine_code = bit7 + op + data_reg + base_reg_bits + offset_bits

        else:
            raise ValueError(f"Unknown instruction: {cmd}")

        hex_val = hex(int(machine_code, 2))[2:].lower()
        if len(hex_val) == 1:
            hex_val = "0" + hex_val
        hex_values.append(hex_val)

    return hex_values


def assemble_data(lines):
    hex_values = []
    for line in lines:
        values = line.split()
        for val in values:
            val = val.strip()
            if val.startswith('0x') or val.startswith('0X'):
                num = int(val, 16)
            else:
                num = int(val)
            hex_val = hex(num)[2:].lower()
            if len(hex_val) == 1:
                hex_val = "0" + hex_val
            hex_values.append(hex_val)
    return hex_values


def write_img(hex_values, output_file):
    output_lines = ["v2.0 raw"]
    output_lines.append(" ".join(hex_values))
    with open(output_file, 'w', newline='\n') as f:
        f.write('\n'.join(output_lines) + '\n')


def assemble(input_file):
    """
    Assemble a file containing .data and .text segments.
    Generates two output files: *_instructions.img and *_data.img
    """
    output_prefix = os.path.splitext(input_file)[0]

    with open(input_file, 'r') as f:
        lines = f.readlines()

    # Parse segments
    data_lines = []
    text_lines = []
    current_segment = None

    for line in lines:
        # Remove comments and strip whitespace
        line = line.split('#')[0].strip()
        if not line:
            continue

        # Check for segment directives
        if line.lower() == '.data':
            current_segment = 'data'
            continue
        elif line.lower() == '.text':
            current_segment = 'text'
            continue

        # Add line to appropriate segment
        if current_segment == 'data':
            data_lines.append(line)
        elif current_segment == 'text':
            text_lines.append(line)

    # Generate output files
    if text_lines:
        instr_hex = assemble_instructions(text_lines)
        instr_output = f"{output_prefix}_instructions.img"
        write_img(instr_hex, instr_output)
        print(f"Instructions written to {instr_output}")

    if data_lines:
        data_hex = assemble_data(data_lines)
        data_output = f"{output_prefix}_data.img"
        write_img(data_hex, data_output)
        print(f"Data written to {data_output}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python assembler.py <input_file>")
        print("")
        print("Example:")
        print("  python assembler.py demo.asm")
        print("    -> Outputs: demo_instructions.img, demo_data.img")
        sys.exit(1)

    assemble(sys.argv[1])
