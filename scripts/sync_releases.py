#!/usr/bin/env python3
"""Pull gacha-navi's Japanese release data and turn it into English data for this site.

  in : gacha-navi data/gacha.json  (URL or --file)
       data/releases_en.json        (translation cache: id -> {name, description, lineup})
  out: data/releases.json           (what build.py renders)

New items are translated automatically if a key is set (checked in this order):
  DEEPL_API_KEY    DeepL API (Free keys end with ":fx")
  GEMINI_API_KEY   Google AI Studio key  (model: GEMINI_MODEL, default "gemini-flash-latest")
With no key, new items still appear, using the Japanese name and an English summary built
from maker / genre / price. Standard library only.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.request, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "releases_en.json"
OUT = ROOT / "data" / "releases.json"
DEFAULT_URL = "https://raw.githubusercontent.com/gundamdplanetageekk-debug/gacha-navi/main/data/gacha.json"

MAKERS = {
    "バンダイ": "Bandai", "タカラトミーアーツ": "Takara Tomy A.R.T.S", "ケンエレファント": "Kenelephant",
    "ブシロードクリエイティブ": "Bushiroad Creative", "キタンクラブ": "Kitan Club", "エポック社": "Epoch",
    "トイズキャビン": "Toys Cabin", "クオリア": "Qualia", "スタンド・ストーンズ": "Stand Stones",
    "海洋堂": "Kaiyodo", "SO-TA": "SO-TA", "ターリンインターナショナル": "Tarlin International",
    "ピーナッツ・クラブ": "Peanuts Club", "ビーム": "Beam", "レインボー": "Rainbow", "J.DREAM": "J.DREAM",
    "アミューズ": "Amuse", "夢屋": "Yumeya", "ターリン・インターナショナル": "Tarlin International", "ホットライン": "Hotline",
    "ブライトリンク": "BRIGHT LINK", "ベネリック": "Benelic", "ピーナッツクラブ": "Peanuts Club", "アイピーフォー": "IP4",
    "フリュー": "FuRyu", "スタジオソータ": "Studio SOTA", "十影堂エンターテイメント": "Tokagedo", "東宝": "Toho",
    "リアンキューラボ": "Lien Q Lab", "ブルーマウンテン": "Blue Mountain", "Jドリーム": "J.DREAM", "三日月うさぎ": "Mikazuki Usagi",
    "エール": "Yell", "いきもん": "IKIMON", "エポック": "Epoch", "コトフル": "Kotofull", "マズル": "Muzzle",
    "ウルトラニュープランニング": "Ultra New Planning", "エイチエムエー": "HMA", "トーシン": "Toshin", "イエロー": "Yellow",
    "エス・トラスト": "S-Trust", "スタジオUG": "Studio UG", "カルビー": "Calbee", "トイズスピリッツ": "Toys Spirits",
    "スタンドストーンズ": "Stand Stones", "その他メーカー": "other makers",
}
GENRES = {
    "人気キャラ": "Anime & Characters", "アート・クリエイター": "Art & Creators", "企業・作品コラボ": "Brand Collabs",
    "ミニチュア家電": "Miniature Gadgets", "メカ・ロボット": "Mecha & Robots", "動物": "Animals",
    "雑貨・実用": "Useful Goods", "ミニチュア": "Miniatures", "食品": "Food Replicas", "食品サンプル": "Food Replicas", "その他": "Capsule Toys",
}


def month_label(ym):
    try:
        return dt.date(int(ym[:4]), int(ym[5:7]), 1).strftime("%B %Y")
    except Exception:
        return ym or "TBA"


def http_json(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def translate_deepl(texts, key):
    host = "api-free.deepl.com" if key.endswith(":fx") else "api.deepl.com"
    body = urllib.parse.urlencode([("text", t) for t in texts] + [("source_lang", "JA"), ("target_lang", "EN-US")]).encode()
    res = http_json(f"https://{host}/v2/translate", body, {"Authorization": f"DeepL-Auth-Key {key}",
                                                          "Content-Type": "application/x-www-form-urlencoded"})
    return [t["text"] for t in res["translations"]]


def translate_item(item):
    """Return {name, description, lineup} in English, or None if no translator is configured."""
    deepl, gemini = os.environ.get("DEEPL_API_KEY"), os.environ.get("GEMINI_API_KEY")
    lineup = item.get("lineup") or []
    if deepl:
        out = translate_deepl([item["name"], item.get("description") or ""] + lineup, deepl)
        return {"name": out[0], "description": out[1], "lineup": out[2:]}
    if gemini:
        model = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")
        prompt = ("Translate this Japanese capsule toy (gachapon) listing into natural English for overseas tourists. "
                  "Use official English titles for anime/brands when they exist. Keep it factual and don't add information. "
                  'Reply with JSON only: {"name": str, "description": str, "lineup": [str]}.\n\n'
                  + json.dumps({"name": item["name"], "description": item.get("description"), "lineup": lineup}, ensure_ascii=False))
        body = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                           "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}}).encode()
        res = http_json(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                        body, {"Content-Type": "application/json", "x-goog-api-key": gemini})
        txt = res["candidates"][0]["content"]["parts"][0]["text"]
        t = json.loads(re.sub(r"^```(?:json)?|```$", "", txt.strip()).strip())
        return {"name": t["name"], "description": t.get("description", ""), "lineup": t.get("lineup", [])}
    return None


def fallback(item, maker, genre):
    bits = ["A new capsule toy" + (f" from {maker}" if maker != "other makers" else "")]
    if item.get("kinds"):
        bits.append(f"with {item['kinds']} designs to collect")
    s = " ".join(bits) + f", out {month_label(item.get('release'))}."
    if item.get("price"):
        s += f" ¥{item['price']} per spin."
    return {"name": item["name"], "description": s, "lineup": item.get("lineup") or []}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", help="read gacha.json from a local path instead of the URL")
    args = ap.parse_args()

    src = json.loads(Path(args.file).read_text(encoding="utf-8")) if args.file else http_json(os.environ.get("GACHA_NAVI_URL", DEFAULT_URL))
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    changed_cache, items, untranslated, seen = False, [], 0, set()

    for it in src.get("items", []):
        maker = MAKERS.get(it.get("maker"), it.get("maker") or "Unknown maker")
        genre = GENRES.get(it.get("genre"), it.get("genre") or "Capsule Toys")
        en = cache.get(it["id"])
        if not en:
            try:
                en = translate_item(it)
            except Exception as e:  # keep the daily job green even if the API hiccups
                print(f"! translation failed for {it['id']}: {e}", file=sys.stderr)
                en = None
            if en:
                cache[it["id"]] = en
                changed_cache = True
        translated = bool(en)
        if not en:
            en, untranslated = fallback(it, maker, genre), untranslated + 1
        elif not en.get("description"):  # hand-made entries may hold only the name (and lineup)
            en = {**fallback(it, maker, genre), **en, "lineup": en.get("lineup") or []}
        if (en["name"], maker, it.get("release")) in seen:  # the source sometimes lists the same product twice
            continue
        seen.add((en["name"], maker, it.get("release")))
        items.append({
            "id": it["id"], "name": en["name"], "name_ja": it["name"], "maker": maker, "maker_ja": it.get("maker"),
            "genre": genre, "release": it.get("release"), "release_label": month_label(it.get("release")),
            "price": it.get("price"), "kinds": it.get("kinds"), "lineup": en.get("lineup") or [],
            "description": en.get("description", ""), "source_url": it.get("source_url"), "translated": translated,
        })

    items.sort(key=lambda x: (x["release"] or "0000-00", x["name"]), reverse=True)
    out = {"source_updated_at": src.get("updated_at"), "count": len(items), "items": items}
    new_text = json.dumps(out, ensure_ascii=False, indent=1)
    if not OUT.exists() or OUT.read_text(encoding="utf-8") != new_text:
        OUT.write_text(new_text, encoding="utf-8")
        if untranslated:
            print("! still in Japanese (add {\"name\": ...} to data/releases_en.json):", [x["id"] for x in items if not x["translated"]][:40])
        print(f"releases.json updated: {len(items)} items ({untranslated} untranslated)")
    else:
        print("releases.json unchanged")
    if changed_cache:
        CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
