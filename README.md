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

Verilog FPGA Assistant is a compact FPGA assistant skill for everyday RTL, testbench, XDC, Vivado/XSim report, and timing-analysis tasks where one agent can work directly.

It steers the agent to classify the task branch, gather hardware facts, load only the relevant reference, act on the artifact, verify what can be verified, and report assumptions plus residual risk.

Use this skill for:

| Branch | Typical tasks |
| --- | --- |
| RTL implementation | Counters, PWM, FSMs, UART/SPI-style blocks, FIFOs, ready/valid slices, synchronizers |
| RTL review | Synthesis safety, reset behavior, CDC risk, width issues, inferred memories/DSPs |
| Testbenches | Self-checking tests, timeout guards, scoreboards, reset and boundary coverage |
| Constraints | XDC clocks, generated clocks, IO timing, clock groups, false/multicycle path review |
| Vivado reports | XSim logs, synthesis warnings, utilization, DRC, methodology, timing summaries |
| Timing debug | Path classification before proposing RTL or XDC changes |

For heavier work that benefits from explicit AI hardware roles, handoff packets, evidence ledgers, and orchestrator arbitration, use [fpga-multi-agent-team](https://github.com/makabaka165/fpga-multi-agent-team) instead.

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
  scripts/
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
|-- evals/
|   |-- README.md
|   `-- evals.json
|-- examples/
|   `-- pwm_smoke/
|       |-- README.md
|       |-- constraints/pwm_smoke.xdc
|       |-- rtl/pwm.v
|       `-- tb/tb_pwm.v
`-- skill/
    `-- verilog-fpga-assistant/
        |-- SKILL.md
        |-- agents/openai.yaml
        |-- scripts/
        |   |-- quick_validate.py
        |   |-- vivado_probe.py
        |   |-- run_vivado_smoke.py
        |   `-- parse_vivado_reports.py
        `-- references/
            |-- rtl-style-guidelines.md
            |-- vivado-rtl-guidelines.md
            |-- vivado-xdc-guidelines.md
            |-- timing-closure.md
            |-- rtl-patterns.md
            |-- testbench-patterns.md
            |-- vivado-mcp-workflow.md
            `-- vivado-local-batch-workflow.md
```

## Validation Status

Validation is reproducible from the repository root:

```bash
python skill/verilog-fpga-assistant/scripts/quick_validate.py skill/verilog-fpga-assistant
python skill/verilog-fpga-assistant/scripts/vivado_probe.py --vivado E:/Xilinx/Vivado
python skill/verilog-fpga-assistant/scripts/run_vivado_smoke.py --vivado E:/Xilinx/Vivado --mode sim
python skill/verilog-fpga-assistant/scripts/run_vivado_smoke.py --vivado E:/Xilinx/Vivado --mode synth --part xc7a35tcpg236-1
```

Latest local validation:

```text
quick_validate.py: PASS
vivado_probe.py: PASS, Vivado v2024.2 (64-bit), E:\Xilinx\Vivado\2024.2\bin\vivado.bat
run_vivado_smoke.py --mode sim: PASS, ERROR=0, CRITICAL WARNING=0, WARNING=0, PASS line found
run_vivado_smoke.py --mode synth --part xc7a35tcpg236-1: PASS, ERROR=0, CRITICAL WARNING=0, WARNING=1
parse_vivado_reports.py: WNS=7.067, TNS=0.000, WHS=4.500, THS=0.000
git diff --check: PASS
```

`vivado_probe.py` exits with code 2 when Vivado is not found and explains how to set `--vivado`, `VIVADO`, or `VIVADO_PATH`. Passing a Vivado install root such as `E:/Xilinx/Vivado` is supported; the script resolves the versioned `bin/vivado.bat` or `bin/vivado` path.

The Vivado smoke test is a local example for script validation, not board-level signoff. It runs behavioral simulation and optional non-project synthesis only. Implementation, bitstream generation, hardware programming, real board pin constraints, I/O standards, configuration voltage, and external I/O timing are not run or implied by default.

The synthesis smoke DRC report is expected to include board-level warnings such as missing `PACKAGE_PIN`, `IOSTANDARD`, `CFGBVS`, and `CONFIG_VOLTAGE`, because the example XDC intentionally contains only a clock constraint.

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
