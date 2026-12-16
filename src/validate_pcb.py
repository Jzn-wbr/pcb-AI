"""Contrôles structurels, DRC et comparaison optionnelle des contraintes KiCad 9."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from inspect_pcb import copper, field, load, nodes, report, require_cli, run, value


def constraints(path, board):
    project = json.loads(path.with_suffix(".kicad_pro").read_text(encoding="utf-8"))
    rules = path.with_suffix(".kicad_dru")
    return {
        "dru_sha256": hashlib.sha256(rules.read_bytes()).hexdigest(),
        "design_settings": project["board"]["design_settings"],
        "net_settings": project["net_settings"],
        "layers": str(field(board, "layers")),
        "stackup": str(field(field(board, "setup"), "stackup")),
        "thickness": value(field(board, "general"), "thickness"),
    }


def geometry(board):
    layers = copper(board)
    nets = {n[1] for n in nodes(board, "net") if n[2]}
    for kind in ("via", "segment", "arc"):
        for item in nodes(board, kind):
            name = f'{kind} {value(item, "uuid")}'
            if value(item, "net") not in nets:
                yield f"{name} réseau absent"
            if kind == "via":
                if not 0 < value(item, "drill", 0) < value(item, "size", 0):
                    yield f"{name} perçage ou couronne invalide"
                if field(item, "layers") != [layers[0], layers[-1]]:
                    yield f"{name} via non traversant ou couches incorrectes"
            elif value(item, "width", 0) <= 0 or value(item, "layer") not in layers:
                yield f"{name} largeur ou couche invalide"
    zones = nodes(board, "zone")
    for footprint in nodes(board, "footprint"):
        zones.extend(nodes(footprint, "zone"))
    for zone in zones:
        if nodes(zone, "keepout"):
            continue
        selected = field(zone, "layers") or field(zone, "layer")
        expected = set(layers) if "*.Cu" in selected else set(selected).intersection(layers)
        filled = {value(poly, "layer") for poly in nodes(zone, "filled_polygon")}
        if expected and value(zone, "net") not in nets:
            yield f'Zone {value(zone, "uuid")} sans réseau valide'
        if expected - filled:
            yield f'Zone {value(zone, "uuid")} sans remplissage sur {sorted(expected - filled)}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pcb", type=Path)
    parser.add_argument("--reference", type=Path, help="PCB de référence avec .kicad_pro et .kicad_dru")
    args = parser.parse_args()
    require_cli()
    board = load(args.pcb)
    issues = list(geometry(board))
    try:
        current = constraints(args.pcb, board)
        if args.reference:
            baseline = constraints(args.reference, load(args.reference))
            issues.extend(f"Modification de {k}" for k in current if current[k] != baseline[k])
    except (OSError, KeyError, ValueError) as exc:
        raise SystemExit(f"Contraintes illisibles ou incomplètes — {exc}")
    if not args.pcb.with_suffix(".kicad_sch").is_file():
        raise SystemExit("Schéma manquant pour la parité")
    with TemporaryDirectory() as tmp:
        output = Path(tmp) / "drc.json"
        run("kicad-cli", "pcb", "drc", "--format", "json", "--schematic-parity",
            "--severity-all", "-o", output, args.pcb.resolve())
        data = json.loads(output.read_text(encoding="utf-8"))
    drc = {k: data[k] for k in ("violations", "unconnected_items", "schematic_parity")}
    report(dict(issues=issues, drc=drc, dru_sha256=current["dru_sha256"],
                compared_to=args.reference))
    return int(bool(issues or any(drc.values())))


if __name__ == "__main__":
    raise SystemExit(main())
