from graphviz import Digraph
import os

os.makedirs("images", exist_ok=True)

dot = Digraph("LOW_POWER_ALU", format="png")

# ================= INPUTS =================
dot.node("A", "A[W-1:0]")
dot.node("B", "B[W-1:0]")
dot.node("OP", "OPCODE[3:0]")
dot.node("EN", "EN")
dot.node("LP", "LP_MODE")
dot.node("CLK", "CLK")

# ================= CONTROL =================
dot.node("CTRL", "OPCODE DECODER")

dot.edge("OP", "CTRL")

# ================= LOW POWER =================
dot.node("LPC", "LOW POWER CONTROL\n(EN + LP_MODE + Isolation)")

dot.edge("EN", "LPC")
dot.edge("LP", "LPC")
dot.edge("CLK", "LPC")

# ================= UNITS =================
dot.node("ADD", "ADD/SUB UNIT")
dot.node("LOGIC", "LOGIC UNIT\nAND OR XOR")
dot.node("SHIFT", "SHIFT UNIT")
dot.node("CMP", "COMPARE UNIT")

# Control → Units
dot.edge("CTRL", "ADD")
dot.edge("CTRL", "LOGIC")
dot.edge("CTRL", "SHIFT")
dot.edge("CTRL", "CMP")

# Inputs → Units
for u in ["ADD","LOGIC","SHIFT","CMP"]:
    dot.edge("A", u)
    dot.edge("B", u)

# ================= MUX =================
dot.node("MUX", "MUX SELECT")

dot.edge("ADD", "MUX")
dot.edge("LOGIC", "MUX")
dot.edge("SHIFT", "MUX")
dot.edge("CMP", "MUX")

# ================= OUTPUT =================
dot.node("REG", "OUTPUT REGISTER (Y)")

dot.edge("MUX", "REG")

# ================= FLAGS =================
dot.node("FLAG", "FLAGS\nZ N C V")

dot.edge("REG", "FLAG")

# ================= LOW POWER GATES =================
dot.edge("LPC", "ADD", style="dashed")
dot.edge("LPC", "LOGIC", style="dashed")
dot.edge("LPC", "SHIFT", style="dashed")

# ================= SAVE =================
dot.render("images/rtl_screenshot", cleanup=True)

print("RTL diagram generated successfully")