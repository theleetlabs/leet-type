"""Draw leet-mono-editor.webp from editor.html with the current Leet Mono.

Run from the repository root. Needs Chromium: set CHROMIUM to use an installed browser.
uv run --with playwright --with pillow python assets/editor.py
"""
from collections import defaultdict
from io import BytesIO
from pathlib import Path
import os

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent

# The output the program in the picture would print.
groups = defaultdict(str)
for line in (HERE.parent / "src/mono/paths.txt").read_text().splitlines():
    groups[line[2:].count("M")] += line[0]
rows = [("strokes", "letters")] + [(str(k), groups[k]) for k in sorted(groups)]
cells = [f"│ {a:<7} │ {b:<35} │" for a, b in rows]
rule = lambda l, m, r: l + "─" * 9 + m + "─" * 37 + r
table = "\n".join([rule("┌", "┬", "┐"), cells[0], rule("├", "┼", "┤"), *cells[1:], rule("└", "┴", "┘")])

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
    page = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=2)
    page.goto((HERE / "editor.html").as_uri())
    page.evaluate("text => { document.querySelector('#table').textContent = text }", table)
    page.evaluate("document.fonts.ready")
    assert page.evaluate("[...document.fonts].every(f => f.status === 'loaded')"), "Leet Mono did not load"
    shot = page.screenshot()
    browser.close()
image = Image.open(BytesIO(shot)).convert("RGB").resize((2000, 1125), Image.LANCZOS)
image.save(HERE / "leet-mono-editor.webp", quality=90, method=6)
