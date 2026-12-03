"""Sheet-level check of the output pad's slot part inside slot_16 (2026-12-03, XD2S): the subcircuits of d2s_slot as xschem
netlists them from the slot_16 sheet (slot_16's xschemrc, the whole hierarchy below XD2S) must equal, line by line, the
same subcircuits netlisted from g2-output-pad's own sheet d2s_slot.sch with its own xschemrc (the netlist g2-output-pad's
check_split.py --sheet proves against the unsplit pad).
Why: two symbols share the name std_inv_2.sym with different pin positions (macros/glue/std_inv_2 and the output pad's
own); d2s_slot's sheets use the bare name, so a library path that finds the glue one first rewires XI1 / XI2 silently.
Contexts: the slot_16 sheet (slot_16 rc), the project top sheet (schematic/xschem rc) and the top testbench tb_tran
(testbenches/xschem rc). Compared: every .subckt block of the pad's own netlist (d2s_slot and all cells below it), comments and blank lines
removed. --negative: the same with the glue folder put before the pad folder in a temporary copy of slot_16's rc (must
fail).
Usage: python3 scripts/g2slot/check_d2s_sheet.py [--negative]"""
import os, re, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import xs

SLOT = f"{xs.ROOT}/macros/slot_16/schematic/xschem"
PAD = f"{xs.ROOT}/macros/gf180mcu_IOPadDiff2Single/schematic/xschem"


def netlist(sch, rc):
    out = tempfile.mkdtemp()
    d = os.path.dirname(sch)
    env = dict(os.environ, PWD=d, PDK="gf180mcuD")
    subprocess.run(["xschem", "--rcfile", rc, "-n", "-s", "-q", "-x", "--no_x", "--tcl", "set top_is_subckt 1", "-o", out, sch],
                   cwd=d, env=env, capture_output=True, text=True, timeout=300)
    t = open(os.path.join(out, os.path.basename(sch)[:-4] + ".spice")).read()
    if "IS MISSING" in t:
        raise SystemExit(f"missing symbol in {sch}")
    return t


def blocks(t):
    t = re.sub(r"\n\+", " ", t)
    out = {}
    for m in re.finditer(r"^\.subckt\s+(\S+)(.*?)^\.ends", t, re.M | re.S | re.I):
        lines = [l.strip() for l in (".subckt " + m.group(1) + m.group(2)).split("\n")
                 if l.strip() and not l.strip().startswith("*")]
        out[m.group(1)] = lines
    return out


def main(negative):
    ref = blocks(netlist(f"{PAD}/d2s_slot.sch", f"{PAD}/xschemrc"))
    rc = f"{SLOT}/xschemrc"
    if negative:
        tmp = os.path.join(SLOT, ".xschemrc_negative")
        s = open(rc).read()
        line = [l for l in s.split("\n") if "gf180mcu_IOPadDiff2Single/schematic/xschem" in l and l.startswith("append")][0]
        s = s.replace(line + "\n", "")
        s = s.replace("source [file dirname [info script]]/../../../glue/xschemrc_glue.tcl\n",
                      "source [file dirname [info script]]/../../../glue/xschemrc_glue.tcl\n" + line + "\n")
        open(tmp, "w").write(s)
        rc = tmp
    try:
        got = blocks(netlist(f"{SLOT}/slot_16.sch", rc))
    finally:
        if negative:
            os.remove(rc)
    ctx = {"slot_16.sch (slot_16 rc)": got}
    if not negative:   # the project top and its testbenches use their own rcs: same check there
        ctx["project top sheet (schematic/xschem rc)"] = blocks(netlist(f"{xs.ROOT}/schematic/xschem/gf180_cm_ip__single2diff2single.sch",
                                                                         f"{xs.ROOT}/schematic/xschem/xschemrc"))
        ctx["top testbench tb_tran (testbenches/xschem rc)"] = blocks(netlist(
            f"{xs.ROOT}/testbenches/xschem/gf180_cm_ip__single2diff2single_tb_tran.sch", f"{xs.ROOT}/testbenches/xschem/xschemrc"))
    bad = []
    for where, g in ctx.items():
        for name, lines in sorted(ref.items()):
            if name not in g:
                bad.append(f"{where}: {name} missing"); continue
            if g[name] != lines:
                diff = [f"      pad: {a}\n      here: {b}" for a, b in zip(lines, g[name]) if a != b][:3]
                bad.append(f"{where}: {name} differs ({len(lines)} / {len(g[name])} lines)\n" + "\n".join(diff))
    print(f"{'PASS' if not bad else 'FAIL'}{' (negative test: glue before the pad folder)' if negative else ''}: "
          f"{len(ref)} subcircuits of d2s_slot ({', '.join(sorted(ref))}) compared in {len(ctx)} context(s) "
          f"({'; '.join(ctx)}), {len(bad)} differ")
    for b in bad:
        print("   ", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main("--negative" in sys.argv[1:]))
