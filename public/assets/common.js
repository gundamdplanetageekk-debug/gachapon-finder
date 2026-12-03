/* Shared helpers for every page: affiliate links, ads, analytics, footer. */
(function () {
  "use strict";
  const C = window.CONFIG;
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const isSet = (v) => !!v && !/^YOUR_|^yourtag|X{6,}/.test(v);

  function affiliateUrl(raw) {
    try {
      const u = new URL(raw), A = C.AFFILIATE;
      // Klook: official 30-day tracking redirect (same format as Klook's link generator)
      if (u.hostname.endsWith("klook.com") && u.hostname !== "affiliate.klook.com" && isSet(A.KLOOK_AID))
        return `https://affiliate.klook.com/redirect?aid=${encodeURIComponent(A.KLOOK_AID)}&k_site=${encodeURIComponent(raw)}`;
      if (u.hostname.endsWith("viator.com") && isSet(A.VIATOR_PID)) {
        u.searchParams.set("pid", A.VIATOR_PID);
        if (isSet(A.VIATOR_MCID)) u.searchParams.set("mcid", A.VIATOR_MCID);
        u.searchParams.set("medium", "link");
      }
      return u.toString();
    } catch (e) { return raw; }
  }
  function amazonUrl(query) {
    const A = C.AFFILIATE.AMAZON;
    let url = `https://${A.DOMAIN}/s?k=${encodeURIComponent(query)}`;
    if (isSet(A.TAG)) url += `&tag=${encodeURIComponent(A.TAG)}`;
    return url;
  }
  const mapsUrl = (q) => `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(q)}`;

  function track(name, params) {
    try { if (typeof window.gtag === "function") window.gtag("event", name, params); } catch (e) {}
  }

  function loadScript(src, attrs) {
    const s = document.createElement("script");
    s.async = true; s.src = src;
    Object.entries(attrs || {}).forEach(([k, v]) => s.setAttribute(k, v));
    document.head.appendChild(s);
  }

  /* --- analytics --- */
  if (isSet(C.ANALYTICS.GA4_ID) && /^G-/.test(C.ANALYTICS.GA4_ID)) {
    loadScript(`https://www.googletagmanager.com/gtag/js?id=${C.ANALYTICS.GA4_ID}`);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", C.ANALYTICS.GA4_ID);
  }

  /* --- ads --- */
  const adsLive = C.ADS.ENABLED && isSet(C.ADS.ADSENSE_CLIENT);
  if (adsLive && !document.querySelector('script[src*="adsbygoogle.js"]')) loadScript(`https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${C.ADS.ADSENSE_CLIENT}`, { crossorigin: "anonymous" });

  /* House ads: until AdSense is live, ad slots show our own affiliate offers & sister sites. */
  let houseIdx = 0;
  function pageCity() {
    const m = document.querySelector("main[data-city]");
    return m ? m.dataset.city : "Tokyo";
  }
  function houseAds() {
    const A = C.AFFILIATE, city = pageCity(), tour = A.TOURS[city] || A.TOURS.Tokyo, list = [];
    list.push({ kind: "esim", tone: "blue", emoji: "📶", label: "Sponsored", title: "Stay online in Japan", sub: "Get a Japan eSIM in minutes for maps & translation", cta: "Get eSIM", href: affiliateUrl(A.ESIM.url), sponsored: true });
    list.push({ kind: "tour", tone: "pink", emoji: city === "Airport" ? "🚐" : "🎌", label: "Sponsored", title: tour.label, sub: tour.sub, cta: "See tours", href: affiliateUrl(tour.url), sponsored: true });
    if (!location.pathname.startsWith("/new-releases")) list.push({ kind: "new", tone: "yellow", emoji: "🆕", label: "On this site", title: "New gachapon this month", sub: "The latest capsule toys, translated and updated daily", cta: "See list", href: "/new-releases/", sponsored: false });
    (C.CROSS_PROMO_LINKS || []).forEach(p => list.push({ kind: "promo", tone: "green", emoji: p.emoji, label: "From our network", title: p.title, sub: p.desc, cta: "Visit", href: p.url, sponsored: false }));
    return list;
  }
  function houseAd(box, position) {
    const ads = houseAds();
    const pick = position === "header" ? ads[0] : position === "footer" ? ads[ads.length - 1] : ads[1 + (houseIdx++ % (ads.length - 1))];
    box.classList.add("house");
    const a = document.createElement("a");
    a.className = `house-ad tone-${pick.tone}`;
    a.href = pick.href;
    a.target = pick.href.startsWith("/") ? "_self" : "_blank";
    a.rel = pick.sponsored ? "sponsored noopener" : "noopener";
    a.dataset.cta = `house_${pick.kind}`;
    a.dataset.spot = position;
    a.innerHTML = `<span class="ha-emoji" aria-hidden="true">${esc(pick.emoji)}</span>
      <span class="ha-text"><small>${esc(pick.label)}</small><b>${esc(pick.title)}</b><span>${esc(pick.sub)}</span></span>
      <span class="ha-cta">${esc(pick.cta)} →</span>`;
    box.appendChild(a);
    return box;
  }

  /** Responsive ad slot. Shows a house ad until AdSense is enabled. */
  function createAdSlot(position) {
    const box = document.createElement("div");
    box.className = "ad-slot";
    box.dataset.position = position;
    if (!adsLive) return houseAd(box, position);
    const ins = document.createElement("ins");
    ins.className = "adsbygoogle";
    ins.setAttribute("data-ad-client", C.ADS.ADSENSE_CLIENT);
    ins.setAttribute("data-ad-slot", C.ADS.SLOTS[position] || "");
    ins.setAttribute("data-ad-format", "auto");
    ins.setAttribute("data-full-width-responsive", "true");
    box.appendChild(ins);
    requestAnimationFrame(() => { try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {} });
    return box;
  }

  /** Re-applies CONFIG to links baked into static pages, so editing config.js is enough. */
  function hydrate(root) {
    const A = C.AFFILIATE;
    (root || document).querySelectorAll("a[data-aff]").forEach(a => {
      const kind = a.dataset.aff;
      if (kind === "tour") { const t = A.TOURS[a.dataset.city] || A.TOURS.Tokyo; a.href = affiliateUrl(t.url); }
      else if (kind === "esim") a.href = affiliateUrl(A.ESIM.url);
      else if (kind === "amazon") a.href = amazonUrl(a.dataset.q === "packing" ? A.AMAZON.PACKING_QUERY : A.AMAZON.CARD_QUERY);
    });
  }

  function renderChrome() {
    document.querySelectorAll("[data-ad]").forEach(el => { if (!el.firstChild) el.appendChild(createAdSlot(el.dataset.ad)); });
    const promo = document.getElementById("promo");
    if (promo) promo.innerHTML = C.CROSS_PROMO_LINKS.map(p =>
      `<a href="${esc(p.url)}" target="_blank" rel="noopener" data-cta="cross_promo" data-spot="${esc(p.title)}">
         <span class="p-emoji" aria-hidden="true">${esc(p.emoji)}</span>
         <span><b>${esc(p.title)}</b><span>${esc(p.desc)}</span></span></a>`).join("");
    const set = (id, v) => { const el = document.getElementById(id); if (el) el.textContent = v; };
    set("disclosure", C.DISCLOSURE);
    set("year", new Date().getFullYear());
    set("updated", C.LAST_UPDATED);
    document.querySelectorAll("[data-site-name]").forEach(el => el.textContent = C.SITE_NAME);
    hydrate(document);
  }

  document.addEventListener("click", (e) => {
    const a = e.target.closest("a[data-cta]");
    if (a) track("cta_click", { cta: a.dataset.cta, spot: a.dataset.spot || "", link_url: a.href });
  });

  window.GF = { esc, isSet, affiliateUrl, amazonUrl, mapsUrl, track, createAdSlot, hydrate, renderChrome };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", renderChrome);
  else renderChrome();
})();
