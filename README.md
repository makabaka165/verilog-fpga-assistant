<p align="right">
  <strong>English</strong> | <a href="README.zh-CN.md">简体中文</a>
</p>

<div align="center">

# Verilog FPGA Assistant

**A single-agent Codex skill for Vivado-oriented Verilog/SystemVerilog FPGA work.**

![Skill](https://img.shields.io/badge/Skill-Verilog%20FPGA%20Assistant-2563eb)
![Mode](https://img.shields.io/badge/Mode-Single%20Agent-0f766e)
![Vivado](https://img.shields.io/badge/Vivado-Oriented-8b5cf6)
![License](https://img.shields.io/badge/License-Apache--2.0-111827)

</div>

## What This Skill Is For

Verilog FPGA Assistant is the compact FPGA assistant skill: use it for everyday RTL, testbench, XDC, Vivado/XSim report, and timing-analysis tasks where one agent can do the work directly.

It is designed to make an AI agent behave more like an FPGA engineer: classify the task branch, gather hardware facts, load only the relevant reference, act on the artifact, verify what can be verified, and hand off assumptions plus residual risk.

Use this skill for:

| Branch | Typical tasks |
| --- | --- |
| RTL implementation | Counters, PWM, FSMs, UART/SPI-style blocks, FIFOs, ready/valid slices, synchronizers |
| RTL review | Synthesis safety, reset behavior, CDC risk, width issues, inferred memories/DSPs |
| Testbenches | Self-checking tests, timeout guards, scoreboards, reset and boundary coverage |
| Constraints | XDC clocks, generated clocks, IO timing, clock groups, false/multicycle path review |
| Vivado reports | XSim logs, synthesis warnings, utilization, DRC, methodology, timing summaries |
| Timing debug | Path classification before proposing RTL or XDC changes |

For heavier work that benefits from explicit AI hardware roles, handoff packets, evidence ledgers, and Orchestrator arbitration, use [fpga-multi-agent-team](https://github.com/makabaka165/fpga-multi-agent-team) instead.

## Install

Clone the repository:

```powershell
git clone https://github.com/makabaka165/verilog-fpga-assistant.git
cd verilog-fpga-assistant
```

Copy the installable skill folder into your Codex skills directory.

PowerShell:

```powershell
$dest = "$env:USERPROFILE\.codex\skills\verilog-fpga-assistant"
Remove-Item -Recurse -Force $dest -ErrorAction SilentlyContinue
Copy-Item -Recurse skill/verilog-fpga-assistant $dest
```

Bash:

```bash
mkdir -p ~/.codex/skills
rm -rf ~/.codex/skills/verilog-fpga-assistant
cp -R skill/verilog-fpga-assistant ~/.codex/skills/
```

The installable folder is:

```text
skill/verilog-fpga-assistant/
  SKILL.md
  agents/openai.yaml
  references/
```

## Usage

Ask Codex or another compatible agent to use the skill by name:

```text
Use verilog-fpga-assistant to implement a parameterized PWM module.
Before writing RTL, list clocks, resets, interfaces, widths, assumptions, and verification strategy.
```

Review RTL:

```text
Use verilog-fpga-assistant to review this Verilog module for synthesis safety,
reset behavior, CDC risk, timing risk, and testbench gaps.
```

Analyze constraints and timing reports:

```text
Use verilog-fpga-assistant to analyze these XDC constraints and Vivado timing reports.
Classify failing paths before proposing RTL or constraint changes.
```

## Runtime Contract

For nontrivial FPGA tasks, the skill steers the agent to report:

- `Branch`: primary branch and any secondary branches.
- `Hardware facts`: clocks, resets, interfaces, widths, CDC, target assumptions, and hardware-changing unknowns.
- `Artifacts`: changed or proposed RTL/testbench/XDC/report work, with integration notes.
- `Evidence`: checks run, checks not run, and why.
- `Residual risk`: unverified behavior and the next engineering check.

## Workflow

```mermaid
flowchart LR
  B[Classify branch] --> F[Gather hardware facts]
  F --> P[Plan hardware intent]
  P --> R[Load relevant reference]
  R --> A[Implement, review, or debug]
  A --> V[Verify with available checks]
  V --> H[Handoff evidence and risk]
```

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

## Validation Status

This version has been checked as a Codex skill package:

```text
quick_validate.py: passed
agents/openai.yaml: parsed successfully
```

It was also smoke-tested during development with Vivado 2024.2 on a small PWM example:

```text
XSim behavioral simulation: PASS
Vivado synthesis: completed with 0 errors and 0 critical warnings
Implementation / bitstream: not run
```

Board-level readiness still requires real board constraints, pin locations, I/O standards, configuration voltage, external I/O timing where applicable, and post-implementation timing/DRC/methodology evidence.

## Design Boundaries

- This skill does not replace simulation, synthesis, implementation, timing closure, CDC review, DRC, methodology review, or board-level signoff.
- Timing exceptions must describe real hardware intent; they should not hide failing paths.
- Tool-backed claims should cite actual logs or reports. If a check was not run, the result must stay unverified.
- Vendor documentation should be consulted for exact Vivado behavior, XDC semantics, timing analysis, and device-specific details.

## Legal Notes

This project is independently written and is not affiliated with, endorsed by, or sponsored by AMD/Xilinx, lowRISC, or any third-party skill project. Product and project names are used only for compatibility, attribution, and technical context.

See [ATTRIBUTIONS.md](ATTRIBUTIONS.md), [NOTICE](NOTICE), and [LEGAL_REVIEW.md](LEGAL_REVIEW.md).

## License

Apache License 2.0. See [LICENSE](LICENSE).
