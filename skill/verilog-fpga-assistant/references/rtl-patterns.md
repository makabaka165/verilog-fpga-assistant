# RTL Patterns

Use this reference when generating common FPGA logic. Treat snippets as starting points and adapt reset, width, naming, and interface behavior to the project.

## Contents

- [Pattern Selection](#pattern-selection)
- [Counter Tick](#counter-tick)
- [Edge Detector](#edge-detector)
- [Two-Stage Synchronizer](#two-stage-synchronizer)
- [Valid/Ready Register Slice](#validready-register-slice)
- [FSM Skeleton](#fsm-skeleton)
- [FIFO Notes](#fifo-notes)

## Pattern Selection

- 1-bit async input to clock domain: destination-domain synchronizer.
- Mechanical button: synchronize, debounce, then edge-detect.
- One-cycle event in one clock domain: edge detector.
- Slow periodic action: counter tick or clock enable, not a fabric-generated clock.
- Streaming data: valid/ready with registered payload and control.
- Same-clock buffering: synchronous FIFO.
- Cross-clock stream: asynchronous FIFO with gray-coded pointers or a verified vendor/core implementation.
- Cross-clock infrequent multi-bit command: request/ack handshake.
- Long combinational transform: pipeline stage(s).

## Counter Tick

```verilog
reg [CNT_WIDTH-1:0] cnt;
reg                 tick;

always @(posedge clk) begin
  if (rst) begin
    cnt  <= {CNT_WIDTH{1'b0}};
    tick <= 1'b0;
  end else if (cnt == TERMINAL_COUNT - 1) begin
    cnt  <= {CNT_WIDTH{1'b0}};
    tick <= 1'b1;
  end else begin
    cnt  <= cnt + 1'b1;
    tick <= 1'b0;
  end
end
```

## Edge Detector

```verilog
reg sig_q;

always @(posedge clk) begin
  if (rst) begin
    sig_q <= 1'b0;
  end else begin
    sig_q <= sig;
  end
end

assign rise_pulse =  sig & ~sig_q;
assign fall_pulse = ~sig &  sig_q;
```

## Two-Stage Synchronizer

```verilog
(* ASYNC_REG = "TRUE" *) reg sync_0;
(* ASYNC_REG = "TRUE" *) reg sync_1;

always @(posedge clk_dst) begin
  if (rst_dst) begin
    sync_0 <= 1'b0;
    sync_1 <= 1'b0;
  end else begin
    sync_0 <= async_in;
    sync_1 <= sync_0;
  end
end

assign sync_out = sync_1;
```

## Valid/Ready Register Slice

```verilog
assign s_ready = !m_valid || m_ready;

always @(posedge clk) begin
  if (rst) begin
    m_valid <= 1'b0;
    m_data  <= {WIDTH{1'b0}};
  end else if (s_ready) begin
    m_valid <= s_valid;
    m_data  <= s_data;
  end
end
```

## FSM Skeleton

```verilog
localparam ST_IDLE = 2'd0;
localparam ST_RUN  = 2'd1;
localparam ST_DONE = 2'd2;

reg [1:0] state;
reg [1:0] state_next;

always @* begin
  state_next = state;
  case (state)
    ST_IDLE: begin
      if (start) state_next = ST_RUN;
    end
    ST_RUN: begin
      if (last) state_next = ST_DONE;
    end
    ST_DONE: begin
      state_next = ST_IDLE;
    end
    default: begin
      state_next = ST_IDLE;
    end
  endcase
end

always @(posedge clk) begin
  if (rst) begin
    state <= ST_IDLE;
  end else begin
    state <= state_next;
  end
end
```

## FIFO Notes

- Synchronous FIFOs should define simultaneous read/write behavior.
- Full/empty logic usually needs either an occupancy counter or an extra pointer bit.
- Asynchronous FIFOs require CDC-aware pointer transfer and verification; do not generate them casually without simulation and CDC review.
