#!/usr/bin/env python3
"""Static site generator for Gachapon Finder.

Source of truth:  data/spots.json  +  config.js
Generates:        index.html, spots/<id>/index.html, tokyo|osaka|kyoto|airports/index.html,
                  sitemap.xml, robots.txt, 404.html

Run:  python3 build.py        (needs Node.js only to read config.js; falls back to defaults)
"""
import json, html, os, sys, re, shutil, subprocess, urllib.parse
from guides import GUIDES, SOURCES as GUIDE_SOURCES
from city_plans import CITY_PLANS, DISTRICT_PICK, BEST_INTRO, GUIDES_INTRO
from characters import CHARACTERS, MIN_ITEMS, items_for
from best import PAGES as BEST_PAGES, select as best_select, latest_close
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "public"
SPOTS = json.loads((ROOT / "data/spots.json").read_text(encoding="utf-8"))
_rel = ROOT / "data/releases.json"
RELEASES = json.loads(_rel.read_text(encoding="utf-8"))["items"] if _rel.exists() else []
_ev = ROOT / "data/events.json"
EVENTS = json.loads(_ev.read_text(encoding="utf-8"))["events"] if _ev.exists() else []


def load_config():
    js = "global.window={};require('./public/config.js');process.stdout.write(JSON.stringify(window.CONFIG))"
    try:
        out = subprocess.run(["node", "-e", js], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return json.loads(out)
    except Exception as e:  # noqa
        print("! could not read config.js via node, using defaults:", e)
        return {"SITE_NAME": "Gachapon Spot & Rare Item Finder", "SITE_URL": "https://example.com", "LAST_UPDATED": ""}


C = load_config()
SITE, NAME, UPDATED = C["SITE_URL"].rstrip("/"), C["SITE_NAME"], C.get("LAST_UPDATED", "")
e = lambda s: html.escape(str(s if s is not None else ""), quote=True)

CITY = {
    "Tokyo":   {"slug": "tokyo",    "name": "Tokyo",   "emoji": "🗼", "title": "Best Gachapon Stores in Tokyo"},
    "Osaka":   {"slug": "osaka",    "name": "Osaka",   "emoji": "🏯", "title": "Best Gachapon Stores in Osaka"},
    "Kyoto":   {"slug": "kyoto",    "name": "Kyoto",   "emoji": "⛩️", "title": "Best Gachapon Stores in Kyoto"},
    "Yokohama":  {"slug": "yokohama",  "name": "Yokohama",  "emoji": "⚓", "title": "Best Gachapon Stores in Yokohama"},
    "Nagoya":    {"slug": "nagoya",    "name": "Nagoya",    "emoji": "🏯", "title": "Best Gachapon Stores in Nagoya"},
    "Fukuoka":   {"slug": "fukuoka",   "name": "Fukuoka",   "emoji": "🍜", "title": "Best Gachapon Stores in Fukuoka"},
    "Sapporo":   {"slug": "sapporo",   "name": "Sapporo",   "emoji": "❄️", "title": "Best Gachapon Stores in Sapporo"},
    "Hiroshima": {"slug": "hiroshima", "name": "Hiroshima", "emoji": "🕊️", "title": "Best Gachapon Stores in Hiroshima"},
    "Okinawa":   {"slug": "okinawa",   "name": "Okinawa",   "emoji": "🌺", "title": "Best Gachapon Stores in Okinawa (Naha)"},
    "Kobe":      {"slug": "kobe",      "name": "Kobe",      "emoji": "⛵", "title": "Best Gachapon Stores in Kobe"},
    "Nara":      {"slug": "nara",      "name": "Nara",      "emoji": "🦌", "title": "Best Gachapon Stores in Nara"},
    "Kanazawa":  {"slug": "kanazawa",  "name": "Kanazawa",  "emoji": "🏮", "title": "Best Gachapon Stores in Kanazawa"},
    "Sendai":    {"slug": "sendai",    "name": "Sendai",    "emoji": "🌳", "title": "Best Gachapon Stores in Sendai"},
    "Airport": {"slug": "airports", "name": "Japan's Airports", "emoji": "✈️", "title": "Gachapon at Japan's Airports"},
}
CITY_INTRO = {
    "Tokyo": "Tokyo has the densest cluster of mega capsule toy stores on the planet, including the Guinness-certified world's largest in Ikebukuro. "
             "Akihabara is the place for anime and quirky grown-up gacha, Harajuku and Shibuya lean kawaii and Japan-themed, and Ueno keeps its panda theme.",
    "Osaka": "Osaka rivals Tokyo for sheer machine count. Umeda is home to West Japan's largest store, Nipponbashi's Otaroad is the otaku hub, "
             "and Namba and Shinsaibashi put big stores right on the main tourist routes from Kansai Airport.",
    "Kyoto": "Kyoto has two gachapon areas. The largest stores are in AEON MALL KYOTO, 5 minutes from Kyoto Station. The rest sit around Kawaramachi, the main shopping district, "
             "where you can fit one in between Nishiki Market and dinner in Gion. For a late spin, #C-pla Shijo Kawaramachi is open until 23:00.",
    "Yokohama": "Yokohama, a short train ride from Tokyo, has big Gashapon Department Stores both on the Minato Mirai waterfront and around the west exit of Yokohama Station.",
    "Nagoya": "Nagoya's gacha scene centers on Osu, the city's otaku and street-shopping district, and on downtown Sakae. Look out for Tokai-only local exclusives.",
    "Fukuoka": "Fukuoka packs Kyushu's biggest capsule toy stores into Hakata and Tenjin, many right next to stations and open late. Perfect for a quick spin between ramen stalls.",
    "Sapporo": "Sapporo's big gacha stores cluster around the covered Tanukikoji arcade and Odori Station, so you can visit several without a long walk in the snow. There is also one by Sapporo Station for a last spin before the airport train.",
    "Hiroshima": "Downtown Hiroshima has a late-opening Gashapon Department Store, easy to visit after Peace Memorial Park and an okonomiyaki dinner.",
    "Okinawa": "Naha's capsule toy stores are a short walk from Kokusai-dori and in the Shintoshin mall area, handy on rainy island days.",
    "Kobe": "Kobe's gacha stores cluster in two walkable pockets: the Sannomiya Center Gai arcade and Kobe Marui right by Sannomiya Station, and the Motomachi shopping street on the edge of Nankinmachi (Chinatown), about ten minutes west. "
            "Both areas gained big new stores in 2025 and 2026, including a 1,000-machine Capcom store.",
    "Nara": "Nara has no mega store at its main stations, but a 500-machine shop sits in the Mochiidono arcade between Kintetsu Nara Station and the Naramachi old town, "
            "an easy add-on to a day with the deer. A bigger mall store is one stop west at Yamato-Saidaiji.",
    "Kanazawa": "Kanazawa's gacha stores line the route tourists already take: Forus right at Kanazawa Station, M'za across from Omicho Market, "
                "and a late-opening #C-pla in the Katamachi dining district, all linked by the city's loop buses.",
    "Sendai": "Sendai's biggest capsule toy stores line the covered Clis Road and Ichibancho arcades west of the station, where #C-pla runs three large shops. "
              "Right at Sendai Station, Bandai has stores in PARCO (west exit) and BiVi (east exit), handy before a shinkansen.",
    "Airport": "Japan's major airports have dedicated capsule toy corners, built so travelers can turn leftover yen coins into one last souvenir. "
               "Most are before security, so play before you go through. Kansai Airport also has machines near the gates.",
}
# Neighborhood guides (/tokyo/<slug>/, /osaka/<slug>/). "city" defaults to Tokyo. Facts here must match data/spots.json.
DISTRICTS = {
    "shinjuku": {
        "name": "Shinjuku", "areas": ["Shinjuku"],
        "intro": "Shinjuku's big capsule toy stores sit on the east side of the station: a two-floor #C-pla near Shinjuku-sanchome and two Gachagacha no Mori shops in the Subnade underground mall.",
        "plan": ["Do the two Subnade shops together. They are underground, so they work on rainy days, and they close at 21:00.",
                 "Finish at #C-pla Adhoc Shinjuku, which stays open until 23:00."],
        "late": "#C-pla Adhoc Shinjuku, until 23:00. The two Subnade shops close at 21:00.",
    },
    "akihabara": {
        "name": "Akihabara", "areas": ["Akihabara"],
        "intro": "Akihabara mixes Bandai's latest anime lines next to the station, Animate's capsule floors, and the old-school Gachapon Kaikan with its odd, grown-up picks.",
        "plan": ["Start at Akihabara Gachapon Kaikan near Suehirocho, which closes first (20:00, or 19:00 on Sundays and holidays).",
                 "Walk back toward the station via Animate Akihabara's ANNEX building.",
                 "End at namco Akihabara 4F, one minute from the station and open until 23:00."],
        "late": "The Bandai shops on namco Akihabara 4F, until 23:00.",
    },
    "ikebukuro": {
        "name": "Ikebukuro", "areas": ["Ikebukuro"],
        "intro": "Ikebukuro is Tokyo's heavyweight for machine count: the Guinness-certified Gashapon Department Store in Sunshine City, plus a capsule corner of about 3,000 machines at Yodobashi and about 1,500 machines at gashacoco, both by the station.",
        "plan": ["Head to Sunshine City first for the World Import Mart store and the Alta branch of Gachagacha no Mori. It is about 8 minutes on foot from Ikebukuro Station.",
                 "Spin your last coins at gashacoco or Yodobashi on the station's east side. Both are listed as open until 22:00."],
        "late": "gashacoco and Yodobashi's 5th floor, both until 22:00.",
    },
    "shibuya-harajuku": {
        "name": "Shibuya & Harajuku", "areas": ["Shibuya", "Harajuku"],
        "intro": "Shibuya has four #C-pla stores, led by the three-floor flagship on Center-gai, and two more shops close to the station. Harajuku's #C-pla+ on Takeshita Street is one stop away on the JR Yamanote Line.",
        "plan": ["In Harajuku, spin at #C-pla+ while you walk Takeshita Street. It closes at 21:00.",
                 "In Shibuya, go from Dream Capsule by the Hachiko exit to #C-pla Center-gai, then finish at TOYS SPOT PALO, open until 23:30. If it rains, #C-pla in Tokyu Plaza is indoors beside the station."],
        "late": "TOYS SPOT PALO Shibuya A2, until 23:30.",
        "extra": "Smaller capsule corners listed in Tokyu's Shibuya guide (May 2026): Animate Shibuya (about 250 machines, Shibuya BEAM 3F), Yamada Denki LABI Shibuya (about 260 on 1F and 6F) and Hands Shibuya (about 150).",
    },
    "asakusa-ueno": {
        "name": "Asakusa, Ueno & Tokyo Station", "areas": ["Asakusa", "Ueno", "Tokyo Station"],
        "intro": "On Tokyo's east side you can spin beside Senso-ji temple, pick up panda capsules in Ueno, and use your last coins at Tokyo Station.",
        "plan": ["Visit the two Hanayashiki shops in Asakusa early: they close at 18:00 and hours can change with the weather.",
                 "Continue to Dream Capsule at Ueno Marui, a minute from Ueno Station.",
                 "If you are leaving by shinkansen, stop at Bandai's shop on Tokyo Character Street."],
        "late": "Bandai's Tokyo Station shop (until 20:30) and Dream Capsule Ueno Marui (until 20:00).",
    },
    "namba": {
        "city": "Osaka", "name": "Namba, Dotonbori & Shinsaibashi", "areas": ["Namba", "Dotonbori", "Shinsaibashi", "Nipponbashi"],
        "intro": "Osaka's main sightseeing strip has capsule toys in the Shinsaibashi-suji arcade, on Dotonbori, underground in Namba Walk and in the Nipponbashi otaku quarter.",
        "plan": ["Walk south: start at #C-pla+ in Shinsaibashi, then stop at Gurungurun on Dotonbori.",
                 "Continue to Namba for CAPSULE LAB in Namba Walk (listed as cash only) and #C-pla in Namba CITY.",
                 "Try to reach Gachagacha no Mori in Nipponbashi before 21:00, its listed closing time."],
        "late": "#C-pla+ Osaka Shinsaibashi-suji, listed as open until 23:00.",
    },
    "umeda": {
        "city": "Osaka", "name": "Umeda & Osaka Station", "areas": ["Umeda"],
        "intro": "Around JR Osaka and Umeda stations you will find the huge Chayamachi store, a Gashapon Department Store at HEP FIVE and two Bandai Official Shops.",
        "plan": ["See Gachagacha no Mori Chayamachi and HEP FIVE in the daytime.",
                 "If you are going up the Umeda Sky Building, add the Bandai shop on 3F of the east tower.",
                 "Keep the Bandai shop in the OS Building for last, as it is listed as open until 24:00."],
        "late": "Gashapon Bandai Official Shop Umeda in the OS Building, listed as open until 24:00.",
    },
}
DISTRICT_OF = {(v.get("city", "Tokyo"), a): k for k, v in DISTRICTS.items() for a in v["areas"]}


def district_path(k):
    return f'/{CITY[DISTRICTS[k].get("city", "Tokyo")]["slug"]}/{k}/'
GENRE_LABEL = {"anime": "Anime & Games", "miniature": "Miniatures", "japanese": "Japanese Culture",
               "kawaii": "Kawaii Characters", "animals": "Animals", "premium": "Premium ¥500+"}
GENRE_TEXT = {
    "anime": "anime and game characters, often grouped by series so you can zero in on your fandom",
    "miniature": "impossibly detailed miniatures, from tiny food replicas to mini brand bags and furniture",
    "japanese": "only-in-Japan themes like sushi, ramen, omikuji fortunes and local souvenirs",
    "kawaii": "kawaii character lines such as Sanrio and Chiikawa, plus charms you can clip to a bag",
    "animals": "animal figures and sea creatures, a hit with kids and collectors alike",
    "premium": "premium capsules at ¥500 and up, with larger, higher-quality figures",
}


def nice_date(d):
    import datetime
    try: return datetime.date.fromisoformat(d).strftime("%b %-d, %Y")
    except Exception: return d or ""


def maps_url(q):
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q)


