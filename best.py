"""Traveler-intent store lists (/best/...). Every fact comes from data/spots.json;
keep "why" lines consistent with the store data. Stores whose status is unconfirmed are never listed."""
import re

LATE_FROM = 22 * 60


def latest_close(hours):
    """Latest closing time (minutes) found in an hours string, or None."""
    times = [int(h) * 60 + int(m) for h, m in re.findall(r"–\s*(\d{1,2}):(\d{2})", hours or "")]
    return max(times) if times else None


# Each page: either "rule" (computed from the data) or "picks" [(spot id, why)].
PAGES = [
    {
        "slug": "biggest-gachapon-stores",
        "emoji": "🏆",
        "h1": "Biggest gachapon stores in Japan",
        "title": "Biggest Gachapon Stores in Japan, Ranked by Published Count",
        "desc": "The largest capsule toy stores in Japan on our list, ranked by published machine or capsule-line counts, with hours and how each figure was reported.",
        "lead": "The 15 largest capsule toy stores we list, ranked by the counts that operators and local sources have published.",
        "intro": [
            "Read the note under each store before comparing. Some companies count machines, while #C-pla often publishes \"capsule lines\", and some figures date from a store's opening. Treat the order as a guide, not an exact measurement.",
        ],
        "rule": "biggest",
        "faq": [
            ("What is the biggest gachapon store in Japan?", "Gashapon Department Store Ikebukuro Main Store has the highest count on our list, about 3,220 machines. It set a Guinness World Record in 2021 with more than 3,000."),
            ("How long should I spend in a mega gachapon store?", "For a store with 2,000 or more machines, budget at least an hour. With about 1,000, 30 to 60 minutes is usually enough to look around."),
        ],
    },
    {
        "slug": "late-night-gachapon",
        "emoji": "🌙",
        "h1": "Late-night gachapon in Japan",
        "title": "Late-Night Gachapon in Japan: Stores Open Until 22:00 or Later",
        "desc": "Capsule toy stores in Japan listed as open until 22:00 or later, by city, for a spin after dinner or a late arrival.",
        "lead": "Stores listed as open until 22:00 or later on at least some days, grouped by city.",
        "intro": [
            "Good for jet-lagged first evenings and after-dinner walks. Hours are as listed by each store's sources and can change on holidays, including the New Year period, so check before making a special trip.",
        ],
        "rule": "late",
        "faq": [
            ("Are any gachapon stores open until midnight?", "Yes. Gashapon Bandai Official Shop Umeda in Osaka is listed as open until 24:00 every day."),
            ("Are gachapon stores open over New Year in Japan?", "Many shops follow the hours of the building they are in, and those change around December 31 to January 3. Check the building's official notice before you go."),
        ],
    },
    {
        "slug": "station-gachapon",
        "emoji": "🚉",
        "h1": "Gachapon near major train stations",
        "title": "Gachapon Near Japan's Major Train Stations (Tokyo, Osaka, Kyoto & more)",
        "desc": "Capsule toy stores in, beside or a few minutes from major Japanese train stations: an easy last spin before your train.",
        "lead": "Stores in, beside or a few minutes from the stations travelers actually use.",
        "intro": [
            "Short on time? These stores are close to a major station. Walking times depend on which exit you use, and big stations are easy to get lost in, so leave a margin before a reserved train.",
        ],
        "picks": [
            ("tokyo-station-bandai-official", "On Tokyo Character Street on the Yaesu side, outside the ticket gates."),
            ("akiba-gashapon-dept", "About 1 minute from JR Akihabara Station, open until 23:00."),
            ("ueno-dream-capsule", "Inside Ueno Marui, next to JR Ueno Station."),
            ("shibuya-dreamcapsule-magnet", "Just outside Shibuya Station's Hachiko exit. Cash only."),
            ("ikebukuro-gashacoco", "About 2 minutes from Ikebukuro Station's East Exit."),
            ("ikebukuro-yodobashi", "In Yodobashi Camera at Ikebukuro Station's East Exit."),
            ("yokohama-vivre-gashapon", "On Yokohama Station's west side, with a Bandai official shop on the same floor."),
            ("kyoto-aeonmall-gashapon", "About 5 minutes from Kyoto Station's Hachijo Exit, the shinkansen side."),
            ("kyoto-edion-gashapon", "Direct access from Exit 2 of Hankyu Kyoto-kawaramachi Station."),
            ("umeda-bandai-official", "About 5 minutes from JR Osaka Station and open until 24:00."),
            ("namba-cpla", "In Namba CITY at Nankai Namba Station, handy for the train to Kansai Airport."),
            ("kobe-sannomiya-cpla-marui", "Kobe Marui, next to JR Sannomiya Station."),
            ("kanazawa-forus-gashapon", "About 1 minute from JR Kanazawa Station."),
            ("sapporo-tokyu-gashapon", "In the Tokyu department store, 2 to 3 minutes from Sapporo Station."),
            ("sendai-station-gashapon-bivi", "Steps from Sendai Station's east exit."),
            ("sendai-parco-gashapon-official", "Sendai PARCO, next to the station's west exit."),
            ("fukuoka-busterminal-gashapon", "Hakata Bus Terminal, next to JR Hakata Station."),
            ("fukuoka-cpla-hakata-sta", "By the subway ticket gates at Hakata Station."),
        ],
        "faq": [
            ("Can I buy gachapon before catching the shinkansen?", "Yes. Stores on this list are at or near Tokyo, Ueno, Kyoto, Sendai, Kanazawa and Hakata stations, among others."),
            ("Do station gachapon stores take IC cards?", "Do not count on it. Most machines take ¥100 coins, so carry some cash."),
        ],
    },
    {
        "slug": "anime-gachapon",
        "emoji": "✨",
        "h1": "Best gachapon stores for anime and game fans",
        "title": "Best Gachapon Stores in Japan for Anime & Game Fans",
        "desc": "Where anime and game fans should spin in Japan: Bandai flagships, Akihabara and Nipponbashi stores, and Capcom's capsule shop in Kobe.",
        "lead": "Bandai flagships, otaku-district favorites and a Capcom capsule store.",
        "intro": [
            "No store can promise a particular series: capsule toys sell out and machines change constantly. These are good places to start, and the {newreleases} shows what is coming out.",
        ],
        "picks": [
            ("ikebukuro-gashapon-dept", "The largest store we list, with anime lines grouped by series."),
            ("akiba-gashapon-dept", "Bandai stores on namco Akihabara's 4F, with showcases of new lines."),
            ("akiba-animate-capsule", "A capsule toy space on two floors of the anime goods chain Animate."),
            ("akiba-gachapon-kaikan", "An Akihabara long-runner with quirky picks for grown-ups. The owner speaks English."),
            ("nipponbashi-gachamori", "In Osaka's otaku district, strong on anime, game characters and miniatures."),
            ("umeda-hepfive", "Bandai's Kansai showcase with premium anime figures."),
            ("kobe-nankinmachi-capsule-lab", "Capcom's own capsule shop: look for Monster Hunter and Street Fighter lines. Coins only."),
            ("fukuoka-canalcity-gashapon", "A large Bandai store and official shop in Canal City Hakata."),
        ],
        "faq": [
            ("Where is the best place in Tokyo for anime gachapon?", "Akihabara for variety within a short walk, or Ikebukuro for the largest single store."),
            ("Can I choose which character I get?", "Normally no: each spin is random. Secondhand hobby shops often sell single pieces if you want one specific design."),
        ],
    },
    {
        "slug": "rainy-day-gachapon",
        "emoji": "☔",
        "h1": "Rainy-day gachapon spots",
        "title": "Rainy-Day Gachapon in Japan: Underground Malls & Covered Arcades",
        "desc": "Capsule toy stores in underground malls, covered shopping arcades and with direct station access, for wet or snowy days in Japan.",
        "lead": "Underground malls, covered arcades and station-linked stores for wet or snowy days.",
        "intro": [
            "Covered does not always mean you stay dry from your hotel to the door, so check the route. Arcade stores are easy to combine with lunch or shopping under the same roof.",
        ],
        "picks": [
            ("shinjuku-gachamori", "In the Subnade underground mall in Shinjuku."),
            ("shinjuku-gachamori-east", "The second Subnade shop, so you can visit both without going outside."),
            ("shinsaibashi-cpla", "In the Shinsaibashi-suji shopping arcade."),
            ("namba-walk-capsule-lab", "In the Namba Walk underground mall. Cash only."),
            ("kyoto-edion-gashapon", "Direct access from Hankyu Kyoto-kawaramachi Station."),
            ("kyoto-cpla-zest-oike", "In the Zest Oike underground mall, joined to the subway. Closes at 20:00."),
            ("kobe-sannomiya-cpla-centergai", "On the covered Sannomiya Center Gai arcade."),
            ("kobe-motomachi-gachamori", "In the covered Motomachi shopping arcade."),
            ("nara-naramachi-pon", "In the Mochiidono arcade. Closes at 18:00."),
            ("sapporo-cpla-tanukikoji2", "In the covered Tanukikoji arcade, useful on snowy days."),
            ("sapporo-cpla-tanukikoji4", "Also on Tanukikoji, two blocks along."),
            ("sapporo-gachamori-moyuk", "In the basement of moyuk SAPPORO, by the arcade. Open until 22:00."),
            ("sendai-cpla-chuodori3", "On the covered Ichibancho arcade. Hours are not published, so check first."),
            ("sendai-cpla-chuodori", "On the covered Clis Road arcade, a short walk from Sendai Station."),
        ],
        "faq": [
            ("What can I do in Japan on a rainy day with gachapon?", "Pick a covered arcade or underground mall from this list and combine it with shopping or lunch nearby."),
        ],
    },
]


def listable(s):
    """Leave out stores whose status is in doubt; missing hours alone is fine."""
    note = s.get("status_note", "")
    return not note or note.startswith("Opening hours")


def select(page, spots):
    """Return [(spot, why)] for a page. A typo in a pick id fails the build."""
    ok = [s for s in spots if listable(s)]
    rule = page.get("rule")
    if rule == "biggest":
        top = sorted((s for s in ok if s["machines"]), key=lambda s: -s["machines"])[:15]
        return [(s, s["machines_note"] + ".") for s in top]
    if rule == "late":
        late = [(s, latest_close(s["hours"])) for s in ok]
        late = sorted((x for x in late if x[1] and x[1] >= LATE_FROM), key=lambda x: -x[1])
        return [(s, f'Listed hours: {s["hours"]}.') for s, _ in late]
    by_id = {s["id"]: s for s in spots}
    out = []
    for sid, why in page["picks"]:
        s = by_id[sid]
        if listable(s):
            out.append((s, why))
    return out
