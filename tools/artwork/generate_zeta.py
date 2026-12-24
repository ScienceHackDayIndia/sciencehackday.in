#!/usr/bin/env python3
"""
Generate the mathematical artwork for the Science Hack Day India 2026 website.

Everything is computed numerically with mpmath, so the pictures are real plots,
not illustrations. Output is plain SVG (inlined into templates via Nunjucks)
plus a small JSON data file, so the site has no runtime maths dependencies.

    python3 tools/artwork/generate_zeta.py          # from the repo root

Requires: mpmath (pip install mpmath). Tested with mpmath 1.2.1.

Outputs
-------
_includes/svg/zeta-trajectory.svg
    The curve traced by w = ζ(½ + it) in the complex *w-plane* as t runs from
    0 to T_MAX. Each time the curve passes through w = 0, t is the height of a
    non-trivial zero of ζ on the critical line. The curve is split into one
    <path> per interval between consecutive zeros.

_includes/svg/critical-strip.svg
    The *s-plane*: the critical strip 0 < Re(s) < 1, the critical line
    Re(s) = ½, and the first zeros ½ + iγₙ plotted at their computed heights.

_includes/svg/prime-staircase.svg
    The prime-counting function π(x) (a staircase that steps up at every prime)
    against the logarithmic integral li(x). The Riemann hypothesis is equivalent
    to a sharp bound on the gap between them.

_data/zeta.json
    Heights γₙ of the zeros shown, the value ζ(½), and generation parameters.
"""
import json
import math
import pathlib

import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parents[2]
SVG_DIR = ROOT / "_includes" / "svg"
DATA_FILE = ROOT / "_data" / "zeta.json"

mp.mp.dps = 20
T_MAX = 50.0        # plot t in [0, T_MAX]; contains the first 10 zeros
STEP = 0.005        # sampling step in t before simplification
TOLERANCE = 0.0025  # Ramer-Douglas-Peucker tolerance, in w-plane units
N_STRIP_ZEROS = 10
PRIME_X_MAX = 100


# ---------------------------------------------------------------- helpers
def rdp(points, eps):
    """Ramer–Douglas–Peucker polyline simplification (iterative)."""
    if len(points) < 3:
        return points
    keep = [False] * len(points)
    keep[0] = keep[-1] = True
    stack = [(0, len(points) - 1)]
    while stack:
        a, b = stack.pop()
        (x1, y1), (x2, y2) = points[a], points[b]
        dx, dy = x2 - x1, y2 - y1
        norm = math.hypot(dx, dy) or 1e-12
        best, idx = 0.0, None
        for i in range(a + 1, b):
            x0, y0 = points[i]
            d = abs(dy * x0 - dx * y0 + x2 * y1 - y2 * x1) / norm
            if d > best:
                best, idx = d, i
        if idx is not None and best > eps:
            keep[idx] = True
            stack += [(a, idx), (idx, b)]
    return [p for p, k in zip(points, keep) if k]


def path_d(points, fx, fy):
    out = []
    for i, (x, y) in enumerate(points):
        out.append(("M" if i == 0 else "L") + f"{fx(x):.2f} {fy(y):.2f}")
    return "".join(out)


def svg_open(w, h, label_id, desc_id, cls):
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-labelledby="{label_id} {desc_id}">')


# ------------------------------------------------------------------ zeros
zeros = [float(mp.im(mp.zetazero(n))) for n in range(1, N_STRIP_ZEROS + 1)]
for g in zeros:  # sanity check: these really are zeros on the line
    assert abs(mp.zeta(mp.mpc(0.5, g))) < 1e-12, g
zeta_half = float(mp.re(mp.zeta(0.5)))
zeros_in_range = [g for g in zeros if g <= T_MAX]