def aff_url(raw):
    """Bake affiliate params at build time (common.js re-applies them at runtime too)."""
    A = C.get("AFFILIATE", {})
    ok = lambda v: v and not re.match(r"^YOUR_|^yourtag|.*X{6,}", v)
    u = urllib.parse.urlparse(raw)
    q = dict(urllib.parse.parse_qsl(u.query))
    if u.netloc.endswith("klook.com") and u.netloc != "affiliate.klook.com" and ok(A.get("KLOOK_AID")):
        return ("https://affiliate.klook.com/redirect?aid=" + urllib.parse.quote(A["KLOOK_AID"])
                + "&k_site=" + urllib.parse.quote(raw, safe=""))
    if u.netloc.endswith("viator.com") and ok(A.get("VIATOR_PID")):
        q.update(pid=A["VIATOR_PID"], medium="link")
        if ok(A.get("VIATOR_MCID")):
            q["mcid"] = A["VIATOR_MCID"]
    return urllib.parse.urlunparse(u._replace(query=urllib.parse.urlencode(q)))


def amazon_url(kind="card"):
    A = C.get("AFFILIATE", {}).get("AMAZON", {})
    q = A.get("PACKING_QUERY" if kind == "packing" else "CARD_QUERY", "japanese gachapon")
    url = f"https://{A.get('DOMAIN', 'www.amazon.com')}/s?k={urllib.parse.quote(q)}"
    tag = A.get("TAG", "")
    if tag and not tag.startswith("yourtag"):
        url += f"&tag={urllib.parse.quote(tag)}"
    return url


def cta_block(s_or_city):
    city = s_or_city if isinstance(s_or_city, str) else s_or_city["city"]
    sid = "" if isinstance(s_or_city, str) else s_or_city["id"]
    A = C["AFFILIATE"]
    tour = A["TOURS"].get(city, A["TOURS"]["Tokyo"])

    def a(kind, cls, label, sub, href, extra=""):
        return (f'<a class="cta {cls}" href="{e(href)}" data-aff="{kind}" data-city="{e(city)}" {extra}target="_blank" '
                f'rel="sponsored noopener" data-cta="{kind}" data-spot="{e(sid)}"><span>{e(label)}<small>{e(sub)}</small></span>'
                f'<span class="arrow" aria-hidden="true">→</span></a>')
    t = a("tour", "", f"{tour['label']} ({tour['provider']})", tour["sub"], aff_url(tour["url"]))
    s = a("esim", "", A["ESIM"]["label"], A["ESIM"]["sub"], aff_url(A["ESIM"]["url"]))
    m = a("amazon", "cta-secondary", "Shop Gachapon Sets", "on Amazon", amazon_url(), 'data-q="card" ')
    if city == "Airport":
        first, second = s.replace('class="cta "', 'class="cta cta-primary"'), t.replace('class="cta "', 'class="cta cta-secondary"')
    else:
        first, second = t.replace('class="cta "', 'class="cta cta-primary"'), s.replace('class="cta "', 'class="cta cta-secondary"')
    return f'<div class="cta-row"><div class="cta-head">Plan your visit</div>{first}<div class="cta-grid">{second}{m}</div></div>'


HEAD_COMMON = """<meta name="google-site-verification" content="b9c7XRA2JWBz0IXNcKzrsfeB9pHUiMDdmmQXeKGnfag" />
<meta name="google-site-verification" content="GGKspQc_b-qxuitV6atRbqbr2g6L4U82djkk15HHZes" />
<meta name="p:domain_verify" content="0b0e863b06a58cd6ec56631e818a3e24"/>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5430601809748856" crossorigin="anonymous"></script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#FF4D6D">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='44' fill='%23CFE8FF'/><path d='M50 16l8 18 19 2-14 13 4 19-17-9-17 9 4-19-14-13 19-2z' fill='%23FFC93C'/><path d='M6 52h88a44 44 0 0 1-88 0z' fill='%23FF4D6D'/><rect x='3' y='47' width='94' height='10' rx='5' fill='%23FF9DB0'/></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<script src="/config.js"></script>"""


SHORT_NAME = "Gachapon Finder"
TITLE_MAX = 62  # search results cut titles at roughly 60 characters


def fit_title(title):
    """Keep the page's own words visible in search results: shorten or drop the site name when the title is long."""
    base = title.removesuffix(f" | {NAME}")
    if base == title or len(title) <= TITLE_MAX:
        return title
    short = f"{base} | {SHORT_NAME}"
    return short if len(short) <= TITLE_MAX else base


def og_image(path):
    """Share image: one per city or section in public/assets/og/, with a general fallback."""
    parts = path.strip("/").split("/")
    key = parts[0]
    if key == "spots" and len(parts) > 1:
        spot = next((s for s in SPOTS if s["id"] == parts[1]), None)
        key = CITY[spot["city"]]["slug"] if spot else ""
    return f'{SITE}/assets/og/{key if key and (OUT / "assets/og" / (key + ".jpg")).exists() else "default"}.jpg'


ADSENSE_TAG = re.compile(r'<script async src="https://pagead2\.googlesyndication\.com[^>]*></script>\n?')


def head_common(noindex):
    """Pages kept out of search repeat other pages, so they carry no AdSense code (owner approved 2026-12-24)."""
    return ADSENSE_TAG.sub("", HEAD_COMMON) if noindex else HEAD_COMMON


def store_indexed(s):
    """Only store pages with real hand-written detail (two or more "sections" in spots.json) go to search engines.
    The rest repeat what the city page already says; they stay reachable from the site with noindex."""
    return len(s.get("sections", [])) >= 2


def head(title, desc, path, jsonld=(), noindex=False):
    title = fit_title(title)
    url = SITE + path
    ld = "".join(f'\n<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{head_common(noindex)}
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(url)}"><link rel="alternate" type="application/rss+xml" title="{e(NAME)}" href="{SITE}/pins.xml">{'<meta name="robots" content="noindex, follow">' if noindex else ''}
<meta property="og:type" content="website"><meta property="og:url" content="{e(url)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:site_name" content="{e(NAME)}"><meta property="og:image" content="{e(og_image(path))}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">{ld}
</head>
<body>"""


def hero(h1, lead="", slim=True):
    return f"""
<header class="hero{' slim' if slim else ''}">
  <div class="wrap">
    <div class="brand"><a href="/"><span class="capsule-logo" aria-hidden="true"></span><span data-site-name>{e(NAME)}</span></a></div>
    <h1>{h1}</h1>
    {f'<p class="lead">{lead}</p>' if lead else ''}
  </div>
</header>"""


def footer():
    return f"""
