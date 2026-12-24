"""Build the offline tester, coverage.json and leet-type.css from the font files in src."""
from base64 import b64encode
from pathlib import Path
import json

from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "src"
FONTS = {
    "Mono": [("mono/LeetMono-Thin", 100), ("mono/LeetMono-Regular", 400), ("mono/LeetMono-Bold", 700)],
    "Sans": [("sans/LeetSans-Regular", 400)],
    "Grid": [("grid/LeetGrid-2.2-RC1", 400)],
}

styles = rows = css = ""
coverage = {}
for name, cuts in FONTS.items():
    maps = [sorted(TTFont(SRC / (cut + ".ttf")).getBestCmap()) for cut, _ in cuts]
    assert all(m == maps[0] for m in maps), name + " weights cover different characters"
    coverage[name] = maps[0]
    links = ""
    for cut, weight in cuts:
        for ext in ("woff2", "ttf"):
            path = SRC / f"{cut}.{ext}"
            uri = f"data:font/{ext};base64," + b64encode(path.read_bytes()).decode()
            label = path.stem.split("-", 1)[1] + " " if len(cuts) > 1 else ""
            links += f'<a href="{uri}" download="{path.name}">{label}{ext.upper()}</a>'
            if ext == "woff2":
                styles += f"@font-face{{font-family:{name};font-weight:{weight};src:url({uri})}}"
                css += f'@font-face{{font-family:"Leet {name}";src:url("../src/{cut}.woff2") format("woff2");font-weight:{weight};font-display:swap}}\n'
    rows += f'<section><small>LEET {name.upper()} / {len(coverage[name])}</small><div>{links}</div><article dir="auto" class="{name}"></article><span></span></section>'

(HERE / "coverage.json").write_text(json.dumps(coverage))
(HERE / "leet-type.css").write_text(css)
html = (HERE / "template.html").read_text()
for key, value in (("@FONTS@", styles), ("@ROWS@", rows), ("@COV@", json.dumps(coverage))):
    html = html.replace(key, value)
(HERE / "Leet-Type-0.6.html").write_text(html)
