# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Small helpers to write CACE 5.2 decks from compact Python tables (g1-test-decks).

A deck file says at its top which generator wrote it. The YAML is the deck CACE reads; after generation it may be
edited by hand, but then the generator is stale: say so in the deck header.
"""
import yaml

ANY = "any"


def spec(display, unit=None, lo=ANY, typ=ANY, hi=ANY, desc=None):
    d = {"display": display}
    if desc:
        d["description"] = desc
    if unit:
        d["unit"] = unit
    d["minimum"] = {"value": lo}
    d["typical"] = {"value": typ}
    d["maximum"] = {"value": hi}
    return d


def param(template, variables, specs, conditions, collate=None, plot=None):
    """variables: the echo order of the template; None for a column not used by this parameter."""
    ng = {"template": template, "format": "ascii", "suffix": ".data", "variables": variables}
    if collate:
        ng["collate"] = collate
    p = {"spec": specs, "tool": {"ngspice": ng}}
    # plots are not written: CACE 2.11 crashes in makeplot (KeyError simpath) and ignores --no-plot there
    p["conditions"] = conditions
    return p


def xy(x, y):
    return {"type": "xyplot", "xaxis": x, "yaxis": y, "limits": "auto"}


def enum(*v):
    return {"enumerate": list(v)}


def typ(v):
    return {"typical": v}


def iterations(n):
    return {"description": "Iterations to run", "display": "Iterations", "minimum": 1, "maximum": n,
            "step": "linear", "stepsize": 1}


def cond(description, display, typical, unit=None):
    d = {"description": description, "display": display}
    if unit:
        d["unit"] = unit
    d["typical"] = typical
    return d


class _Dumper(yaml.SafeDumper):
    pass


def _str(dumper, s):
    return dumper.represent_scalar("tag:yaml.org,2002:str", s)


_Dumper.add_representer(str, _str)


def write(path, header, deck):
    body = yaml.dump(deck, Dumper=_Dumper, sort_keys=False, width=118, default_flow_style=False)
    # blank line before each top-level key and each parameter, for reading
    out = []
    for line in body.splitlines():
        if (line and not line.startswith(" ") and out) or (line.startswith("  ") and not line.startswith("   ")
                                                           and line.rstrip().endswith(":") and out
                                                           and in_params[0]):
            out.append("")
        if line.startswith("parameters:"):
            in_params[0] = True
        out.append(line)
    in_params[0] = False
    with open(path, "w") as f:
        f.write(header.rstrip() + "\n\n" + "\n".join(out) + "\n")
    print("wrote", path)


in_params = [False]
