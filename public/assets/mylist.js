/* "My gachapon list": save stores on this device, tick them off, open a route, share the list. */
(function () {
  "use strict";
  const KEY = "gf_mylist_v1";
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const track = (n, p) => { try { if (window.GF) window.GF.track(n, p); } catch (e) {} };

  let mem = { ids: [], visited: [] };           // fallback when storage is blocked
  function load() {
    try {
      const raw = localStorage.getItem(KEY);
      if (raw) {
        const d = JSON.parse(raw);
        if (d && Array.isArray(d.ids)) mem = { ids: d.ids.filter(x => typeof x === "string"), visited: Array.isArray(d.visited) ? d.visited : [] };
      }
    } catch (e) {}
    return mem;
  }
  function save(d) {
    mem = d;
    try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {}
    syncAll();
  }
  const has = (id) => load().ids.includes(id);
  function toggle(id) {
    const d = load(), on = !d.ids.includes(id);
    d.ids = on ? [...d.ids, id] : d.ids.filter(x => x !== id);
    if (!on) d.visited = d.visited.filter(x => x !== id);
    save(d);
    track(on ? "mylist_add" : "mylist_remove", { spot: id });
    return on;
  }

  /* --- Save buttons anywhere on the page: <button data-save="spot-id"> --- */
  function syncButtons(root) {
    (root || document).querySelectorAll("[data-save]:not(.ml-remove)").forEach(b => {
      const on = has(b.dataset.save);
      b.setAttribute("aria-pressed", on ? "true" : "false");
      b.classList.toggle("saved", on);
      b.innerHTML = on ? '<span aria-hidden="true">★</span> Saved to my list' : '<span aria-hidden="true">☆</span> Save to my list';
    });
  }
  function syncPill() {
    const n = load().ids.length;
    let pill = document.getElementById("mylist-pill");
    if (!n || location.pathname.startsWith("/my-list")) { if (pill) pill.remove(); return; }
    if (!pill) {
      pill = document.createElement("a");
      pill.id = "mylist-pill"; pill.className = "mylist-pill"; pill.href = "/my-list/";
      pill.dataset.cta = "mylist_pill";
      document.body.appendChild(pill);
    }
    pill.innerHTML = `<span aria-hidden="true">★</span> My list <b>${n}</b>`;
    pill.setAttribute("aria-label", `My gachapon list, ${n} store${n === 1 ? "" : "s"}`);
  }
  function syncAll() { if (page) page.render(); syncButtons(document); syncPill(); }

  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-save]");
    if (!b) return;
    e.preventDefault();
    const on = toggle(b.dataset.save);
    const live = document.getElementById("mylist-live");
    if (live) live.textContent = on ? "Saved to your list." : "Removed from your list.";
  });

  /* --- The /my-list/ page --- */
  let page = null;
  function setupPage() {
  const root = document.getElementById("mylist-root");
  if (!root || !document.getElementById("mylist-data")) return;
  {
    const SPOTS = JSON.parse(document.getElementById("mylist-data").textContent);
    const BY = Object.fromEntries(SPOTS.map(s => [s.id, s]));
    const CITY_ORDER = [...new Set(SPOTS.map(s => s.city))];
    const params = new URLSearchParams(location.search);
    let shared = (params.get("ids") || "").split(",").map(x => x.trim()).filter(x => BY[x]);
    shared = [...new Set(shared)].slice(0, 60);

    const mapsSearch = (q) => `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(q)}`;
    function routeUrl(stops) {
      // Starts from the traveller's current location; Google allows up to 9 waypoints in a URL.
      const s = stops.slice(0, 10), dest = s[s.length - 1];
      let u = `https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent(dest.maps_query)}`;
      if (s.length > 1) u += `&waypoints=${s.slice(0, -1).map(x => encodeURIComponent(x.maps_query)).join("%7C")}`;
      return u;
    }
    const shareUrl = (ids) => `${location.origin}/my-list/?ids=${ids.map(encodeURIComponent).join(",")}`;

    function sharedBanner(d) {
      const fresh = shared.filter(id => !d.ids.includes(id));
      if (!shared.length || !fresh.length) return "";
      return `<div class="ml-shared" role="region" aria-label="Shared list">
        <p><b>Someone shared a gachapon list with you</b> (${shared.length} store${shared.length === 1 ? "" : "s"}):
        ${shared.map(id => esc(BY[id].name_en)).join(", ")}.</p>
        <button type="button" class="btn-reset" id="ml-import">Add ${fresh.length} to my list</button></div>`;
    }

    function itemHTML(s, visited) {
      return `<li class="ml-item${visited ? " done" : ""}">
        <label class="ml-check"><input type="checkbox" data-visit="${esc(s.id)}"${visited ? " checked" : ""}>
          <span class="sr-only">Mark ${esc(s.name_en)} as visited</span></label>
        <div class="ml-main">
          <a class="ml-name" href="/spots/${esc(s.id)}/">${esc(s.name_en)}</a>
          <span class="ml-ja" lang="ja">${esc(s.name_ja)}</span>
          <span class="ml-meta">${esc(s.district)}${s.machines ? ` · ${s.machines.toLocaleString("en-US")} machines` : ""}${s.hours ? ` · ${esc(s.hours)}` : ""}</span>
          <span class="ml-links"><a href="${esc(mapsSearch(s.maps_query))}" target="_blank" rel="noopener" data-cta="maps" data-spot="${esc(s.id)}">🗺️ Map</a>
          <button type="button" class="ml-remove" data-save="${esc(s.id)}" aria-label="Remove ${esc(s.name_en)} from my list">Remove</button></span>
        </div></li>`;
    }

    function emptyHTML() {
      const top = SPOTS.slice().sort((a, b) => (b.machines || 0) - (a.machines || 0)).slice(0, 6);
      return `<div class="ml-empty"><p><b>Your list is empty.</b> Tap <b>☆ Save to my list</b> on any store to add it here.
        It's a quick way to plan a gachapon crawl before your trip.</p>
        <h2 class="sec-title" style="font-size:18px">Popular places to start</h2>
        <ul class="ml-list">${top.map(s => `<li class="ml-item"><div class="ml-main">
          <a class="ml-name" href="/spots/${esc(s.id)}/">${esc(s.name_en)}</a>
          <span class="ml-meta">${esc(s.city === "Airport" ? s.district : s.district + ", " + s.city)} · ${s.machines.toLocaleString("en-US")} machines</span>
          <span class="ml-links"><button type="button" class="save-btn" data-save="${esc(s.id)}"></button></span></div></li>`).join("")}</ul>
        <p><a class="btn-reset" style="text-decoration:none" href="/">Browse all stores →</a></p></div>`;
    }

    page = {
      render() {
        const d = load();
        const ids = d.ids.filter(id => BY[id]);
        let html = sharedBanner(d);
        if (!ids.length) { root.innerHTML = html + emptyHTML(); bind(); syncButtons(root); return; }
        const done = ids.filter(id => d.visited.includes(id)).length;
        html += `<div class="ml-summary"><span><b>${ids.length}</b> saved · <b>${done}</b> visited</span>
          <span class="ml-actions"><button type="button" class="ml-btn" id="ml-share">🔗 Share list</button>
          <button type="button" class="ml-btn ghost" id="ml-clear">Clear all</button></span></div>
          <p class="ml-note" id="ml-share-note" hidden></p>`;
        CITY_ORDER.forEach(city => {
          const group = ids.map(id => BY[id]).filter(s => s.city === city);
          if (!group.length) return;
          const todo = group.filter(s => !d.visited.includes(s.id));
          const label = city === "Airport" ? "✈️ Airports" : esc(city);
          html += `<section class="ml-city"><div class="ml-city-head"><h2>${label} <small>${group.length}</small></h2>
            ${city !== "Airport" && todo.length ? `<a class="ml-route" href="${esc(routeUrl(todo))}" target="_blank" rel="noopener" data-cta="mylist_route" data-spot="${esc(city)}">🧭 Route in Google Maps${todo.length > 10 ? " (first 10)" : ""}</a>` : ""}</div>
            <ul class="ml-list">${group.map(s => itemHTML(s, d.visited.includes(s.id))).join("")}</ul></section>`;
        });
        root.innerHTML = html;
        bind();
      }
    };

    function bind() {
      const imp = document.getElementById("ml-import");
      if (imp) imp.onclick = () => {
        const d = load();
        d.ids = [...d.ids, ...shared.filter(id => !d.ids.includes(id))];
        track("mylist_import", { count: shared.length });
        shared = []; history.replaceState(null, "", "/my-list/"); save(d);
      };
      const clr = document.getElementById("ml-clear");
      if (clr) clr.onclick = () => { if (confirm("Remove every store from your list?")) save({ ids: [], visited: [] }); };
      const sh = document.getElementById("ml-share");
      if (sh) sh.onclick = async () => {
        const url = shareUrl(load().ids.filter(id => BY[id])), note = document.getElementById("ml-share-note");
        track("mylist_share", {});
        try {
          if (navigator.share) { await navigator.share({ title: "My gachapon list", url }); return; }
        } catch (e) { if (e && e.name === "AbortError") return; }
        let ok = false;
        try { await navigator.clipboard.writeText(url); ok = true; } catch (e) {}
        note.hidden = false;
        note.innerHTML = ok ? "Link copied. Open it on your phone or send it to your travel buddy."
                            : `Copy this link: <input class="ml-url" readonly value="${esc(url)}" onfocus="this.select()">`;
      };
      root.querySelectorAll("[data-visit]").forEach(cb => cb.onchange = () => {
        const d = load(), id = cb.dataset.visit;
        d.visited = cb.checked ? [...new Set([...d.visited, id])] : d.visited.filter(x => x !== id);
        if (cb.checked) track("mylist_visited", { spot: id });
        save(d);
      });
    }
  }

  }

  function init() { setupPage(); syncAll(); }
  window.GFList = { sync: syncButtons, has, toggle };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
