# Vivado Local Batch Workflow

Use this reference when Vivado MCP tools are unavailable, when a user asks for reproducible local evidence, or when the repository's batch scripts are the fastest credible check. Prefer MCP when the task depends on an already-open Vivado session, GUI state, block design inspection, waveforms, or project-specific interactive context.

## Non-Project Check Levels

Escalate only as needed:

1. Syntax and elaboration: read known RTL sources and catch parser/elaboration errors.
2. XSim behavioral simulation: run a self-checking testbench and require a clear PASS line.
3. `synth_design`: check synthesizability, inferred resources, and synthesis warnings.
4. `report_utilization`: capture resource shape after synthesis.
5. `report_timing_summary`: capture setup/hold status when clocks and constraints are meaningful.
6. `report_drc`: check structural and constraint issues visible at the current stage.
7. `report_methodology`: run when the command is available and the result helps explain risk.

Do not run implementation, generate a bitstream, or program hardware by default. Treat those as explicit user-request actions with separate readiness checks.

## Evidence To Record

When reporting a local batch run, include:

- Vivado version and platform.
- Target part.
- Exact command line and generated Tcl path.
- Log and report paths.
- Error, critical warning, and warning counts.
- PASS/FAIL line for simulation.
- WNS/WHS, TNS/THS, and key DRC/methodology messages when available.
- Checks not run and why.

## Board-Level Boundary

Local smoke examples are not board signoff. Board readiness still needs the real board XDC, verified pinout, IOSTANDARD, configuration voltage, external I/O timing for timed interfaces, post-implementation timing, DRC, methodology review, and any hardware-specific bring-up checks requested by the user.

## Safe Constraints

Never add `false_path`, `multicycle_path`, or broad async clock groups to make a smoke test pass. Timing exceptions must describe real hardware semantics and should be reviewed with `report_exceptions`, `report_clock_interaction`, and CDC evidence where applicable.
