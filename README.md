# ⚡ Low-Power ALU Design using Verilog

![Verilog](https://img.shields.io/badge/Verilog-HDL-blue)
![FPGA](https://img.shields.io/badge/FPGA-Design-orange)
![VLSI](https://img.shields.io/badge/VLSI-Low%20Power-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## 📌 Repository
🔗 GitHub Link:  
https://github.com/vyawaha/low-power-alu-verilog.git

---

## 🚀 Project Overview
This project implements a **parameterized Low-Power ALU (8/16/32-bit)** using Verilog HDL.

It supports:
- Arithmetic operations (ADD, SUB, INC, DEC)
- Logical operations (AND, OR, XOR, NOT)
- Shift operations
- Comparison operations
- Low-power techniques (Operand Isolation + Clock Enable)

---

## 🧠 RTL Architecture (IEEE Style)

![Low Power ALU RTL](images/rtl_screenshot.png)

---

## ⚙️ Features
- Parameterized WIDTH (8/16/32-bit)
- 11 ALU operations
- Flags: Zero, Carry, Overflow, Negative
- Operand isolation (reduces switching activity)
- Clock-enable based RTL power control
- Low-power mode (LP_MODE)
- Fully verified using testbench

---

## 🔢 Opcode Table

| Opcode | Operation |
|--------|----------|
| 0000 | ADD |
| 0001 | SUB |
| 0010 | AND |
| 0011 | OR |
| 0100 | XOR |
| 0101 | NOT A |
| 0110 | SHIFT LEFT |
| 0111 | SHIFT RIGHT |
| 1000 | INC |
| 1001 | DEC |
| 1010 | COMPARE |

---

## 📊 Simulation Waveform

![Waveform](images/waveform.png)

---

## 🧪 Testbench Verification

- Self-checking testbench used
- Random stimulus generation
- VCD waveform dump enabled
- All opcode scenarios verified

---

## ⚡ Low Power Design Techniques

This design reduces dynamic power using:

- ✔ Operand Isolation → disables unused functional units  
- ✔ Clock Enable (EN signal) → prevents unnecessary register switching  
- ✔ LP_MODE → reduces switching in shift operations  

---

## 🧾 RTL Design

![RTL Code](images/rtl_screenshot.png)

---

## 📈 Synthesis Report

![Synthesis](images/synthesis_report.png)

---

## 🔋 Power Analysis Concept

Even without silicon tools, power reduction is evaluated using:

- Switching activity in VCD files
- Comparison of LP_MODE vs normal mode
- Toggle reduction observation

---

## 🛠️ Tech Stack

- Verilog HDL
- Icarus Verilog / Vivado
- GTKWave
- Yosys (Synthesis)
- VS Code

---

## 📂 Project Structure
Low-Power-ALU-Verilog/
│
├── rtl/
├── tb/
├── constraints/
├── simulation/
├── waveforms/
├── reports/
├── images/
├── docs/
└── README.md

---

## 📸 Screenshots

### ✔ RTL Design
Add screenshot in:
images/rtl_screenshot.png

### ✔ Simulation Output
images/simulation_run.png


### ✔ Waveform Output

images/waveform.png


### ✔ Synthesis Report

images/synthesis_report.png

## RTL Architecture (IEEE Style)
![RTL](images/rtl_screenshot.png)

---

## 🚀 How to Run

```bash
iverilog -o alu_sim tb/alu_tb.v rtl/alu.v rtl/adder.v
vvp alu_sim
gtkwave waves.vcd

📌 Future Improvements
Pipelined ALU architecture
Carry Lookahead Adder (CLA)
Power gating (UPF-style)
FPGA hardware implementation
AI-based workload optimization

🎯 Learning Outcomes
RTL design in Verilog
Low-power VLSI concepts
Testbench verification
FPGA synthesis flow
Industry-standard ALU design

👨‍💻 Author

Muktai Vyawahare

⭐ Repository

If you like this project:
⭐ Star the repo → https://github.com/vyawaha/low-power-alu-verilog.git