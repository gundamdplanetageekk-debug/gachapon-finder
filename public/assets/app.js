/* Top page: search, filters, cards, in-list ads. */
(function () {
  "use strict";
  const C = window.CONFIG, GF = window.GF, esc = GF.esc;
  const SPOTS = JSON.parse(document.getElementById("spots-data").textContent);

  const AREAS = [
    { key: "all", label: "All Japan" }, { key: "Tokyo", label: "🗼 Tokyo" }, { key: "Osaka", label: "🏯 Osaka" },
    { key: "Kyoto", label: "⛩️ Kyoto" },
    { key: "Yokohama", label: "⚓ Yokohama" }, { key: "Nagoya", label: "🏯 Nagoya" }, { key: "Fukuoka", label: "🍜 Fukuoka" },
    { key: "Sapporo", label: "❄️ Sapporo" }, { key: "Hiroshima", label: "🕊️ Hiroshima" }, { key: "Okinawa", label: "🌺 Okinawa" },
    { key: "Kobe", label: "⛵ Kobe" }, { key: "Nara", label: "🦌 Nara" }, { key: "Kanazawa", label: "🏮 Kanazawa" }, { key: "Sendai", label: "🌳 Sendai" },
    { key: "Airport", label: "✈️ Airports" }
  ];
  const GENRES = [
    { key: "all", label: "All genres" }, { key: "anime", label: "Anime & Games" }, { key: "miniature", label: "Miniatures" },
    { key: "japanese", label: "Japanese Culture" }, { key: "kawaii", label: "Kawaii Characters" },
    { key: "animals", label: "Animals" }, { key: "premium", label: "Premium ¥500+" }
  ];
  const GENRE_LABEL = Object.fromEntries(GENRES.map(g => [g.key, g.label]));
  const state = { area: "all", genre: "all", q: "", sort: "size" };
  const $ = (s) => document.querySelector(s);

  function sizeInfo(n) {
    if (n == null) return { label: "Varies", pct: 18 };
    const label = n >= 2000 ? "Mega" : n >= 1000 ? "Huge" : n >= 500 ? "Large" : "Compact";
    return { label, pct: Math.max(10, Math.min(100, Math.round(Math.log10(n) / Math.log10(3000) * 100))) };
  }

  const inlistAdCache = new Map();
  const getInlistAd = (i) => { if (!inlistAdCache.has(i)) inlistAdCache.set(i, GF.createAdSlot("inlist")); return inlistAdCache.get(i); };

  function renderChips(el, items, key) {
    el.innerHTML = items.map(it =>
      `<button type="button" class="chip" data-key="${esc(it.key)}" aria-pressed="${state[key] === it.key}">${esc(it.label)}</button>`).join("");
    el.onclick = (e) => {
      const b = e.target.closest(".chip"); if (!b) return;
      state[key] = b.dataset.key; renderChips(el, items, key); update();
    };
  }

  function cta(kind, s, cls, label, sub) {
    return `<a class="cta ${cls}" href="#" data-aff="${kind}" data-city="${esc(s.city)}" target="_blank" rel="sponsored noopener"
              data-cta="${kind}" data-spot="${esc(s.id)}"><span>${esc(label)}<small>${esc(sub)}</small></span><span class="arrow" aria-hidden="true">→</span></a>`;
  }

  function cardHTML(s) {
    const size = sizeInfo(s.machines), A = C.AFFILIATE, tour = A.TOURS[s.city] || A.TOURS.Tokyo;
    const air = s.city === "Airport";
    const primary = air ? cta("esim", s, "cta-primary", A.ESIM.label, A.ESIM.sub)
                        : cta("tour", s, "cta-primary", `${tour.label} (${tour.provider})`, tour.sub);
    const second = air ? cta("tour", s, "cta-secondary", tour.label, tour.sub)
                       : cta("esim", s, "cta-secondary", A.ESIM.label, A.ESIM.sub);
    const amazon = cta("amazon", s, "cta-secondary", "Shop Gachapon Sets", "on Amazon");
    const tags = s.genres.map(g => `<span class="tag g">${esc(GENRE_LABEL[g] || g)}</span>`).join("") +
                 s.tags.map(t => `<span class="tag">${esc(t)}</span>`).join("");
    return `
    <article class="card" id="${esc(s.id)}">
      <div class="card-body">
        <div class="card-top">
          <div>
            <span class="badge b-${esc(s.city)}">${esc(s.city)} · ${esc(s.district)}</span>
            <h2><a href="/spots/${esc(s.id)}/" style="text-decoration:none">${esc(s.name_en)}</a></h2>
            <p class="ja" lang="ja">${esc(s.name_ja)}</p>
          </div>
          <div class="size"><div class="size-num">${s.machines ? s.machines.toLocaleString("en-US") : "—"}</div><div class="size-lbl">${esc(size.label)}</div></div>
        </div>
        <div class="meter" aria-hidden="true"><span style="width:${size.pct}%"></span></div>
        <div class="meter-note">${esc(s.machines_note)}</div>
        <p class="loc"><span aria-hidden="true">📍</span><span>${esc(s.location)}</span></p>
        <p class="desc">${esc(s.highlights)}</p>
        <div class="tags">${tags}</div>
        <a class="map-btn" href="${esc(GF.mapsUrl(s.maps_query))}" target="_blank" rel="noopener" data-cta="maps" data-spot="${esc(s.id)}">🗺️ Open in Google Maps</a>
        <div class="spot-actions"><a class="detail-link" style="margin:0" href="/spots/${esc(s.id)}/">Hours, address & tips →</a>
        <button type="button" class="save-btn" data-save="${esc(s.id)}" aria-pressed="false"><span aria-hidden="true">☆</span> Save to my list</button></div>
      </div>
      <div class="cta-row"><div class="cta-head">Plan your visit</div>${primary}<div class="cta-grid">${second}${amazon}</div></div>
    </article>`;
  }

  function filtered() {
    const terms = state.q.trim().toLowerCase().split(/\s+/).filter(Boolean);
    const out = SPOTS.filter(s => {
      if (state.area !== "all" && s.city !== state.area) return false;
      if (state.genre !== "all" && !s.genres.includes(state.genre)) return false;
      if (!terms.length) return true;
      const hay = [s.name_en, s.name_ja, s.city, s.district, s.location, s.highlights, s.address_ja || "",
                   ...s.tags, ...s.genres.map(g => GENRE_LABEL[g] || g)].join(" ").toLowerCase();
      return terms.every(t => hay.includes(t));
    });
    return out.sort(state.sort === "az" ? (a, b) => a.name_en.localeCompare(b.name_en)
                                        : (a, b) => (b.machines ?? -1) - (a.machines ?? -1));
  }

  function renderList() {
    const list = $("#list"), items = filtered();
    $("#count").textContent = `${items.length} spot${items.length === 1 ? "" : "s"} found`;
    list.replaceChildren();
    if (!items.length) {
      list.innerHTML = `<div class="empty"><p>No spots match that search.</p><button type="button" class="btn-reset" id="resetBtn">Reset filters</button></div>`;
      $("#resetBtn").onclick = resetAll; return;
    }
    const tpl = document.createElement("template"), every = Math.max(1, C.ADS.INLIST_EVERY | 0);
    items.forEach((s, i) => {
      tpl.innerHTML = cardHTML(s).trim();
      list.appendChild(tpl.content.firstElementChild);
      if ((i + 1) % every === 0 && i !== items.length - 1) list.appendChild(getInlistAd(Math.floor(i / every)));
    });
    GF.hydrate(list);
    if (window.GFList) window.GFList.sync(list);
  }

  function syncURL() {
    const p = new URLSearchParams();
    if (state.area !== "all") p.set("area", state.area);
    if (state.genre !== "all") p.set("genre", state.genre);
    if (state.q) p.set("q", state.q);
    if (state.sort !== "size") p.set("sort", state.sort);
    const qs = p.toString();
    history.replaceState(null, "", qs ? `?${qs}` : location.pathname);
  }
  const update = () => { renderList(); syncURL(); };

  function resetAll() {
    Object.assign(state, { area: "all", genre: "all", q: "", sort: "size" });
    $("#q").value = ""; $("#sort").value = "size";
    renderChips($("#areaChips"), AREAS, "area"); renderChips($("#genreChips"), GENRES, "genre"); update();
  }

  function readURL() {
    const p = new URLSearchParams(location.search);
    if (AREAS.some(a => a.key === p.get("area"))) state.area = p.get("area");
    if (GENRES.some(g => g.key === p.get("genre"))) state.genre = p.get("genre");
    state.q = (p.get("q") || "").slice(0, 80);
    state.sort = p.get("sort") === "az" ? "az" : "size";
    $("#q").value = state.q; $("#sort").value = state.sort;
  }

  let t;
  $("#q").addEventListener("input", (e) => { clearTimeout(t); t = setTimeout(() => { state.q = e.target.value.slice(0, 80); update(); }, 200); });
  $("#sort").addEventListener("change", (e) => { state.sort = e.target.value; update(); });

  readURL();
  renderChips($("#areaChips"), AREAS, "area");
  renderChips($("#genreChips"), GENRES, "genre");
  renderList();
})();
