# Vivado-Oriented RTL Guidelines

Use this reference when writing or reviewing synthesizable RTL intended for a Xilinx/Vivado FPGA flow.

## Defaults

- Match the project's language level first. If absent, prefer Verilog-2001 for maximum portability.
- Use conservative SystemVerilog only when the project already uses it or the user requests it.
- Keep synthesizable modules free of delays, display statements, file IO, force/release, and simulation-only initial behavior.
- Parameterize widths and clock-derived constants rather than hard-coding board-specific assumptions inside reusable RTL.

## Clocks And Resets

- Use clock enables for divided-rate logic unless the design intentionally instantiates or configures real clocking resources.
- Do not create clocks with ordinary LUT logic.
- Choose reset polarity and synchrony from the surrounding project. If there is no convention, use one style consistently and document it.
- For reset signals entering multiple clock domains, treat reset release as a CDC problem.
- Avoid resetting large memories unless the design requires known contents; reset pointers, valid bits, and control state instead.

## Combinational And Sequential Logic

- Keep each register driven by one sequential block.
- Assign all combinational outputs on every path.
- Use sized constants in arithmetic and comparisons.
- Avoid accidental priority chains in wide decode logic.
- Register module boundaries when timing or protocol clarity benefits from it.

## Memory And DSP Inference

- Match inferred memory code to the required read/write behavior before trying attributes.
- Prefer synchronous read patterns for block RAM-oriented storage.
- Use synthesis attributes only with a short reason.
- Keep DSP-intended arithmetic widths and pipeline stages visible in the RTL.

## CDC And Synchronizers

- Single-bit asynchronous inputs need destination-domain synchronization.
- Multi-bit data crossings need a protocol, such as handshake, async FIFO, or gray-coded pointer transfer.
- Pulses crossing domains need stretching, toggling, or handshake so the destination can observe them reliably.
- Mark synchronizer registers with the appropriate tool attribute when the project uses Vivado CDC/timing analysis.
- Do not add timing exceptions unless a real CDC structure exists.

## Review Checklist

- No unintended latches.
- No combinational loops.
- No implicit nets.
- No register driven from multiple blocks.
- All counters have enough width for their terminal values.
- All cross-domain inputs have an explicit CDC strategy.
- Reset behavior is documented and testbench-covered.
- Testbench has timeout and self-checking pass/fail behavior.
