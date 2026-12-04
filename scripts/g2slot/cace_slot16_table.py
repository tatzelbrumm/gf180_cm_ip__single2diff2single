"""Collects one CACE run of macros/slot_16/verification/cace/slot_16.yaml into a table (task V row 6): every case of the
representative subset with its conditions, the outputs and pass / fail against the deck's limits (read from the deck).
Usage: python3 scripts/g2slot/cace_slot16_table.py <RUN_dir> <view> <out_dir>
       python3 scripts/g2slot/cace_slot16_table.py --compare <schematic cases.csv> <rcx cases.csv> <out.md>
Writes <out_dir>/cases.csv and <out_dir>/cases.md; copies CACE's summary.md as cace_summary.md."""
import csv, glob, os, shutil, sys
import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
DECK = f"{ROOT}/macros/slot_16/verification/cace/slot_16.yaml"
SCALE = {"uA": 1e6, "nA": 1e9, "V": 1.0}   # the data files are SI; CACE (and this table) show the deck's units
MODES = {0: "OA", 1: "bandgap", 2: "swap", 3: "mon", 4: "feed", 5: "ext", 6: "disabled"}


def lim(v):
    return None if v in (None, "any") else float(v)


def main(run, view, out):
    deck = yaml.safe_load(open(DECK))
    rows = []
    for pname, p in deck["parameters"].items():
        outs = p["tool"]["ngspice"]["variables"]
        for d in sorted(glob.glob(f"{run}/parameters/{pname}/run_*")):
            c = yaml.safe_load(open(f"{d}/conditions.yaml"))
            data = glob.glob(f"{d}/*.data")
            vals = open(data[0]).read().split() if data else []
            r = dict(param=pname, mode=int(c["mode"]), mode_name=MODES[int(c["mode"])], corner_mos=c["corner_mos"],
                     corner_r=c["corner_r"], temp=float(c["temp"]), vdd3=float(c["vdd3"]), vdd5=float(c["vdd5"]))
            fails = []
            if len(vals) != len(outs):
                fails.append("NO RESULT")
            for o, v in zip(outs, vals):
                s = p["spec"][o]
                v = float(v) * SCALE[s["unit"]]; r[o] = v
                lo, hi = lim(s["minimum"]["value"]), lim(s["maximum"]["value"])
                if (lo is not None and v < lo) or (hi is not None and v > hi):
                    fails.append(f"{o} {v:.4g} outside [{lo if lo is not None else '-'}, {hi if hi is not None else '-'}]")
                if lo is not None or hi is not None:
                    r[f"{o}_limit"] = f"{lo if lo is not None else ''}..{hi if hi is not None else ''}"
            r["result"] = "FAIL: " + "; ".join(fails) if fails else "pass"
            rows.append(r)
    os.makedirs(out, exist_ok=True)
    keys = ["param", "mode", "mode_name", "corner_mos", "corner_r", "temp", "vdd3", "vdd5", "Vcm", "Vcm_limit", "Vref",
            "Vref_limit", "Ivdd5", "Ivdd3", "Ivdd3_limit", "Iring", "Ivddd", "Ven_hvd", "Vpadout", "result"]
    with open(f"{out}/cases.csv", "w", newline="") as f:
        w = csv.DictWriter(f, keys, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    L = [f"# slot_16 deck, view `{view}`: {len(rows)} cases (representative subset, owner 4 Dec)", "",
         f"CACE run `{os.path.basename(run)}`; table written by `scripts/g2slot/cace_slot16_table.py`. Limits from the deck",
         "(docs/SPEC.md); an empty limit column = no SPEC limit (reported only).", "",
         "| Case | Mode | MOS | R | T | vdd_3v3 | vdd_5v0 | Vcm (V) | limit | Vref (V) | limit | I vdd_5v0 (uA) | I vdd_3v3 (nA) | limit | en_hvd (V) | I ring (uA) | Result |",
         "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | ---: | --- | ---: | ---: | --- | ---: | ---: | --- |"]
    f = lambda r, k, fmt: (fmt.format(r[k]) if k in r else "-")
    for r in rows:
        L.append(f"| {r['param'][:1]} | {r['mode']} {r['mode_name']} | {r['corner_mos']} | {r['corner_r']} | {r['temp']:g} | "
                 f"{r['vdd3']:g} | {r['vdd5']:g} | {f(r, 'Vcm', '{:.4f}')} | {r.get('Vcm_limit', '')} | {f(r, 'Vref', '{:.4f}')} | "
                 f"{r.get('Vref_limit', '')} | {f(r, 'Ivdd5', '{:.2f}')} | {f(r, 'Ivdd3', '{:.1f}')} | {r.get('Ivdd3_limit', '')} | "
                 f"{f(r, 'Ven_hvd', '{:.3f}')} | {f(r, 'Iring', '{:.1f}')} | {r['result']} |")
    n_fail = sum(r["result"] != "pass" for r in rows)
    L += ["", f"**{len(rows) - n_fail} pass, {n_fail} fail** of {len(rows)} cases."]
    open(f"{out}/cases.md", "w").write("\n".join(L) + "\n")
    if os.path.isfile(f"{run}/summary.md"):
        shutil.copy(f"{run}/summary.md", f"{out}/cace_summary.md")
    print("\n".join(L))


if __name__ == "__main__" and sys.argv[1:2] != ["--compare"]:
    main(*sys.argv[1:4])


def compare(a_csv, b_csv, out_md):
    """case-by-case difference of two views (rows in the same order: the deck's order)"""
    A, B = list(csv.DictReader(open(a_csv))), list(csv.DictReader(open(b_csv)))
    assert [(r["param"], r["mode"]) for r in A] == [(r["param"], r["mode"]) for r in B]
    L = ["# slot_16 deck: schematic vs rcx, case by case", "",
         "Difference rcx - schematic over the 39 cases of the representative subset (written by",
         "`scripts/g2slot/cace_slot16_table.py --compare`).", "",
         "| Output | Unit | max abs difference | case (param, mode) | schematic | rcx |", "| --- | --- | ---: | --- | ---: | ---: |"]
    for o, u in (("Vcm", "V"), ("Vref", "V"), ("Ivdd5", "uA"), ("Ivdd3", "nA"), ("Iring", "uA"), ("Ven_hvd", "V")):
        d = [(abs(float(b[o]) - float(a[o])), a, b) for a, b in zip(A, B)]
        m, a, b = max(d, key=lambda x: x[0])
        L.append(f"| {o} | {u} | {m:.4g} | {a['param']}, mode {a['mode']} | {float(a[o]):.5g} | {float(b[o]):.5g} |")
    open(out_md, "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "--compare":
    compare(*sys.argv[2:5])
