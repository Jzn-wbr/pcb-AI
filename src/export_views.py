"""Exporter les cuivres isolés et trois vues 3D dans un nouveau dossier."""
import argparse
from pathlib import Path

from PIL import Image, ImageChops

from inspect_pcb import copper, load, require_cli, run


def crop_layers(paths):
    # Un seul cadre pour garder l'alignement, même si une couche est vide.
    boxes = []
    for path in paths:
        with Image.open(path) as img:
            box = ImageChops.difference(img, Image.new("RGB", img.size, "white")).getbbox()
            if box:
                boxes.append(box)
    if not boxes:
        raise SystemExit("Tous les rendus cuivre sont vides")
    left, top, right, bottom = zip(*boxes)
    for path in paths:
        with Image.open(path) as img:
            clipped = img.crop((max(0, min(left)-20), max(0, min(top)-20),
                                min(img.width, max(right)+20), min(img.height, max(bottom)+20)))
        clipped.save(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pcb", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    require_cli()
    layers = copper(load(args.pcb))
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    pcb = args.pcb.resolve()
    for layer in layers:
        pdf = out / (layer + ".pdf")
        run("kicad-cli", "pcb", "export", "pdf", "--mode-single", "--layers", layer,
            "-o", pdf, pcb)
        run("pdftoppm", "-png", "-singlefile", "-scale-to", "2800", pdf, out / layer)
    crop_layers([out / (layer + ".png") for layer in layers])
    views = {"top": ["--side", "top"], "bottom": ["--side", "bottom"],
             "perspective": ["--perspective", "--rotate", "35,0,30"]}
    for name, options in views.items():
        run("kicad-cli", "pcb", "render", "--width", "1600", "--height", "1200",
            *options, "-o", out / (name + ".png"), pcb)
    for name in [*layers, *views]:
        with (out / (name + ".png")).open("rb") as image:
            if image.read(8) != b"\x89PNG\r\n\x1a\n":
                raise SystemExit(f"PNG invalide pour {name}")
    print(f"{out} — cuivres vus du dessus, bottom 3D vu du dessous")


if __name__ == "__main__":
    main()
