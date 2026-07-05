---
name: verilog-fpga-assistant
description: "FPGA assistant for Vivado-oriented Verilog/SystemVerilog RTL work. Use for single-agent FPGA tasks: generate or modify RTL, review synthesis/CDC/reset safety, create self-checking testbenches, write or review XDC constraints, analyze Vivado/XSim reports, debug timing/resource issues, or adapt common blocks such as FSMs, counters, PWM, UART, SPI, FIFOs, debouncers, edge detectors, and ready/valid pipelines."
---

# Verilog FPGA Assistant

Run a compact FPGA assistant loop: classify the branch, gather hardware facts, act with the relevant reference only, verify what can be verified, and hand off assumptions plus residual risk.

This skill is not affiliated with, endorsed by, or sponsored by AMD/Xilinx, lowRISC, or any third-party skill project. See the repository `ATTRIBUTIONS.md` and `NOTICE` before redistributing this skill.

## Source Priority

1. User requirements, repository files, board schematics, vendor constraints, and existing project conventions.
2. Actual tool evidence: simulator logs, Vivado reports, timing summaries, DRC/methodology reports, CDC reports, and synthesis/implementation messages.
3. Official vendor documentation for checking Vivado behavior, XDC semantics, timing analysis, and device-specific primitives. Cite document titles or links rather than copying vendor prose.
4. This skill's bundled references for workflow heuristics, review checklists, and reusable RTL/testbench patterns.
5. Public style guides may inform readability preferences only when attributed; project style overrides generic style.

## Steps

1. Classify the branch before acting: `rtl-implement`, `rtl-review`, `testbench`, `constraints`, `timing-report`, `vivado-run`, or `common-block`. Complete this step when the primary branch, any secondary branches, and the references to load are known.

2. Gather hardware facts from the user request and repository before writing RTL or XDC. Account for clocks, resets, interfaces, widths, latency/throughput, target board/part, project language/style, and every CDC signal. Ask only for missing facts that would change hardware behavior; otherwise choose conservative defaults and state them. Complete this step when the hardware-changing unknowns are either answered or listed as assumptions.

3. Plan new or complex modules before coding. Include purpose, parameters, ports, clock/reset assumptions, datapath, control flow, CDC handling, expected latency, verification strategy, and required constraints. Complete this step when the plan is specific enough that another engineer could review the hardware intent before seeing RTL.

4. Implement, review, or debug using branch references. Prefer synthesizable Verilog-2001 unless the project already uses SystemVerilog or the user requests it. Use explicit widths, named port connections, deterministic reset behavior, separated combinational/sequential logic, complete branch coverage, and no simulation-only constructs in synthesizable RTL. Complete this step when every changed or proposed artifact has an integration note.

5. Verify with the fastest credible check available. Prefer static/lint/compile checks first, then simulation, synthesis, implementation, timing, CDC/methodology/DRC, and bitstream readiness as risk increases. Complete this step when checks actually run are listed, checks not run have reasons, and no timing or CDC claim is presented as verified without report evidence.

6. Hand off the result. For RTL changes, include what changed, assumptions, integration notes, and how it was checked. For timing or constraint changes, include the report symptom, path classification, chosen fix, hardware justification, verification command/report, and residual risk. Complete this step when the user can tell what is ready, what remains unverified, and the next engineering check.

## Vivado Evidence Ladder

Use the highest useful evidence level that is available and proportional to the task:

1. No-tool reasoning: design review, branch classification, hardware assumptions, and risk only.
2. Static/file checks: repository inspection, syntax-oriented review, and validation scripts.
3. Behavioral simulation: XSim or project simulator evidence with a clear PASS/FAIL.
4. Synthesis plus critical-warning review: elaboration, inferred resources, utilization, DRC, and synthesis messages.
5. Implementation plus timing/DRC/methodology reports: only when the task needs post-place/route evidence.
6. Bitstream readiness: discuss or check only by explicit user request; do not generate bitstreams or program hardware by default.

When local Vivado is available and the user asks for verification, prefer the local batch scripts before making tool-backed claims. If tools are not run, do not claim synthesis, timing, CDC, or board behavior has been verified. Routine RTL/testbench/XDC tasks remain single-agent work; do not upgrade them into a full multi-agent team workflow.

## Available Local Scripts

Paths below are relative to the skill folder; from the repository root, run them as `python skill/verilog-fpga-assistant/scripts/<script>.py`.

- `scripts/quick_validate.py`: validate the skill package structure and reference links.
- `scripts/vivado_probe.py`: locate Vivado via `--vivado`, `VIVADO`, `VIVADO_PATH`, or `PATH`, then run `vivado -version`.
- `scripts/run_vivado_smoke.py`: run the `examples/pwm_smoke` XSim simulation or non-project synthesis without implementation or bitstream generation.
- `scripts/parse_vivado_reports.py`: summarize Vivado logs, timing, DRC, methodology, and utilization reports into markdown and JSON.

## Branch References

- Load `references/rtl-patterns.md` for common blocks such as counters, edge detectors, synchronizers, valid/ready slices, FSMs, PWM, UART/SPI-style blocks, and FIFOs. Adapt patterns to the project protocol, reset, width, and clocking assumptions.
- Load `references/testbench-patterns.md` when creating or repairing tests. Prefer self-checking tests with clock-edge synchronization, timeout guards, directed edge cases, randomized stress when useful, and expected-vs-actual checks.
- Load `references/vivado-xdc-guidelines.md` for XDC clocks, IO constraints, generated clocks, clock groups, false paths, multicycle paths, and constraint validation. Never add an exception as a cosmetic timing fix.
- Load `references/timing-closure.md` for timing failures or timing-report analysis. Read actual report data before changing RTL/XDC, and classify the failing path before proposing a fix.
- Load `references/vivado-rtl-guidelines.md` for Vivado synthesis behavior, reset choices, RAM/DSP/register inference, CDC attributes, and synthesis safety.
- Load `references/rtl-style-guidelines.md` only when project style is absent or the user asks for readability/style guidance; project style overrides it.
- Load `references/vivado-mcp-workflow.md` when Vivado MCP tools are available and the task needs tool-backed checks.
- Load `references/vivado-local-batch-workflow.md` when Vivado MCP tools are unavailable but local Vivado CLI is available, or when using this skill's local scripts for reproducible evidence.

## Loading Discipline

- Load only the primary branch reference first. Add a secondary reference only when the artifact or report actually touches that branch.
- Do not load style guidance, Vivado MCP workflow, or XDC guidance speculatively.
- For timing tasks, load `references/timing-closure.md` first; add `references/vivado-xdc-guidelines.md` only when clocks, exceptions, IO constraints, or XDC edits are part of the question.
- For nontrivial tasks, report `References loaded` in the final answer so reference use is auditable.

## Output Contract

For nontrivial tasks, include:

- `Branch`: primary branch and secondary branches used.
- `Hardware facts`: clocks, resets, interfaces, widths, CDC, target assumptions, and hardware-changing unknowns.
- `Artifacts`: files changed or proposed code, with integration notes.
- `Evidence`: checks run, checks not run, and why.
- `Residual risk`: unverified behavior and next engineering check.

## Hardware Rules

- Prefer project-local files and measured tool output over generic advice.
- Use official vendor documentation to verify Vivado behavior, XDC semantics, timing analysis, and device-specific primitives when precision matters; cite document titles or links instead of copying vendor prose.
- Do not hide failing checks behind a polished answer. If implementation cannot be verified, state exactly what was not run and why.
- Treat timing exceptions as hardware claims. Each `false_path`, `multicycle_path`, or async clock group must match real path semantics and include written justification.