# ----------------------------------------------- 1. w-plane trajectory
def sample(t0, t1):
    n = max(2, int((t1 - t0) / STEP))
    pts = []
    for i in range(n + 1):
        t = t0 + (t1 - t0) * i / n
        z = mp.zeta(mp.mpc(0.5, t))
        pts.append((float(z.real), float(z.imag)))
    return pts


breaks = [0.0] + zeros_in_range + [T_MAX]
segments = [rdp(sample(a, b), TOLERANCE) for a, b in zip(breaks, breaks[1:])]
allpts = [p for s in segments for p in s]
xmin = min(p[0] for p in allpts); xmax = max(p[0] for p in allpts)
ymin = min(p[1] for p in allpts); ymax = max(p[1] for p in allpts)

W = 1000
PAD = 0.25
scale = W / (xmax - xmin + 2 * PAD)
H = round((ymax - ymin + 2 * PAD) * scale)
fx = lambda x: (x - xmin + PAD) * scale
fy = lambda y: (ymax - y + PAD) * scale  # flip: +Im is up
ox, oy = fx(0), fy(0)

parts = [svg_open(W, H, "zt-title", "zt-desc", "zeta-trajectory"),
         '<title id="zt-title">The path of ζ(½ + it) in the complex plane</title>',
         f'<desc id="zt-desc">A curve computed from the Riemann zeta function along the critical line, '
         f'for t from 0 to {T_MAX:g}. It starts at ζ(½) ≈ {zeta_half:.4f} on the real axis and loops '
         f'repeatedly through the origin; it passes through the origin {len(zeros_in_range)} times, '
         f'once for each non-trivial zero with height below {T_MAX:g}.</desc>',
         '<g class="zt-axes">',
         f'<line x1="0" y1="{oy:.2f}" x2="{W}" y2="{oy:.2f}"/>',
         f'<line x1="{ox:.2f}" y1="0" x2="{ox:.2f}" y2="{H}"/>',
         '</g>']
for i, seg in enumerate(segments):
    cls = "zt-seg zt-seg-first" if i == 0 else "zt-seg"
    parts.append(f'<path class="{cls}" style="--i:{i}" pathLength="1" d="{path_d(seg, fx, fy)}"/>')
parts += [f'<circle class="zt-origin" cx="{ox:.2f}" cy="{oy:.2f}" r="5"/>',
          f'<circle class="zt-start" cx="{fx(zeta_half):.2f}" cy="{oy:.2f}" r="4"/>',
          '</svg>']
(SVG_DIR).mkdir(parents=True, exist_ok=True)
(SVG_DIR / "zeta-trajectory.svg").write_text("".join(parts))


# --------------------------------------------- 2. s-plane critical strip
SW, SH = 260, 720
re_min, re_max = -0.5, 1.5
t_top = math.ceil(zeros[-1] / 10) * 10 + 2
sx = lambda r: (r - re_min) / (re_max - re_min) * SW
sy = lambda t: SH - 30 - t / t_top * (SH - 50)
parts = [svg_open(SW, SH, "cs-title", "cs-desc", "critical-strip"),
         '<title id="cs-title">The critical strip in the s-plane</title>',
         f'<desc id="cs-desc">The region 0 &lt; Re(s) &lt; 1 of the complex s-plane, with the critical '
         f'line Re(s) = ½ through its middle. The first {N_STRIP_ZEROS} non-trivial zeros of ζ are '
         f'marked on the line at heights {", ".join(f"{g:.2f}" for g in zeros)}.</desc>',
         f'<rect class="cs-strip" x="{sx(0):.1f}" y="0" width="{sx(1) - sx(0):.1f}" height="{SH - 30}"/>',
         f'<line class="cs-axis" x1="0" y1="{sy(0):.1f}" x2="{SW}" y2="{sy(0):.1f}"/>',
         f'<line class="cs-line" x1="{sx(.5):.1f}" y1="0" x2="{sx(.5):.1f}" y2="{sy(0):.1f}"/>',
         f'<text class="cs-tick" x="{sx(0):.1f}" y="{SH - 8}" text-anchor="middle">0</text>',
         f'<text class="cs-tick" x="{sx(.5):.1f}" y="{SH - 8}" text-anchor="middle">½</text>',
         f'<text class="cs-tick" x="{sx(1):.1f}" y="{SH - 8}" text-anchor="middle">1</text>']