<footer>
  <div class="wrap">
    <h3>Browse by area</h3>
    <div class="area-links">{''.join(f'<a class="chip" href="/{c["slug"]}/">{c["emoji"]} {e(c["name"])}</a>' for c in CITY.values())}<a class="chip" href="/new-releases/">🆕 New releases</a><a class="chip" href="/characters/sanrio/">🎀 Sanrio</a><a class="chip" href="/characters/pokemon/">⚡ Pokémon</a><a class="chip" href="/characters/gundam/">🤖 Gundam</a><a class="chip" href="/events/">🎪 Events</a><a class="chip" href="/guides/">📖 Gachapon guides</a><a class="chip" href="/best/">🏆 Best of</a><a class="chip" href="/my-list/">★ My list</a></div>
    <h3>Tokyo by neighborhood</h3>
    {district_chips()}
    <h3>Osaka by neighborhood</h3>
    {district_chips("Osaka")}
    <h3>More Japan travel tools</h3>
    <div class="promo" id="promo"></div>
    <div class="fine">
      <p id="disclosure"></p>
      <p>Store info comes from public sources and was last checked on <span id="updated">{e(UPDATED)}</span>. Machine counts are approximate and change often. Check hours and details with each store before you go.</p>
      <p><a href="/about/">About</a> · <a href="/privacy/">Privacy Policy</a> · <a href="/contact/">Contact</a></p>
      <p>© <span id="year"></span> <span data-site-name>{e(NAME)}</span>. Not affiliated with Bandai Namco, #C-pla, Gachagacha no Mori or any store listed.</p>
    </div>
  </div>
