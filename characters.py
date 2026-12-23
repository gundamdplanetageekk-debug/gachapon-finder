"""Character and series pages: /characters/<slug>/. Each lists the current gachapon releases whose English name matches.

Pages build themselves from data/releases.json, so new releases appear without edits. A page with fewer than
MIN_ITEMS current releases stays reachable but is kept out of search engines and the sitemap.
"""
import re

MIN_ITEMS = 4
CHARACTERS = [
    {"slug": "sanrio", "name": "Sanrio", "emoji": "🎀", "ja": "サンリオ", "match": r"Sanrio|Hello Kitty|Kuromi|My Melody|Cinnamoroll|Sugarbunnies|Hangyodon|Pompompurin",
     "intro": "Hello Kitty, Kuromi, Cinnamoroll and friends turn up in more new capsule toys than almost any other characters. Expect charms, plush pouches and small figures."},
    {"slug": "pokemon", "name": "Pokémon", "emoji": "⚡", "ja": "ポケモン", "match": r"Pok[eé]mon|Pok[eé]peace",
     "intro": "Pokémon capsule toys range from poseable kits by Bandai to relaxing mascots and sweets charms by Takara Tomy A.R.T.S. Popular lines empty quickly, so go early in the month."},
    {"slug": "gundam", "name": "Gundam", "emoji": "🤖", "ja": "ガンダム", "match": r"Gundam|Gunnyam",
     "intro": "Bandai makes both Gundam models and Gashapon capsules, so the line is deep: detailed mini mobile suits, waiting-around figures and even Gundams in cat costumes."},
    {"slug": "demon-slayer", "name": "Demon Slayer", "emoji": "🗡️", "ja": "鬼滅の刃", "match": r"Demon Slayer",
     "intro": "Demon Slayer (Kimetsu no Yaiba) capsule toys follow the Infinity Castle films closely, with new figures of the Hashira and the upper-rank demons."},
    {"slug": "haikyu", "name": "HAIKYU!!", "emoji": "🏐", "ja": "ハイキュー!!", "match": r"HAIKYU",
     "intro": "HAIKYU!! remains one of the busiest anime names in gachapon, with charms, beanbag mascots, shoulder-lean figures and Sanrio crossovers."},
    {"slug": "disney-pixar", "name": "Disney and Pixar", "emoji": "🏰", "ja": "ディズニー", "match": r"Disney|Pooh|Stitch|Toy Story|Pixar",
     "intro": "Japan-only Disney and Pixar capsules cover Stitch, Winnie the Pooh, Toy Story and Frozen, often as hide-and-seek figures or miniature charms."},
    {"slug": "kamen-rider-ultraman", "name": "Kamen Rider and Ultraman", "emoji": "🦸", "ja": "仮面ライダー", "ask": "仮面ライダーかウルトラマン", "match": r"Kamen Rider|Ultraman|Tsuburaya|Super Sentai",
     "intro": "Tokusatsu heroes were in capsule machines long before anime took over. Look for retro-style vinyl figures, waiting-around figures and monster charms."},
    {"slug": "godzilla", "name": "Godzilla", "emoji": "🦖", "ja": "ゴジラ", "match": r"Godzilla",
     "intro": "Godzilla capsules get wonderfully specific, down to sets that contain only the tails or dorsal fins from different films."},
    {"slug": "monchhichi", "name": "Monchhichi", "emoji": "🐵", "ja": "モンチッチ", "match": r"Monchhichi|Bebichhichi",
     "intro": "The 1970s monkey doll is back in fashion, and capsule makers have noticed. New charms, keychains and bags arrive most months."},
    {"slug": "k-pop", "name": "K-pop", "emoji": "🎤", "ja": "K-POP", "ask": "K-POPのキャラクター", "match": r"BT21|TWICE|aespa|LE SSERAFIM|MINITEEN|SKZOO|ILLIT",
     "intro": "Character lines from BTS (BT21), SEVENTEEN (MINITEEN), Stray Kids (SKZOO), TWICE, aespa and more now come in Japanese capsule machines."},
    {"slug": "cats", "name": "Cat", "emoji": "🐈", "ja": "猫", "match": r"\b(Cats?|Kitty Kitchen|Neko|Nekoshka|Nurenuko|Nyanko|Gunnyam|mofusand)\b",
     "intro": "Cats are a genre of their own in gachapon: wood-carved cats, soaking-wet cats, cats shaped like bread and cats in Gundam suits."},
    {"slug": "tamagotchi", "name": "Tamagotchi", "emoji": "🥚", "ja": "たまごっち", "match": r"Tamagotchi",
     "intro": "Tamagotchi capsules lean on nostalgia, with miniature versions of the original blister packs and other 1990s-style goods."},
]


def items_for(c, releases):
    return [r for r in releases if re.search(c["match"], r["name"], re.I if c["slug"] == "godzilla" else 0) or
            (c["slug"] in ("gundam", "haikyu") and re.search(c["match"], r["name"], re.I))]
