/* =============================================================
   CONFIG — the ONLY file you need to edit.
   Every page (top page, 24 store pages, area pages) reads from here.
   ============================================================= */
window.CONFIG = {
  SITE_NAME: "Gachapon Spot & Rare Item Finder",
  SITE_URL: "https://gachapon-finder.gundamd-planeta-geek-k.workers.dev",   // your live domain (no trailing slash)
  LAST_UPDATED: "2026-11-27",

  AFFILIATE: {
    // Klook: added as ?aid= to every klook.com link
    KLOOK_AID: "YOUR_KLOOK_AID",
    // Viator: added as ?pid=&mcid=&medium=link to every viator.com link
    VIATOR_PID: "YOUR_VIATOR_PID",
    VIATOR_MCID: "YOUR_VIATOR_MCID",

    // Tour CTA by city. Swap the URLs for your own deep links (Klook or Viator).
    TOURS: {
      Tokyo:   { label: "Book Nearby Anime/Street Tour", sub: "Akihabara & Tokyo pop culture tours", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=tokyo%20anime%20tour" },
      Osaka:   { label: "Book Nearby Street Food Tour", sub: "Dotonbori, Namba & Den Den Town", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=osaka%20food%20tour" },
      Kyoto:   { label: "Book a Kyoto Walking Tour", sub: "Gion, Nishiki Market & temples", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=kyoto%20walking%20tour" },
      Airport: { label: "Book an Airport Transfer", sub: "Skip the train with luggage", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=japan%20airport%20transfer" }
    },

    ESIM: { label: "Get Japan eSIM", sub: "Maps & translation on the go", provider: "Klook",
            url: "https://www.klook.com/en-US/search/result/?query=japan%20esim" },

    AMAZON: {
      TAG: "yourtag-20",               // Amazon Associates tracking ID
      DOMAIN: "www.amazon.com",         // e.g. www.amazon.co.uk / www.amazon.com.au
      CARD_QUERY: "japanese gachapon capsule toy set",
      PACKING_QUERY: "capsule toy display case storage box"
    }
  },

  ADS: {
    ENABLED: false,                               // set true once AdSense is approved
    ADSENSE_CLIENT: "ca-pub-XXXXXXXXXXXXXXXX",
    SLOTS: { header: "1111111111", inlist: "2222222222", footer: "3333333333" },
    INLIST_EVERY: 5                               // an ad after every N cards
  },

  ANALYTICS: { GA4_ID: "" },                      // e.g. "G-XXXXXXXXXX" (tracks CTA clicks)

  CROSS_PROMO_LINKS: [
    { emoji: "🎿", title: "Hakuba Snow Compass", desc: "Snow, resorts and rentals in Hakuba, Japan Alps", url: "https://hakuba-snow-compass.pages.dev/" },
    { emoji: "🆕", title: "Gacha Navi (Japanese)", desc: "The latest new capsule toy releases, updated in Japanese", url: "https://gacha-navi.pages.dev/" }
    // Add the tattoo-friendly onsen app here once it has a URL:
    // { emoji: "♨️", title: "Tattoo-Friendly Onsen Finder", desc: "Hot springs that welcome tattoos", url: "https://..." }
  ],

  DISCLOSURE: "Some links on this site are affiliate links. If you book or buy through them we may earn a small commission at no extra cost to you."
};
