"""Leet Mono status icons and braille patterns on a 600-unit grid."""

from fontTools.pens.ttGlyphPen import TTGlyphPen
from shapely.affinity import rotate
from shapely.geometry import LineString, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union


def circle(pen, x, y, radius, reverse=False):
    """Eight quadratic arcs. Outer rings run clockwise."""
    a, b = round(radius * 0.414214), round(radius * 0.707107)
    r = radius
    pen.moveTo((x, y + r))
    points = [
        (a, r),
        (b, b),
        (r, a),
        (r, 0),
        (r, -a),
        (b, -b),
        (a, -r),
        (0, -r),
        (-a, -r),
        (-b, -b),
        (-r, -a),
        (-r, 0),
        (-r, a),
        (-b, b),
        (-a, r),
        (0, r),
    ]
    for (u, v), (h, k) in zip(points[::2], points[1::2]):
        d = -1 if reverse else 1
        pen.qCurveTo((x + d * u, y + v), (x + d * h, y + k))
    pen.closePath()


def extend_symbols(cm, glyphs, metrics, weight):
    line, dot = {100: (39, 64), 400: (65, 78), 700: (86, 92)}[weight]

    def put(c, pen):
        key = cm.setdefault(ord(c), "uni%04X" % ord(c))
        g = glyphs[key] = pen.glyph()
        metrics[key] = (
            600,
            min((x for x, _ in getattr(g, "coordinates", [])), default=0),
        )

    def shape(c, geometry):
        pen = TTGlyphPen(None)
        for poly in getattr(geometry, "geoms", [geometry]):
            obj = orient(poly, -1)
            for ring in (obj.exterior, *obj.interiors):
                pts = [(round(x), round(y)) for x, y in list(ring.coords)[:-1]]
                pen.moveTo(pts[0])
                for xy in pts[1:]:
                    pen.lineTo(xy)
                pen.closePath()
        put(c, pen)

    # Dots 1..3 and 4..6 occupy the two columns. 7 and 8 form the final row.
    centers = [(165, y) for y in (725, 475, 225)] + [(435, y) for y in (725, 475, 225)]
    centers += [(165, -25), (435, -25)]
    for bits in range(256):
        pen = TTGlyphPen(None)
        for bit, (x, y) in enumerate(centers):
            if bits & (1 << bit):
                circle(pen, x, y, dot)
        put(chr(0x2800 + bits), pen)

    for c, r in [("●", 234), ("○", 234), ("◉", 234), ("•", dot + 28), ("◦", 140)]:
        pen = TTGlyphPen(None)
        circle(pen, 300, 350, r)
        if c in "○◉◦":
            circle(pen, 300, 350, r - line, True)
        if c == "◉":
            circle(pen, 300, 350, 72)
        put(c, pen)

    for pair, geo in [
        ("■□", box(68, 118, 532, 582)),
        ("▪▫", box(150, 200, 450, 500)),
        ("◆◇", Polygon([(300, 64), (558, 350), (300, 636), (42, 350)])),
    ]:
        shape(pair[0], geo)
        shape(pair[1], geo.difference(geo.buffer(-line, join_style=2)))
    for size, pairs in [
        (238, ["▶▷", "▲△", "◀◁", "▼▽"]),
        (156, ["▸▹", "▴▵", "◂◃", "▾▿"]),
    ]:
        tri = Polygon(
            [
                (300 - 0.77 * size, 350 - size),
                (300 + size, 350),
                (300 - 0.77 * size, 350 + size),
            ]
        )
        for i, pair in enumerate(pairs):
            geo = rotate(tri, 90 * i, origin=(300, 350))
            shape(pair[0], geo)
            shape(pair[1], geo.difference(geo.buffer(-line * 0.7, join_style=2)))

    def strokes(*paths, scale=1):
        return unary_union(
            [
                LineString(path).buffer(line * scale / 2, cap_style=2, join_style=2)
                for path in paths
            ]
        )

    for i, c in enumerate("↗↖↙↘"):
        arrow = strokes([(109, 159), (477, 527)], [(191, 527), (477, 527), (477, 241)])
        shape(c, rotate(arrow, i * 90, origin=(300, 350)))
    shape(
        "↵",
        strokes(
            [(500, 614), (500, 280), (103, 280)], [(258, 435), (103, 280), (258, 125)]
        ),
    )
    shape(
        "↳",
        strokes(
            [(100, 614), (100, 280), (497, 280)], [(342, 435), (497, 280), (342, 125)]
        ),
    )
    shape(
        "↕",
        strokes(
            [(300, 29), (300, 671)],
            [(109, 482), (300, 673), (491, 482)],
            [(109, 218), (300, 27), (491, 218)],
        ),
    )
    for c, factor in [("✓", 1), ("✔", 1.36)]:
        shape(c, strokes([(66, 358), (228, 174), (528, 566)], scale=factor))
    for c, factor in [("✗", 1), ("✘", 1.36), ("✕", 0.82)]:
        inset = 145 if c == "✕" else 103
        shape(
            c,
            strokes(
                [(inset, 144), (600 - inset, 556)],
                [(inset, 556), (600 - inset, 144)],
                scale=factor,
            ),
        )
