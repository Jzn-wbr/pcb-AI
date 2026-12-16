"""Inventaire en lecture seule d'un circuit KiCad 9."""
import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess

import sexpdata


def nodes(parent, key):
    return [n for n in parent if isinstance(n, list) and n and str(n[0]) == key]


def field(parent, key):
    return next(iter(nodes(parent, key)), [key])[1:]


def value(parent, key, default=None):
    return next(iter(field(parent, key)), default)


def properties(item):
    return {p[1]: p[2] for p in nodes(item, "property")}


def read(path):
    return sexpdata.loads(path.read_text(encoding="utf-8"), nil=None, true=None)


def load(path):
    board = read(path)
    if str(board[0]) != "kicad_pcb" or not str(value(board, "generator_version")).startswith("9."):
        raise SystemExit("PCB attendu au format KiCad 9 avec generator_version 9.x")
    return board


def copper(board):
    return [layer[1] for layer in field(board, "layers") if layer[1].endswith(".Cu")]


def run(*args):
    proc = subprocess.run(args, capture_output=True, text=True)
    if proc.returncode:
        raise SystemExit(f"{args[0]} ({proc.returncode})\n{proc.stdout}\n{proc.stderr}")
    return proc


def require_cli():
    version = run("kicad-cli", "version").stdout.strip()
    if not version.startswith("9."):
        raise SystemExit(f"KiCad CLI 9 requis, trouvé {version}")


def report(data):
    print(json.dumps(data, ensure_ascii=False, indent=2, default=str))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pcb", type=Path)
    parser.add_argument("--details", action="store_true", help="Inclure placements et réseaux")
    args = parser.parse_args()
    board = load(args.pcb)
    parts = nodes(board, "footprint")
    tracks = nodes(board, "segment") + nodes(board, "arc")
    zones = nodes(board, "zone") + [z for f in parts for z in nodes(f, "zone")]
    exclusions = sum(bool(nodes(z, "keepout")) for z in zones)
    nets = {n[1]: n[2] for n in nodes(board, "net") if n[1]}
    result = dict(copper=copper(board), footprints=len(parts), nets=len(nets),
                  pads=sum(len(nodes(f, "pad")) for f in parts),
                  tracks=len(tracks), widths_mm=Counter(value(t, "width") for t in tracks),
                  vias=len(nodes(board, "via")), zones=len(zones)-exclusions, keepouts=exclusions)
    if args.details:
        result["net_names"] = nets
        result["placements"] = [
            dict(ref=properties(f).get("Reference"), footprint=f[1], layer=value(f, "layer"),
                 xy_mm=field(f, "at")[:2], degrees=next(iter(field(f, "at")[2:]), 0),
                 nets=sorted({value(p, "net") for p in nodes(f, "pad") if value(p, "net")}))
            for f in parts]
    report(result)


if __name__ == "__main__":
    main()
