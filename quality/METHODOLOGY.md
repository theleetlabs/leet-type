# Engineering checks · 0.6

The pass rate is 100 × passed checks / applicable checks, rounded to one decimal. All checks are mandatory. A crash or missing input fails the run. Compare within a family using the same test definitions. A perfect pass rate alone cannot qualify a stable release.

Each report records SHA-256 hashes, WOFF2 bytes, mapped Unicode count and individual results. Both formats must pass OTS and agree on mapping, metrics and glyph coordinates. The desktop file must cover printable ASCII and the frozen repertoire in required.json (0.6 for Mono, 0.4 for Sans), have ink on non-space ASCII and positive ASCII widths, and shape the ordered mapped characters through HarfBuzz without glyph zero. This is a smoke test. It cannot establish correct positioning or full language support.

Grid must match the hashes in src/grid/SHA256SUMS. Each weight of Mono has its own report and is compared with the same Mono baseline. Mono requires 600-unit printable ASCII advances and U+2500–259F coverage. Sans needs multiple ASCII widths. File size is informational.

Run python quality/check.py --font mono for one family. The previous comparison uses the committed baseline directory, now the 0.4 release reports. Before the next release, preserve the last approved reports there. Review any change to required.json separately from generated coverage. Update the README table manually after reviewing results. CI rejects stale reports.

## Unverified

Record platform, application, size, display scale and screenshot for each visual review. Check Grid at 32–64 px, Sans and Mono at 12–18 px in light and dark themes. Compare 0Oo, 1Il|, rn/m, brackets, accents and mixed Japanese and Chinese fallback. Check terminal columns and real RaidFrame and BlankSlate screens on macOS, Windows and Linux. Track blind preference separately with sample size. None of these human judgments contributes to this pass rate.
