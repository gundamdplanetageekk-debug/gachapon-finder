"""Pinterest auto-publishing: public/pins.xml (RSS) and the 1000x1500 images it uses.

Pinterest reads the feed about once a day and turns each new item into a Pin. PER_DAY new items are released per day,
so the account grows steadily instead of posting everything at once. data/pins.json records when each item was released;
an item keeps its date forever. Images are drawn once with headless Chrome (python3 pins.py) and kept in public/assets/pins/.
"""
import datetime as dt
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from email.utils import format_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATE, IMGS = ROOT / "data/pins.json", ROOT / "public/assets/pins"
PER_DAY, KEEP = 2, 60
JST = dt.timezone(dt.timedelta(hours=9))
e = lambda s: html.escape(str(s), quote=True)
BG = {"city": "#1B1B3A", "guide": "#FF4D6D", "character": "#2A2F8F", "month": "#0E7C7B", "best": "#7A2E8E", "spot": "#1B1B3A"}


def strip(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip()


def catalog(b):
    """Everything worth pinning, as (id, kind, path, title, small facts, description). b is the build module."""
    chars, months, guides, cities, best, spots = [], [], [], [], [], []
    now = b.jst_today().isoformat()[:7]
    for c in b.CHARACTERS:
        items = b.items_for(c, b.RELEASES)
        if len(items) >= b.MIN_ITEMS:
            chars.append((f'character-{c["slug"]}', "character", f'/characters/{c["slug"]}/', f'{c["name"]} gachapon in Japan',
                          ["Prices and release months", "Japanese names to show staff"], c["intro"]))
    for m in sorted(b.release_months()):
        n = sum(r["release"] == m for r in b.RELEASES)
        if m >= now and m <= b.month_after(now) and n >= 20:
            months.append((f"month-{m}", "month", f"/new-releases/{m}/", f"New gachapon in Japan: {b.month_name(m)}",
                           ["Capsule toys listed in English", "Prices, makers and stores"], f"New capsule toys coming to Japan's gachapon machines in {b.month_name(m)}, listed in English with prices and the stores most likely to have them."))
    for g in b.GUIDES:
        guides.append((f'guide-{g["slug"]}', "guide", f'/guides/{g["slug"]}/', g["h1"], ["Free guide for travelers"], g["desc"]))
    for p in b.BEST_PAGES:
        best.append((f'best-{p["slug"]}', "best", f'/best/{p["slug"]}/', p["title"], ["Hours, access and maps"], p["desc"]))
    for k, c in b.CITY.items():
        items = b.by_size([s for s in b.SPOTS if s["city"] == k])
        cities.append((f'city-{c["slug"]}', "city", f'/{c["slug"]}/', f'Where to find gachapon in {c["name"]}' if k != "Airport" else "Gachapon at Japan's airports",
                       ["Store sizes, opening hours", "and how to get there"], f"{c['title']}: {len(items)} capsule toy stores with machine counts, opening hours and how to get there."))
    for s in b.by_size([s for s in b.SPOTS if s["machines"]]):
        spots.append((f'spot-{s["id"]}', "spot", f'/spots/{s["id"]}/', s["name_en"], [s["district"] + ("" if s["city"] == "Airport" else ", " + s["city"]), "Hours, access and tips"], s["highlights"]))
    lanes, out = [chars, guides, cities, best + months, spots], []
    while any(lanes):  # mix the topics so the board does not look repetitive
        for lane in lanes:
            if lane: out.append(lane.pop(0))
    return out


def released(b, today):
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    items = catalog(b)
    ready = [i for i in items if (IMGS / f"{i[0]}.jpg").exists()]
    room = PER_DAY - sum(d == today for d in state.values())
    for i in ready:
        if room <= 0: break
        if i[0] not in state:
            state[i[0]] = today; room -= 1
    STATE.write_text(json.dumps(state, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    by_id = {i[0]: i for i in ready}
    return [(state[k], by_id[k]) for k in sorted((k for k in state if k in by_id), key=lambda k: state[k], reverse=True)][:KEEP]


def write_feed(b):
    site, today = b.SITE, b.jst_today().isoformat()
    xml = ""
    for day, (pid, _kind, path, title, _facts, desc) in released(b, today):
        when = dt.datetime.fromisoformat(day + "T08:00:00").replace(tzinfo=JST)
        img = IMGS / f"{pid}.jpg"
        xml += (f"<item><title>{e(strip(title))}</title><link>{e(site + path)}</link><guid isPermaLink=\"false\">{e(pid)}</guid><pubDate>{format_datetime(when)}</pubDate>"
                f"<description>{e(strip(desc)[:450])}</description>"
                f"<enclosure url=\"{site}/assets/pins/{pid}.jpg\" length=\"{img.stat().st_size}\" type=\"image/jpeg\"/></item>\n")
    (ROOT / "public/pins.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{e(b.NAME)}</title><link>{site}/</link>'
        f"<description>Gachapon stores, characters and new releases in Japan, in English.</description><language>en</language>\n{xml}</channel></rss>\n", encoding="utf-8")


def art(seed):
    cols = ["#FFC93C", "#2EC4B6", "#FF4D6D", "#5B6CFF", "#FF8A3D"]
    toys = ['<path d="M0 -58 13 -22 51 -20 21 3 32 40 0 18 -32 40 -21 3 -51 -20 -13 -22Z" fill="#FFC93C"/>',
            '<path d="M-34 -6 -40 -52 -12 -34q12 -4 24 0L40 -52 34 -6q0 40-34 40t-34-40z" fill="#fff"/><circle cx="-13" cy="-6" r="5" fill="#1B1B3A"/><circle cx="13" cy="-6" r="5" fill="#1B1B3A"/>',
            '<path d="M-44 6q0-48 44-48t44 48z" fill="#FF8A3D"/><rect x="-46" y="6" width="92" height="16" rx="8" fill="#fff"/>',
            '<path d="M0 26C-60 -14-34 -56 0 -30 34 -56 60 -14 0 26z" fill="#FF9DB0"/>']
    out = ""
    for k, (x, y, r, a) in enumerate([(270, 1130, 190, -14), (700, 1070, 230, 12), (470, 1390, 170, 8), (900, 1370, 150, -20), (90, 1420, 150, 18)]):
        c, t = cols[(k + seed) % 5], toys[(k + seed) % 4]
        out += (f'<g transform="translate({x} {y}) rotate({a}) scale({r / 100})"><circle r="100" fill="#fff" opacity=".24"/><g transform="translate(0 -18)">{t}</g>'
                f'<path d="M-100 8a100 100 0 0 0 200 0z" fill="{c}"/><rect x="-106" width="212" height="17" rx="8.5" fill="{c}"/><rect x="-106" width="212" height="17" rx="8.5" fill="#fff" opacity=".35"/>'
                f'<circle r="99" fill="none" stroke="#fff" stroke-width="3" opacity=".6"/><path d="M-76 -28a82 82 0 0 1 44 -46" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".85"/></g>')
    return out


def draw(b, limit=200):
    chrome = next((c for c in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser") if shutil.which(c)), None)
    if not chrome:
        print("! Chrome not found, no new pin images"); return
    IMGS.mkdir(parents=True, exist_ok=True)
    todo = [i for i in catalog(b) if not (IMGS / f"{i[0]}.jpg").exists()][:limit]
    for n, (pid, kind, _p, title, facts, _d) in enumerate(todo):
        size = 104 if len(title) < 34 else 88 if len(title) < 52 else 72
        page = f'''<!DOCTYPE html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Rubik:wght@500;700;800&display=swap" rel="stylesheet">
<style>*{{margin:0;box-sizing:border-box}}body{{width:1000px;height:1500px;overflow:hidden;background:{BG[kind]};color:#fff;font-family:Rubik,"Inter Display",Inter,sans-serif;position:relative}}
svg{{position:absolute;inset:0}}div{{position:absolute;left:72px;right:72px;top:84px}}h1{{font-size:{size}px;line-height:1.08;font-weight:800;letter-spacing:-.02em;text-wrap:balance}}p{{font-size:38px;line-height:1.4;font-weight:500;margin-top:30px}}b{{display:block;font-size:32px;font-weight:700;color:#FFE08A;margin-bottom:26px}}</style>
<svg width="1000" height="1500">{art(sum(map(ord, pid)))}</svg><div><b>gacha.japantravellabs.com</b><h1>{e(title)}</h1><p>{"<br>".join(e(f) for f in facts)}</p></div>'''
        with tempfile.TemporaryDirectory() as tmp:
            src, png = Path(tmp) / "p.html", Path(tmp) / "p.png"
            src.write_text(page, encoding="utf-8")
            subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--window-size=1000,1500", "--virtual-time-budget=2500",
                            f"--screenshot={png}", src.as_uri()], check=True, capture_output=True, timeout=60)
            from PIL import Image
            Image.open(png).convert("RGB").save(IMGS / f"{pid}.jpg", quality=84)
    print("drew", len(todo), "pin images")


if __name__ == "__main__":
    import build
    draw(build)
    write_feed(build)
