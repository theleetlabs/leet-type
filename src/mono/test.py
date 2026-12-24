import os
from pathlib import Path
import sys, subprocess
import unicodedata
from fontTools.ttLib import TTFont
import uharfbuzz as hb

from symbol_test import check

os.chdir(Path(__file__).resolve().parent)
ofl = Path("OFL.txt").read_text().strip()

for style, weight in [("Thin", 100), ("Regular", 400), ("Bold", 700)]:
    base = "LeetMono-" + style
    for ext in ["ttf", "woff2"]:
        subprocess.run([sys.executable, "-m", "ots", base + "." + ext], check=True)
    f, w = [TTFont(base + "." + e) for e in ["ttf", "woff2"]]
    c = f.getBestCmap()
    assert len(c) == 812 and c == w.getBestCmap()
    assert f["OS/2"].usWeightClass == weight
    assert f["hmtx"].metrics == w["hmtx"].metrics
    for n in f.getGlyphOrder():
        assert f["glyf"][n].getCoordinates(f["glyf"]) == w["glyf"][n].getCoordinates(
            w["glyf"]
        )
    for i in range(33, 127):
        g = f["glyf"][c[i]]
        assert 0 <= g.xMin < g.xMax <= 600 and abs(g.xMin + g.xMax - 600) <= 3, (
            style,
            i,
            g.xMin,
            g.xMax,
        )
    b = hb.Buffer()
    b.add_str("".join(map(chr, range(32, 127))))
    b.guess_segment_properties()
    hb.shape(hb.Font(hb.Face(open(base + ".ttf", "rb").read())), b)
    assert [p.x_advance for p in b.glyph_positions] == [600] * 95
    for font in [f, w]:
        check(font)
        assert font["name"].getDebugName(13) == ofl
        assert font["name"].getDebugName(14) == "https://openfontlicense.org"
        assert font["post"].isFixedPitch and font["head"].unitsPerEm == 1000
        assert (font["hhea"].ascent, font["hhea"].descent) == (950, -250)
        for n in font.getGlyphOrder():
            g = font["glyf"][n]
            if g.numberOfContours:
                assert -250 <= g.yMin < g.yMax <= 950, (style, n, g.yMin, g.yMax)
        for code, n in c.items():
            advance = font["hmtx"][n][0]
            assert advance == (0 if 768 <= code <= 879 or code == 173 else 600), (
                code,
                n,
                advance,
            )
        for pair in ["‘’", "“”", "0O", "1l", "Il"]:
            a, z = [font["glyf"][c[ord(k)]] for k in pair]
            assert a.coordinates != z.coordinates
        for char in "─│█":
            g = font["glyf"][c[ord(char)]]
            if char != "│":
                assert (g.xMin, g.xMax) == (0, 600)
            if char != "─":
                assert (g.yMin, g.yMax) == (-250, 950)
    assert set(range(160, 384)) <= set(c)
    for sample in ["Áéÿ", "A\u0301e\u0301y\u0308", "╭───╮", "⠋⠙⠹⠸⠼⠴", "●✓✗○▶"]:
        b = hb.Buffer()
        b.add_str(sample)
        b.guess_segment_properties()
        hb.shape(hb.Font(hb.Face(Path(base + ".ttf").read_bytes())), b)
        assert all(i.codepoint for i in b.glyph_infos)
        assert sum(p.x_advance for p in b.glyph_positions) == 600 * len(
            unicodedata.normalize("NFC", sample)
        )
    print(style, "passed")
print("All checks passed")
