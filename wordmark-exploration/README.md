# OverSight wordmark exploration

Exploration only. The production logo (`assets/logo/`) and the website are not changed, and this folder is not deployed to GitHub Pages.

Open `index.html` to see the presentation. Round 3 is at the top, then round 2, then round 1.

**Round 3** is in `round-3-geometric-o/`: four passes that carry the geometric O into every letter. See that folder's README.

## Concepts

| Folder | Concept | Direction |
|---|---|---|
| `01-fundament/` | Fundament | Professional and authoritative: display serif, full capitals O and S, the rest in weight-compensated small caps |
| `02-struktur/` | Struktur | Modern and structured: geometric capitals, generous spacing, custom rounded-square O |
| `03-signatur/` | Signatur (chosen in round 1) | Distinctive and premium: compact grotesk, rounded-square i dot in teal, joined "ht" |
| `04-rolig/` | Rolig | Calm and human: soft serif, quieter capitals, slightly open spacing |

### Round 2: Signatur refinement

All use the colour split from Lars's reference: "Over" in navy and "Sight" in teal.

| Folder | Variation |
|---|---|
| `05-signatur-original/` | Round-1 Signatur with the colour split |
| `06-signatur-geometric-o/` | Struktur's rounded-square O placed in Signatur |
| `07-signatur-refined/` | **Recommended.** Tapered ht join, stem-wide navy dot on the cap line, 14% shorter g descender, optical spacing |
| `08-signatur-geometric-o-refined/` | Geometric O redrawn as a stroked squircle with Signatur's stroke contrast, plus every refinement from 07 |

Each folder has:

- `wordmark-light.svg` / `wordmark-dark.svg`: the word alone
- `lockup-light.svg` / `lockup-dark.svg`: with the existing symbol, unchanged, placed by the logo manual's rules (symbol 1.3 × cap height, gap 0.28 × symbol height)

All lettering is outlined paths. The SVGs have no font dependencies.

## Colours

These follow the logo manual. On light: navy `#1D2940` and deep teal `#3F7F76`. On navy: cream `#F4F3EF` and teal `#66ABA0`. In round 2, "Over" uses the first colour and "Sight" the second. The colours sampled from Lars's reference (`#18202C` and `#387470`) are nearly identical to these.

## Regenerating

The `_source/` folder holds the generators: `concepts.py` for round 1, `signatur2.py` for round 2, and `geo.py` plus `round3.py` for round 3. Shared helpers are in `wm.py`. It needs Python with `fonttools`, `uharfbuzz`, `skia-pathops` and `brotli`, and the variable fonts from npm: `@fontsource-variable/source-serif-4`, `manrope`, `instrument-sans` and `fraunces`.

Source fonts: Source Serif 4, Manrope, Instrument Sans and Fraunces, all under the SIL Open Font License.
