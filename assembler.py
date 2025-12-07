import sys

# --- The Rules (Based on your Manual) ---
# Bit 7: 0=Memory, 1=Math
# Memory (0): Bit 6 (0=Load, 1=Store)
# Math   (1): Bit 6 (0=Add,  1=Sub)

def assemble(input_file, output_file):
    with open(input_file, 'r') as f:
        lines = f.readlines()

    hex_codes = []

    # Helper to convert "R2" -> "10" (binary)
    def reg_to_bin(reg_str):
        num = int(reg_str.replace('R', '').replace(',', '').strip())
        return f"{num:02b}" # Formats as 2-bit binary

    # Helper to convert "#3" or "3" -> "11" (binary)
    def imm_to_bin(imm_str):
        # Cleans up "2(R1)" format to just get the "2"
        clean = imm_str.split('(')[0].strip()
        num = int(clean)
        return f"{num:02b}"

    print("v2.0 raw") # Logisim Requirement Header

    for line in lines:
        parts = line.upper().split()
        if not parts: continue # Skip empty lines

        cmd = parts[0]
        machine_code = ""

        # --- ARITHMETIC (Bit 7 = 1) ---
        if cmd in ["ADD", "SUB"]:
            # Format: ADD R1, R2, R3
            # Bit 7: 1
            # Bit 6: 0 for ADD, 1 for SUB

            opcode_type = "1"
            op_func = "0" if cmd == "ADD" else "1"

            rd = reg_to_bin(parts[1]) # Dest
            rs = reg_to_bin(parts[2]) # Source A
            rt = reg_to_bin(parts[3]) # Source B

            machine_code = opcode_type + op_func + rd + rs + rt

        # --- MEMORY (Bit 7 = 0) ---
        elif cmd in ["LOAD", "STORE"]:
            # Format: LOAD R1, 2(R2)
            # Bit 7: 0
            # Bit 6: 0 for LOAD, 1 for STORE

            opcode_type = "0"
            op_func = "0" if cmd == "LOAD" else "1"

            # Parse: LOAD R1, 2(R2)
            data_reg = reg_to_bin(parts[1]) # The register to load into / store from

            # Parsing the "2(R2)" part is tricky
            offset_part = parts[2]
            offset_val = offset_part.split('(')[0] # Gets '2'
            base_reg_str = offset_part.split('(')[1].replace(')', '') # Gets 'R2'

            offset_bits = imm_to_bin(offset_val)
            base_reg_bits = reg_to_bin(base_reg_str)

            # Manual Order: Data Reg (5-4), Addr Reg (3-2), Offset (1-0)
            machine_code = opcode_type + op_func + data_reg + base_reg_bits + offset_bits

        # Convert binary string to Hex
        hex_val = hex(int(machine_code, 2))[2:].upper()
        if len(hex_val) == 1: hex_val = "0" + hex_val # Ensure 2 digits (e.g., "A" -> "0A")

        print(hex_val, end=" ") # Prints to screen for copy-pasting

# Run it: python assembler.py input.txt
if __name__ == "__main__":
    # You can change 'demo.txt' to your filename
    assemble('demo.txt', 'out.img')