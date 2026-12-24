"""Run from the repository root. Exit nonzero on any failure."""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parent
source = root.parent / "src"
FILES = {
    "Grid": ["grid/LeetGrid-2.2-RC1"],
    "Sans": ["sans/LeetSans-Regular"],
    "Mono": ["mono/LeetMono-Thin", "mono/LeetMono-Regular", "mono/LeetMono-Bold"],
}
required = json.loads((root / "required.json").read_text())


def audit(name, stem):
    desktop, web = (source / (stem + ext) for ext in (".ttf", ".woff2"))
    f, w = TTFont(desktop), TTFont(web)
    cmap = f.getBestCmap()
    ascii_chars = range(32, 127)
    widths = {f["hmtx"][cmap[c]][0] for c in ascii_chars if c in cmap}
    buf = hb.Buffer()
    buf.add_str("".join(map(chr, sorted(cmap))))
    buf.guess_segment_properties()
    hb.shape(hb.Font(hb.Face(desktop.read_bytes())), buf)
    checks = {}
    for path in (desktop, web):
        checks[path.suffix + " sanitizer"] = subprocess.run(
            [sys.executable, "-m", "ots", str(path)]).returncode == 0
    checks.update({
        "Printable ASCII": set(ascii_chars) <= cmap.keys(),
        "Required repertoire": set(required[name]) <= cmap.keys(),
        "Matching Unicode maps": cmap == w.getBestCmap(),
        "Matching metrics": f["hmtx"].metrics == w["hmtx"].metrics,
        "Matching outlines": f.getGlyphOrder() == w.getGlyphOrder() and all(
            f["glyf"][g].getCoordinates(f["glyf"]) == w["glyf"][g].getCoordinates(w["glyf"])
            for g in f.getGlyphOrder()),
        "Shaping without missing glyphs": bool(buf.glyph_infos) and all(i.codepoint for i in buf.glyph_infos),
        "Visible ASCII ink": all(c in cmap and f["glyf"][cmap[c]].numberOfContours != 0 for c in range(33,127)),
        "Positive ASCII advances": bool(widths) and min(widths) > 0,
    })
    if name == "Mono":
        checks["Fixed ASCII width"] = widths == {600}
        checks["Box and block coverage"] = set(range(0x2500,0x25a0)) <= cmap.keys()
    elif name == "Grid":
        sums = dict(line.split()[::-1] for line in (source/"grid/SHA256SUMS").read_text().splitlines())
        checks["Pinned Grid files"] = all(hashlib.sha256(p.read_bytes()).hexdigest() == sums[p.name] for p in (desktop,web))
    else:
        checks["Proportional spacing"] = len(widths) > 1
    return dict(family=name, version=f["name"].getDebugName(5), mapped=len(cmap),
                web_bytes=web.stat().st_size, checks=checks, passed=sum(checks.values()),
                score=round(100*sum(checks.values())/len(checks),1),
                sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (desktop,web)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--font", choices=["grid","mono","sans"])
    group.add_argument("--all", action="store_true")
    parser.add_argument("--compare", choices=["previous"])
    args = parser.parse_args()
    bad = False
    for name in ([args.font.title()] if args.font else list(FILES)):
        for stem in FILES[name]:
            result = audit(name, stem)
            # One report per weight. Each weight is compared with the family's baseline.
            label = name.lower() + ("-" + stem.split("-")[1].lower() if len(FILES[name]) > 1 else "")
            if args.compare:
                old = json.loads((root/"baseline"/(name.lower()+".json")).read_text())
                lost = [k for k,v in old["checks"].items() if v and not result["checks"].get(k)]
                print(label, "lost checks", lost, "mapped delta", result["mapped"]-old["mapped"])
                bad |= bool(lost)
            (root/"reports"/(label+".json")).write_text(json.dumps(result, indent=2)+"\n")
            print(label, result["passed"], "/", len(result["checks"]), result["web_bytes"])
            bad |= not all(result["checks"].values())
    sys.exit(int(bad))
