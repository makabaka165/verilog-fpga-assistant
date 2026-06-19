---
name: verilog-fpga-assistant
description: Vivado-oriented Verilog/SystemVerilog FPGA development workflow. Use when an AI agent needs to write, modify, review, constrain, simulate, synthesize, implement, or debug RTL for FPGA projects, especially Xilinx/Vivado flows, XDC constraints, timing closure, CDC/reset handling, testbenches, common RTL blocks such as FSMs, counters, PWM, UART, SPI, FIFO, debouncers, edge detectors, ready/valid pipelines, or when analyzing XSim/Vivado warnings, reports, timing, utilization, DRC, methodology, or FPGA coding style.
---

# Verilog FPGA Assistant

Use this skill for FPGA RTL work where hardware correctness, verification evidence, and implementation reports matter. Prefer project-local files and measured tool output over generic advice. Use vendor documentation only to verify tool behavior, constraints, and device-specific details when precision matters. Keep responses practical: identify the hardware intent, choose conservative RTL structures, verify with the fastest suitable checks, and escalate to Vivado implementation/timing only when the task requires it.

This skill is not affiliated with, endorsed by, or sponsored by AMD/Xilinx, lowRISC, or any third-party skill project. See the repository `ATTRIBUTIONS.md` and `NOTICE` before redistributing this skill.

## Source Priority

1. User requirements, repository files, board schematics, vendor constraints, and existing project conventions.
2. Actual tool evidence: simulator logs, Vivado reports, timing summaries, DRC/methodology reports, CDC reports, and synthesis/implementation messages.
3. Official vendor documentation for checking Vivado behavior, XDC semantics, timing analysis, and device-specific primitives. Cite document titles or links rather than copying vendor prose.
4. This skill's bundled references for workflow heuristics, review checklists, and reusable RTL/testbench patterns.
5. Public style guides may inform readability preferences only when attributed; project style overrides generic style.

## Workflow

Before writing or changing RTL, identify clocks, resets, interfaces, widths, latency/throughput needs, target board/part, and every signal that crosses clock domains. Ask only when missing information can change hardware behavior; otherwise choose conservative defaults and state them.

For new modules, produce a concise hardware plan first: purpose, parameters, ports, clock/reset assumptions, datapath, control flow, CDC handling, expected latency, verification strategy, and any required constraints. For complex modules, include a small block diagram, transaction table, or state table before coding.

When coding, prefer synthesizable Verilog-2001 unless the project already uses SystemVerilog or the user requests it. Use explicit widths, named port connections, deterministic reset behavior, separated combinational/sequential logic, complete branch coverage, and no simulation-only constructs in synthesizable RTL.

When constraints are involved, load `references/vivado-xdc-guidelines.md`. Never add `false_path`, `multicycle_path`, or async clock groups as a cosmetic timing fix; each exception must match real hardware intent and have written justification.

When timing is involved, load `references/timing-closure.md`. Read actual report data before changing RTL/XDC. Classify the failing path before fixing it: missing constraint, incorrect clock relationship, CDC, long logic depth, high fanout, route delay, IO timing, clocking, reset/control path, or congestion.

When testbenches are needed, load `references/testbench-patterns.md`. Prefer self-checking tests with clock-edge synchronization, timeout guards, directed edge cases, randomized stress when useful, and expected-vs-actual checks.

When common logic is requested, load `references/rtl-patterns.md` and adapt the relevant pattern to the project style and interface. Do not paste a pattern blindly when the protocol, reset, or clocking assumptions differ.

When style guidance is needed, load `references/rtl-style-guidelines.md`. Treat it as a local readability baseline, not an external standard.

When Vivado MCP tools are available, load `references/vivado-mcp-workflow.md`. Prefer fast static/lint/compile checks first, then simulation, synthesis, implementation, timing, CDC/methodology/DRC, and bitstream readiness as risk increases.

## Reference Map

- `references/rtl-style-guidelines.md`: Local RTL naming, organization, always-block, FSM, comment, and beginner-friendly style guidance.
- `references/vivado-rtl-guidelines.md`: Vivado-oriented RTL review points for reset, memory/DSP inference, CDC attributes, and synthesis safety.
- `references/vivado-xdc-guidelines.md`: XDC clock, IO, generated-clock, timing-exception, and validation workflow guidance.
- `references/timing-closure.md`: Timing report interpretation and hardware-first closure workflow.
- `references/rtl-patterns.md`: Common RTL building blocks and selection rules.
- `references/testbench-patterns.md`: Self-checking Verilog/SystemVerilog testbench patterns.
- `references/vivado-mcp-workflow.md`: Vivado MCP tool usage order and report expectations.

## Output Expectations

For RTL changes, include what changed, assumptions, and how it was checked. For generated modules, include integration notes when useful. For timing or constraint changes, include the report symptom, path classification, chosen fix, hardware justification, verification command/report, and residual risk.
