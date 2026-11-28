/* Shared helpers for every page: affiliate links, ads, analytics, footer. */
(function () {
  "use strict";
  const C = window.CONFIG;
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const isSet = (v) => !!v && !/^YOUR_|^yourtag|X{6,}/.test(v);

  function affiliateUrl(raw) {
    try {
      const u = new URL(raw), A = C.AFFILIATE;
      if (u.hostname.endsWith("klook.com") && isSet(A.KLOOK_AID)) u.searchParams.set("aid", A.KLOOK_AID);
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
  if (adsLive) loadScript(`https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${C.ADS.ADSENSE_CLIENT}`, { crossorigin: "anonymous" });

  /** Responsive ad slot. Shows a placeholder box until ads are enabled. */
  function createAdSlot(position) {
    const box = document.createElement("div");
    box.className = "ad-slot";
    box.dataset.position = position;
    if (!adsLive) { box.classList.add("placeholder"); box.textContent = `Ad space · ${position}`; return box; }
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
