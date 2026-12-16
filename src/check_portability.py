"""Auditer les dépendances locales d'un projet KiCad 9 autonome."""
import argparse
from pathlib import Path, PureWindowsPath

from inspect_pcb import load, nodes, properties, read, report, value


class Audit:
    def __init__(self, root):
        self.root = root
        self.issues = set()
        self.sheets = set()
        self.symbols = set()

    def check(self, raw, source, base=None, directory=False):
        raw = raw.replace("\\", "/")
        if not raw or PureWindowsPath(raw).drive or raw.startswith("/"):
            self.issues.add(f"{source} — chemin vide ou absolu {raw}")
            return None
        path = ((base or self.root) / raw.replace("${KIPRJMOD}", str(self.root))).resolve()
        if "$" in str(path) or not path.is_relative_to(self.root):
            self.issues.add(f"{source} — dépendance externe {raw}")
        elif not (path.is_dir() if directory else path.is_file()):
            self.issues.add(f"{source} — introuvable {raw}")
        else:
            return path
        return None

    def libraries(self, table):
        result = {}
        path = self.check(table, table)
        if path:
            for lib in nodes(read(path), "lib"):
                name = value(lib, "name")
                folder = self.check(value(lib, "uri", ""), name, directory=table == "fp-lib-table")
                if folder:
                    result[name] = folder
        return result

    def sheet(self, path):
        if not path or path in self.sheets:
            return
        self.sheets.add(path)
        sch = read(path)
        self.symbols.update(value(s, "lib_id", "") for s in nodes(sch, "symbol"))
        for child in nodes(sch, "sheet"):
            filename = next((v for k, v in properties(child).items()
                             if k.lower().replace(" ", "") == "sheetfile"), "")
            self.sheet(self.check(filename, path.name, path.parent))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pcb", type=Path)
    parser.add_argument("--no-model", action="append", default=[], metavar="REF",
                        help="Absence de corps 3D prévue pour cette référence, répétable")
    args = parser.parse_args()
    board = load(args.pcb)
    audit = Audit(args.pcb.resolve().parent)
    for ext in (".kicad_pro", ".kicad_dru"):
        audit.check(args.pcb.with_suffix(ext).name, args.pcb.name)
    audit.sheet(audit.check(args.pcb.with_suffix(".kicad_sch").name, args.pcb.name))
    libs = audit.libraries("sym-lib-table")
    available = {f"{name}:{sym[1]}" for name, path in libs.items()
                 for sym in nodes(read(path), "symbol")}
    audit.issues.update(f"Symbole hors bibliothèque locale — {sym}" for sym in audit.symbols - available)
    footprints = audit.libraries("fp-lib-table")
    missing = []
    for part in nodes(board, "footprint"):
        ref = properties(part).get("Reference", "?")
        name, _, item = part[1].partition(":")
        if name in footprints:
            audit.check(item + ".kicad_mod", ref, footprints[name])
        else:
            audit.issues.add(f"{ref} — bibliothèque absente pour {part[1]}")
        models = nodes(part, "model")
        if not models and ref not in args.no_model:
            missing.append(ref)
        for model in models:
            audit.check(model[1], ref)
    report(dict(sheets=len(audit.sheets), issues=sorted(audit.issues), no_model=sorted(missing)))
    return int(bool(audit.issues or missing))


if __name__ == "__main__":
    raise SystemExit(main())
