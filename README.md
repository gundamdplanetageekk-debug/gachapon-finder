# Gachapon Spot & Rare Item Finder

Static site for inbound travelers: Japan's biggest capsule toy (gachapon) stores.

- Edit settings (affiliate IDs, ads, cross-promo links): `config.js`
- Store data: `data/spots.json` → run `python3 build.py` (writes to `public/`) to regenerate pages + sitemap
- New releases: `.github/workflows/daily.yml` pulls gacha-navi daily, translates new items (set secret `DEEPL_API_KEY` or `GEMINI_API_KEY`), rebuilds, commits.
- Deploy: Cloudflare Workers (Git integration). `wrangler.jsonc` serves `public/` as static assets.
