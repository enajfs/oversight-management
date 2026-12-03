# OverSight logo

The symbol's shape is the original OverSight mark, unchanged. Its colours follow the same rule as the Kontinu set, so the frame is always teal. The wordmark is custom-drawn in the same style as Kontinu and replaces the old OverSight lettering, so always use these files and never retype it in a font.

## The colour rule

**The frame is always teal. The square behind it always matches the lettering.**

| Version | Frame | Square behind | Wordmark and tagline | Background |
|---|---|---|---|---|
| Light (`colour`) | Deep teal `#3F7F76` | Navy `#1D2940` | Navy | White or cream |
| Dark mode (`dark`) | Teal `#66ABA0` | Cream `#F4F3EF` | Cream | Navy |

Light mode uses a deeper teal because the brand teal is too faint on a light background (2.4:1). The deep teal reaches 4.2:1. Because the frame never matches the lettering, the symbol reads as a symbol rather than as a second "O" in front of the word. This holds down to 120 px wide.

## Files

| Folder | Contents |
|---|---|
| `svg/` | Vector masters. Use these wherever possible. The tagline is outlined, so no font is needed. |
| `png/` | 2400 px wide (the symbol is 1024 px), transparent background. |
| `app-icon/` | The symbol on a white tile (1024, 512, 180 px) and favicons with the symbol alone (16, 32, 48 px and `favicon.ico`). |

Lockups:

- **horizontal**: the primary logo
- **tagline**: horizontal with the Danish tagline underneath
- **tagline-en**: the same with the English tagline
- **stacked**: for square or narrow spaces
- **wordmark**: the word without the symbol, for cases where the symbol already appears nearby
- **symbol**: the symbol alone

Each lockup comes as `colour` (light) and `dark` (for a navy background).

## Colours

| Name | Hex | Used for |
|---|---|---|
| Navy | `#1D2940` | Lettering and the square behind (light); dark-mode background |
| Deep teal | `#3F7F76` | Frame (light) |
| Teal | `#66ABA0` | Frame (dark mode) |
| Cream | `#F4F3EF` | Light background; the square and lettering in dark mode |

- Dark mode is always navy, never near-black.

## Construction

- **Horizontal:** the symbol is 1.3 × the wordmark's cap height, centred vertically on it. The gap between the symbol and the "O" is 0.28 × the symbol's height.
- **Stacked:** the symbol is 1.45 × the cap height, centred above the wordmark, with a gap of 0.42 × the cap height.

## Clear space

- **Lockups:** X is the x-height of the wordmark (the height of the "e"). Keep X free on every side.
- **Symbol alone:** keep half its height free on every side.

## Minimum sizes

| Lockup | Screen | Print |
|---|---|---|
| Horizontal | 125 px wide | 39 mm wide |
| With tagline | 310 px wide | 80 mm wide |
| Stacked | 80 px wide | 20 mm wide |
| Symbol alone | 16 px | 4 mm |

These give the wordmark and tagline the same rendered size at minimum as the Kontinu set. OverSight is a longer word, so the widths are larger. Below the horizontal minimum, use the symbol alone.

## Tagline

- **Type:** Inter Medium, capitals, in the lettering colour (navy, or cream in dark mode).
- **Size:** cap height 15.3% of the wordmark's cap height.
- **Position:** starts at the wordmark's left edge, under the "O", and ends where the words end. Its cap top sits half a cap height below the wordmark's baseline.
- **Danish line:** SÅ ER DER STYR PÅ DET., set at 0.22 em letter-spacing.
- **English line:** EVERYTHING’S IN HAND., set at 0.22 em letter-spacing. The two lines are almost the same length, so they share one setting.
- **Why it doesn't span the lockup** (as the Kontinu tagline does): both lines are about half as wide as the OverSight lockup. Spanning it would take about 1.2 em letter-spacing, and the words would fall apart into single letters.
- **If the wording changes:** keep the cap height and the left edge, and adjust the letter-spacing (0.12–0.3 em) rather than the size. The tagline must not be wider than the wordmark.

## Don't

- Redraw or re-proportion the symbol, or colour it in any other way than the two versions above.
- Retype the wordmark in a font, or pair the symbol with the old OverSight lettering.
- Change the symbol's size or position relative to the wordmark.
- Put the light version on dark or busy backgrounds. Use the dark version on navy.
- Add shadows, outlines, gradients or other effects.

## Not defined yet

- **One-colour version.** The frame and the square touch, so a one-colour version needs a gap between them.
- **The sliver in the original symbol file.** There's a small sliver at the frame's top-left join that can show as a faint line at 16–32 px.
- **Name clearance.** "Oversight" is an ordinary English word and is used by several software products. Before launch, check trademarks in the EU (EUIPO) and Denmark in your software classes.
