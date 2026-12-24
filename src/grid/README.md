# Leet Grid

A geometric display font from The Leet Labs for wordmarks, hardware labels and short headings.

![Leet Grid rendered with the words theleetlabs, Night Circuit and Player One](preview.png)

**2.2 RC1** · Regular 400 · 95 printable ASCII characters · 68 kerning pairs · [SIL OFL 1.1](OFL.txt)

## Try it

Download the repository and open [the type tester](LeetGrid-2.2-RC1.html) in your browser. It runs offline. Type a name, toggle kerning and compare RC1 with 2.1 at several sizes. The older face in baseline.woff2 is only for comparison.

Install [the TTF](LeetGrid-2.2-RC1.ttf) for desktop use. Select **Leet Grid 2.2 RC1** in your app. If you installed the earlier RC1 package, replace that copy to avoid duplicate family names.

## Use on the web

Copy [the WOFF2](LeetGrid-2.2-RC1.woff2) and [the stylesheet](leet-grid.css) into the same directory. Keep a copy of OFL.txt with your distribution.

```html
<link rel="stylesheet" href="/fonts/leet-grid.css">
<span class="leet-grid">Hello, world!</span>
```

The stylesheet uses system-ui and sans-serif as fallbacks. Check both the header width and the fallback with the font request blocked. Use your regular UI font for paragraphs, code and strings outside U+0020–U+007E.

## What's in RC1

Compared with 2.1, RC1 has smaller clipped corners, lighter strokes, shorter capitals and adjusted spacing. The numerals have equal advances and a slashed zero. The tester includes a character comparison for 0Oo, 1Il and rn.

This is a release candidate. Native desktop rendering and Safari still need testing. If you report a rendering issue, include the text, size, zoom level, operating system, application and a screenshot.

## Build and verify

Use Python 3.12 in a virtual environment. From the repository root, run

```sh
python -m pip install -r requirements.txt
python build.py
python test.py
```

The generator writes the TTF, WOFF2, tester and SHA256SUMS. The test checks OpenType sanitization, coverage, contours, metrics, shaping and license records. To verify an untouched download on macOS, run `shasum -a 256 -c SHA256SUMS` before rebuilding.

For optional browser tests, run

```sh
python -m pip install playwright
python -m playwright install chromium
python browser_test.py
```

## License

Copyright (c) 2026 Aditya Arakeri

The fonts are distributed under the [SIL Open Font License 1.1](OFL.txt), with "Leet Grid" as a Reserved Font Name. The build code, tests, stylesheet and documentation are under the [MIT License](LICENSE). The font files also carry the full license in OpenType name record 13.

Project and product names appear as examples. This release does not grant trademark rights or imply endorsement. Third-party build dependencies retain their own licenses.
