"""Draw the README images from the same source lines the fonts are built from.

Run from the repository root, after building the fonts:
uv run --with-requirements requirements.txt python assets/draw.py
"""
from pathlib import Path

import pathops
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "src"
LINES = {l[0]: l[2:] for l in (SRC / "sans/paths.txt").read_text().splitlines() if l}
SX, SY, PEN = 9.65, 10, 8.65  # Leet Sans, from src/sans/build.py
THEMES = {"light": ("#17191b", "#a33700", "#57606a"), "dark": ("#f3f2ed", "#ffa172", "#9a9da3")}
num = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
FONTS = {}


def font(name):
    """Grid, Sans or Mono, or another weight such as Mono-Bold."""
    if name not in FONTS:
        family, _, weight = name.partition("-")
        file = next((SRC / family.lower()).glob(f"Leet{family}-{weight or ('*' if family == 'Grid' else 'Regular')}.ttf"))
        f = TTFont(file)
        FONTS[name] = f, f.getGlyphSet(), f.getGlyphOrder(), hb.Font(hb.Face(file.read_bytes()))
    return FONTS[name]


def shape(name, text):
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font(name)[3], buf)
    return list(zip(buf.glyph_infos, buf.glyph_positions))


def text(name, string, size, x, y, fill):
    """Outlined text. Returns the SVG path and the x position after it."""
    f, glyphs, order, _ = font(name)
    s = size / f["head"].unitsPerEm
    pen = SVGPathPen(glyphs, ntos=num)
    for info, pos in shape(name, string):
        glyphs[order[info.codepoint]].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
        x += pos.x_advance * s
    assert x <= 832, (string, x)
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>', x


def left_edge(char):
    p = pathops.Path()
    parse_path(LINES[char], p.getPen())
    p.stroke(PEN, pathops.LineCap.BUTT_CAP, pathops.LineJoin.MITER_JOIN, 2)
    return p.bounds[0]


def place(char, size, x, baseline):
    """Where a source line sits when it is set as Leet Sans."""
    f = font("Sans")[0]
    k = size / 1000
    lsb = f["hmtx"][f.getBestCmap()[ord(char)]][1]
    return f"matrix({num(SX*k)} 0 0 {num(SY*k)} {num(x + (lsb - SX*left_edge(char))*k)} {num(baseline - 720*k)})"


def save(name, height, label, body):
    for theme, colors in THEMES.items():
        (HERE / f"{name}-{theme}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}" width="840" height="{height}" '
            f'role="img" aria-label="{label}">{body(*colors)}</svg>\n')


def hero(ink, accent, soft):
    """The name, then the easily confused characters in all three fonts."""
    left, right = 72, 768
    size = 100 * (right - left) / text("Grid", "Leet Type", 100, 0, 0, ink)[1]
    out, _ = text("Grid", "Leet Type", size, left, 124, ink)
    sample = 36
    width = lambda name: text(name, "0Oo 1Il", sample, 0, 0, ink)[1]
    for name, x in (("Grid", left), ("Sans", (left + right - width("Sans")) / 2), ("Mono", right - width("Mono"))):
        zero, after = text(name, "0", sample, x, 200, accent)
        rest, _ = text(name, "Oo 1Il", sample, after, 200, soft)
        out += zero + rest
    return out


def spaced(name, string, size, y, fill, gap):
    """One centered line with even space between the characters."""
    f = font(name)[0]
    cmap, scale = f.getBestCmap(), size / f["head"].unitsPerEm
    widths = [f["hmtx"][cmap[ord(c)]][0] * scale + gap for c in string]
    x, out = (840 - sum(widths) + gap) / 2, ""
    for char, width in zip(string, widths):
        out += text(name, char, size, x, y, fill)[0]
        x += width
    return out


def characters(name, extra=(), extra_gap=7):
    def body(ink, accent, soft):
        out, y = "", 42
        for row in ("ABCDEFGHIJKLM", "NOPQRSTUVWXYZ", "abcdefghijklm", "nopqrstuvwxyz"):
            out += spaced(name, row, 46, y, ink, 9)
            y += 56
        out += spaced(name, "0123456789", 46, y, accent, 9)
        y += 54
        for row in ("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~", *extra):
            out += spaced(name, row, 30, y, soft, extra_gap if row in extra else 4)
            y += 48
        return out
    return body


def lines(ink, accent, _):
    """One stroke of each letter, in the same color as the text that draws it."""
    out = ""
    for row, char in enumerate("AQi"):
        base = 98 + row * 128
        cut = LINES[char].rindex(" M") + 1
        first, last = LINES[char][:cut].strip(), LINES[char][cut:]
        f = font("Sans")[0]
        width = f["hmtx"][f.getBestCmap()[ord(char)]][0] * 0.13
        at = place(char, 130, 72 - width / 2, base)
        out += f'<g transform="{at}" fill="none" stroke-width="{PEN}" stroke-miterlimit="2"><path stroke="{ink}" d="{first}"/><path stroke="{accent}" d="{last}"/></g>'
        a, x = text("Mono", char + " " + first + " ", 22, 166, base - 34, ink)
        b, _ = text("Mono", last, 22, x, base - 34, accent)
        out += a + b
    return out


save("hero", 216, "Leet Type", hero)
save("lines", 385, "The letters A, Q and i, each next to the line of text that draws it", lines)
save("grid", 340, "Leet Grid characters", characters("Grid"))
save("sans", 434, "Leet Sans characters", characters("Sans", ("ÀÅÆÇÉÊÍÑÖØÜŁŚŽ", "àåæçéêíñöøüłśž")))
save("mono", 482, "Leet Mono characters", characters("Mono", ("ÀÅÆÇÉÊÍÑÖØÜŁŚŽ", "┌─┬─┐╔═╦═╗░▒▓█", "● ○ ✓ ✗ ▶ ◆ ↗ ↵ ⠋ ⠙ ⠹ ⠸"), 0))


def weights(ink, accent, soft):
    out = ""
    for row, weight in enumerate(("Thin", "Regular", "Bold")):
        y = 48 + row * 52
        out += text("Mono", weight, 18, 72, y, accent)[0]
        out += text(f"Mono-{weight}", "if (lap <= 3) { go(); }", 32, 204, y, ink)[0]
    return out


save("weights", 180, "Leet Mono in Thin, Regular and Bold", weights)
