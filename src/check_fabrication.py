"""Comparer un ZIP ou dossier de fabrication KiCad 9 à un nouvel export du PCB."""
import argparse
from collections import Counter
from pathlib import Path
import re
from shutil import copyfileobj
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from inspect_pcb import copper, field, load, nodes, report, require_cli, run, value


def inputs(source, destination):
    if source.is_dir():
        return {p.name: p for p in source.iterdir() if p.is_file()}
    files = {}
    with ZipFile(source) as archive:
        for item in archive.infolist():
            name = item.filename
            if name != Path(name).name or name in files or "\\" in name or name in (".", ".."):
                raise SystemExit(f"Entrée ZIP non admise — {name}")
            files[name] = destination / name
            with archive.open(item) as inp, files[name].open("xb") as out:
                copyfileobj(inp, out)
    return files


def normalized(path):
    # Les seules lignes volatiles acceptées sont les commentaires de date KiCad.
    stamps = ("G04 #@! TF.CreationDate,", "G04 Created by KiCad (",
              "; DRILL file {KiCad ", "; #@! TF.CreationDate,")
    lines = path.read_text(encoding="utf-8").splitlines()
    return [line for line in lines if not line.startswith(stamps)
            or (line.startswith("G04") and ("*" in line[:-1] or not line.endswith("*")))]


def drill_counts(path):
    tools = {}
    counts = Counter()
    for line in normalized(path):
        if match := re.fullmatch(r"(T\d+)C([0-9.]+)", line):
            tools[match[1]] = float(match[2])
        elif re.fullmatch(r"T\d+", line):
            diameter = tools[line]
        elif line.startswith("X"):
            counts[diameter] += 1
    return counts


def board_holes(board):
    holes = {"PTH": Counter(), "NPTH": Counter()}
    for via in nodes(board, "via"):
        holes["PTH"][value(via, "drill")] += 1
    for fp in nodes(board, "footprint"):
        for pad in nodes(fp, "pad"):
            drill = [v for v in field(pad, "drill") if isinstance(v, (int, float))]
            if drill:
                kind = "NPTH" if str(pad[2]) == "np_thru_hole" else "PTH"
                holes[kind][min(drill)] += 1
    return holes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pcb", type=Path)
    parser.add_argument("source", type=Path, help="ZIP plat ou dossier réservé aux exports")
    parser.add_argument("output", type=Path, help="Nouveau dossier de rendus Gerbv")
    parser.add_argument("--paste", choices=["front", "back", "both", "none"], default="front")
    args = parser.parse_args()
    require_cli()
    pcb = args.pcb.resolve()
    board = load(pcb)
    layers = copper(board) + ["F.Mask", "B.Mask", "F.Silkscreen", "B.Silkscreen", "Edge.Cuts"]
    if args.paste in ("front", "both"):
        layers.append("F.Paste")
    if args.paste in ("back", "both"):
        layers.append("B.Paste")
    issues = []
    holes = board_holes(board)
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        source = root / "input"
        source.mkdir()
        files = inputs(args.source, source)
        ref = root / "reference"
        ref.mkdir()
        run("kicad-cli", "pcb", "export", "gerbers", "--no-x2", "--layers", ",".join(layers),
            "-o", str(ref) + "/", pcb)
        run("kicad-cli", "pcb", "export", "drill", "--excellon-separate-th",
            "--excellon-units", "mm", "-o", str(ref) + "/", pcb)
        expected = {p.name for p in ref.iterdir() if p.suffix != ".gbrjob"}
        if len(expected) < len(layers):
            raise SystemExit("Export de référence incomplet")
        for name in sorted(expected - files.keys()):
            issues.append(f"Absent — {name}")
        for name in sorted(files.keys() - expected - {pcb.stem + "-job.gbrjob"}):
            issues.append(f"Inattendu — {name}")
        for name in sorted(expected & files.keys()):
            if normalized(files[name]) != normalized(ref / name):
                issues.append(f"Différent du nouvel export — {name}")
        for kind, counts in holes.items():
            name = f"{pcb.stem}-{kind}.drl"
            exported = drill_counts(ref / name) if name in expected else Counter()
            if exported != counts:
                issues.append(f"Perçages {kind} du PCB différents du réexport — {dict(exported)}")
        if not issues:
            out = args.output.resolve()
            out.mkdir(parents=True, exist_ok=False)
            views = {name: [files[name].resolve()] for name in sorted(expected)}
            alignment = [f"{pcb.stem}-{suffix}" for suffix in
                         ("NPTH.drl", "PTH.drl", "Edge_Cuts.gm1", "F_Cu.gtl")]
            views["alignement"] = [files[n].resolve() for n in alignment if n in expected]
            for name, paths in views.items():
                image = out / (name + ".png")
                result = run("gerbv", "-x", "png", "-D", "300", "-o", image, *paths)
                if result.stderr.strip() or result.stdout.strip():
                    issues.append(f"{name} — {result.stderr} {result.stdout}".strip())
                if not image.is_file() or not image.stat().st_size:
                    issues.append(f"Rendu Gerbv absent — {name}")
        report(dict(files=len(expected), holes_by_diameter_mm=holes, issues=issues))
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
