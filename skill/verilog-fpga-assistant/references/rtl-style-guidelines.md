# RTL Style Guidelines

Use this reference as a local readability baseline for Verilog/SystemVerilog FPGA work. Existing project conventions take priority.

## Naming

- Use descriptive `lower_snake_case` names for modules, signals, files, and instances unless the project already uses another convention.
- Let file names match the primary module name.
- Use a clear suffix for active-low signals, such as `_n`.
- Name clocks by domain when more than one clock exists, for example `clk_sys`, `clk_axi`, or `clk_pix`.
- Name resets by polarity and domain, for example `rst_n`, `rst_sys_n`, or `rst_axi`.
- Use `UPPER_SNAKE_CASE` for parameters and localparams.
- Use instance names that describe role or hierarchy, for example `u_fifo`, `u_uart_rx`, or `u_clk_sync`.

## File Organization

Prefer a stable order so reviews can move quickly:

1. Purpose and key assumptions.
2. Parameters.
3. Ports grouped by clock/reset, input interface, and output interface.
4. Localparams and derived widths.
5. Internal signals.
6. Combinational assignments.
7. Sequential blocks.
8. Submodule instances.

## Formatting

- Follow the surrounding project's indentation and line-wrapping style.
- Keep important declarations one per line.
- Use named port connections for module instances.
- Use explicit vector widths for arithmetic, counters, and interface signals.
- Avoid relying on implicit nets; add ``default_nettype none`` when compatible with the project.

## Always Blocks

- Put one clock edge in each sequential block.
- Use nonblocking assignments for registers.
- Use blocking assignments for combinational temporary values.
- Do not drive the same register from multiple always blocks.
- Give combinational outputs defaults before conditionals.
- Give every `case` a safe fallback unless the project has a stronger local pattern.

## FSMs

- For plain Verilog, define states with localparams.
- For SystemVerilog projects, `typedef enum` is acceptable when it matches local style.
- Reset into a documented idle/safe state.
- Recover from illegal states when the design can do so safely.
- Register outputs when glitches would affect downstream logic or external pins.

## Comments

- Comment hardware intent, not syntax.
- Document clock domains, reset behavior, latency, protocol assumptions, and timing exception assumptions.
- Explain non-obvious constants and tradeoffs.
- Avoid stale block comments that repeat port names without adding behavior.

## Beginner-Friendly Default

When the user is learning FPGA/Verilog or the repository has no style signal:

- generate plain `.v` Verilog-2001 unless `.sv` is requested
- use one clock and one reset per simple module
- keep `reg`/`wire` explicit
- use a two-process FSM for non-trivial control
- provide a self-checking testbench
- keep XDC notes separate from synthesizable RTL
