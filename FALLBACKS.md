# Localized interfaces

Use the Web/fonts.css file in the corresponding release. Apply .leet-sans to ordinary labels, .leet-mono to code and .leet-grid to short approved ASCII branding. Keep the original string, punctuation and accessible name. Set lang and direction at the component boundary. Use dir="auto" for unknown text and bdi to isolate inserted identifiers in RTL messages.

## What the fonts contain

Mono 0.6 and Sans 0.4 include printable ASCII, U+00A0–00FF and U+0100–017F, selected combining marks, currency signs, math symbols and arrows. Mono adds U+2500–259F, U+2800–28FF and a set of status symbols, the same in all three weights. Grid 2.2 RC1 stays ASCII-only. coverage.json maps family names to decimal Unicode scalar values. A mapped character is not a guarantee of language coverage or visual quality. Soft hyphen is discretionary. Supported base-plus-mark combinations use OpenType composition. Arbitrary mark stacking is unsupported.

For labels, use a normalized copy for coverage checks. Do not rewrite source code, filenames or identifiers. If a normalized label includes a missing scalar or an uncomposed combining mark, switch the entire label to system UI. For example, with coverage.json loaded into coverage:

~~~js
const supported = new Set(coverage.Sans)
function localizeLabel(element, text, language) {
  element.lang = language
  element.dir = "auto"
  element.textContent = text
  const value = text.normalize("NFC")
  const ok = !/\p{M}/u.test(value) &&
    [...value].every(ch => supported.has(ch.codePointAt(0)))
  element.classList.toggle("leet-sans", ok)
  element.style.fontFamily = ok ? "" : "system-ui, sans-serif"
}
~~~

For Arabic, Hebrew, Greek, Cyrillic, Indic, CJK and other unsupported scripts use a system font or a separately licensed local font appropriate to the language. Vietnamese needs fallback for many vowel combinations. Emoji need platform support. If the device lacks suitable fonts, missing-glyph boxes are still possible. Test offline with target locales installed. Use locale-specific fonts for entire runs when typography must be consistent.

For code use the original string and a shaping-aware editor. Account for grapheme clusters, wide cells, bidi behavior, input methods and cursor position. Allow independent font configuration. Mono's visible characters advance 600/1000 em. Marks and soft hyphen have zero advance. Try 1.2 line height without added tracking. Raster rounding, terminal overrides and fallback can affect box joins.

Test both light and dark themes, narrow screens, zoom, copy and paste, and a denied or missing font asset. Loading should never block navigation. The HTML preview embeds fonts and its Disable fonts switch simulates using platform faces. The optional browser test also exercises a real intercepted 404. Tests on Linux Chromium do not replace native checks.
