# Leet Type

Three typefaces from The Leet Labs.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/specimen-dark.svg">
  <img alt="Player 1 ready in Leet Grid, a line of patch notes in Leet Sans and a line of code in Leet Mono" src="assets/specimen-light.svg" width="840">
</picture>

## Download

**[Download all three fonts](https://github.com/theleetlabs/leet-type/releases/download/v0.4/LeetType-0.4.zip)** (271 KB)

Or get one at a time:

- [Leet Grid](https://github.com/theleetlabs/leet-type/releases/download/v0.4/LeetGrid-2.2-RC1.zip) (22 KB)
- [Leet Sans](https://github.com/theleetlabs/leet-type/releases/download/v0.4/LeetSans-0.4.zip) (45 KB)
- [Leet Mono](https://github.com/theleetlabs/leet-type/releases/download/v0.4/LeetMono-0.4.zip) (51 KB)

Each zip has a TTF to install, a WOFF2 and stylesheet for websites, and the licence.

## The fonts

| Font | Version | Made for | Characters | WOFF2 |
|---|---|---|---:|---:|
| Leet Grid | 2.2 RC1 | Game UI, wordmarks and short headings | 95 | 6,612 bytes |
| Leet Sans | 0.4 preview | Interface text and short paragraphs | 359 | 15,800 bytes |
| Leet Mono | 0.4 preview | Code editors and terminals | 519 | 17,808 bytes |

Each has one weight, Regular 400. Leet Grid is optimized for gaming UI and only covers printable ASCII. Sans and Mono add accented Latin letters, and Mono adds box-drawing characters.

To try them without installing anything, open [the offline tester](src/type/Leet-Type-0.4.html) locally.

## Install

[Download a zip](#download) and unzip it. The one with all three fonts also has the offline tester. Open the TTF files in Desktop to install. Disable older previews of the same name first. For a website, copy Web as a unit and link its CSS. Keep OFL.txt with redistributed fonts. For previewing without installation, open the HTML in the family bundle.

## Build

Use Python 3.12 and a virtual environment from the repository root.

~~~sh
python -m pip install -r src/type/requirements.txt
python src/grid/build.py
python src/grid/test.py
python src/type/build.py
python src/type/test.py
python package.py
~~~

Grid has its own version. Its binaries in src/type are pinned for the tester. When updating Grid, refresh both copies and the filenames in the scripts before packaging. The 0.2 files in reference are build inputs only.

The packaging script checks the embedded downloads, writes four ZIPs to dist and verifies their contents. They are not stored in the repository. Attach them to the same release. The source stays in the repository. See FALLBACKS.md for coverage and testing limitations.

## Quality checks

The current files pass all of the automated checks: [Grid](quality/reports/grid.json), [Mono](quality/reports/mono.json) and [Sans](quality/reports/sans.json). Those checks can't judge how the fonts look. See [how we measure](quality/METHODOLOGY.md). To run them from the repository root:

~~~sh
uv run --with-requirements src/type/requirements.txt python quality/check.py --all --compare previous
~~~

## License

Copyright (c) 2026 Aditya Arakeri

- **Fonts:** [SIL Open Font License 1.1](OFL.txt), with the Reserved Font Names "Leet Grid", "Leet Sans" and "Leet Mono". You can use them for free, including in commercial work. Modified versions need a different name and stay under the OFL.
- **Build scripts, stylesheets and documentation:** [MIT](LICENSE).

## Languages

Read [FALLBACKS.md](FALLBACKS.md) and open src/type/Leet-Type-0.4.html locally. Coverage is generated from the binaries. Use the package CSS for language rules. The reference subfolder contains 0.2 glyph sources required by the build.

For the optional Chromium checks, install Playwright and its Chromium browser, then run python src/type/browser_test.py. The test host needs a Japanese fallback font. CHROMIUM may point to a specific browser executable.
