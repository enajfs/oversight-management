# OverSight wordmark exploration

Exploration only. The production logo (`assets/logo/`) and the website are not changed, and this folder is not deployed to GitHub Pages.

Open `index.html` to see the presentation.

## Concepts

| Folder | Concept | Direction |
|---|---|---|
| `01-fundament/` | Fundament | Professional and authoritative: display serif, full capitals O and S, the rest in weight-compensated small caps |
| `02-struktur/` | Struktur | Modern and structured: geometric capitals, generous spacing, custom rounded-square O |
| `03-signatur/` | Signatur (recommended) | Distinctive and premium: compact grotesk, rounded-square i dot in teal, joined "ht" |
| `04-rolig/` | Rolig | Calm and human: soft serif, quieter capitals, slightly open spacing |

Each folder has:

- `wordmark-light.svg` / `wordmark-dark.svg`: the word alone
- `lockup-light.svg` / `lockup-dark.svg`: with the existing symbol, unchanged, placed by the logo manual's rules (symbol 1.3 × cap height, gap 0.28 × symbol height)

All lettering is outlined paths. The SVGs have no font dependencies.

## Colours

These follow the logo manual. On light: navy `#1D2940` lettering and deep teal `#3F7F76` accent. On navy: cream `#F4F3EF` lettering and teal `#66ABA0` accent.

## Regenerating

The `_source/` folder holds the generator (`concepts.py` plus the helpers in `wm.py`). It needs Python with `fonttools`, `uharfbuzz`, `skia-pathops` and `brotli`, and the variable fonts from npm: `@fontsource-variable/source-serif-4`, `manrope`, `instrument-sans` and `fraunces`.

Source fonts: Source Serif 4, Manrope, Instrument Sans and Fraunces, all under the SIL Open Font License.
