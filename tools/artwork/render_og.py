#!/usr/bin/env python3
"""
Render the social preview image (assets/2026/og-image.jpg, 1200×630) from the
computed ζ(½+it) trajectory plus the event title, date and SHD logo.

    python3 tools/artwork/generate_zeta.py   # first, if the curve changed
    python3 tools/artwork/render_og.py

Requires Google Chrome (or Chromium) for headless rendering and ImageMagick
(`convert`) for the final resize. Renders at 2× and downsamples for crisp lines.
The page uses Montserrat and STIX Two Text from Google Fonts, so it needs network
access; without it Chrome falls back to system fonts.
"""
import base64
import json
import pathlib
import shutil
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
SVG = (ROOT / "_includes/svg/zeta-trajectory.svg").read_text()
ZETA = json.loads((ROOT / "_data/zeta.json").read_text())
LOGO = base64.b64encode((ROOT / "assets/2026/shd-logo.png").read_bytes()).decode()
OUT = ROOT / "assets/2026/og-image.jpg"

W, H, SCALE = 1200, 630, 2

html = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600&family=STIX+Two+Text:ital@0;1&display=block" rel="stylesheet">
<style>
  :root {{ --bg:#0b1030; --ink:#e6ebf5; --muted:#9ea9c8; --cyan:#6fd6ea; --amber:#f2b950; --violet:#a796ff; }}
  * {{ margin:0; box-sizing:border-box; }}
  html, body {{ width:{W}px; height:{H}px; overflow:hidden; }}
  html {{ background: var(--bg); }}
  body {{
    background: var(--bg); color: var(--ink); font-family: Montserrat, sans-serif;
    background-image: linear-gradient(rgba(111,214,234,.055) 1px, transparent 1px),
                      linear-gradient(90deg, rgba(111,214,234,.055) 1px, transparent 1px);
    background-size: 42px 42px; background-position: -1px -1px;
    position: relative;
  }}
  .art {{ position:absolute; right:40px; top:34px; height:{H - 68}px; }}
  .art svg {{ height:100%; width:auto; display:block; }}
  .zt-axes line {{ stroke: var(--cyan); stroke-opacity:.3; stroke-width:1.5; }}
  .zt-seg {{ fill:none; stroke: var(--amber); stroke-width:2.6; stroke-linecap:round; stroke-linejoin:round; }}
  .zt-seg-first {{ stroke: var(--violet); }}
  .zt-origin {{ fill: var(--cyan); }}
  .zt-start {{ fill: var(--violet); }}
  .text {{ position:absolute; left:64px; top:62px; bottom:58px; width:560px; display:flex; flex-direction:column; }}
  .brand {{ display:flex; align-items:center; gap:14px; font-weight:600; font-size:20px; letter-spacing:.02em; }}
  .brand img {{ width:46px; height:auto; }}
  .brand span {{ color: var(--cyan); }}
  h1 {{ font-weight:500; font-size:62px; line-height:1.06; letter-spacing:-.02em; margin-top:auto; }}
  h1 span {{ color: var(--cyan); }}
  .tagline {{ font-family:"STIX Two Text", serif; font-style:italic; color: var(--amber); font-size:34px; margin-top:16px; }}
  .meta {{ margin-top:auto; font-size:21px; font-weight:500; line-height:1.5; }}
  .meta .muted {{ color: var(--muted); font-weight:400; }}
  .formula {{ position:absolute; right:56px; bottom:44px; font-family:"STIX Two Text", serif; font-size:20px; color: var(--muted); }}
  .formula i {{ font-style:italic; }}
</style></head><body>
  <div class="art">{SVG}</div>
  <div class="text">
    <div class="brand"><img src="data:image/png;base64,{LOGO}" alt="">SHD India <span>2026</span></div>
    <h1>Science Hack Day<br>India <span>2026</span></h1>
    <p class="tagline">One Day… Infinite Curiosity</p>
    <p class="meta">Saturday, 26 December 2026<br><span class="muted">Makerspace Belgaum · sciencehackday.in</span></p>
  </div>
  <p class="formula">ζ(½ + <i>it</i>), 0 ≤ <i>t</i> ≤ {ZETA["t_max"]:g}</p>
</body></html>"""

chrome = next((shutil.which(c) for c in ("google-chrome", "chromium", "chromium-browser") if shutil.which(c)), None)
if not chrome:
    raise SystemExit("Chrome/Chromium not found")

with tempfile.TemporaryDirectory() as tmp:
    page = pathlib.Path(tmp, "og.html")
    page.write_text(html)
    shot = pathlib.Path(tmp, "og@2x.png")
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    f"--force-device-scale-factor={SCALE}", f"--window-size={W},{H + 200}",  # headless viewport is shorter than the window; cropped below
                    "--virtual-time-budget=10000", f"--screenshot={shot}", page.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
    subprocess.run(["convert", str(shot), "-crop", f"{W*SCALE}x{H*SCALE}+0+0", "+repage",
                    "-filter", "Lanczos", "-resize", f"{W}x{H}!", "-strip",
                    "-sampling-factor", "4:4:4", "-quality", "90", str(OUT)], check=True)

print(f"{OUT.relative_to(ROOT)}: {OUT.stat().st_size / 1024:.0f} KB")
