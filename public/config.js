/* =============================================================
   CONFIG — the ONLY file you need to edit.
   Every page (top page, 24 store pages, area pages) reads from here.
   ============================================================= */
window.CONFIG = {
  SITE_NAME: "Gachapon Spot & Rare Item Finder",
  SITE_URL: "https://gacha.japantravellabs.com",   // your live domain (no trailing slash)
  LAST_UPDATED: "2026-12-11",

  // Awin: status only. Do NOT add Awin links (or placeholders) until the owner confirms approval.
  AWIN: { PUBLISHER_ID: "3174650", STATUS: "pending", TRIP_COM: "pending" },
  AFFILIATE: {
    // Klook: every klook.com link is wrapped in affiliate.klook.com/redirect?aid=...
    KLOOK_AID: "145487",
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
      Yokohama: { label: "Book a Yokohama Tour", sub: "Minato Mirai, Chinatown & day trips", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=yokohama%20tour" },
      Nagoya:  { label: "Book a Nagoya Tour", sub: "Nagoya Castle, food & Ghibli Park", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=nagoya%20tour" },
      Fukuoka: { label: "Book a Fukuoka Food Tour", sub: "Hakata ramen & yatai stalls", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=fukuoka%20food%20tour" },
      Sapporo: { label: "Book a Sapporo Tour", sub: "Otaru, snow tours & Hokkaido food", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=sapporo%20tour" },
      Hiroshima: { label: "Book a Hiroshima Tour", sub: "Peace Park & Miyajima", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=hiroshima%20miyajima%20tour" },
      Okinawa: { label: "Book an Okinawa Tour", sub: "Snorkeling, aquarium & island trips", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=okinawa%20tour" },
      Kobe:    { label: "Book a Kobe Tour", sub: "Kobe beef, Chinatown & Arima Onsen", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=kobe%20tour" },
      Nara:    { label: "Book a Nara Tour", sub: "Nara Park deer & Todaiji", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=nara%20tour" },
      Kanazawa: { label: "Book a Kanazawa Tour", sub: "Kenrokuen, geisha district & Shirakawa-go", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=kanazawa%20tour" },
      Sendai:  { label: "Book a Sendai Tour", sub: "Matsushima, Zao & Tohoku day trips", provider: "Klook",
                 url: "https://www.klook.com/en-US/search/result/?query=sendai%20tour" },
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
    { emoji: "🎿", title: "Hakuba Snow Compass", desc: "Snow, resorts and rentals in Hakuba, Japan Alps", url: "https://hakubacompass.com/" },
    { emoji: "🆕", title: "Gacha Navi (Japanese)", desc: "The latest new capsule toy releases, updated in Japanese", url: "https://gacha-navi.pages.dev/" }
    ,{ emoji: "♨️", title: "Inked Onsen", desc: "Tattoo-friendly hot springs in Japan", url: "https://onsen.japantravellabs.com/" }
    ,{ emoji: "🛏️", title: "Tattoo-Friendly Stays", desc: "Capsule hotels and onsen stays that accept tattoos", url: "https://stays.japantravellabs.com/?ref=gachapon" }
  ],

  DISCLOSURE: "Some links on this site are affiliate links. If you book or buy through them we may earn a small commission at no extra cost to you."
};
