#!/usr/bin/env python3
"""Build derived, print-ready PDFs from the commissioned SVG masters."""
from copy import deepcopy
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
ART = ROOT / "art"
SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def svg(tag: str) -> str:
    return f"{{{SVG_NS}}}{tag}"


def render_pdf(source: Path, target: Path) -> None:
    subprocess.run(
        ["rsvg-convert", "-f", "pdf", "-o", str(target), str(source)],
        check=True,
    )


def build_cover() -> None:
    source = ART / "art-chick" / "out" / "cover-a5.svg"
    root = ET.parse(source).getroot()
    # The subtitle is owner text, held: the cover is wordmark, cat, drive and
    # sunbeam only. The artist master no longer carries a placeholder; refuse
    # one if it comes back.
    if any(e.text and "subtitle" in e.text for e in root.iter(svg("text"))):
        raise SystemExit("cover master has subtitle text; the subtitle is owner-held")

    # Reader cover: exact A5 trim size, with the artist's 592x840 viewBox.
    reader_root = deepcopy(root)
    reader_root.set("width", "148mm")
    reader_root.set("height", "210mm")
    reader_root.set("viewBox", "0 0 592 840")
    reader_svg = ART / "cover-final-a5.svg"
    ET.ElementTree(reader_root).write(reader_svg, encoding="utf-8", xml_declaration=True)
    render_pdf(reader_svg, ART / "cover-final-a5.pdf")

    # Print cover: add 3 mm of matching background bleed on all sides.
    print_root = ET.Element(root.tag, {
        "width": "154mm",
        "height": "216mm",
        "viewBox": "0 0 616 864",
        "shape-rendering": "crispEdges",
    })
    ET.SubElement(print_root, svg("rect"), {
        "width": "616", "height": "864", "fill": "#1f1a4a"
    })
    group = ET.SubElement(print_root, svg("g"), {"transform": "translate(12 12)"})
    for child in list(root):
        # The outer background is supplied by the larger bleed rectangle.
        if child.tag == svg("rect") and child.get("width") == "592" and child.get("height") == "840":
            continue
        group.append(deepcopy(child))
    print_svg = ART / "cover-final-print.svg"
    ET.ElementTree(print_root).write(print_svg, encoding="utf-8", xml_declaration=True)
    render_pdf(print_svg, ART / "cover-final-print.pdf")


def main() -> None:
    build_cover()
    sources = [
        ART / "art-chick" / "out" / "wordmark.svg",
        ART / "art-chick" / "out" / "wordmark-light.svg",
        ART / "art-chick" / "out" / "motif-sunbeam.svg",
        ART / "art-chick" / "out" / "motif-drive.svg",
        ART / "art-chick" / "out" / "motif-cat.svg",
        ART / "smudge" / "01-three-files.svg",
        ART / "smudge" / "02-what-load-does.svg",
        ART / "smudge" / "03-who-gets-fast.svg",
        ART / "smudge" / "04-speed.svg",
        ART / "smudge" / "05-memory.svg",
    ]
    # Dark-background variant for the back cover; keep the artist master untouched.
    cat_source = ART / "art-chick" / "out" / "motif-cat.svg"
    cat_text = cat_source.read_text(encoding="utf-8")
    if "#17142e" not in cat_text.lower():
        raise SystemExit("expected dark ink fill in the artist cat motif")
    cat_light = ART / "art-chick" / "out" / "motif-cat-light.svg"
    cat_light.write_text(cat_text.replace("#17142e", "#c8c0f0").replace("#17142E", "#c8c0f0"), encoding="utf-8")
    sources.append(cat_light)
    for source in sources:
        if not source.is_file():
            raise SystemExit(f"missing commissioned SVG: {source}")
        render_pdf(source, source.with_suffix(".pdf"))


if __name__ == "__main__":
    main()