</footer>
<script src="/assets/common.js"></script>
<script src="/assets/mylist.js"></script>
<p id="mylist-live" class="sr-only" aria-live="polite"></p>"""


def by_size(lst):
    return sorted(lst, key=lambda s: -(s["machines"] or -1))


def related_links(items):
    out = []
    for r in items:
        n = f'{r["machines"]:,}' if r["machines"] else "—"
        out.append(f'<a href="/spots/{e(r["id"])}/"><span><b>{e(r["name_en"])}</b><small>{e(r["district"])}</small></span>'
                   f'<span class="n">{n}</span></a>')
    return '<div class="related">' + "".join(out) + "</div>"


def write(path, content):
    p = OUT / path.lstrip("/")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- store pages
def spot_page(s):
    city = CITY[s["city"]]
    n = s["machines"]
    n_txt = f"{n:,}" if n else "Varies"
    place = s["district"] if s["city"] == "Airport" else f'{s["district"]}, {s["city"]}'
    where = "" if s["city"] == "Airport" or s["city"].lower() in s["name_en"].lower() else f', {s["city"]}'
    title = f'{s["name_en"]}{where}: {f"{n_txt} Machines, Hours" if n else "Gachapon, Hours"} & Access | {NAME}'
    desc = (f'{s["name_en"]} ({s["name_ja"]}) in {place}: ' + (f"about {n:,} capsule toy machines. " if n else "")
            + "Address, hours, access and tips for visitors, plus nearby gachapon stores.")[:300]
    title = f'{s["seo_title"]} | {NAME}' if s.get("seo_title") else title
    desc = s.get("seo_desc") or desc
    path = f'/spots/{s["id"]}/'

    genres_sentence = ", ".join(GENRE_TEXT[g] for g in s["genres"][:3])
    size_sentence = ("The operator hasn't published a machine count, so check recent photos if you want a very large selection." if not n else
                     "It's one of the biggest capsule toy stores anywhere, so budget at least an hour." if n and n >= 2000 else
                     "With over a thousand machines, plan on 30–60 minutes to see everything." if n and n >= 1000 else
                     "It's big enough for a proper browse but quick to cover in 20–30 minutes." if n and n >= 400 else
                     "It's a quick stop, perfect for spending spare coins.")

    faq = [
        (f'How many gachapon machines does {s["name_en"]} have?', s["machines_note"] + "."),
        (f'Where is {s["name_en"]}?', (s["location"].rstrip(".") + ". ") + (f'Japanese address: {s["address_ja"]}.' if s["address_ja"] else "Search the Japanese name in Google Maps for exact directions.")),
        (f'What are the opening hours of {s["name_en"]}?', (f'{s["hours"]} (as listed; hours can change on holidays).' if s["hours"] else "Hours aren't published in one reliable place; check Google Maps or the store's social account before visiting.")),
        ("Do I need ¥100 coins?", "Most machines take ¥100 coins only. Large specialty stores usually have change machines for ¥1,000 notes, and some offer cashless machines."
            + (" This store has a foreign currency exchanger." if "Foreign currency exchanger" in s["tags"] else "")
            + (" This store has cashless Smart Gashapon machines." if "Cashless machines" in s["tags"] else "")),
    ]

    faq = [tuple(x) for x in s.get("faq_extra", [])] + faq
    # "sections": hand-written, sourced detail for stores people search for by name. {spot:id} becomes a link.
    detail = "".join(f'<h2>{e(x["h"])}</h2>' + re.sub(r"\{spot:([\w-]+)\}", lambda m: f'<a href="/spots/{m.group(1)}/">{e(next(q["name_en"] for q in SPOTS if q["id"] == m.group(1)))}</a>', x["html"]) for x in s.get("sections", []))
    detail = f'<article class="prose">{detail}</article>' if detail else ""

    same = [x for x in by_size(SPOTS) if x["city"] == s["city"] and x["id"] != s["id"]]
    near = [x for x in same if x["district"] == s["district"]] + [x for x in same if x["district"] != s["district"]]

    ld = [
        {"@context": "https://schema.org", "@type": "Store", "name": s["name_en"], "alternateName": s["name_ja"], "url": SITE + path,
         "description": s["highlights"],
         "address": {"@type": "PostalAddress", "streetAddress": s["address_ja"] or s["location"],
                     "addressLocality": s["district"], "addressCountry": "JP"},
         "hasMap": maps_url(s["maps_query"])},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": city["name"], "item": f'{SITE}/{city["slug"]}/'},
            {"@type": "ListItem", "position": 3, "name": s["name_en"], "item": SITE + path}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]

    facts = [("Machines", e(s["machines_note"])), ("Area", f'{e(city["emoji"])} {e(place)}'), ("Location", e(s["location"]))]
    if s["address_ja"]: facts.append(("Address", f'<span lang="ja">{e(s["address_ja"])}</span>'))
    facts.append(("Hours", e(s["hours"] or "Check before visiting")))
    if s["access"]: facts.append(("Access", e(s["access"])))
    facts.append(("Genres", ", ".join(e(GENRE_LABEL[g]) for g in s["genres"])))
    facts.append(("Verified", f'✅ Confirmed open as of {e(nice_date(s["verified"]))}' if s.get("verified") else e(s.get("verified_text") or "⚠️ Not re-confirmed in 2026")))
    status_box = (f'<div class="status-note" role="note"><strong>Heads-up:</strong> {e(s["status_note"])}</div>' if s.get("status_note") else "")
    srcs = s.get("sources") or []
    sources_html = ("<h2>Sources</h2><p>Details on this page were checked against these public sources"
                    + (f' on {e(nice_date(s.get("verified") or s.get("checked")))}' if s.get("verified") or s.get("checked") else "") + ":</p><ul class=\"src-list\">"
                    + "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener nofollow">{e(urllib.parse.urlparse(u).netloc.removeprefix("www."))}</a></li>' for u in srcs)
                    + "</ul>") if srcs else ""

    body = f"""{head(title, desc, path, ld, noindex=not store_indexed(s))}
{hero(e(s["name_en"]), f'<span lang="ja">{e(s["name_ja"])}</span> · {e(place)}')}
<main class="wrap" data-city="{e(s["city"])}">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/{city["slug"]}/">{e(city["name"])}</a> › {e(s["name_en"])}</nav>
  <div data-ad="header"></div>
  {status_box}
  <div class="facts"><dl>{"".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in facts)}</dl></div>
  <div class="spot-actions">
    <a class="map-btn" href="{e(maps_url(s["maps_query"]))}" target="_blank" rel="noopener" data-cta="maps" data-spot="{e(s["id"])}">🗺️ Get directions in Google Maps</a>
    <button type="button" class="save-btn" data-save="{e(s["id"])}" aria-pressed="false"><span aria-hidden="true">☆</span> Save to my list</button>
  </div>

  <article class="prose">
    <h2>Why visit</h2>
    <p>{e(s["highlights"])}</p>
    {"" if store_indexed(s) else f"<p>Expect {e(genres_sentence)}. {e(size_sentence)}</p>"}
    <div class="tags">{"".join(f'<span class="tag">{e(t)}</span>' for t in s["tags"])}</div>
  </article>

  {detail}

  <div class="cta-box">{cta_block(s)}</div>

  <article class="prose">
    <h2>Tips for your visit</h2>
    <ul>
      <li>{"Bring ¥100 coins. Break a note at a shop on the way if you can." if s["city"] == "Airport" else "Bring ¥100 coins, or break a ¥1,000 note at the store's change machine."}</li>
      <li>Open capsules away from the machines and drop the empties in the recycling box.</li>
      <li>{"Airport corners are perfect for using up leftover coins, so empty your pockets before you fly." if s["city"] == "Airport" else "Weekday mornings mean fuller machines and shorter lines."}</li>
      <li>Keep fragile figures in their capsules and pack them in your carry-on. <a href="{e(amazon_url("packing"))}" data-aff="amazon" data-q="packing" data-cta="amazon_packing" target="_blank" rel="sponsored noopener">Storage cases on Amazon</a></li>
    </ul>

    <h2>Map</h2>
    <iframe class="map-embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Map of {e(s["name_en"])}"
      src="https://www.google.com/maps?q={e(urllib.parse.quote(s["maps_query"]))}&output=embed"></iframe>

    <h2>FAQ</h2>
    {"".join(f"<details><summary>{e(q)}</summary><div class='guide-body'><p>{e(a)}</p></div></details>" for q, a in faq)}

    {sources_html}

    <h2>More gachapon {"at Japan's airports" if s["city"] == "Airport" else "in " + e(s["city"])}</h2>
  </article>
  {related_links(near[:4])}
  <p><a class="detail-link" style="margin-left:0" href="/{city["slug"]}/">See all {e(city["name"])} stores →</a></p>
  {district_link(s)}
  {('<h2 class="sec-title">Featured in</h2>' + best_links(spot_id=s["id"])) if best_links(spot_id=s["id"]) else ""}
  {guides_box(SPOT_GUIDES)}
  <p class="updated-note">Last checked {e(s.get("verified") or s.get("checked") or UPDATED)}. Machine counts and hours change. Confirm with the store before a special trip.</p>
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>"""
    write(path + "index.html", body)


# ---------------------------------------------------------------- Tokyo neighborhood pages
def district_link(s):
    k = DISTRICT_OF.get((s["city"], s["district"]))
    if not k:
        return ""
    return f'<p><a class="detail-link" style="margin-left:0" href="{district_path(k)}">Gachapon in {e(DISTRICTS[k]["name"])}: neighborhood guide →</a></p>'


def district_chips(city="Tokyo", current=""):
    return '<div class="area-links">' + "".join(
        f'<a class="chip" href="{district_path(k)}">{e(v["name"])}</a>' for k, v in DISTRICTS.items()
        if v.get("city", "Tokyo") == city and k != current) + "</div>"


def store_card(i, s, key):
    return f"""
    <article class="card"><div class="card-body">
      <span class="badge b-{e(key)}">#{i + 1} · {e(s["district"])}</span>
      <h2><a href="/spots/{e(s["id"])}/" style="text-decoration:none">{e(s["name_en"])}</a></h2>
      <p class="ja" lang="ja">{e(s["name_ja"])}</p>
      <p class="meter-note" style="margin-top:6px">{e(s["machines_note"])}</p>
      <p class="meter-note">🕒 {e(s["hours"] or "Check before visiting")}</p>
      <p class="desc">{e(s["highlights"])}</p>
      <div class="spot-actions"><a class="detail-link" style="margin:0" href="/spots/{e(s["id"])}/">Hours, address & tips →</a>
      <button type="button" class="save-btn" data-save="{e(s["id"])}" aria-pressed="false"><span aria-hidden="true">☆</span> Save to my list</button></div>
    </div></article>"""


def district_page(k):
    d = DISTRICTS[k]
    city = d.get("city", "Tokyo")
    c = CITY[city]
    items = by_size([s for s in SPOTS if s["city"] == city and s["district"] in d["areas"]])
    path = district_path(k)
    h1 = f'Gachapon in {d["name"]}'
    title = f'{h1}: {len(items)} Capsule Toy Stores ({UPDATED[:4]}) | {NAME}'
    desc = f'Where to find gachapon in {d["name"]}, {city}: {len(items)} capsule toy stores with machine counts, opening hours, access and a suggested order to visit.'
    top = items[0]
    faq = [
        (f'Which is the biggest gachapon store in {d["name"]}?', f'Of the stores listed here, {top["name_en"]} has the highest published count. {top["machines_note"]}.'),
        (f'Which gachapon store in {d["name"]} is open latest?', d["late"]),
        (f'Do I need cash for gachapon in {d["name"]}?', "Yes, bring cash. Most machines take ¥100 coins, and cashless machines are only available at some stores."),
    ]
    ld = [
        {"@context": "https://schema.org", "@type": "ItemList", "name": h1, "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": f'{SITE}/spots/{s["id"]}/', "name": s["name_en"]} for i, s in enumerate(items)]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": c["name"], "item": f'{SITE}/{c["slug"]}/'},
            {"@type": "ListItem", "position": 3, "name": d["name"], "item": SITE + path}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]
    write(path + "index.html", f"""{head(title, desc, path, ld)}
{hero(e(h1), e(d["intro"]))}
<main class="wrap" data-city="{e(city)}">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/{c["slug"]}/">{e(c["name"])}</a> › {e(d["name"])}</nav>
  <div data-ad="header"></div>
  <article class="prose">
    <h2>Suggested order</h2>
    <ol>{"".join(f"<li>{e(x)}</li>" for x in d["plan"])}</ol>
  </article>
  {plan_html(DISTRICT_PICK[k], "Which shop for what")}
  {compare_table(items, d["name"])}
  <h2 class="sec-title">Store by store</h2>
  <div class="list">{"".join(store_card(i, s, city) for i, s in enumerate(items))}</div>
  <article class="prose">
    {f'<p>{e(d["extra"])}</p>' if d.get("extra") else ""}
    <h2>FAQ</h2>
    {"".join(f"<details><summary>{e(q)}</summary><div class='guide-body'><p>{e(a)}</p></div></details>" for q, a in faq)}
    <h2>Other {e(c["name"])} neighborhoods</h2>
  </article>
  {district_chips(city, k)}
  <p><a class="detail-link" style="margin-left:0" href="/{c["slug"]}/">All {e(c["name"])} stores →</a></p>
  <div class="cta-box">{cta_block(city)}</div>
  {guides_box(SPOT_GUIDES)}
  <p class="updated-note">Machine counts and hours change. Each store page lists its sources and check date.</p>
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>""")


def city_events(key):
    live = [(s, v) for s, v in events_visible() if s != "ended" and v["city"] == key]
    if not live:
        return ""
    items = "".join(f'<a href="/events/{e(v["id"])}/"><span><b>{e(v["name"])}</b><small>{e(event_dates(v))}</small></span>'
                    f'<span class="n">{"ON NOW" if s == "ongoing" else "SOON"}</span></a>' for s, v in live)
    return f'<h2 class="sec-title">🎪 Gachapon events in {e(CITY[key]["name"])}</h2><div class="related">{items}</div>'


# ---------------------------------------------------------------- area pages
def plan_html(pairs, h2):
    return f'<article class="prose"><h2>{e(h2)}</h2>' + "".join(f"<h3>{e(a)}</h3><p>{e(b)}</p>" for a, b in pairs) + "</article>" if pairs else ""


def compare_table(items, name):
    if len(items) < 2:
        return ""
    area = len({s["district"] for s in items}) > 1
    rows = "".join(f'<tr><td><a href="/spots/{e(s["id"])}/">{e(s["name_en"])}</a></td>{"<td>" + e(s["district"]) + "</td>" if area else ""}<td>{format(s["machines"], ",") if s["machines"] else "Not published"}</td><td>{e(s["hours"] or "Not published")}</td></tr>' for s in items)
    return f'<article class="prose"><h2>{e(name)} stores compared</h2><div style="overflow-x:auto"><table><thead><tr><th>Store</th>{"<th>Area</th>" if area else ""}<th>Machines (approx.)</th><th>Hours</th></tr></thead><tbody>{rows}</tbody></table></div></article>'


def area_page(key):
    c = CITY[key]
    items = by_size([s for s in SPOTS if s["city"] == key])
    path = f'/{c["slug"]}/'
    title = f'{c["title"]}: {len(items)} Shops ({UPDATED[:4]}) | {NAME}'
    desc = f'{len(items)} big gachapon (capsule toy) stores in {c["name"]}, ranked by machine count, with hours, access and tips.'
    ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": c["title"], "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f'{SITE}/spots/{s["id"]}/', "name": s["name_en"]} for i, s in enumerate(items)]}]
    rows = "".join(f"""
    <article class="card"><div class="card-body">
      <span class="badge b-{e(key)}">#{i + 1} · {e(s["district"])}</span>
      <h2><a href="/spots/{e(s["id"])}/" style="text-decoration:none">{e(s["name_en"])}</a></h2>
      <p class="ja" lang="ja">{e(s["name_ja"])}</p>
      <p class="meter-note" style="margin-top:6px">{e(s["machines_note"])}</p>
      <p class="desc">{e(s["highlights"])}</p>
      <div class="spot-actions"><a class="detail-link" style="margin:0" href="/spots/{e(s["id"])}/">Hours, address & tips →</a>
      <button type="button" class="save-btn" data-save="{e(s["id"])}" aria-pressed="false"><span aria-hidden="true">☆</span> Save to my list</button></div>
    </div></article>""" for i, s in enumerate(items))
    body = f"""{head(title, desc, path, ld)}
{hero(f'{c["emoji"]} {e(c["title"])}', e(CITY_INTRO[key]))}
<main class="wrap" data-city="{e(key)}">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › {e(c["name"])}</nav>
  <div data-ad="header"></div>
  {('<h2 class="sec-title">Browse by neighborhood</h2>' + district_chips(key)) if key in ("Tokyo", "Osaka") else ""}
  {plan_html(CITY_PLANS[key], "Which airport and when" if key == "Airport" else f'How to plan it in {c["name"]}')}
  {compare_table(items, "Airport" if key == "Airport" else c["name"])}
  <h2 class="sec-title">Store by store</h2>
  <div class="list">{rows}</div>
  <div class="cta-box">{cta_block(key)}</div>
  {city_events(key)}
  <p>Looking across cities? See <a href="/best/">stores by need</a>: biggest, latest, closest to a station.</p>
  <p style="margin-top:20px"><a class="btn-reset" style="text-decoration:none" href="/?area={e(key)}">Search & filter all stores →</a></p>
  {guides_box(SPOT_GUIDES)}
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>"""
    write(path + "index.html", body)


# ---------------------------------------------------------------- top page
def index_page():
    path = "/"
    title = f"{NAME} — Japan's Biggest Capsule Toy Stores"
    desc = ("Find Japan's biggest gachapon (capsule toy) stores in Tokyo, Osaka, Kyoto, Yokohama, Nagoya, Fukuoka, Sapporo, Hiroshima, Okinawa, Kobe, Nara, Kanazawa, Sendai and major airports. "
            "Machine counts, top genres, coin tips, packing advice and Google Maps links.")
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE + "/"}]
    all_links = "".join(f'<li><a href="/spots/{e(s["id"])}/">{e(s["name_en"])}</a> <small>({e(s["district"])})</small></li>'
                        for s in by_size(SPOTS))
    body = f"""{head(title, desc, path, ld)}
{hero("Find Japan's best gachapon stores — fast.", "Mega capsule toy shops in Tokyo, Osaka, Kyoto, Fukuoka, Sapporo, Nagoya and more, with machine counts, top genres and one-tap directions.", slim=False)}
<main class="wrap">
  <div class="search-box">
    <label for="q" class="sr-only">Search stores</label>
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
    <input id="q" type="search" placeholder="Try “Akihabara”, “anime”, “miniature”…" autocomplete="off" enterkeyhint="search">
  </div>
  <div data-ad="header"></div>
  <div class="filters">
    <div class="filter-label" id="areaLabel">Area</div>
    <div class="chips" id="areaChips" role="group" aria-labelledby="areaLabel"></div>
    <div class="filter-label" id="genreLabel">Genre</div>
    <div class="chips" id="genreChips" role="group" aria-labelledby="genreLabel"></div>
  </div>
  <div class="toolbar">
    <span id="count" aria-live="polite"></span>
    <label><span class="sr-only">Sort</span>
      <select id="sort"><option value="size">Most machines</option><option value="az">Name A–Z</option></select></label>
  </div>
  <div class="list" id="list"></div>

  <section class="guide" id="guide" aria-labelledby="guideTitle">
    <h2 class="sec-title" id="guideTitle">Gacha 101 for travelers</h2>
    <p class="sec-sub">Quick tips so your first spin goes smoothly.</p>
    <details open><summary><span class="emoji">🪙</span> Coins & change machines</summary><div class="guide-body"><ul>
      <li>Most machines take <b>¥100 coins only</b>. Prices usually run ¥300–¥500; premium capsules can cost more.</li>
      <li>Big stores have <b>change machines (両替機)</b> that turn ¥1,000 notes into ¥100 coins. Some take only ¥1,000 notes, so carry a few.</li>
      <li>Some stores offer <b>cashless machines</b> (QR pay or IC cards like Suica/PASMO). Look for the touchscreen units.</li>
      <li>Don't use change machines just to break cash for other shopping — they're for customers.</li></ul>
      <div class="phrase"><b>Ryōgaeki wa doko desu ka?</b>Where is the change machine? (両替機はどこですか？)</div></div></details>
    <details><summary><span class="emoji">🙇</span> Gacha manners</summary><div class="guide-body"><ul>
      <li>Step aside to open capsules so others can reach the machines.</li>
      <li>Drop empty capsules in the <b>recycling boxes</b> — never leave them on top of machines.</li>
      <li>If a machine jams or eats your coin, don't shake it. Find staff or call the number on the machine.</li>
      <li>Doing a big run on one machine? Let people waiting behind you take a turn now and then.</li>
      <li>Many shops ban photos of other customers. Snap the machines and your haul, not people.</li></ul></div></details>
    <details><summary><span class="emoji">🧳</span> Packing your haul for the flight</summary><div class="guide-body"><ul>
      <li>Keep fragile miniatures <b>inside their capsules</b>. The capsule is free bubble armor.</li>
      <li>Group small parts in zip bags and keep the paper insert (it shows the full set).</li>
      <li>Put delicate figures in your <b>carry-on</b>, padded with socks or a scarf.</li>
      <li>Buying a lot? A hard-shell case or a small foldable bin keeps everything crush-free.</li></ul>
      <a class="inline-cta" href="{e(amazon_url("packing"))}" data-aff="amazon" data-q="packing" data-cta="amazon_packing" target="_blank" rel="sponsored noopener">Shop storage cases & display boxes on Amazon →</a></div></details>
    <details><summary><span class="emoji">🔍</span> How to hunt rare items</summary><div class="guide-body"><ul>
      <li>New series drop all the time. Large stores restock almost daily, so check the "NEW" corners first.</li>
      <li>Bandai stores (Gashapon Department Store) let you <b>check stock online</b> before you go.</li>
      <li>Weekday mornings mean fuller machines and shorter lines.</li>
      <li>Want a specific design? Ask staff whether a machine was restocked recently. Fuller machines don't change your odds, but they mean more of the set is still inside.</li>
      <li>Missed one? Secondhand shops in Akihabara and Nipponbashi often sell single pieces.</li></ul></div></details>
    <p style="margin-top:14px"><a class="detail-link" style="margin-left:0" href="/guides/">Read the full gachapon guides →</a></p>
  </section>
  <section class="guide" aria-labelledby="guidesTitle">
    <h2 class="sec-title" id="guidesTitle">Gachapon guides</h2>
    <p class="sec-sub">Everything first-timers ask, answered properly.</p>
    {guide_links([g["slug"] for g in GUIDES])}
  </section>

  <section class="guide" aria-labelledby="bestTitle">
    <h2 class="sec-title" id="bestTitle">🏆 Pick by what you need</h2>
    <p class="sec-sub">Biggest, open late, near the station and more.</p>
    {best_links()}
  </section>
{events_teaser()}
{releases_teaser()}
  <section class="guide" aria-labelledby="allTitle">
    <h2 class="sec-title" id="allTitle">All store guides</h2>
    <ul class="prose">{all_links}</ul>
  </section>
  <div data-ad="footer"></div>
