# Vivado XDC Guidelines

Use this reference when creating or reviewing constraints for a Vivado FPGA project.

## Constraint Order

1. Define primary clocks.
2. Define generated clocks when they are not already derived correctly.
3. Define IO timing for interfaces that interact with external timing requirements.
4. Define valid clock relationships and timing exceptions.
5. Define physical constraints such as pins, IO standards, drive, slew, and placement attributes.

## Clocks

- Every real design clock should have a matching clock constraint on the proper port or source.
- Use the actual oscillator or generated clock period from the board/design.
- Verify generated clocks with reports instead of assuming they were inferred.
- Check clock interaction reports before deciding two clock domains are unrelated.

Example:

```tcl
create_clock -name sys_clk -period 10.000 [get_ports clk]
```

## IO Constraints

- Do not guess pins. Use the board schematic, master XDC, or verified pinout source.
- Pair physical pin constraints with the correct IO standard for the bank and board voltage.
- Add input/output delay constraints when external setup/hold timing matters.
- Simple LEDs/buttons may only need pin and IO standard, but the clock still needs timing coverage.

## Timing Exceptions

Timing exceptions describe design intent; they are not a way to hide failing paths.

- Use asynchronous clock groups only when clocks are genuinely asynchronous and crossings are handled by CDC logic.
- Use false paths only for paths that are not functionally timed.
- Use multicycle paths only when the protocol intentionally captures data after multiple cycles.
- Document the reason for every broad exception.
- Avoid wildcard exceptions unless the matched object set has been inspected.

Example:

```tcl
set_clock_groups -asynchronous \
  -group [get_clocks clk_a] \
  -group [get_clocks clk_b]
```

## Validation Commands

- `report_clocks`
- `report_clock_interaction`
- `report_exceptions`
- `report_timing_summary`
- `report_methodology`
- `report_drc`

## Review Checklist

- All primary clocks are constrained.
- Generated clocks are present or intentionally auto-derived.
- Physical IO constraints match board voltage and pinout.
- Timing exceptions have written hardware reasons.
- CDC paths have real synchronizers, FIFOs, or handshakes.
- No timing path is waived only because WNS/TNS was negative.
