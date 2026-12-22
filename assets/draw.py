"""Draw the README images from the same source lines the fonts are built from.

Run from the repository root, after building the fonts:
uv run --with-requirements src/type/requirements.txt python assets/draw.py
"""
from pathlib import Path

import pathops
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
TYPE = HERE.parent / "src/type"
LINES = {l[0]: l[2:] for l in (TYPE / "paths.txt").read_text().splitlines() if l}
SX, SY, PEN = 9.65, 10, 8.65  # Leet Sans, from src/type/build.py
THEMES = {"light": ("#26282a", "#c2491d", "#6b6f73"), "dark": ("#f3f2ed", "#ffa371", "#9a9da3")}
num = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
FONTS = {}


def font(name):
    if name not in FONTS:
        file = next(TYPE.glob(f"Leet{name}-*.ttf"))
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


def save(name, height, label, body, style=""):
    for theme, colors in THEMES.items():
        (HERE / f"{name}-{theme}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}" width="840" height="{height}" '
            f'role="img" aria-label="{label}">{style}{body(*colors)}</svg>\n')


def hero(ink, accent, _):
    """The name goes from bare source lines to finished letters."""
    word, size = "Leet Type", 181
    drawn = [c for c in word if c != " "]
    out, x, i = "", -5, 0
    for char, (_, pos) in zip(word, shape("Sans", word)):
        if char != " ":
            weight = PEN * (i / (len(drawn) - 1)) ** 1.15
            line = max(1.15, 2.6 - i * 0.21)
            at = place(char, size, x, 148)
            out += f'<g transform="{at}" fill="none" stroke-miterlimit="2">'
            source = f'<path class="l" pathLength="1" style="animation-delay:{num(i*.04)}s" stroke="{accent}" stroke-width="{num(line)}" d="{LINES[char]}"/>'
            solid = f'<path class="w" style="animation-delay:{num(.6 + i*.06)}s" stroke="{ink}" stroke-width="{num(weight)}" d="{LINES[char]}"/>'
            # The last letter is finished, so its ink covers the source line.
            out += source + solid if i == len(drawn) - 1 else solid + source if weight > line else source
            out += "</g>"
            i += 1
        x += pos.x_advance * size / 1000
    assert x <= 836, x
    return out


HERO_STYLE = ("<style>.l{animation:l .8s ease-in-out backwards}.w{animation:w .7s ease-out backwards}"
              "@keyframes l{from{stroke-dasharray:1;stroke-dashoffset:1}to{stroke-dasharray:1;stroke-dashoffset:0}}@keyframes w{from{stroke-width:0}}"
              "@media(prefers-reduced-motion:reduce){.l,.w{animation:none}}</style>")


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


def rows(*items):
    def body(ink, accent, soft):
        colors = {"ink": ink, "accent": accent, "soft": soft}
        out = ""
        for name, size, y, *parts in items:
            x = 8
            for color, string in parts:
                path, x = text(name, string, size, x, y, colors[color])
                out += path
        return out
    return body


save("hero", 196, "Leet Type", hero, HERO_STYLE)
save("lines", 385, "The letters A, Q and i, each next to the line of text that draws it", lines)
save("sans", 236, "Leet Sans sample", rows(
    ("Sans", 60, 56, ("ink", "The rain starts on lap three")),
    ("Sans", 34, 118, ("ink", "Łódź, São Paulo, Kraków, İstanbul, Zürich, Plzeň")),
    ("Sans", 26, 170, ("ink", "Change tires early and you lose four seconds. Change them")),
    ("Sans", 26, 208, ("ink", "late and you lose the race. “Your call,” says Moss."))))
save("mono", 330, "Leet Mono sample", rows(
    ("Mono", 26, 28, ("accent", "const "), ("ink", "low = energy <= 25;  "), ("soft", "// 0O 1Il")),
    ("Mono", 26, 62, ("ink", "frame.color = low ? "), ("accent", '"#ffa371"'), ("ink", " : "), ("accent", '"#f6f5ef"'), ("ink", ";")),
    *[("Mono", 26, 116 + i * 31.2, ("ink", s)) for i, s in enumerate((
        "╔══════╦════════╦══════════╗", "║ Name ║ Energy ║ Bar      ║", "╠══════╬════════╬══════════╣",
        "║ Vex  ║     71 ║ ▓▓▓▓▓▓░░ ║", "╟──────╫────────╫──────────╢", "║ Pip  ║     18 ║ ▓░░░░░░░ ║", "╚══════╩════════╩══════════╝"))]))
