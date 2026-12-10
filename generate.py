#!/usr/bin/env python3
"""Turn a portrait on a plain background into an animated terminal dot SVG."""
import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

SIZE, SPACING, DURATION = 760, 5, 9.0


def subject_mask(rgb):
    """Remove the plain white and grey backdrop connected to the image border."""
    h, w = rgb.shape[:2]
    pixels = rgb.astype(int)
    white = (pixels.min(axis=2) > 244)
    # backdrop colour is sampled near the top of the circle
    backdrop = np.median(pixels[int(h * .05):int(h * .08), int(w * .25):int(w * .30)], axis=(0, 1))
    plain = white | (np.abs(pixels - backdrop).max(axis=2) < 16)
    _, labels = cv2.connectedComponents(plain.astype(np.uint8), connectivity=4)
    edge = np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]])
    background = np.isin(labels, edge[edge > 0]) & plain
    subject = (~background).astype(np.uint8) * 255
    return cv2.morphologyEx(subject, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))


def generate(image_path, output_path):
    image = Image.open(image_path).convert("RGBA")
    flat = Image.new("RGBA", image.size, "white")
    flat.alpha_composite(image)
    side = max(flat.size)
    square = Image.new("RGB", (side, side), "white")
    square.paste(flat.convert("RGB"), ((side - flat.width) // 2, side - flat.height))
    rgb = np.array(square.resize((SIZE, SIZE), Image.Resampling.LANCZOS))

    mask = subject_mask(rgb)
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    # sharpen so glasses, eyes and lips stay readable as dots
    sharp = cv2.addWeighted(gray, 1.8, cv2.GaussianBlur(gray, (0, 0), 4), -0.8, 0)

    cells = SIZE // SPACING
    tone = cv2.resize(sharp, (cells, cells), interpolation=cv2.INTER_AREA) / 255
    keep = cv2.resize(mask, (cells, cells), interpolation=cv2.INTER_AREA)

    rows = []
    for y in range(cells):
        dots = []
        for x in range(cells):
            if keep[y, x] < 128:
                continue
            level = float(tone[y, x]) ** 1.35
            dots.append(
                f'<circle cx="{x * SPACING + 2.5}" cy="{y * SPACING + 2.5}" '
                f'r="{0.95 + level * 1.35:.2f}" fill-opacity="{0.45 + level * 0.55:.2f}"/>')
        if dots:
            delay = y / cells * 4
            rows.append(f'<g style="animation-delay:{delay:.2f}s">{"".join(dots)}</g>')

    output_path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" '
        f'viewBox="0 0 {SIZE} {SIZE}">'
        f'<style>g{{animation:scan {DURATION}s linear infinite both}}'
        '@keyframes scan{0%{opacity:0}5%,92%{opacity:1}100%{opacity:0}}</style>'
        '<rect width="100%" height="100%" fill="#000"/>'
        f'<g style="animation:none" fill="#78ff9c">{"".join(rows)}</g></svg>',
        encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("-o", "--output", type=Path, default=Path("portrait.svg"))
    args = parser.parse_args()
    generate(args.image, args.output)
    print(f"Generated {args.output}")
