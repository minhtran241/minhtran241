# /// script
# requires-python = ">=3.11"
# dependencies = ["uharfbuzz", "fonttools"]
# ///
"""Draws the banner. Change the words below, then run: uv run assets/banner.py

The dots carry one ring of the wave equation u_tt = c² ∇²u − γ u_t, solved with
the code behind https://minhtran241.github.io. RING is its height and its pull
on a point 300 px from the source, over time. Every other dot plays the same
ring later by its distance over the speed, and weaker by the root of it.
"""

from math import cos, exp, hypot, sin, tau
from pathlib import Path
from urllib.request import urlopen

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen

INK, FIELD = "#1d1011", "#ff7a5c"
FONT = "https://github.com/google/fonts/raw/main/ofl/archivo/Archivo%5Bwdth%2Cwght%5D.ttf"
GAP, SPEED, FRICTION, LOOP = 30, 280, 0.7, 7
# seconds after the ring arrives, height, pull in pixels
RING = [
    (-0.37, 0.058, -2.7), (-0.27, 0.110, -3.2), (-0.17, 0.145, -0.8),
    (-0.07, 0.106, 4.3), (0.03, -0.022, 8.2), (0.13, -0.166, 6.6),
    (0.23, -0.218, 0.1), (0.33, -0.148, -5.0), (0.43, -0.037, -5.0),
    (0.53, 0.032, -2.1), (0.63, 0.043, 0.1), (0.83, 0.016, 0.4),
    (1.03, 0.0, 0.0),
]  # fmt: skip

BANNERS = {
    "banner.svg": {
        "size": (1200, 400), "type": 82, "source": (960, 215), "calm": 0.45,
        "lines": ["I study whether", "machine learning holds up", "outside the benchmark."],
    },
    "banner-narrow.svg": {
        "size": (640, 520), "type": 78, "source": (500, 300), "calm": 0.4,
        "lines": ["I study whether", "machine learning", "holds up outside", "the benchmark."],
    },
}  # fmt: skip


def outline(font: hb.Font, text: str, size: float) -> str:
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    hb.shape(font, buffer)
    scale, x, parts = size / font.face.upem, 0, []
    for info, at in zip(buffer.glyph_infos, buffer.glyph_positions):
        pen = SVGPathPen(None, ntos=lambda v: f"{v:.0f}")
        font.draw_glyph_with_pen(info.codepoint, pen)
        if path := pen.getCommands():
            parts.append(f'<path transform="translate({x})" d="{path}"/>')
        x += at.x_advance - 0.015 * font.face.upem
    return f'<g transform="scale({scale:.5f} -{scale:.5f})">{"".join(parts)}</g>'


def keyframes() -> str:
    start = RING[0][0]
    steps = [f"0%{{transform:none}}"]
    for time, height, pull in RING:
        at = 100 * (time - start + 0.05) / LOOP
        grow = f"calc(1 + var(--a)*{height * 3.2:.2f})"
        steps.append(
            f"{at:.2f}%{{transform:translate(calc(var(--x)*{pull:.1f}px),"
            f"calc(var(--y)*{pull:.1f}px)) scale({grow})}}"
        )
    return "@keyframes ring{" + "".join(steps) + "}"


def swell(x: float, y: float) -> float:
    waves = [(0.95, 760, 0.5), (0.35, 540, 0.3), (1.6, 430, 0.2)]
    return sum(s * cos(tau / l * (x * cos(a) + y * sin(a)) - 2) for a, l, s in waves)


def draw(font: hb.Font, spec: dict) -> str:
    (width, height), (sx, sy) = spec["size"], spec["source"]
    dots = []
    for row in range(height // GAP + 1):
        for column in range(width // GAP + 1):
            x, y = column * GAP, row * GAP + GAP / 2
            shown = (x / width - spec["calm"]) / (1 - spec["calm"])
            if shown <= 0.02:
                continue
            far = max(hypot(x - sx, y - sy), 1)
            arrives = far / SPEED
            loud = min(2.4, (300 / max(far, 40)) ** 0.5) * exp(-FRICTION / 2 * (arrives - 300 / SPEED))
            lift = (1 + swell(x, y)) / 2
            style = (
                f"--a:{loud:.2f};--x:{loud * 1.5 * (x - sx) / far:.2f};"
                f"--y:{loud * 1.5 * (y - sy) / far:.2f};animation-delay:{arrives:.2f}s"
            )
            dots.append(
                f'<circle cx="{x}" cy="{y:g}" r="{1.6 + 2.2 * lift**2:.1f}" '
                f'opacity="{min(1, shown * 1.6) * (0.3 + 0.6 * lift**2):.2f}" style="{style}"/>'
            )
    size, lines = spec["type"], spec["lines"]
    leading = size * 1.03
    top = (height - leading * len(lines)) / 2 + size * 0.8
    words = "".join(
        f'<g transform="translate(40 {top + i * leading:.1f})">{outline(font, line, size)}</g>'
        for i, line in enumerate(lines)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">'
        f"<title>{' '.join(lines)}</title><style>circle{{transform-box:fill-box;"
        f"transform-origin:center;animation:ring {LOOP}s linear infinite backwards}}"
        f"{keyframes()}@media(prefers-reduced-motion:reduce){{circle{{animation:none}}}}</style>"
        f'<rect width="{width}" height="{height}" fill="{FIELD}"/>'
        f'<g fill="{INK}">{"".join(dots)}{words}</g></svg>\n'
    )


face = hb.Face(urlopen(FONT).read())
font = hb.Font(face)
font.set_variations({"wght": 700, "wdth": 88})
for name, spec in BANNERS.items():
    (Path(__file__).parent / name).write_text(draw(font, spec))