for n, g in enumerate(zeros, 1):
    y = sy(g)
    parts.append(f'<circle class="cs-zero" cx="{sx(.5):.1f}" cy="{y:.1f}" r="4.5"/>')
    parts.append(f'<text class="cs-label" x="{sx(.5) + 12:.1f}" y="{y + 4:.1f}">{g:.3f}</text>')
parts.append('</svg>')
(SVG_DIR / "critical-strip.svg").write_text("".join(parts))


# ----------------------------------------------- 3. prime staircase
primes = [p for p in range(2, PRIME_X_MAX + 1) if all(p % d for d in range(2, int(p ** .5) + 1))]
PW, PH = 1000, 360
ML, MB, MT = 40, 34, 14
px = lambda x: ML + x / PRIME_X_MAX * (PW - ML - 30)
pmax = len(primes) + 6
py = lambda y: PH - MB - y / pmax * (PH - MB - MT)
step = [(0, 0)]
for k, p in enumerate(primes, 1):
    step += [(p, k - 1), (p, k)]
step.append((PRIME_X_MAX, len(primes)))
li_pts = [(x, float(mp.li(x)) - float(mp.li(2))) for x in [2 + i * 0.5 for i in range(int((PRIME_X_MAX - 2) / 0.5) + 1)]]
parts = [svg_open(PW, PH, "ps-title", "ps-desc", "prime-staircase"),
         '<title id="ps-title">Counting primes</title>',
         f'<desc id="ps-desc">A staircase showing π(x), the number of primes up to x, for x up to '
         f'{PRIME_X_MAX}: it steps up by one at each prime. A smooth curve, li(x) − li(2), runs '
         f'close to it. There are {len(primes)} primes up to {PRIME_X_MAX}.</desc>',
         f'<line class="ps-axis" x1="{ML}" y1="{py(0):.1f}" x2="{px(PRIME_X_MAX):.1f}" y2="{py(0):.1f}"/>',
         f'<path class="ps-li" d="{path_d(li_pts, px, py)}"/>',
         f'<path class="ps-pi" d="{path_d(step, px, py)}"/>']
for p in primes:
    parts.append(f'<circle class="ps-prime" cx="{px(p):.1f}" cy="{py(0):.1f}" r="2.6"/>')
for x in range(0, PRIME_X_MAX + 1, 20):
    parts.append(f'<text class="ps-tick" x="{px(x):.1f}" y="{PH - 10}" text-anchor="middle">{x}</text>')
for y in range(0, pmax, 10):
    parts.append(f'<text class="ps-tick" x="{ML - 8}" y="{py(y) + 4:.1f}" text-anchor="end">{y}</text>')
parts.append('</svg>')
(SVG_DIR / "prime-staircase.svg").write_text("".join(parts))


# ------------------------------------------------------------ data file
DATA_FILE.write_text(json.dumps({
    "zeta_half": round(zeta_half, 6),
    "t_max": T_MAX,
    "zeros": [round(g, 6) for g in zeros],
    "zeros_in_trajectory": len(zeros_in_range),
    "primes_up_to": PRIME_X_MAX,
    "prime_count": len(primes),
    "generator": "tools/artwork/generate_zeta.py",
    "mpmath": mp.__version__,
}, indent=2, ensure_ascii=False) + "\n")

for f in sorted(SVG_DIR.glob("*.svg")):
    print(f"{f.relative_to(ROOT)}: {f.stat().st_size / 1024:.1f} KB")
print(f"zeros: {[round(g, 3) for g in zeros]}  ζ(½) = {zeta_half:.6f}")
