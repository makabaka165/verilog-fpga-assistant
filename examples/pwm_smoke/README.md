# PWM Smoke Example

This is the minimal local smoke example for the `verilog-fpga-assistant` validation scripts. It is intended to prove that the scripts can drive XSim behavioral simulation and Vivado non-project synthesis on a tiny design.

It is not board-level signoff. The example XDC only contains a clock constraint and does not include real PACKAGE_PIN, IOSTANDARD, configuration voltage, external I/O timing, implementation, bitstream generation, or hardware programming.

Run simulation:

```bash
python skill/verilog-fpga-assistant/scripts/run_vivado_smoke.py --mode sim
```

Run synthesis with the default Artix-7 example part:

```bash
python skill/verilog-fpga-assistant/scripts/run_vivado_smoke.py --mode synth --part xc7a35tcpg236-1
```

Use `--part` to replace the example part with a device installed in your local Vivado environment.

The testbench instantiates three DUT variants: `DUTY=0`, `DUTY=4`, and `DUTY=PERIOD`.
