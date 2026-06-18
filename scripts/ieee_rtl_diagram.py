from graphviz import Digraph
import os

os.makedirs("images", exist_ok=True)

dot = Digraph("IEEE_LOW_POWER_ALU", format="png")

# ================= TITLE =================
dot.attr(label="Low-Power ALU (IEEE RTL Architecture)\nParameterizable WIDTH + Low Power Techniques",
         labelloc="t",
         fontsize="18",
         fontname="Helvetica")

# ================= INPUTS =================
with dot.subgraph(name="cluster_inputs") as c:
    c.attr(label="INPUT INTERFACE", style="filled", color="lightgrey")

    c.node("A", "A [W-1:0]")
    c.node("B", "B [W-1:0]")
    c.node("OP", "OPCODE [3:0]")
    c.node("EN", "ENABLE (EN)")
    c.node("LP", "LOW POWER MODE")
    c.node("CLK", "CLOCK")

# ================= CONTROL =================
with dot.subgraph(name="cluster_control") as c:
    c.attr(label="CONTROL UNIT", style="filled", color="lightblue")

    c.node("DEC", "OPCODE DECODER")
    c.node("LPC", "LOW POWER CONTROL\n(Operand Isolation + Clock Enable)")

# ================= DATAPATH =================
with dot.subgraph(name="cluster_datapath") as c:
    c.attr(label="DATAPATH", style="filled", color="lightyellow")

    c.node("ADD", "ARITHMETIC UNIT\nADD / SUB")
    c.node("LOG", "LOGIC UNIT\nAND OR XOR NOR")
    c.node("SHF", "SHIFT UNIT")
    c.node("CMP", "COMPARE UNIT (SLT)")
    c.node("MUX", "RESULT MUX")
    c.node("REG", "OUTPUT REGISTER")

# ================= FLAGS =================
with dot.subgraph(name="cluster_flags") as c:
    c.attr(label="STATUS FLAGS", style="filled", color="lightgreen")

    c.node("FLAG", "Z | N | C | V")

# ================= CONNECTIONS =================

# Inputs → Control
dot.edge("OP", "DEC")

# Control → Datapath
dot.edge("DEC", "ADD")
dot.edge("DEC", "LOG")
dot.edge("DEC", "SHF")
dot.edge("DEC", "CMP")

# Inputs → Datapath
for u in ["ADD", "LOG", "SHF", "CMP"]:
    dot.edge("A", u)
    dot.edge("B", u)

# Datapath → MUX
dot.edge("ADD", "MUX")
dot.edge("LOG", "MUX")
dot.edge("SHF", "MUX")
dot.edge("CMP", "MUX")

# MUX → Register
dot.edge("MUX", "REG")

# Register → Flags
dot.edge("REG", "FLAG")

# Low power control
dot.edge("EN", "LPC")
dot.edge("LP", "LPC")
dot.edge("CLK", "LPC")

# Gating effects (dashed = power intent)
dot.edge("LPC", "ADD", style="dashed", label="gating")
dot.edge("LPC", "LOG", style="dashed", label="gating")
dot.edge("LPC", "SHF", style="dashed", label="gating")

# ================= OUTPUT =================
dot.render("images/rtl_screenshot", cleanup=True)

print("IEEE-grade RTL diagram generated successfully")