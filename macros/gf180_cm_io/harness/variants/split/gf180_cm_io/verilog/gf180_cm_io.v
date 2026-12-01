// gf180_cm_io: gutted custom pads; port directions as seen from the pad.
// scripts/parse_config.py reads this file for the core-side pins of each pad type.

module gf180_cm_io__asig_in (DVDD, DVSS, VDD, VSS, pad, ana);
    inout DVDD;
    inout DVSS;
    inout VDD;
    inout VSS;
    inout pad;
    inout ana;
endmodule

module gf180_cm_io__asig_out (DVDD, DVSS, VDD, VSS, pad, x, y, vfb, vabp, vabn, vbnc, vbpc, vcn2, en_3v3, en_3v3_b);
    inout DVDD;
    inout DVSS;
    inout VDD;
    inout VSS;
    inout pad;
    input x;
    input y;
    output vfb;
    input vabp;
    input vabn;
    input vbnc;
    input vbpc;
    input vcn2;
    input en_3v3;
    input en_3v3_b;
endmodule
