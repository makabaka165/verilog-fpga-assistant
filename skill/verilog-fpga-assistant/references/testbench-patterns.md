# Testbench Patterns

Use this reference when creating, repairing, or reviewing simulation testbenches for RTL modules. Do not load it for pure RTL, XDC, or timing-report work.

## Defaults

- Keep the testbench self-checking.
- Drive and sample signals on clock edges, not arbitrary delays, unless modeling an intentional asynchronous event.
- Add a timeout so failed tests do not hang.
- Print a clear pass/fail line.
- Test reset behavior before normal transactions.
- Cover boundary values and protocol stalls.
- Keep simulator directives such as `timescale` consistent across DUT and testbench files to avoid XSim warning noise.
- For XSim-friendly smoke tests, print exactly one clear final PASS line after all checks complete.
- On mismatch, emit a FAIL line and stop the simulation so batch scripts can detect failure.
- Use `!==` for checks that must catch X/Z values.
- Avoid arbitrary delays except for clock/reset generation or intentionally asynchronous stimulus.

## Structure

Recommended order:

1. Parameters and localparams.
2. Clock and reset generation.
3. DUT instance with named ports.
4. Small tasks for repeated bus/protocol actions.
5. Scoreboard or expected-value checks.
6. Directed tests.
7. Optional randomized stress.
8. Timeout and final pass/fail.

## Clocked Checks

```verilog
task expect_eq;
  input [31:0] actual;
  input [31:0] expected;
  begin
    if (actual !== expected) begin
      $display("FAIL: actual=%0h expected=%0h at %0t", actual, expected, $time);
      $fatal;
    end
  end
endtask
```

## Timeout

```verilog
initial begin
  repeat (10000) @(posedge clk);
  $display("FAIL: timeout");
  $fatal;
end
```

## Coverage Checklist

- Reset entry and reset release.
- First transaction after reset.
- Minimum and maximum parameter values that are practical to simulate.
- Empty, full, idle, stall, and simultaneous operations for buffering logic.
- Back-to-back transfers.
- Invalid or ignored inputs when the interface defines them.
- CDC stress with unrelated clock ratios when the design crosses domains.
