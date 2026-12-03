# Oversight Management – landing page (DA)

Statisk landing page. Ingen build-trin. Deployes via Cloudflare Pages ved hvert push til `main`.

## Filer
- `index.html` – alt indhold og alle sektioner (01 Hero … 08 Kontakt), markeret med kommentarer
- `styles.css` – farver, typografi og spacing styres af variablerne i `:root` øverst
- `main.js` – menu, scroll-effekter og `LINKS` (booking- og produkt-URL)
- `_headers` – Cloudflare-headers. `X-Robots-Tag: noindex` holder siden ude af Google, mens den er midlertidig. Fjern linjen ved lancering.

## Deploy
GitHub Actions (`.github/workflows/deploy.yml`) deployer til Cloudflare Pages-projektet `oversight-management` ved hvert push til `main`.
Kræver to repository secrets: `CLOUDFLARE_API_TOKEN` (rettighed: Cloudflare Pages – Edit) og `CLOUDFLARE_ACCOUNT_ID`.

## Åbne punkter før lancering
- Booking-link og produkt-URL i `main.js`
- Autentisk OverSight-skærmbillede i sektion 07
- Privatlivsinformation og afsenderoplysninger i sidefoden
