`timescale 1ns/1ps

module pwm #(
  parameter integer PERIOD = 16,
  parameter integer DUTY   = 4
) (
  input  wire clk,
  input  wire rst,
  output reg  pwm_out
);

  /* Static parameter contract:
   * PERIOD must be greater than 0.
   * DUTY must be in the range 0 <= DUTY <= PERIOD.
   */
  function integer clog2;
    input integer value;
    integer shifted;
    integer result;
    begin
      shifted = value - 1;
      result = 0;
      while (shifted > 0) begin
        shifted = shifted >> 1;
        result = result + 1;
      end
      if (result < 1) begin
        clog2 = 1;
      end else begin
        clog2 = result;
      end
    end
  endfunction

  localparam integer COUNT_WIDTH = clog2(PERIOD);
  localparam [COUNT_WIDTH-1:0] PERIOD_LAST = PERIOD - 1;
  localparam [COUNT_WIDTH-1:0] DUTY_COUNT  = DUTY;

  reg [COUNT_WIDTH-1:0] count;

  wire duty_active = (DUTY <= 0)      ? 1'b0 :
                     (DUTY >= PERIOD) ? 1'b1 :
                     (count < DUTY_COUNT);

  always @(posedge clk) begin
    if (rst) begin
      count   <= {COUNT_WIDTH{1'b0}};
      pwm_out <= 1'b0;
    end else begin
      if (count == PERIOD_LAST) begin
        count <= {COUNT_WIDTH{1'b0}};
      end else begin
        count <= count + {{COUNT_WIDTH-1{1'b0}}, 1'b1};
      end

      pwm_out <= duty_active;
    end
  end

endmodule
