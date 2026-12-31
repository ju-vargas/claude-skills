module fifo_level #(
  parameter int DEPTH = 16
) (
  input  logic clk_i,
  input  logic rst_ni,
  input  logic push_i,
  input  logic pop_i,
  output logic [$clog2(DEPTH):0] level_o
);

  // register that holds the level
  logic [$clog2(DEPTH):0] level_q  /* verilator public_flat_rd */;

  // sequential block
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      level_q <= '0;
    end else begin
      // verilator lint_off WIDTHEXPAND
      level_q <= level_q + push_i - pop_i;
      // verilator lint_on WIDTHEXPAND
    end
  end

  // assign the output
  assign level_o = level_q;

  // pragma translate_off
  always_ff @(posedge clk_i) begin
    if (rst_ni && level_q == DEPTH && push_i && !pop_i) $error("fifo overflow");
  end
  // pragma translate_on

endmodule
