# Oversight Management – landing page (DA)

Statisk landing page. Ingen build-trin. Deployes via Cloudflare Pages ved hvert push til `main`.

## Filer
- `index.html` – alt indhold og alle sektioner (01 Hero … 08 Kontakt), markeret med kommentarer
- `styles.css` – farver, typografi og spacing styres af variablerne i `:root` øverst
- `main.js` – menu, scroll-effekter og `LINKS` (booking- og produkt-URL)
- `_headers` – Cloudflare-headers. `X-Robots-Tag: noindex` holder siden ude af Google, mens den er midlertidig. Fjern linjen ved lancering.

## Cloudflare Pages
- Framework preset: None
- Build command: (tom)
- Build output directory: `/`

## Åbne punkter før lancering
- Booking-link og produkt-URL i `main.js`
- Autentisk OverSight-skærmbillede i sektion 07
- Privatlivsinformation og afsenderoplysninger i sidefoden
