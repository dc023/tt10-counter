`default_nettype none

module tt_um_daud_chaudhry_counter (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    // Counter enable input
    wire enable = ui_in[0];

    // 4-bit counter register
    reg [3:0] counter_out;

    // Synchronous counter logic
    always @(posedge clk) begin
        if (!rst_n)
            counter_out <= 4'b0000;
        else if (enable)
            counter_out <= counter_out + 4'd1;
    end

    // Map counter outputs
    assign uo_out[3:0] = counter_out;
    assign uo_out[7:4] = 4'b0000;

    // Disable unused bidirectional pins
    assign uio_out = 8'b0;
    assign uio_oe  = 8'b0;

    // Prevent unused input warnings
    wire _unused = &{ena, ui_in[7:1],
                     uio_in, 1'b0};

endmodule
