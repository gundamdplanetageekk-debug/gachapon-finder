# Gachapon Spot & Rare Item Finder

Static site for inbound travelers: Japan's biggest capsule toy (gachapon) stores.

- Edit settings (affiliate IDs, ads, cross-promo links): `config.js`
- Store data: `data/spots.json` → run `python3 build.py` to regenerate pages + sitemap
- Deploy: Cloudflare Pages (Git integration), no build command, output = repo root
