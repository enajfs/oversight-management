# Oversight Management – landing page (DA)

Statisk landing page. Ingen build-trin. Deployes til GitHub Pages ved hvert push til `main`.

## Filer
- `index.html` – alt indhold og alle sektioner (01 Hero … 08 Kontakt), markeret med kommentarer
- `styles.css` – farver, typografi og spacing styres af variablerne i `:root` øverst
- `main.js` – menu, scroll-effekter og `LINKS` (booking- og produkt-URL)
- `assets/fonts/` – Manrope og Inter, hostet lokalt (ingen Google Fonts, GDPR-venligt)
- `assets/logo/` – officielle OverSight-logofiler (mørk version på navy) og logomanual (`README-logo.md`). Logoet må ikke genskrives med en skrifttype.
- `favicon.ico` – officielt favicon
- `assets/og.png` – delingsbillede (1200×630) til LinkedIn, Slack og e-mail
- `_headers` – bruges kun, hvis siden senere flyttes til Cloudflare Pages

## Deploy
GitHub Actions (`.github/workflows/pages.yml`) deployer til GitHub Pages ved hvert push til `main`:
https://enajfs.github.io/oversight-management/

`<meta name="robots" content="noindex">` i `index.html` holder den midlertidige side ude af Google. Fjern den ved lancering.

## Åbne punkter før lancering
- Opdatér `og:url` og `og:image` i `index.html` til det endelige domæne
- Booking-link og produkt-URL i `main.js`
- Autentisk OverSight-skærmbillede i sektion 07
- Privatlivsinformation og afsenderoplysninger i sidefoden
