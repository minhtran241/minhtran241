# /// script
# requires-python = ">=3.11"
# dependencies = ["uharfbuzz", "fonttools", "numpy"]
# ///
"""Draws the picture at the top of the README. Run: uv run assets/hero.py

Flat ground is the benchmark, the hills are the real world, each dot is an agent.
Words, sizes and colours are in THEMES and SHAPES. SEED picks the landscape.
"""

import re
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen

FONT = "https://github.com/google/fonts/raw/main/ofl/archivo/Archivo%5Bwdth%2Cwght%5D.ttf"
LOOP, FRAMES = 14, 12  # seconds, and drawings of the land per loop
SEED = 9
OUT = Path(__file__).parent
THEMES = {
    "dark": dict(
        field="#140d0c",
        ink="#fff1ea",
        calm="#6b463d",
        hot="#ff7a5c",
        tip="#ffe2c4",
        quiet="#b79a90",
        agent="#ffffff",
    ),
    "light": dict(
        field="#fff5f0",
        ink="#1d1011",
        calm="#e3c3b7",
        hot="#ff6a48",
        tip="#b3270b",
        quiet="#8a6a60",
        agent="#1d1011",
    ),
}
SHAPES = {
    "wide": dict(
        size=(1200, 600),
        rows=42,
        top=292,
        bottom=612,
        edge=(520, 400),
        rise=250,
        step=8,
        peaks=34,
        type=66,
        at=(44, 88),
        lines=["I study whether machine learning", "holds up outside the benchmark."],
        note=19,
    ),
    "narrow": dict(
        size=(640, 760),
        rows=38,
        top=450,
        bottom=775,
        edge=(250, 170),
        rise=205,
        step=8,
        peaks=26,
        type=74,
        at=(32, 92),
        lines=["I study whether", "machine learning", "holds up outside", "the benchmark."],
        note=22,
    ),
}
face = hb.Face(urlopen(FONT).read())


def outline(text, size, wght, wdth, track=-0.015):
    font = hb.Font(face)
    font.set_variations({"wght": wght, "wdth": wdth})
    b = hb.Buffer()
    b.add_str(text)
    b.guess_segment_properties()
    hb.shape(font, b)
    s, x, out = size / face.upem, 0, []
    for i, p in zip(b.glyph_infos, b.glyph_positions):
        pen = SVGPathPen(None, ntos=lambda v: f"{v:.0f}")
        font.draw_glyph_with_pen(i.codepoint, pen)
        if d := pen.getCommands():
            out.append(f'<path transform="translate({x:.0f})" d="{d}"/>')
        x += p.x_advance + track * face.upem
    return f'<g transform="scale({s:.5f} -{s:.5f})">{"".join(out)}</g>', x * s


