`timescale 1ns/1ps

module tb_pwm;

  localparam integer PERIOD = 16;
  localparam integer DUTY_MID = 4;

  reg clk;
  reg rst;
  reg done;

  wire pwm_zero;
  wire pwm_mid;
  wire pwm_full;

  pwm #(
    .PERIOD(PERIOD),
    .DUTY(0)
  ) u_pwm_zero (
    .clk(clk),
    .rst(rst),
    .pwm_out(pwm_zero)
  );

  pwm #(
    .PERIOD(PERIOD),
    .DUTY(DUTY_MID)
  ) u_pwm_mid (
    .clk(clk),
    .rst(rst),
    .pwm_out(pwm_mid)
  );

  pwm #(
    .PERIOD(PERIOD),
    .DUTY(PERIOD)
  ) u_pwm_full (
    .clk(clk),
    .rst(rst),
    .pwm_out(pwm_full)
  );

  initial begin
    clk = 1'b0;
    forever #5 clk = ~clk;
  end

  task fail;
    input [8*96-1:0] message;
    begin
      $display("FAIL: %0s at %0t", message, $time);
      $finish;
    end
  endtask

  task expect_bit;
    input [8*32-1:0] label;
    input actual;
    input expected;
    begin
      if (actual !== expected) begin
        $display("FAIL: %0s actual=%b expected=%b at %0t", label, actual, expected, $time);
        $finish;
      end
    end
  endtask

  task check_all_periods;
    input [8*32-1:0] label;
    integer cycle;
    integer zero_high_count;
    integer mid_high_count;
    integer full_high_count;
    begin
      zero_high_count = 0;
      mid_high_count = 0;
      full_high_count = 0;
      for (cycle = 0; cycle < PERIOD; cycle = cycle + 1) begin
        @(negedge clk);
        if ((pwm_zero !== 1'b0) && (pwm_zero !== 1'b1)) begin
          $display("FAIL: %0s pwm_zero has X/Z value %b at %0t", label, pwm_zero, $time);
          $finish;
        end
        if ((pwm_mid !== 1'b0) && (pwm_mid !== 1'b1)) begin
          $display("FAIL: %0s pwm_mid has X/Z value %b at %0t", label, pwm_mid, $time);
          $finish;
        end
        if ((pwm_full !== 1'b0) && (pwm_full !== 1'b1)) begin
          $display("FAIL: %0s pwm_full has X/Z value %b at %0t", label, pwm_full, $time);
          $finish;
        end
        if (pwm_zero === 1'b1) begin
          zero_high_count = zero_high_count + 1;
        end
        if (pwm_mid === 1'b1) begin
          mid_high_count = mid_high_count + 1;
        end
        if (pwm_full === 1'b1) begin
          full_high_count = full_high_count + 1;
        end
      end
      if (zero_high_count != 0) begin
        $display("FAIL: %0s pwm_zero high_count=%0d expected=0 at %0t",
                 label, zero_high_count, $time);
        $finish;
      end
      if (mid_high_count != DUTY_MID) begin
        $display("FAIL: %0s pwm_mid high_count=%0d expected=%0d at %0t",
                 label, mid_high_count, DUTY_MID, $time);
        $finish;
      end
      if (full_high_count != PERIOD) begin
        $display("FAIL: %0s pwm_full high_count=%0d expected=%0d at %0t",
                 label, full_high_count, PERIOD, $time);
        $finish;
      end
    end
  endtask

  initial begin
    done = 1'b0;
    repeat (1000) @(posedge clk);
    if (!done) begin
      fail("timeout");
    end
  end

  initial begin
    rst = 1'b1;
    repeat (3) @(posedge clk);
    @(negedge clk);
    expect_bit("pwm_zero reset", pwm_zero, 1'b0);
    expect_bit("pwm_mid reset", pwm_mid, 1'b0);
    expect_bit("pwm_full reset", pwm_full, 1'b0);

    rst = 1'b0;
    @(posedge clk);

    check_all_periods("period 0");
    check_all_periods("period 1");
    check_all_periods("period 2");

    done = 1'b1;
    $display("PASS: pwm_smoke");
    $finish;
  end

endmodule
