<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img alt="Leet Type, with 0Oo 1Il in Leet Grid, Leet Sans and Leet Mono" src="./assets/hero-light.svg" width="760" />
  </picture>

  <p><strong>Three open fonts drawn in plain text. Every letter is one line you can edit.</strong></p>

  <p>
    <a href="#download">Download</a> &middot;
    <a href="#web-usage">Web usage</a> &middot;
    <a href="#leet-grid">Leet Grid</a> &middot;
    <a href="#leet-sans">Leet Sans</a> &middot;
    <a href="#leet-mono">Leet Mono</a> &middot;
    <a href="#one-line-per-letter">How it's made</a>
  </p>

  <p>
    <strong>0.4 preview</strong> &middot; Regular 400 &middot; Up to 519 characters &middot; <a href="LICENSE">SIL OFL 1.1</a> / <a href="MIT.txt">MIT</a>
  </p>
</div>

---

## Download

Grab **[LeetType-0.4.zip](https://github.com/theleetlabs/leet-type/releases/download/v0.4/LeetType-0.4.zip)** (271 KB) for all three fonts and an offline tester, or pick one:

| Font | Size | Use |
| :--- | ---: | :--- |
| [Leet Grid 2.2 RC1](https://github.com/theleetlabs/leet-type/releases/download/v0.4/LeetGrid-2.2-RC1.zip) | 22 KB | Game UI, wordmarks and short headings |
| [Leet Sans 0.4](https://github.com/theleetlabs/leet-type/releases/download/v0.4/LeetSans-0.4.zip) | 45 KB | Menus, buttons and short paragraphs |
| [Leet Mono 0.4](https://github.com/theleetlabs/leet-type/releases/download/v0.4/LeetMono-0.4.zip) | 51 KB | Code editors and terminals |

**Desktop install:** Unzip and open the TTF files in the `Desktop` folder. If you have an older preview of the same font, turn it off first.

The fonts are free, including in commercial work. Keep `OFL.txt` with them if you pass them on.

## Web usage

Copy the `Web` folder from the zip to your site, then link its stylesheet:

```html
<link rel="stylesheet" href="/Web/fonts.css">

<h1 class="leet-grid">Player 1 ready</h1>
<p class="leet-sans">The rain starts on lap three.</p>
<code class="leet-mono">energy &lt;= 25</code>
```

The web files are small: 6.6 KB for Grid, 15.8 KB for Sans and 17.8 KB for Mono.

## Leet Grid

<div align="center">
  <img alt="A racing game with its display set in Leet Grid. It shows position 3 of 8, lap 2 of 3, a lap time of 0:58.31, a speed of 187 km/h and a short leaderboard. The banner over the track and the trackside boards use the font too." src="./assets/leet-grid-racing.webp" width="760" />
</div>

Leet Grid is optimized for gaming UI. All the numbers are the same width, so a lap timer doesn't jiggle as it counts. Zero has a slash, so you won't read it as an O. It has 68 kerning pairs to keep titles tight.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/grid-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/grid-light.svg" />
    <img alt="All 95 characters of Leet Grid" src="./assets/grid-light.svg" width="720" />
  </picture>
</div>

## Leet Sans

<div align="center">
  <img alt="A poem called Low tide on a pale blue page, set in Leet Sans. The last letter of the title runs on into a wave that crosses the page in front of a yellow sun." src="./assets/leet-sans-poem.webp" width="760" />
</div>

Leet Sans is for menus, buttons and short paragraphs. It has 359 characters, including the accented letters for languages like Spanish, Polish, Czech and Turkish.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/sans-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/sans-light.svg" />
    <img alt="Letters, numbers, punctuation and some accented letters in Leet Sans" src="./assets/sans-light.svg" width="720" />
  </picture>
</div>

## Leet Mono

<div align="center">
  <img alt="Rust code in a light green code editor, set in Leet Mono. Below the code, a terminal shows a table drawn with box-drawing characters." src="./assets/leet-mono-editor.webp" width="760" />
</div>

Leet Mono is for code editors and terminals. It has 519 characters. That includes all 160 box-drawing and block characters, which join up into tables when the line height is 1.2.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/mono-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/mono-light.svg" />
    <img alt="Letters, numbers, punctuation, accented letters and box-drawing characters in Leet Mono" src="./assets/mono-light.svg" width="720" />
  </picture>
</div>

## One line per letter

Fonts are usually made in a font editor. These are made in a text file. This is the source code for three letters in Leet Sans:

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/lines-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/lines-light.svg" />
    <img alt="The letters A, Q and i in Leet Sans, each next to its line of source text. The crossbar of the A, the tail of the Q and the dot of the i are orange, and so is the part of the line that draws them." src="./assets/lines-light.svg" width="760" />
  </picture>
</div>

Each line says where a pen goes, and the build script runs a pen along it. A pen 8.65 units wide gives you Leet Sans. A slightly thinner one, fitted to equal widths, gives you most of Leet Mono.

All 62 letters and numbers in Leet Sans fit in [a 2.3 KB text file](src/type/paths.txt). You can read it, `grep` it and see exactly what changed in a pull request.

### Change a letter

You need [uv](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/theleetlabs/leet-type
cd leet-type
```

Open `src/type/paths.txt` and take the crossbar off the A:

```diff
-A M0 72L24 4H27L51 72 M8 49H43
+A M0 72L24 4H27L51 72
```

Then build it:

```sh
uv run --with-requirements src/type/requirements.txt python src/type/build.py
```

Open `src/type/Leet-Type-0.4.html` in your browser and type a capital A. The new letter is in Sans, in Mono and in accented letters like Á.

Leet Grid works a little differently. Its lines in [`src/grid/build.py`](src/grid/build.py) trace the outside of each letter instead of the middle.

If you share your version, give it a different name. The license keeps "Leet Grid", "Leet Sans" and "Leet Mono" for these fonts.

## When to pick something else

- **You need bold or italic.** Each font has one weight, Regular 400.
- **You need Greek, Cyrillic, Arabic or Asian scripts.** These fonts only cover Latin letters, and Leet Grid only has basic ones without accents. Vietnamese isn't fully covered. [FALLBACKS.md](FALLBACKS.md) shows how to switch to another font cleanly.
- **You need something finished.** Sans and Mono are early previews, and Grid is a release candidate.

If something looks wrong, [open an issue](https://github.com/theleetlabs/leet-type/issues) with the text, size, app and a screenshot.

## Build and test

<details>
<summary>Build everything from source</summary>

Use Python 3.12 and a virtual environment from the repository root.

```sh
python -m pip install -r src/type/requirements.txt
python src/grid/build.py
python src/grid/test.py
python src/type/build.py
python src/type/test.py
python package.py
```

Grid has its own version. Its binaries in src/type are pinned for the tester. When updating Grid, refresh both copies and the filenames in the scripts before packaging. The 0.2 files in reference are build inputs only.

The packaging script checks the embedded downloads, writes four ZIPs to dist and verifies their contents. They are not stored in the repository. Attach them to the same release. The source stays in the repository. See FALLBACKS.md for coverage and testing limitations.

To redraw the banner, character sets and letter diagram on this page, run `python assets/draw.py`.

</details>

<details>
<summary>Run the quality checks</summary>

The current files pass all of the automated checks: [Grid](quality/reports/grid.json), [Mono](quality/reports/mono.json) and [Sans](quality/reports/sans.json). Those checks can't judge how the fonts look. See [how we measure](quality/METHODOLOGY.md).

```sh
uv run --with-requirements src/type/requirements.txt python quality/check.py --all --compare previous
```

</details>

<details>
<summary>Languages and browser tests</summary>

Read [FALLBACKS.md](FALLBACKS.md) and open src/type/Leet-Type-0.4.html locally. Coverage is generated from the binaries. Use the package CSS for language rules. The reference subfolder contains 0.2 glyph sources required by the build.

For the optional Chromium checks, install Playwright and its Chromium browser, then run python src/type/browser_test.py. The test host needs a Japanese fallback font. CHROMIUM may point to a specific browser executable.

</details>

## License

Copyright (c) 2026 Aditya Arakeri

- **Fonts:** [SIL Open Font License 1.1](LICENSE), with the Reserved Font Names "Leet Grid", "Leet Sans" and "Leet Mono". Modified versions need a different name and stay under the OFL.
- **Build scripts, stylesheets and documentation:** [MIT License](MIT.txt).

See [CHANGELOG.md](CHANGELOG.md) for release notes.
