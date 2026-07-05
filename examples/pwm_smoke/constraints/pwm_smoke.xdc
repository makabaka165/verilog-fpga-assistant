# Minimal smoke-test clock constraint only.
# This is not a board-level XDC and intentionally omits PACKAGE_PIN and IOSTANDARD.
create_clock -name clk -period 10.000 [get_ports clk]
