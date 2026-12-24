"""Validate generated status marks and decode each braille cell independently."""


def check(font):
    cmap = font.getBestCmap()
    icons = "●○◉•◦■□▪▫◆◇▶▷▲△◀◁▼▽▸▹▴▵◂◃▾▿↗↖↙↘↵↳↕✓✔✗✘✕"
    for code in [*map(ord, icons), *range(0x2800, 0x2900)]:
        name = cmap[code]
        g = font["glyf"][name]
        assert font["hmtx"][name][0] == 600, name
        if code == 0x2800:
            assert not g.numberOfContours
            continue
        assert g.numberOfContours > 0, name
        assert 0 <= g.xMin < g.xMax <= 600 and -250 <= g.yMin < g.yMax <= 950, name
        if code >= 0x2800:
            start = mask = 0
            for end in g.endPtsOfContours:
                xs, ys = zip(*g.coordinates[start : end + 1])
                row = round((725 - (min(ys) + max(ys)) / 2) / 250)
                col = int(min(xs) + max(xs) > 600)
                mask |= ((1, 8), (2, 16), (4, 32), (64, 128))[row][col]
                start = end + 1
            assert (
                mask == code - 0x2800 and mask.bit_count() == g.numberOfContours
            ), name