</main>
{footer()}
<script type="application/json" id="spots-data">{json.dumps([{k: v for k, v in x.items() if k not in ("sources", "status_note")} for x in SPOTS], ensure_ascii=False).replace("</", "<\\/")}</script>
<script src="/assets/app.js"></script>
</body>
</html>"""
    write("/index.html", body)



# ---------------------------------------------------------------- new releases (from gacha-navi)
def release_months():
    return sorted({r["release"] for r in RELEASES if r.get("release")}, reverse=True)


def month_name(ym):
    import datetime as _dt
    try:
        return _dt.date(int(ym[:4]), int(ym[5:7]), 1).strftime("%B %Y")
    except Exception:
        return ym


def month_after(ym):
    y, m = int(ym[:4]), int(ym[5:7])
    return f"{y + m // 12}-{m % 12 + 1:02d}"


def where_to_find(r):
    if r["maker"] == "Bandai":
        ids = ["ikebukuro-gashapon-dept", "akiba-gashapon-dept", "umeda-hepfive", "kyoto-edion-gashapon"]
        lead = "Bandai's newest releases often arrive first at Gashapon Department Stores:"
    else:
        ids = ["shibuya-cpla", "ikebukuro-gachamori", "umeda-gachamori", "kyoto-cpla-teramachi"]
        lead = "Your best bet is a big multi-brand store:"
    by_id = {x["id"]: x for x in SPOTS}
    links = ", ".join(f'<a href="/spots/{i}/">{e(by_id[i]["name_en"])}</a>' for i in ids if i in by_id)
    return f"{lead} {links}."


JA_LABEL = {"その他メーカー": "Other maker", "その他": "Other", "食品サンプル": "Food replicas", "other makers": "Other maker"}


def release_card(r):
    meta = [e(JA_LABEL.get(r["maker"], r["maker"])), e(JA_LABEL.get(r["genre"], r["genre"]))]
    if r.get("price"): meta.append(f'¥{r["price"]} per spin')
    if r.get("kinds"): meta.append(f'{r["kinds"]} designs')
    lineup = f'<p class="meter-note">Lineup: {e(", ".join(r["lineup"]))}</p>' if r.get("lineup") else ""
    src = (f' <a href="{e(r["source_url"])}" target="_blank" rel="nofollow noopener" style="color:var(--muted)">Source (Japanese)</a>'
           if r.get("source_url") else "")
    return f"""
    <article class="card" id="{e(r["id"])}"><div class="card-body">
      <span class="badge b-Tokyo">🆕 {e(r["release_label"])}</span>
      <h2>{e(r["name"])}</h2>
      <p class="ja" lang="ja">{e(r["name_ja"])}</p>
      <p class="meter-note" style="margin-top:6px">{" · ".join(meta)}</p>
      <p class="desc">{e(r["description"].replace("その他 capsule", "capsule").replace(" from その他メーカー", ""))}</p>
      {lineup}
      <p class="meter-note">📍 {where_to_find(r)}{src}</p>
    </div></article>"""


def releases_teaser():
    if not RELEASES:
        return ""
    now = jst_today().isoformat()[:7]
    # what is in machines this month, led by characters visitors search for
    known = [r["id"] for c in CHARACTERS for r in items_for(c, RELEASES)[:1] if r["release"] == now] + [r["id"] for c in CHARACTERS for r in items_for(c, RELEASES) if r["release"] == now]
    top = ([next(r for r in RELEASES if r["id"] == i) for i in dict.fromkeys(known)] or RELEASES)[:5]
    items = "".join(f'<a href="/new-releases/{r["release"]}/#{e(r["id"])}"><span><b>{e(r["name"])}</b><small>{e(JA_LABEL.get(r["maker"], r["maker"]))} · {e(r["release_label"])}</small></span>'
                    f'<span class="n">{"¥" + str(r["price"]) if r.get("price") else "NEW"}</span></a>' for r in top)
    return f"""
  <section class="guide" aria-labelledby="newTitle">
    <h2 class="sec-title" id="newTitle">🆕 New gachapon releases</h2>
    <p class="sec-sub">In machines this month. Updated daily.</p>
    <div class="related">{items}</div>
    <p><a class="detail-link" style="margin-left:0" href="/new-releases/">See all new releases →</a></p>
    <h3>By character or series</h3>
    {character_links()}
  </section>"""


def character_links(current=""):
    shown = [(c, len(items_for(c, RELEASES))) for c in CHARACTERS]
    return '<div class="area-links">' + "".join(f'<a class="chip" href="/characters/{c["slug"]}/">{c["emoji"]} {e(c["name"])} ({n})</a>'
                                                for c, n in shown if n >= MIN_ITEMS and c["slug"] != current) + "</div>"


def characters_pages():
    now = jst_today().isoformat()[:7]
    for c in CHARACTERS:
        items = sorted(items_for(c, RELEASES), key=lambda r: ((r["release"] or "9999") < now, r["release"] or "9999", r["name"]))
        path, n, name = f'/characters/{c["slug"]}/', len(items), c["name"]
        out_now = [r for r in items if (r["release"] or "9999") <= now]
        title = f"{name} Gachapon in Japan: {n} New Capsule Toys ({now[:4]}) | {NAME}"
        desc = f"{n} current and upcoming {name} gachapon in Japan, with prices, release months, Japanese names to show staff and the stores most likely to have them."
        prices = sorted({r["price"] for r in items if r.get("price")})
        price_txt = (f"¥{prices[0]:,}" if len(prices) == 1 else f"¥{prices[0]:,} to ¥{prices[-1]:,}") + " a spin" if prices else ""
        ask = f'{c.get("ask", c["ja"])}のガチャはありますか？'
        rows = "".join(f'<tr><td><a href="#{e(r["id"])}">{e(r["name"])}</a></td><td>{e(r["release_label"])}</td><td>{"¥" + format(r["price"], ",") if r.get("price") else "–"}</td></tr>' for r in items)
        faq = [(f"How much is {name} gachapon?", f"The {name} capsule toys listed here with a published price cost {price_txt}. Some makers have not announced a price yet." if price_txt else "Makers have not announced prices for these yet. Most new capsule toys in Japan cost ¥300 to ¥500 a spin."),
               (f"Where can I find {name} gachapon in Japan?", "Start with the largest stores, because no shop stocks every series. Machines are refilled and swapped often, so there is no guarantee that a series is still there.")]
        ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": f"{name} gachapon in Japan", "itemListElement": [
                  {"@type": "ListItem", "position": i + 1, "name": r["name"]} for i, r in enumerate(items)]},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "New releases", "item": SITE + "/new-releases/"},
                  {"@type": "ListItem", "position": 3, "name": name, "item": SITE + path}]}]
        write(path + "index.html", f"""{head(title, desc, path, ld, noindex=True)}
{hero(e(f"{name} gachapon in Japan"), e(c["intro"]))}
<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/new-releases/">New releases</a> › {e(name)}</nav>
  <div data-ad="header"></div>
  <article class="prose">
    <h2>{n} releases at a glance</h2>
    <p>{len(out_now)} of these {"is" if len(out_now) == 1 else "are"} due out by the end of {e(month_name(now))}. The rest are announced for later months.</p>
    <table class="info releases"><thead><tr><th>Capsule toy</th><th>Release</th><th>Price</th></tr></thead><tbody>{rows}</tbody></table>
    <h2>Ask staff in Japanese</h2>
  </article>
  <div class="phrase"><b lang="ja">{e(ask)}</b>“Do you have any {e(name)} gachapon?” For one exact series, show its Japanese name from the list below.</div>
  <div class="list">{"".join(release_card(r) for r in items)}</div>
  <article class="prose">
    <h2>FAQ</h2>
    {"".join(f"<details><summary>{e(q)}</summary><div class='guide-body'><p>{e(a)}</p></div></details>" for q, a in faq)}
    <h2>More characters</h2>
  </article>
  {character_links(c["slug"])}
  <div class="cta-box">{cta_block("Tokyo")}</div>
  {guides_box(SPOT_GUIDES)}
  <p class="updated-note">Release info comes from manufacturers' announcements via <a href="https://gacha-navi.pages.dev/">Gacha Navi</a> and is refreshed daily. Dates and prices can change. This site is not affiliated with the rights holders.</p>
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>""")


def releases_pages():
    if not RELEASES:
        return
    months = release_months()
    month_nav = '<div class="area-links">' + "".join(
        f'<a class="chip" href="/new-releases/{m}/">{e(month_name(m))}</a>' for m in months) + "</div>"
    tip = ('<div class="phrase"><b>How to use this list</b>Capsule toys sell out fast, and each store stocks different series. '
           'Screenshot the Japanese name and show it to staff, or check the stores below.</div>')

    def page(path, title, desc, h1, lead, items, crumbs):
        ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": h1, "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": r["name"]} for i, r in enumerate(items)]}]
        body = f"""{head(title, desc, path, ld, noindex=path != '/new-releases/')}
{hero(e(h1), e(lead))}
<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb">{crumbs}</nav>
  <div data-ad="header"></div>
  {month_nav}
  <h2 class="sec-title">By character or series</h2>
  {character_links()}
  {tip}
  <div class="list">{"".join(release_card(r) for r in items)}</div>
  <div class="cta-box">{cta_block("Tokyo")}</div>
  <p class="updated-note">Release info comes from manufacturers' announcements via <a href="https://gacha-navi.pages.dev/">Gacha Navi</a> and is refreshed daily. Dates and prices can change.</p>
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>"""
        write(path + "index.html", body)

    now = jst_today().isoformat()[:7]
    known = {r["id"] for c in CHARACTERS for r in items_for(c, RELEASES)}
    current = sorted((r for r in RELEASES if r["release"] == now), key=lambda r: r["id"] not in known)  # famous characters first
    coming = sorted((r for r in RELEASES if (r["release"] or "") > now), key=lambda r: r["release"])
    hub_items = (current[:50] + coming[:30]) or RELEASES[:60]
    page("/new-releases/", f"New Gachapon Releases in Japan (Updated Daily) | {NAME}",
         f"The newest capsule toys in Japan's gachapon machines: {len(RELEASES)} recent and upcoming releases in English, with prices and where to find them.",
         "New gachapon releases in Japan", f"{len(current)} capsule toys are out in {month_name(now)}, and {len(coming)} more are on the way. Here are the latest. Pick a month or a character to see the full lists.",
         hub_items, '<a href="/">Home</a> › New releases')
    for m in months:
        items = [r for r in RELEASES if r["release"] == m]
        mn = month_name(m)
        page(f"/new-releases/{m}/", f"New Gachapon in {mn}: {len(items)} Capsule Toy Releases | {NAME}",
             f"Every new gachapon (capsule toy) release for {mn} in Japan, with prices, lineups and where to find them.",
             f"New gachapon in {mn}", f"{len(items)} capsule toy releases for {mn}, with prices, lineups and the stores most likely to have them.",
             items, f'<a href="/">Home</a> › <a href="/new-releases/">New releases</a> › {e(mn)}')



# ---------------------------------------------------------------- events (data/events.json)
EVENT_KEEP_DAYS = 120


def jst_today():
    import datetime as _dt
    return (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(hours=9)).date()


def event_state(ev):
    import datetime as _dt
    t = jst_today()
    st, en = _dt.date.fromisoformat(ev["start"]), _dt.date.fromisoformat(ev["end"])
    if t < st: return "upcoming"
    if t <= en: return "ongoing"
    return "ended"


def events_visible():
    import datetime as _dt
    t = jst_today()
    out = []
    for ev in EVENTS:
        stt = event_state(ev)
        if stt == "ended" and (t - _dt.date.fromisoformat(ev["end"])).days > EVENT_KEEP_DAYS:
            continue
        out.append((stt, ev))
    order = {"ongoing": 0, "upcoming": 1, "ended": 2}
    out.sort(key=lambda x: (order[x[0]], x[1]["start"] if x[0] != "ended" else "", ""))
    ended = sorted([x for x in out if x[0] == "ended"], key=lambda x: x[1]["end"], reverse=True)
    return [x for x in out if x[0] != "ended"] + ended


def event_dates(ev):
    a, b = nice_date(ev["start"]), nice_date(ev["end"])
    return a if ev["start"] == ev["end"] else f"{a} – {b}"


def event_badge(stt):
    label = {"ongoing": "🔴 On now", "upcoming": "📅 Coming up", "ended": "Ended"}[stt]
    return f'<span class="badge b-{"Osaka" if stt == "ongoing" else "Tokyo" if stt == "upcoming" else "Airport"}">{label}</span>'


def event_card(stt, ev):
    price = ev.get("price_short") or ("Free entry" if ev.get("free") else "Paid")
    return f"""
    <article class="card" id="{e(ev["id"])}"><div class="card-body">
      {event_badge(stt)} <span class="badge b-{e(ev["city"])}">{e(ev["city"])}</span>
      <h2><a href="/events/{e(ev["id"])}/">{e(ev["name"])}</a></h2>
      <p class="ja" lang="ja">{e(ev["name_ja"])}</p>
      <p class="meter-note" style="margin-top:6px">📅 {e(event_dates(ev))} · 📍 {e(ev["venue"])} · 🎟 {price}</p>
      <p class="desc">{e(ev["summary"])}</p>
      <p><a class="detail-link" style="margin-left:0" href="/events/{e(ev["id"])}/">Dates, tickets &amp; how to get there →</a></p>
    </div></article>"""


def events_teaser():
    live = [(s, v) for s, v in events_visible() if s != "ended"]
    if not live:
        return ""
    items = "".join(f'<a href="/events/{e(v["id"])}/"><span><b>{e(v["name"])}</b><small>{e(event_dates(v))} · {e(v["city"])}</small></span>'
                    f'<span class="n">{"ON NOW" if s == "ongoing" else "SOON"}</span></a>' for s, v in live[:3])
    return f"""
  <section class="guide" aria-labelledby="evTitle">
    <h2 class="sec-title" id="evTitle">🎪 Gachapon events in Japan</h2>
    <p class="sec-sub">Exhibitions and pop-ups worth planning a trip around.</p>
    <div class="related">{items}</div>
    <p><a class="detail-link" style="margin-left:0" href="/events/">See all events →</a></p>
  </section>"""


def event_ld(ev):
    return {"@context": "https://schema.org", "@type": "Event", "name": ev["name"], "alternateName": ev["name_ja"],
            "startDate": ev["start"], "endDate": ev["end"],
            "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
            "location": {"@type": "Place", "name": ev["venue"], "address": ev["address_en"]},
            "description": ev["summary"], "url": SITE + f"/events/{ev['id']}/"}


def events_pages():
    vis = events_visible()
    if not vis:
        return
    live = [x for x in vis if x[0] != "ended"]
    ended = [x for x in vis if x[0] == "ended"]
    spots_by_city = {}
    for s in by_size(SPOTS):
        spots_by_city.setdefault(s["city"], []).append(s)

    sections = ""
    if live:
        sections += '<h2 class="sec-title">Happening now &amp; coming up</h2><div class="list">' + "".join(event_card(s, v) for s, v in live) + "</div>"
    else:
        sections += '<div class="phrase"><b>No events announced right now</b>New exhibitions are added as soon as they are announced. Check back soon.</div>'
    if ended:
        sections += '<h2 class="sec-title" style="margin-top:28px">Recently ended</h2><div class="related">' + "".join(
            f'<a href="/events/{e(v["id"])}/"><span><b>{e(v["name"])}</b><small>{e(event_dates(v))} · {e(v["city"])}</small></span><span class="n">ENDED</span></a>'
            for s, v in ended) + "</div>"
    title = f"Gachapon Events in Japan: Exhibitions &amp; Pop-ups | {NAME}".replace("&amp;", "&")
    desc = "Current and upcoming gachapon (capsule toy) exhibitions and events in Japan, with dates, venues, ticket prices and how to get there."
    ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": "Gachapon events in Japan",
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": v["name"]} for i, (s, v) in enumerate(live)]}]
    write("/events/index.html", f"""{head(title, desc, "/events/", ld)}
{hero("Gachapon events in Japan", "Capsule toy exhibitions and special events, with dates, tickets and how to get there.")}
<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › Events</nav>
  <div data-ad="header"></div>
  {sections}
  <div class="cta-box">{cta_block("Tokyo")}</div>
  <p class="updated-note">Event details come from the organizers' announcements and are checked weekly. Dates, prices and hours can change, so confirm on the official page before you go.</p>
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>""")

    for stt, ev in vis:
        city = ev["city"]
        near = spots_by_city.get(city, [])[:4]
        notice = ('<div class="phrase"><b>This event has ended</b>See the <a href="/events/">events page</a> for what is on now.</div>'
                  if stt == "ended" else "")
        hl = "".join(f"<li>{e(x)}</li>" for x in ev.get("highlights", []))
        rows = [("Dates", event_dates(ev)), ("Hours", ev["hours"]), ("Venue", f'{ev["venue"]} ({ev["venue_ja"]})'),
                ("Getting there", ev["access"]), ("Admission", ev["price"])]
        info = "".join(f"<tr><th>{e(a)}</th><td>{e(b)}</td></tr>" for a, b in rows)
        extra = "".join(f"<p>{e(ev[k])}</p>" for k in ("background", "tip") if ev.get(k))
        maps = maps_url(f'{ev["venue"]} {ev["address_en"]}')
        near_html = (f'<h2 class="sec-title" style="margin-top:28px">Gachapon stores in {e(city)}</h2>{related_links(near)}' if near else "")
        t2 = f'{ev["name"]} ({ev["start"][:4]}): Dates, Tickets & Access | {NAME}'
        d2 = f'{ev["name"]} ({ev["name_ja"]}) runs {event_dates(ev)} at {ev["venue"]}. Hours, ticket prices and how to get there.'
        write(f'/events/{ev["id"]}/index.html', f"""{head(t2, d2, f'/events/{ev["id"]}/', [event_ld(ev)], noindex=True)}
{hero(e(ev["name"]), e(ev["name_ja"]))}
<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/events/">Events</a> › {e(ev["name"])}</nav>
  <div data-ad="header"></div>
  {notice}
  <p>{event_badge(stt)} <span class="badge b-{e(city)}">{e(city)}</span></p>
  <p class="desc">{e(ev["summary"])}</p>
  <ul>{hl}</ul>
  <table class="info">{info}</table>
  {extra}
  <p><a class="detail-link" style="margin-left:0" href="{e(maps)}" target="_blank" rel="noopener">Open venue in Google Maps →</a>
  · <a class="detail-link" href="{e(ev["source_url"])}" target="_blank" rel="nofollow noopener">Official page (Japanese)</a></p>
  <div class="cta-box">{cta_block(city)}</div>
  {near_html}
  <p class="updated-note">Last checked {e(nice_date(ev["last_verified"]))}. Details can change, so confirm on the official page before you go.</p>
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>""")

# ---------------------------------------------------------------- traveler-intent lists (best.py)
BEST = [(p, best_select(p, SPOTS)) for p in BEST_PAGES]


def best_links(current="", spot_id=""):
    items = [(p, lst) for p, lst in BEST if p["slug"] != current and (not spot_id or any(s["id"] == spot_id for s, _ in lst))]
    if not items:
        return ""
    return '<div class="related">' + "".join(
        f'<a href="/best/{p["slug"]}/"><span><b>{e(p["emoji"])} {e(p["h1"])}</b><small>{e(p["lead"])}</small></span><span class="n">→</span></a>'
        for p, _ in items) + "</div>"


def best_card(i, s, why):
    return f"""
    <article class="card"><div class="card-body">
      <span class="badge b-{e(s["city"])}">#{i + 1} · {e(s["district"] if s["city"] == "Airport" or s["district"] == s["city"] else s["district"] + ", " + s["city"])}</span>
      <h2><a href="/spots/{e(s["id"])}/" style="text-decoration:none">{e(s["name_en"])}</a></h2>
      <p class="ja" lang="ja">{e(s["name_ja"])}</p>
      <p class="desc">{e(why)}</p>
      {"" if why.startswith("Listed hours") else f'<p class="meter-note">🕒 {e(s["hours"] or "Check before visiting")}</p>'}
      <div class="spot-actions"><a class="detail-link" style="margin:0" href="/spots/{e(s["id"])}/">Hours, address & tips →</a>
      <button type="button" class="save-btn" data-save="{e(s["id"])}" aria-pressed="false"><span aria-hidden="true">☆</span> Save to my list</button></div>
    </div></article>"""


def best_pages():
    for p, lst in BEST:
        path = f'/best/{p["slug"]}/'
        ld = [
            {"@context": "https://schema.org", "@type": "ItemList", "name": p["h1"], "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": f'{SITE}/spots/{s["id"]}/', "name": s["name_en"]} for i, (s, _) in enumerate(lst)]},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Best of", "item": SITE + "/best/"},
                {"@type": "ListItem", "position": 3, "name": p["h1"], "item": SITE + path}]},
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}]
        if p.get("rule") == "late":  # group by city, keeping CITY order
            cards = ""
            for key, c in CITY.items():
                group = [x for x in lst if x[0]["city"] == key]
                if group:
                    cards += (f'<h2 class="sec-title">{c["emoji"]} {e(c["name"])}</h2><div class="list">'
                              + "".join(best_card(i, s, w) for i, (s, w) in enumerate(group)) + "</div>")
        else:
            cards = '<div class="list">' + "".join(best_card(i, s, w) for i, (s, w) in enumerate(lst)) + "</div>"
        intro = "".join(f"<p>{expand_links(e(t))}</p>" for t in p["intro"])
        write(path + "index.html", f"""{head(f'{p["title"]} | {NAME}', p["desc"], path, ld)}
{hero(f'{e(p["emoji"])} {e(p["h1"])}', e(p["lead"]))}
<main class="wrap" data-city="Tokyo">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/best/">Best of</a> › {e(p["h1"])}</nav>
  <div data-ad="header"></div>
  <article class="prose">{intro}</article>
  {cards}
  <article class="prose">
    <h2>FAQ</h2>
    {"".join(f"<details><summary>{e(q)}</summary><div class='guide-body'><p>{e(a)}</p></div></details>" for q, a in p["faq"])}
    <h2>More lists</h2>
  </article>
  {best_links(p["slug"])}
  <div class="cta-box">{cta_block("Tokyo")}</div>
  {guides_box(SPOT_GUIDES)}
  <p class="updated-note">Compiled from our store pages, which list their sources and check dates. Hours and counts change, so confirm before you go.</p>
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>""")
    title = f"Best Gachapon Stores in Japan by Traveler Need | {NAME}"
    desc = "Pick a capsule toy store by what you need: the biggest, open late, near a train station, for anime fans or for a rainy day."
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Best gachapon stores by need", "url": SITE + "/best/", "description": desc}]
    city_rows = ""
    for k, c in CITY.items():
        if k == "Airport":
            continue
        its = by_size([x for x in SPOTS if x["city"] == k])
        big = its[0]
        late = max(its, key=lambda x: latest_close(x["hours"]) or 0)
        lt = latest_close(late["hours"])
        link = lambda x: f'<a href="/spots/{e(x["id"])}/">{e(x["name_en"])}</a>'
        city_rows += (f'<tr><td><a href="/{c["slug"]}/">{e(c["name"])}</a></td><td>{len(its)}</td><td>{link(big)}, about {big["machines"]:,}</td>'
                      f'<td>{link(late)}, until {lt // 60}:{lt % 60:02d}{"" if all(latest_close(x["hours"]) for x in its) else "*"}</td></tr>')
    write("/best/index.html", f"""{head(title, desc, "/best/", ld)}
{hero("🏆 Pick your gachapon store", "The biggest, the latest-opening, the closest to your train, and more.")}
<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › Best of</nav>
  <div data-ad="header"></div>
  {plan_html(BEST_INTRO, "How to choose")}
  <h2 class="sec-title">Lists by need</h2>
  {best_links()}
  <article class="prose"><h2>The biggest and the latest in each city</h2>
  <p>Counts are the published figures and are approximate. Hours can change, most often around New Year. An asterisk means at least one store in that city does not publish its hours, so another may close later.</p>
  <div style="overflow-x:auto"><table><thead><tr><th>City</th><th>Stores listed</th><th>Biggest</th><th>Open latest</th></tr></thead><tbody>{city_rows}</tbody></table></div></article>
  <div class="area-links">{''.join(f'<a class="chip" href="/{c["slug"]}/">{c["emoji"]} {e(c["name"])}</a>' for c in CITY.values())}</div>
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>""")


# ---------------------------------------------------------------- evergreen guides (guides.py)
GUIDE_BY = {g["slug"]: g for g in GUIDES}
SPOT_BY = {s["id"]: s for s in SPOTS}
SPOT_GUIDES = ["how-to-use-gachapon", "gachapon-prices", "cashless-gachapon", "secret-rare-gachapon"]


def guide_links(slugs):
    return '<div class="related">' + "".join(
        f'<a href="/guides/{g["slug"]}/"><span><b>{e(g["emoji"])} {e(g["h1"][0].upper() + g["h1"][1:])}</b><small>{e(g["lead"])}</small></span>'
        f'<span class="n">→</span></a>' for g in (GUIDE_BY[x] for x in slugs)) + "</div>"


def guides_box(slugs):
    return f'<section class="prose"><h2>Gachapon guides</h2></section>{guide_links(slugs)}<p><a class="detail-link" style="margin-left:0" href="/guides/">All guides →</a></p>'


def expand_links(body):
    def rep(m):
        kind, key = m.group(1), m.group(2)
        if kind == "spot":
            sp = SPOT_BY[key]  # KeyError = typo in guides.py, fail the build loudly
            return f'<a href="/spots/{e(key)}/">{e(sp["name_en"])}</a>'
        if kind == "guide":
            return f'<a href="/guides/{e(key)}/">{e(GUIDE_BY[key]["h1"][0].upper() + GUIDE_BY[key]["h1"][1:])}</a>'
        if kind == "area":
            c = next(c for c in CITY.values() if c["slug"] == key)
            return f'<a href="/{e(key)}/">{e(c["title"].replace("Best ", "the best ").replace("Gachapon at", "gachapon at"))}</a>'
        raise KeyError(m.group(0))
    body = body.replace("{newreleases}", '<a href="/new-releases/">new releases page</a>')
    return re.sub(r"\{(spot|guide|area):([a-z0-9-]+)\}", rep, body)


def guide_page(g):
    path = f'/guides/{g["slug"]}/'
    title = f'{g["title"]} | {NAME}'
    crumbs_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/guides/"},
        {"@type": "ListItem", "position": 3, "name": g["h1"], "item": SITE + path}]}
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"],
           "mainEntityOfPage": SITE + path, "dateModified": UPDATED, "inLanguage": "en",
           "author": {"@type": "Organization", "name": NAME}, "publisher": {"@type": "Organization", "name": NAME}},
          crumbs_ld,
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}]
    h1 = g["h1"][0].upper() + g["h1"][1:]
    body = f"""{head(title, g["desc"], path, ld)}
{hero(f'{e(g["emoji"])} {e(h1)}', e(g["lead"]))}
<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/guides/">Guides</a> › {e(h1)}</nav>
  <div data-ad="header"></div>
  <article class="prose guide-article">
    {expand_links(g["body"])}
    <h2>FAQ</h2>
    {"".join(f"<details><summary>{e(q)}</summary><div class='guide-body'><p>{e(a)}</p></div></details>" for q, a in g["faq"])}
  </article>
  <div class="cta-box">{cta_block("Tokyo")}</div>
  <section class="prose"><h2>Keep reading</h2></section>
  {guide_links(g["related"])}
  <section class="prose"><h2>Find a store</h2></section>
  <div class="area-links">{''.join(f'<a class="chip" href="/{c["slug"]}/">{c["emoji"]} {e(c["name"])}</a>' for c in CITY.values())}</div>
  <p class="updated-note">Last checked {e(UPDATED)}. Prices, payment options and store details change; confirm on site.
  Background sources: {", ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in GUIDE_SOURCES)}.</p>
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>"""
    write(path + "index.html", body)


def guides_hub():
    path = "/guides/"
    title = f"Gachapon Guides for Travelers: How It Works, Prices, Tips | {NAME}"
    desc = "Everything first-time visitors ask about Japan's capsule toys: how gachapon machines work, prices, cashless payment, secret items, store chains, souvenirs and etiquette."
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Gachapon guides", "url": SITE + path, "description": desc,
           "hasPart": [{"@type": "Article", "headline": g["title"], "url": f'{SITE}/guides/{g["slug"]}/'} for g in GUIDES]}]
    body = f"""{head(title, desc, path, ld)}
{hero("📖 Gachapon guides for travelers", "How the machines work, what they cost, how to pay without coins, and how to hunt secret items.")}
<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › Guides</nav>
  <div data-ad="header"></div>
  {plan_html(GUIDES_INTRO, "Where to start")}
  <h2 class="sec-title">All guides</h2>
  {guide_links([g["slug"] for g in GUIDES])}
  <section class="prose"><h2>Ready to spin?</h2><p>Find the biggest capsule toy stores near you:</p></section>
  <div class="area-links">{''.join(f'<a class="chip" href="/{c["slug"]}/">{c["emoji"]} {e(c["name"])}</a>' for c in CITY.values())}</div>
  <div data-ad="footer"></div>
</main>
{footer()}
</body>
</html>"""
    write(path + "index.html", body)


def mylist_page():
    keep = ("id", "name_en", "name_ja", "city", "district", "machines", "hours", "maps_query")
    data = json.dumps([{k: s.get(k) for k in keep} for s in SPOTS], ensure_ascii=False).replace("</", "<\\/")
    body = f"""{head("My Gachapon List: Plan Your Capsule Toy Crawl | " + NAME,
                 "Save the gachapon stores you want to visit in Japan, tick them off as you go, open a walking route in Google Maps and share the list.",
                 "/my-list/", noindex=True)}
{hero("★ My gachapon list", "Save stores you want to visit, tick them off as you go, and open a route in Google Maps.")}
<main class="wrap" data-city="Tokyo">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › My list</nav>
  <div id="mylist-root" class="mylist"><p>Loading your list…</p></div>
  <noscript><p>Your list needs JavaScript turned on.</p></noscript>
  <p class="updated-note">Your list is saved in this browser on this device only. Nothing is sent to us. Use <b>Share list</b> to move it to another phone or send it to a friend.</p>
  <div data-ad="footer"></div>
</main>
{footer()}
<script type="application/json" id="mylist-data">{data}</script>
</body>
</html>"""
    write("/my-list/index.html", body)


def guides_pages():
    for g in GUIDES:
        for r in g["related"]:
            assert r in GUIDE_BY, r
        guide_page(g)
    guides_hub()



AD_POLICY = """<h2>Advertising (Google AdSense)</h2>
<p>We use Google AdSense to show ads on this site. Google, as a third-party vendor, uses cookies and similar technologies to serve ads based on your prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this site and/or other sites on the internet.</p>
<p>You can opt out of personalized advertising in <a href="https://adssettings.google.com" rel="noopener">Google Ads Settings</a>, or opt out of some third-party vendors' use of cookies for personalized advertising at <a href="https://www.aboutads.info" rel="noopener">aboutads.info</a>. To learn how Google uses data when you use our site, see <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses information from sites or apps that use our services</a>. Where the law requires it (for example in the EEA, UK and Switzerland), we use a consent message provided through Google's consent tools before ads are personalized.</p>"""

LEGAL = {
 "about": ("About", "About Gachapon Finder: an independent English guide to gachapon (capsule toy) stores in Japan.", """
<p>Gachapon Finder is an independent, free English-language guide to gachapon (capsule toy) stores in Japan: where the biggest machine halls are, how to find them, and how to enjoy them as a visitor. It is part of the Japan Travel Lab network, which also includes <a href="https://stays.japantravellabs.com/">Tattoo-Friendly Stays &amp; Saunas Japan</a>, <a href="https://onsen.japantravellabs.com/">Inked Onsen Japan</a> and <a href="https://hakubacompass.com/">Hakuba Snow Compass</a>.</p>
<h2>What we list, and what we leave out</h2>
<p>We look for stores with a few hundred machines or more that a visitor can reach without a car. Smaller corners are included only at airports and major stations, where they are useful before a trip home. Two or three machines outside a supermarket do not make the list, and neither does a store we cannot confirm is still open. When a store closes, we remove it from the lists.</p>
<h2>How we research</h2>
<p>We start with the store's or the chain's own page for the address, hours and size. When the operator publishes no figure, we use a dated news report or local source and say so next to the number. Each store page names its sources and the date we last checked them.</p>
<p>Machine counts need care. Some companies count machines, others count product lines, and many figures date from opening day. We keep the original wording instead of turning everything into one number. We use automated tools to collect new-release announcements and to help translate them. We are not affiliated with any store or manufacturer listed.</p>
<h2>How the site is funded</h2>
<p>Some links are affiliate links (for example to Klook, Agoda or Amazon); if you book or buy through them we may earn a commission at no extra cost to you. We may also show ads through Google AdSense.</p>
<p>Spotted a mistake or a closed store? <a href="/contact/">Let us know</a>.</p>"""),
 "privacy": ("Privacy Policy", "Privacy policy for Gachapon Finder: data, cookies, Google AdSense advertising and affiliate links.", """
<p>Last updated: 3 December 2026</p>
<h2>What we collect</h2>
<p>We do not have user accounts and do not ask for personal information. Our hosting provider (Cloudflare) processes standard technical data such as IP address and browser type to deliver and protect the site. Your saved "My list" stays in your own browser and is never sent to us.</p>
<h2>Third-party services</h2>
<p>Pages load fonts from Google Fonts, which receives your IP address when the page loads.</p>
""" + AD_POLICY + """
<h2>Affiliate links</h2>
<p>Some links are affiliate links (for example Klook, Agoda and Amazon). If you book or buy through them we may earn a commission at no extra cost to you. Our partners may set their own cookies; their privacy policies apply on their sites. As an Amazon Associate we may earn from qualifying purchases.</p>
<h2>Children</h2>
<p>This site is not directed at children under 13 and we do not knowingly collect their data.</p>
<h2>Contact</h2>
<p>Questions about this policy: see our <a href="/contact/">contact page</a>.</p>"""),
 "contact": ("Contact", "Contact Gachapon Finder to report a closed store, a wrong detail or a partnership question.", """
<p>Found a closed store, a wrong address or a new machine hall we should add? Please tell us the store name and what to change.</p>
<p>Email: <a id="mail" href="#">(enable JavaScript to see the address)</a></p>
<p>We read every message but may not be able to reply to all of them.</p>
<script>(function(){var a=['contact.hakubasnow','gmail.com'].join('@');var l=document.getElementById('mail');l.href='mailto:'+a;l.textContent=a;})();</script>"""),
}


def legal_pages():
    for slug, (t, d, inner) in LEGAL.items():
        write(f"/{slug}/index.html", f"""{head(t + " | " + NAME, d, f"/{slug}/")}
{hero(t)}
<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › {t}</nav>
  <article class="prose">{inner}</article>
</main>
{footer()}
</body>
</html>""")



def page_dates(pages, store):
    """Real "last changed" date per URL for the sitemap. The date moves only when the page text changes,
    not on every rebuild (Google ignores <lastmod> when it is always today). pages: {url: html}."""
    import hashlib
    from datetime import datetime, timedelta, timezone
    today = datetime.now(timezone(timedelta(hours=9))).date().isoformat()
    try:
        with open(store, encoding="utf-8") as fh: old = json.load(fh)
    except (OSError, ValueError):
        old = {}
    new = {}
    for url, h in pages.items():
        main = re.search(r"<main.*</main>", h, re.S)
        text = re.sub(r"<script.*?</script>|<[^>]+>", " ", main[0] if main else h, flags=re.S)
        text = re.sub(r"\d{4}-\d\d-\d\d|(January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4}", "", text)
        digest = hashlib.sha1(" ".join(text.split()).encode()).hexdigest()[:12]
        prev = old.get(url, {})
        new[url] = {"hash": digest, "date": prev["date"] if prev.get("hash") == digest else today}
    with open(store, "w", encoding="utf-8") as fh: json.dump(new, fh, indent=1, sort_keys=True)
    return {u: v["date"] for u, v in new.items()}


def extras():
    urls = (["/"] + [f'/{c["slug"]}/' for c in CITY.values()] + [district_path(k) for k in DISTRICTS] + [f'/spots/{s["id"]}/' for s in SPOTS if store_indexed(s)]
            + ["/best/"] + [f'/best/{p["slug"]}/' for p in BEST_PAGES] + ["/guides/"] + [f'/guides/{g["slug"]}/' for g in GUIDES] + [f"/{k}/" for k in LEGAL]
            + (["/new-releases/"] if RELEASES else [])
            + (["/events/"] if events_visible() else []))
    dates = page_dates({u: (OUT / u.strip("/") / "index.html").read_text(encoding="utf-8") for u in urls}, ROOT / "data/lastmod.json")
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{e(SITE + u)}</loc><lastmod>{dates[u]}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    write("/ads.txt", "google.com, pub-5430601809748856, DIRECT, f08c47fec0942fa0\n")
    legal_pages()
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write("/404.html", f"""{head("Page not found | " + NAME, "Page not found.", "/404.html", noindex=True)}
{hero("Oops — this capsule was empty.", '<a href="/" style="color:#fff">Back to all gachapon stores →</a>')}
{footer()}
</body></html>""")
    return len(urls)


if __name__ == "__main__":
    shutil.rmtree(OUT / "spots", ignore_errors=True)
    shutil.rmtree(OUT / "new-releases", ignore_errors=True)
    shutil.rmtree(OUT / "events", ignore_errors=True)
    shutil.rmtree(OUT / "characters", ignore_errors=True)
    shutil.rmtree(OUT / "guides", ignore_errors=True)
    shutil.rmtree(OUT / "best", ignore_errors=True)
    guides_pages()
    best_pages()
    releases_pages()
    characters_pages()
    events_pages()
    for s in SPOTS:
        spot_page(s)
    for k in CITY:
        area_page(k)
    for k in DISTRICTS:
        district_page(k)
    index_page()
    mylist_page()
    print(f"Built {extras()} pages for {SITE}")
    import pins
    pins.write_feed(sys.modules[__name__])
