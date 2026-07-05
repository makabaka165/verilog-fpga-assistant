# Vivado MCP Workflow

Use this reference when Vivado MCP tools are available and the task requires tool-backed evidence.

When MCP is unavailable but local Vivado CLI is available, load `vivado-local-batch-workflow.md` and use batch scripts or generated Tcl for reproducible evidence.

## Check Order

Prefer the cheapest useful check first:

1. Static XDC lint for constraint mistakes.
2. Fast Verilog compile/lint when source files are known.
3. Project inspection for part, top, sources, constraints, IP, and run status.
4. Behavioral simulation for functional checks.
5. Synthesis for elaboration, inference, and utilization issues.
6. Implementation for route, timing, CDC, DRC, and methodology evidence.
7. Bitstream readiness only after route/timing/report checks pass.

## Session Guidance

- Use Tcl/headless mode for scripted checks when GUI inspection is not needed.
- Use GUI or attach mode when waveforms, block design, or interactive debug matter.
- Record Vivado version and project part when reporting results.
- Avoid programming hardware unless the user explicitly asks for board-level testing.

## Before Bitstream Or Board Actions

Run a readiness check:

- implementation route complete
- no timing violations
- no unresolved critical warnings
- DRC/methodology reports reviewed
- IO constraints match board pinout and voltage
- timing-only validation constraints are not a substitute for verified board pinout, IOSTANDARD, and configuration voltage constraints

## Report Back

Always include:

- command or tool used
- pass/fail status
- key warnings/errors
- timing/resource summary when relevant
- residual risk, such as missing board IO delays or untested hardware pins
