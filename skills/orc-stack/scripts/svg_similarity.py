#!/usr/bin/env python3
"""Render an SVG back to PNG and score how close it is to the source raster (0..1).

Usage: svg_similarity.py SOURCE.png OUT.svg [--threshold 0.90] [--size 256] [--out-render render.png]
Needs Pillow (pip install pillow) and one renderer: cairosvg (pip), rsvg-convert, resvg, or ImageMagick.
Score = mean of a pixel score (1 - mean abs gray difference) and an edge score (overlap of edges),
both on images composited onto white and fitted to SIZE x SIZE. Prints a PASS/RETRY verdict.
"""
import argparse, os, shutil, subprocess, sys, tempfile

try:
    from PIL import Image, ImageChops, ImageFilter, ImageOps
except ImportError:
    sys.exit("Pillow missing: pip install pillow")


def render(svg, png, size):
    try:
        import cairosvg
        cairosvg.svg2png(url=svg, write_to=png, output_width=size * 2)
        return "cairosvg"
    except ImportError:
        pass
    for name, cmd in (("rsvg-convert", ["rsvg-convert", "-w", str(size * 2), "-o", png, svg]),
                      ("resvg", ["resvg", "-w", str(size * 2), svg, png]),
                      ("magick", ["magick", "-background", "white", "-density", "300", svg, "-resize",
                                  f"{size * 2}x", png])):
        if shutil.which(name):
            subprocess.run(cmd, check=True, capture_output=True)
            return name
    sys.exit("No SVG renderer: pip install cairosvg, or install librsvg (rsvg-convert), resvg or ImageMagick")


def prep(path, size):
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, "white")
    im = Image.alpha_composite(bg, im).convert("L")
    return ImageOps.pad(im, (size, size), color=255)


def edges(im):
    return im.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 40 else 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("svg")
    ap.add_argument("--threshold", type=float, default=0.90)
    ap.add_argument("--size", type=int, default=256)
    ap.add_argument("--out-render")
    a = ap.parse_args()
    text = open(a.svg, encoding="utf-8", errors="replace").read()
    if "<svg" not in text or "</svg>" not in text:
        print("similarity=0.000 verdict=RETRY reason=incomplete-svg")
        sys.exit(1)
    out = a.out_render or os.path.join(tempfile.mkdtemp(), "render.png")
    used = render(a.svg, out, a.size)
    s, r = prep(a.source, a.size), prep(out, a.size)
    n = a.size * a.size
    pixel = 1 - sum(ImageChops.difference(s, r).tobytes()) / (255 * n)
    es, er = edges(s), edges(r)
    inter = sum(1 for x, y in zip(es.tobytes(), er.tobytes()) if x and y)
    union = sum(1 for x, y in zip(es.tobytes(), er.tobytes()) if x or y)
    # dilate-tolerant edge score: compare blurred edge maps so 1-2 px shifts are not punished
    bs, br = es.filter(ImageFilter.MaxFilter(5)), er.filter(ImageFilter.MaxFilter(5))
    hit_s = sum(1 for x, y in zip(es.tobytes(), br.tobytes()) if x and y) / max(1, sum(1 for x in es.tobytes() if x))
    hit_r = sum(1 for x, y in zip(er.tobytes(), bs.tobytes()) if x and y) / max(1, sum(1 for x in er.tobytes() if x))
    edge = (hit_s + hit_r) / 2 if union else 1.0
    score = (pixel + edge) / 2
    verdict = "PASS" if score >= a.threshold else "RETRY"
    print(f"similarity={score:.3f} pixel={pixel:.3f} edge={edge:.3f} edge_iou={inter / max(1, union):.3f} "
          f"renderer={used} render={out} verdict={verdict}")
    sys.exit(0 if verdict == "PASS" else 1)


if __name__ == "__main__":
    main()
