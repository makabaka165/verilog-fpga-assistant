<p align="right">
  <strong>English</strong> | <a href="README.zh-CN.md">简体中文</a>
</p>

<div align="center">

# Verilog FPGA Assistant

**A Vivado-oriented workflow skill for FPGA RTL design, verification, constraints, and timing analysis.**

![Skill](https://img.shields.io/badge/Skill-Verilog%20FPGA%20Assistant-2563eb)
![RTL](https://img.shields.io/badge/RTL-Verilog%20%2F%20SystemVerilog-0f766e)
![Vivado](https://img.shields.io/badge/Vivado-Oriented-8b5cf6)
![License](https://img.shields.io/badge/License-Apache--2.0-111827)

</div>

## Overview

Verilog FPGA Assistant is a local skill for FPGA engineering work. It helps an AI agent move from a hardware request to practical RTL, verification, constraints, Vivado checks, and timing analysis without losing track of assumptions or evidence.

The skill is designed around a hardware-first workflow:

| Area | What the skill emphasizes |
| --- | --- |
| Requirements | Clocks, resets, interfaces, widths, latency, throughput, target device, and CDC assumptions |
| RTL | Synthesizable Verilog/SystemVerilog, explicit widths, reset behavior, FSM/datapath clarity, and synthesis safety |
| Verification | Self-checking testbenches, timeout guards, reset tests, edge cases, scoreboards, and pass/fail criteria |
| Constraints | XDC clocks, generated clocks, IO constraints, CDC intent, and justified timing exceptions |
| Reports | XSim/Vivado logs, synthesis messages, DRC, methodology, utilization, CDC, and timing summaries |
| Closure | Timing-path classification before proposing RTL, XDC, or implementation-strategy fixes |

## Install

Clone this repository:

```powershell
git clone https://github.com/makabaka165/verilog-fpga-assistant.git
cd verilog-fpga-assistant
```

Copy the installable skill folder into your local skills directory:

```powershell
Copy-Item -Recurse skill/verilog-fpga-assistant "$env:USERPROFILE\.codex\skills\verilog-fpga-assistant"
```

The installable skill folder is:

```text
skill/verilog-fpga-assistant/
  SKILL.md
  agents/openai.yaml
  references/
```

## Usage

Ask your agent to use the skill by name:

```text
Use the verilog-fpga-assistant skill to review this Verilog module for synthesis safety, reset behavior, CDC risk, and testbench gaps.
```

For implementation work:

```text
Use verilog-fpga-assistant to implement this FPGA block.
Before writing RTL, list clocks, resets, interfaces, parameters, latency assumptions, CDC handling, and verification strategy.
```

For constraints or timing work:

```text
Use verilog-fpga-assistant to analyze these XDC constraints and Vivado timing reports.
Classify timing paths before proposing RTL or constraint changes.
```

## Skill Workflow

```mermaid
flowchart LR
  R[Requirements] --> A[Architecture Plan]
  A --> RTL[RTL Implementation or Review]
  RTL --> V[Self-checking Verification]
  V --> C[XDC and CDC Review]
  C --> X[Vivado/XSim Evidence]
  X --> T[Timing Classification]
  T --> H[Engineering Handoff]
```

For nontrivial FPGA tasks, the skill asks the agent to produce:

- a concise hardware plan before RTL changes;
- synthesizable RTL aligned with project language/style;
- self-checking testbench guidance and pass/fail criteria;
- XDC constraint reasoning with hardware justification;
- Vivado/XSim report interpretation when tool output is available;
- timing root-cause classification before fixes;
- residual risks and checks not yet run.

## Repository Contents

```text
.
|-- README.md
|-- README.zh-CN.md
|-- LICENSE
|-- NOTICE
|-- ATTRIBUTIONS.md
|-- LEGAL_REVIEW.md
`-- skill/
    `-- verilog-fpga-assistant/
        |-- SKILL.md
        |-- agents/
        |   `-- openai.yaml
        `-- references/
            |-- rtl-style-guidelines.md
            |-- vivado-rtl-guidelines.md
            |-- vivado-xdc-guidelines.md
            |-- timing-closure.md
            |-- rtl-patterns.md
            |-- testbench-patterns.md
            `-- vivado-mcp-workflow.md
```

## Design Boundaries

- This skill is not a replacement for simulation, synthesis, implementation, timing closure, CDC review, DRC, methodology review, or board-level signoff.
- Timing exceptions must describe real hardware intent; they should not hide failing paths.
- Board readiness requires correct pin constraints, IO standards, voltage compatibility, configuration settings, and external IO timing when applicable.
- Vendor documentation should be consulted for exact tool behavior and device-specific details.

## Validation

The installable skill folder has been checked with the standard skill validator:

```text
Skill is valid!
```

## Legal Notes

This project is independently written and is not affiliated with, endorsed by, or sponsored by AMD/Xilinx, lowRISC, or any third-party skill project. Product and project names are used only for compatibility, attribution, and technical context.

See [ATTRIBUTIONS.md](ATTRIBUTIONS.md), [NOTICE](NOTICE), and [LEGAL_REVIEW.md](LEGAL_REVIEW.md).

## License

Apache License 2.0. See [LICENSE](LICENSE).