def smooth(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def build(shape, theme):
    S, C = SHAPES[shape], THEMES[theme]
    W, H = S["size"]
    rng = np.random.default_rng(SEED)
    n = S["rows"]
    r = np.linspace(0, 1, n)
    depth = r**1.25
    base = S["top"] + (S["bottom"] - S["top"]) * depth
    edge = S["edge"][0] + (S["edge"][1] - S["edge"][0]) * depth
    x = np.arange(-S["step"], W + 2 * S["step"], S["step"], float)
    # peaks of the land outside the benchmark; each one breathes at its own moment
    P = [
        dict(
            x=rng.uniform(S["edge"][1], W * 1.04),
            r=rng.uniform(-0.02, 0.8),
            w=rng.uniform(0.028, 0.075) * max(W, 900),
            d=rng.uniform(0.04, 0.1),
            a=rng.choice([0.45, 0.7, 1.25], p=[0.45, 0.35, 0.2]) * rng.uniform(0.8, 1.15),
            f=rng.uniform(0, 2 * np.pi),
        )
        for _ in range(S["peaks"])
    ]

    def land(px, i, t):
        out = np.zeros_like(px)
        for p in P:
            u = np.abs(px - p["x"]) / p["w"]
            out += (
                p["a"]
                * np.exp(-(u**1.35))
                * np.exp(-(((r[i] - p["r"]) / p["d"]) ** 2))
                * (0.72 + 0.28 * np.cos(2 * np.pi * t + p["f"]))
            )
        grain = 0.035 * np.sin(px / 13 + i * 1.9) * np.sin(px / 31 + i * 0.7) + 0.03 * np.sin(px / 47 - i)
        wild = smooth((px - edge[i]) / (0.2 * max(W, 900)))
        far = 0.55 + 0.45 * depth[i]
        return base[i] - S["rise"] * far * wild * (out / (1 + 0.3 * out) + grain * (1 + out))

    ts = np.linspace(0, 1, FRAMES + 1)

    def d(i, t):
        q = np.concatenate([x[:1], x[x > edge[i] - S["step"]]])
        y = land(q, i, t)
        return (
            f"M{x[0]:.0f} {H + 20}L"
            + " ".join(f"{a:.0f} {b:.1f}" for a, b in zip(q, y))
            + f" {x[-1]:.0f} {H + 20}Z"
        )

    # agents: some cross, some stop for good and fade
    K = 112
    walkers = [
        (int(n * f), s, stop)
        for f, s, stop in [
            (0.18, 0.05, 0.99),
            (0.33, 0.55, 0.60),
            (0.48, 0.28, 0.97),
            (0.62, 0.80, 0.69),
            (0.76, 0.42, 1),
            (0.9, 0.12, 0.54),
        ]
    ]
    dots = {}
    for i, start, stop in walkers:
        k = np.linspace(0, 1, K + 1)
        phase = (k - start) % 1
        px = np.minimum(phase / 0.86, stop) * (W + 40) - 20
        py = np.array([land(np.array([a]), i, t)[0] for a, t in zip(px, k)])
        gone = phase / 0.86 - stop
        op = np.where(gone > 0, np.clip(1 - gone * 6, 0, 1), np.clip(phase * 14, 0, 1))
        op = np.where(phase > 0.97, 0, op)
        v = lambda a, f: ";".join(format(q, f) for q in a)

        def body(lag, inner):
            m = np.roll(np.arange(K), lag)
            m = np.append(m, m[0])
            X, Y, O = px[m], py[m], op[m]
            return (
                f'<g opacity="0"><animateTransform attributeName="transform" type="translate" dur="{LOOP}s" repeatCount="indefinite" values="{";".join(f"{a:.0f} {b - 5:.1f}" for a, b in zip(X, Y))}"/>'
                f'<animate attributeName="opacity" dur="{LOOP}s" repeatCount="indefinite" values="{v(O, ".2g")}"/>{inner}</g>'
            )

        ring = v(10 + 60 * np.clip(gone, 0, 0.3), ".3g")
        trail = "".join(
            body(k, f'<circle r="{4 - k * 0.75:.1f}" opacity="{0.6 - k * 0.13:.2f}"/>') for k in (3, 2, 1)
        )
        dots.setdefault(i, []).append(
            f'<g fill="{C["agent"]}" stroke="none">{trail}'
            + body(
                0,
                f'<circle r="10" opacity=".25"><animate attributeName="r" dur="{LOOP}s" repeatCount="indefinite" values="{ring}"/></circle><circle r="5"/>',
            )
            + "</g>"
        )
    land_svg = []
    for i in range(n):
        frames = [d(i, t) for t in ts]
        land_svg.append(
            f'<path d="{frames[0]}" stroke="url(#r{i})" stroke-width="{0.9 + 0.9 * depth[i]:.2f}"><animate attributeName="d" dur="{LOOP}s" repeatCount="indefinite" values="{";".join(frames)}"/></path>'
            + "".join(dots.get(i, []))
        )
    (tx, ty), size = S["at"], S["type"]
    words = "".join(
        f'<g transform="translate({tx} {ty + k * size * 1.02:.0f})">{outline(l, size, 700, 88)[0]}</g>'
        for k, l in enumerate(S["lines"])
    )
    ex0, ex1 = edge[0], edge[-1]
    line = f'<path d="M{ex0:.0f} {base[0] - 14:.0f}L{ex1:.0f} {H}" stroke="{C["ink"]}" stroke-width="1.6" stroke-dasharray="2 8" stroke-linecap="round" fill="none"/>'
    label, lw = outline("the benchmark", S["note"], 500, 100, 0)
    note = f'<g fill="{C["quiet"]}" transform="translate({ex0 - lw - 14:.0f} {base[0] - 16:.0f})">{label}</g>'
    ramps = "".join(
        f'<linearGradient id="r{i}" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{base[i] + 1:.0f}" y2="{base[i] - S["rise"] * (0.55 + 0.45 * depth[i]) * 0.8:.0f}"><stop stop-color="{C["calm"]}"/><stop offset=".12" stop-color="{C["hot"]}" stop-opacity=".75"/><stop offset=".3" stop-color="{C["hot"]}"/><stop offset="1" stop-color="{C["tip"]}"/></linearGradient>'
        for i in range(n)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img"><title>{" ".join(S["lines"])}</title><defs>'
        f"{ramps}"
        f'<clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs><g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{C["field"]}"/>'
        f'<g fill="{C["field"]}" stroke-linejoin="round">{"".join(land_svg)}</g>{line}{note}<g fill="{C["ink"]}">{words}</g></g></svg>\n'
    )


for s in SHAPES:
    for t in THEMES:
        art = build(s, t)
        (OUT / f"hero-{s}-{t}.svg").write_text(art)
        still = re.sub(r"<animate(Transform)?[^>]*/>", "", art)
        (OUT / f"hero-{s}-{t}-still.svg").write_text(
            re.sub(r'<g fill="[^"]*" stroke="none">.*?</g></g>(?=<path|</g>)', "", still)
        )
