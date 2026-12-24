import unicodedata as U
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.svgLib.path import parse_path
import pathops as po
from shapely.geometry import box, LineString, Polygon
from shapely.ops import unary_union
from shapely.geometry.polygon import orient


def extend(cm, gs, mt, accents, stroke):
    def put(c, pen, adv=600):
        n = "uni%04X" % ord(c)
        cm[ord(c)] = n
        g = gs[n] = pen.glyph()
        mt[n] = (adv, min((x for x, y in getattr(g, "coordinates", [])), default=0))

    def copy(pen, c, x, y, w, h):
        g = gs[cm[ord(c)]]
        xy = g.coordinates
        a, b = min(t[0] for t in xy), min(t[1] for t in xy)
        u, v = w / (max(t[0] for t in xy) - a), h / (max(t[1] for t in xy) - b)
        g.draw(TransformPen(pen, (u, 0, 0, v, x - u * a, y - v * b)), None)

    def poly(pen, shape):
        for part in getattr(shape, "geoms", [shape]):
            p = orient(part, -1)
            for ring in [p.exterior, *p.interiors]:
                pts = [(round(x), round(y)) for x, y in list(ring.coords)[:-1]]
                pen.moveTo(pts[0])
                for pt in pts[1:]:
                    pen.lineTo(pt)
                pen.closePath()

    for c, l in zip("¹²³ªº", "123ao"):
        p = TTGlyphPen(None)
        copy(p, l, 175, 346, 250, 374)
        put(c, p)
    for c, l in zip("©®", "CR"):
        p = TTGlyphPen(None)
        copy(p, "O", 20, 50, 560, 625)
        copy(p, l, 191, 208, 218, 308)
        put(c, p)
    for c, n, d in [("¼", "1", "4"), ("½", "1", "2"), ("¾", "3", "4")]:
        p = TTGlyphPen(None)
        copy(p, n, 12, 409, 207, 315)
        copy(p, d, 375, 0, 212, 315)
        copy(p, "/", 56, 0, 486, 720)
        put(c, p)
    put(chr(173), TTGlyphPen(None), 0)
    for mark, path in accents.items():
        p = TTGlyphPen(None)
        s = po.Path()
        parse_path(path, s.getPen())
        s.stroke(
            (5 if mark == "̊" else 6) * stroke / 7.9,
            po.LineCap.BUTT_CAP,
            po.LineJoin.MITER_JOIN,
            2,
        )
        s = po.simplify(s)
        s.convertConicsToQuads(0.02)
        s.draw(
            TransformPen(
                Cu2QuPen(p, 0.75), (10, 0, 0, -10, 0, 720 if mark in "̧̨" else 520)
            )
        )
        put(mark, p, 0)
    features = "languagesystem DFLT dflt; languagesystem latn dflt; feature ccmp {"
    for i in range(192, 384):
        assert i in cm, chr(i)
        seq = U.normalize("NFD", chr(i))
        if len(seq) == 2:
            features += f"sub {cm[ord(seq[0])]} {cm[ord(seq[1])]} by {cm[i]};"
    for i in range(0x2500, 0x25A0):
        p = TTGlyphPen(None)
        poly(p, tile(i, stroke))
        put(chr(i), p)
    return features + "} ccmp;"


def tile(i, stroke):
    light, heavy, double = (
        (24, 48, 22) if stroke < 5 else (44, 79, 37) if stroke > 9 else (34, 65, 30)
    )
    B = box(0, -250, 600, 950)
    if i >= 0x2580:
        j = i - 0x2580
        if j == 0:
            return box(0, 350, 600, 950)
        if j <= 8:
            return box(0, -250, 600, -250 + j * 150)
        if j <= 15:
            return box(0, -250, 75 * (16 - j), 950)
        if j == 16:
            return box(300, -250, 600, 950)
        if j in [17, 18, 19]:
            return unary_union(
                [
                    box(x * 75, y * 75 - 250, x * 75 + 75, y * 75 - 175)
                    for x in range(8)
                    for y in range(16)
                    if (x + y * 2) % 4 < j - 16
                ]
            )
        if j == 20:
            return box(0, 800, 600, 950)
        if j == 21:
            return box(525, -250, 600, 950)
        q = [
            box(0, 350, 300, 950),
            box(300, 350, 600, 950),
            box(0, -250, 300, 350),
            box(300, -250, 600, 350),
        ]
        return unary_union(
            [
                q[int(k)]
                for k in ["2", "3", "0", "023", "03", "012", "013", "1", "12", "123"][
                    j - 22
                ]
            ]
        )
    name = U.name(chr(i))[13:]
    if "DIAGONAL" in name:
        a = LineString([(0, -250), (600, 950)]).buffer(light)
        b = LineString([(0, 950), (600, -250)]).buffer(light)
        return (a.union(b) if i == 0x2573 else a if i == 0x2571 else b).intersection(B)
    if "DASH" in name:
        n = next(
            v for k, v in [("DOUBLE", 2), ("TRIPLE", 3), ("QUADRUPLE", 4)] if k in name
        )
        h = "HORIZONTAL" in name
        t = heavy if "HEAVY" in name else light
        u = (600 if h else 1200) / n
        return unary_union(
            [
                (
                    box((k + 0.14) * u, 350 - t, (k + 0.86) * u, 350 + t)
                    if h
                    else box(
                        300 - t, (k + 0.14) * u - 250, 300 + t, (k + 0.86) * u - 250
                    )
                )
                for k in range(n)
            ]
        )
    if "ARC" in name:
        x = 1 if "RIGHT" in name else -1
        y = 1 if "UP" in name else -1
        pts = (
            [(300, 350 + y * 600)]
            + [
                (300 + x * 200 * t * t, 350 + y * 200 * (1 - t) ** 2)
                for t in [j / 12 for j in range(13)]
            ]
            + [(300 + x * 300, 350)]
        )
        return LineString(pts).buffer(light, cap_style=2)
    arms = {}
    parts = []
    for part in (
        name.replace("HORIZONTAL", "LEFT RIGHT")
        .replace("VERTICAL", "UP DOWN")
        .split(" AND ")
    ):
        weight = next(
            (w for w in part.split() if w in ["HEAVY", "DOUBLE", "LIGHT", "SINGLE"]),
            name.split()[0],
        )
        for k in ["LEFT", "RIGHT", "UP", "DOWN"]:
            if k in part:
                arms[k] = weight
    assert arms, name
    for k, w in arms.items():
        h = k in ("LEFT", "RIGHT")
        neg = k in ("LEFT", "DOWN")
        for off in ([-68, 68] if w == "DOUBLE" else [0]):
            r = heavy if w == "HEAVY" else double if off else light
            perpendicular = ("DOWN", "UP") if h else ("LEFT", "RIGHT")
            shift = 0
            if (
                off
                and len(arms) == 2
                and sum(d in arms for d in perpendicular) == 1
                and all(t == "DOUBLE" for t in arms.values())
            ):
                shift = (
                    68
                    * (1 if (off > 0) == (perpendicular[1] in arms) else -1)
                    * (-1 if neg else 1)
                )
            a, b = (-600, shift + r) if neg else (shift - r, 600)
            parts.append(
                box(300 + a, 350 + off - r, 300 + b, 350 + off + r)
                if h
                else box(300 + off - r, 350 + a, 300 + off + r, 350 + b)
            )
    return unary_union(parts).intersection(B)
