"""Evergreen gachapon guides for travelers. Rendered by build.py into /guides/<slug>/.

Each guide: slug, emoji, title (<title>), h1, desc (meta), lead, body (HTML using {spot:<id>} / {guide:<slug>} / {area:<slug>} links),
faq [(q, a)], related [guide slugs]. Facts were checked on 2026-11-30; sources listed in SOURCES (shown at the end of each page).
"""

GUIDES = [
    {
        "slug": "what-is-gachapon",
        "emoji": "🥚",
        "title": "What Is Gachapon? Japan's Capsule Toys Explained",
        "h1": "What is gachapon? Japan's capsule toys, explained",
        "desc": "Gachapon, gashapon, gacha-gacha, capsule toys: what the words mean, where the machines came from, and why Japan's capsule toy boom is bigger than ever.",
        "lead": "The words, the 60-year history and why grown-ups line up for them, in five minutes.",
        "body": """
<h2>The short answer</h2>
<p>Gachapon are small toys sold from coin-operated vending machines. You put in coins, turn the handle, and a plastic capsule with a random item from a set drops out. You can see the whole set on the machine's display card, but you can't choose which one you get. That surprise is the whole point.</p>

<h2>Gachapon, gashapon, gacha-gacha: what's the difference?</h2>
<p>They all describe the same thing. The name copies the sound of the machine: <i>gacha</i> (or <i>gasha</i>) for the crank turning and <i>pon</i> for the capsule landing in the tray.</p>
<ul>
  <li><b>Gashapon</b> (ガシャポン) is Bandai's registered brand name. Bandai's own stores are called Gashapon Department Store.</li>
  <li><b>Gacha</b> (ガチャ) is the name used by Takara Tomy Arts for its machines.</li>
  <li><b>Gachagacha</b> (ガチャガチャ) and <b>gachapon</b> are what most people say in everyday Japanese.</li>
  <li><b>Capsule toy</b> (カプセルトイ) is the neutral industry term, and what you'll see on many shop signs.</li>
</ul>
<p>The "gacha" in mobile games (paying for random characters) takes its name from these machines.</p>

<h2>A quick history</h2>
<ul>
  <li><b>1965:</b> Capsule toy machines imported from the US first appeared in Japan, usually in front of neighborhood candy shops. A spin cost about ¥10. The industry celebrated the 60th anniversary of gacha in Japan in 2025.</li>
  <li><b>1977:</b> Bandai entered the market with ¥100 capsules and its Gashapon brand.</li>
  <li><b>1980s:</b> The first big boom. Bandai's Kinnikuman rubber figures sold around 180 million pieces.</li>
  <li><b>1990s–2010s:</b> Higher-quality figures, character lines and adult-oriented series pushed prices up to ¥200–¥300 and beyond. Kitan Club's "Fuchiko on the Cup" figures, which perch on the rim of a glass, became a long-running hit.</li>
  <li><b>2020s:</b> Huge dedicated stores with thousands of machines opened. The {spot:ikebukuro-gashapon-dept} in Ikebukuro opened in 2020 with about 3,000 machines.</li>
</ul>

<h2>Why the boom is still growing</h2>
<p>Capsule toys are now a big business aimed as much at adults as at kids. The Japan Capsule Toy Association put the market at about ¥196 billion in 2025 (manufacturer shipments), up about 39% from about ¥141 billion the year before. By early 2026, Japan had more than 900 specialty capsule toy shops, over 200 more than a year earlier.</p>
<p>For travelers, that means two things: you'll find big stores near almost every major station, and there are hundreds of new series every month, many of them only sold in Japan.</p>

<h2>What's inside the capsules?</h2>
<p>Almost anything small: anime and game figures, tiny replicas of Japanese food and everyday objects, animals, keychains, working mini gadgets, and plenty of joke items that only make sense in Japan. See {guide:japan-souvenir-gachapon} for the kinds of items that make good souvenirs.</p>
""",
        "faq": [
            ("Is it gachapon or gashapon?", "Both are correct. Gashapon is Bandai's brand name; gachapon and gacha-gacha are the everyday words. Capsule toy is the neutral term."),
            ("How old is gachapon in Japan?", "Capsule toy machines first appeared in Japan in 1965, so the industry marked 60 years in 2025. Bandai started its Gashapon line in 1977."),
            ("Are gachapon only for kids?", "No. Many series are made for adult collectors, and adults in their 20s and 30s are among the biggest spenders."),
        ],
        "related": ["how-to-use-gachapon", "gachapon-prices", "gachapon-brands-and-stores"],
    },
    {
        "slug": "how-to-use-gachapon",
        "emoji": "🪙",
        "title": "How to Use a Gachapon Machine in Japan (Step by Step)",
        "h1": "How to use a gachapon machine, step by step",
        "desc": "First time at a Japanese capsule toy machine? How to read the display card, pay with ¥100 coins or cashless, turn the handle and open the capsule, plus what to do if it jams.",
        "lead": "Your first spin, from reading the card to opening the capsule.",
        "body": """
<h2>1. Read the display card</h2>
<p>Every machine has a paper card in the window showing the full set. Look for three things:</p>
<ul>
  <li><b>The price</b>, usually a big number with 円 (yen), for example 300円 or 500円. On older machines you may see a coin icon with a number, meaning how many ¥100 coins to insert.</li>
  <li><b>The lineup</b>: the number of designs in the set (全5種 means "5 kinds in total").</li>
  <li><b>Secret items</b>: a silhouette or a "?" means there's a hidden design not shown. More in {guide:secret-rare-gachapon}.</li>
</ul>

<h2>2. Get the right coins</h2>
<p>Most machines take <b>¥100 coins only</b>. They won't take ¥500 or ¥50 coins, and they can't give change. Big stores have change machines (両替機, <i>ryōgaeki</i>) that turn a ¥1,000 note into ten ¥100 coins. Some stores also have cashless machines; see {guide:cashless-gachapon}.</p>
<div class="phrase"><b>Ryōgaeki wa doko desu ka?</b>Where is the change machine? (両替機はどこですか？)</div>

<h2>3. Insert coins and turn the handle</h2>
<ul>
  <li>Push the coins in one at a time. On most machines the handle won't turn until you've paid the full price.</li>
  <li>Turn the handle <b>clockwise</b> until it clicks and stops, usually one full turn. Don't force it backwards.</li>
  <li>The capsule drops into the tray at the bottom. Lift the little flap to take it out.</li>
</ul>

<h2>4. Open the capsule</h2>
<p>Most capsules twist or pull apart at the seam. Newer eco capsules are often paper or have a tab you peel. Step away from the machine to open it so others can play, and keep the small paper slip inside: it often has assembly instructions.</p>

<h2>5. Recycle the empty capsule</h2>
<p>Large stores have capsule recycling boxes. Please don't leave empties on top of machines. Some Bandai Namco stores even give app points for returned capsules.</p>

<h2>If something goes wrong</h2>
<ul>
  <li><b>The handle won't turn:</b> check that you inserted the full price, then press the coin return lever.</li>
  <li><b>Nothing came out, or the machine ate your coin:</b> don't shake or hit it. Find staff, or call the phone number on the machine's sticker.</li>
  <li><b>"売切" or "SOLD OUT" sign:</b> the machine is empty. Staff can sometimes tell you when it will be restocked.</li>
</ul>
<div class="phrase"><b>Sumimasen, dete kimasen deshita.</b>Excuse me, nothing came out. (すみません、出てきませんでした。)</div>
""",
        "faq": [
            ("Do gachapon machines take ¥500 coins?", "Almost never. Standard machines take ¥100 coins only, even when the price is ¥500 (insert five ¥100 coins). Use the store's change machine to break notes."),
            ("Which way do you turn a gachapon handle?", "Clockwise, usually one full turn until it clicks."),
            ("Can I choose which item I get?", "No. Items come out at random from the set shown on the card. That's part of the fun."),
        ],
        "related": ["cashless-gachapon", "gachapon-tips-and-etiquette", "secret-rare-gachapon"],
    },
    {
        "slug": "gachapon-prices",
        "emoji": "💴",
        "title": "How Much Is Gachapon in Japan? ¥300–¥500 a Spin",
        "h1": "How much does gachapon cost in Japan?",
        "desc": "Most gachapon in Japan cost ¥300 to ¥500 a spin, and premium machines go up to ¥2,500. See prices by type, how much cash to bring, and why they rose.",
        "lead": "Most gachapon cost ¥300 to ¥500 a spin. Simple ones still start at ¥200, and premium machines go up to ¥2,500.",
        "body": """
<h2>Typical prices today</h2>
<ul>
  <li><b>¥200–¥300:</b> simpler items, small keychains, older or kids' series. Still common, but getting rarer.</li>
  <li><b>¥400–¥500:</b> the sweet spot for most new series in 2025–2026: detailed miniatures, character figures and Japan-themed items. ¥500 is now very common for new releases.</li>
  <li><b>¥600–¥1,000:</b> bigger, more detailed figures or items with lights and moving parts.</li>
  <li><b>¥1,000–¥2,500:</b> "premium" machines. Bandai's cashless premium machines can be set as high as ¥2,500 a spin.</li>
</ul>
<p>Prices have climbed over the years: Bandai's first capsules in 1977 cost ¥100, and ¥200–¥300 was normal in the 2010s. Higher manufacturing costs and more detailed, adult-oriented products pushed today's standard to ¥400–¥500.</p>

<h2>How much cash to bring</h2>
<p>A rough guide for one big store visit:</p>
<ul>
  <li><b>Just looking, a few spins:</b> ¥1,000–¥2,000 (that's two to five spins at today's prices).</li>
  <li><b>A proper hunt:</b> ¥3,000–¥5,000.</li>
  <li><b>Chasing a complete set or a secret:</b> it adds up fast. Set a limit before you start, and think about buying the last pieces secondhand (see {guide:secret-rare-gachapon}).</li>
</ul>
<p>Bring ¥1,000 notes rather than ¥10,000 notes: many change machines only take ¥1,000 notes.</p>

<h2>Where to find premium gacha</h2>
<p>Premium ¥500+ machines are grouped in dedicated corners at the biggest stores. Good bets:</p>
<ul>
  <li>{spot:ginza-cpla-premium}, a store focused on ¥500+ capsules</li>
  <li>{spot:ikebukuro-gashapon-dept} and {spot:akiba-gashapon-dept}</li>
  <li>{spot:shinsaibashi-cpla} (premium zone) and {spot:umeda-hepfive} in Osaka</li>
</ul>

<h2>Is gachapon tax-free?</h2>
<p>No. Prices on the card already include consumption tax, and vending machine purchases can't be processed for tax-free shopping.</p>
""",
        "faq": [
            ("How much is one gachapon spin in Japan?", "Most new series cost ¥300–¥500 a spin in 2025–2026. Simple items can be ¥200; premium machines run ¥1,000–¥2,500."),
            ("How many ¥100 coins do I need?", "As many as the price: a ¥400 machine takes four ¥100 coins. Change machines in big stores break ¥1,000 notes into ¥100 coins."),
            ("Can I get a tax refund on gachapon?", "No. Card prices include tax, and capsule machine purchases aren't eligible for tax-free shopping."),
        ],
        "related": ["cashless-gachapon", "how-to-use-gachapon", "secret-rare-gachapon"],
    },
    {
        "slug": "cashless-gachapon",
        "emoji": "📱",
        "title": "Cashless Gachapon in Japan: Suica, QR Pay & No-Coin Machines",
        "h1": "Cashless gachapon: paying without ¥100 coins",
        "desc": "Which gachapon machines in Japan take Suica, PayPay, Alipay or WeChat Pay, how Bandai's Smart Gashapon and Gashapon Station W work, and what tourists should know.",
        "lead": "No coins? Some machines take IC cards or QR payments. Here's how they work.",
        "body": """
<h2>The short version</h2>
<p>Most capsule toy machines in Japan are still coin-only. Cashless machines exist, mainly in Bandai's own Gashapon Department Stores and in some stations, but they're a minority. Bring ¥100 coins (or ¥1,000 notes for the change machine) and treat cashless as a bonus.</p>

<h2>Bandai's cashless machine types</h2>
<ul>
  <li><b>Smart Gashapon</b> (スマートガシャポン): launched in 2019, starting at JR Ikebukuro Station. A touchscreen tower with a card reader and several product faces. It takes transit IC cards such as Suica and PASMO, and some units take code payments. It does not take coins.</li>
  <li><b>Gashapon Station W</b> (ガシャポンステーションW): introduced in late 2022. "W" means it takes both coins and cashless. You scan the QR code on the machine with your phone, pick a payment app, pay, and the price display turns green. Then you turn the handle as normal. Supported apps were PayPay, d-barai, au PAY, Merpay, WeChat Pay and Alipay. Transit IC cards are not accepted on this type.</li>
  <li><b>Premium machines</b>: high-priced capsules (¥1,000 and up) often use cashless payment, since nobody wants to insert 20 coins.</li>
</ul>
<p>On Gashapon Station W, if you don't turn the handle within about a minute after paying, the purchase is cancelled and refunded.</p>

<h2>What works for tourists?</h2>
<ul>
  <li><b>Suica or PASMO</b> (including Welcome Suica and the iPhone/Apple Wallet versions): works on Smart Gashapon-type machines. Top it up at any station.</li>
  <li><b>Alipay and WeChat Pay</b>: accepted on Gashapon Station W, which is handy for visitors from China.</li>
  <li><b>Foreign credit cards</b>: don't count on paying at the machine itself. If you have Suica in Apple Wallet, you can add money to it with your card; otherwise top up a physical IC card with cash at a station, or withdraw yen at a convenience store ATM.</li>
</ul>

<h2>Stores to try</h2>
<ul>
  <li>{spot:umeda-hepfive} in Osaka has cashless machines alongside a change machine.</li>
  <li>Bandai official stores such as {spot:ikebukuro-gashapon-dept}, {spot:akiba-gashapon-dept} and {spot:yokohama-worldporters-gashapon} are the most likely to have cashless units. Look for machines with a touchscreen or a QR sticker.</li>
  <li>{spot:shibuya-cpla} has a foreign currency exchanger, so you can turn foreign cash into yen on the spot.</li>
</ul>

<h2>Bonus: the Namco Points app</h2>
<p>Bandai Namco Amusement's free Namco Points app works at Gashapon Department Stores. You earn stamps for capsules you buy and points for checking in or returning empty capsules, which can be swapped for coupons. Benefits vary by store.</p>
""",
        "faq": [
            ("Can I use Suica on gachapon machines?", "On some. Bandai's Smart Gashapon machines take transit IC cards like Suica and PASMO, but most ordinary machines are coin-only."),
            ("Do gachapon machines take credit cards?", "Generally no. Cashless machines use IC cards or QR payment apps. Load a Suica instead (Apple Wallet Suica can be topped up with a card), or get yen from a convenience store ATM."),
            ("Can I pay with Alipay or WeChat Pay?", "Yes, on Bandai's Gashapon Station W machines, which also accept PayPay and other Japanese QR apps."),
        ],
        "related": ["gachapon-prices", "how-to-use-gachapon", "gachapon-tips-and-etiquette"],
    },
    {
        "slug": "secret-rare-gachapon",
        "emoji": "✨",
        "title": "Secret & Rare Gachapon: How to Find Hidden Items",
        "h1": "Secret and rare gachapon: how to find hidden items",
        "desc": "What 'secret' gachapon items are, how to spot them on the display card, why odds are rarely published, and smart ways to complete a set without overspending.",
        "lead": "That silhouette on the card is a secret item. Here's how hunters go after it.",
        "body": """
<h2>What is a secret item?</h2>
<p>Some sets include one or more designs that aren't shown on the display card. In Japanese they're called <b>シークレット</b> (<i>shīkuretto</i>, "secret"). The card usually shows a black silhouette, a "?" or the word SECRET where the design would be. Secret items are often a special color, a rare pose or a bonus character.</p>

<h2>Are the odds published?</h2>
<p>Usually not. Makers rarely publish how many secret items are in each batch, and the share can differ from set to set. Some sets have no secret at all. A common pattern is that each design isn't packed in equal numbers, so even regular designs can feel rare. Assume a secret is genuinely hard to get, and don't spend more than you're happy to lose.</p>

<h2>How to read a display card</h2>
<ul>
  <li><b>全6種</b> means "6 kinds in total". <b>全6種＋シークレット1種</b> means 6 shown plus one secret.</li>
  <li><b>ノーマル</b> (normal) vs <b>シークレット</b> (secret), and sometimes <b>レア</b> (rare) or <b>クリア</b> (clear-colored version).</li>
  <li>The release month is usually printed in small text. A card showing this month is a fresh set.</li>
</ul>

<h2>Smarter ways to hunt</h2>
<ul>
  <li><b>Go early in a set's life.</b> Big stores restock new series quickly. Check our {newreleases} to see what just came out.</li>
  <li><b>Pick a fuller machine.</b> A just-restocked machine has more of the set left inside. Your odds per spin are about the same, but you're less likely to hit a machine that's nearly out.</li>
  <li><b>Check stock online.</b> Bandai's Gashapon Department Stores, such as {spot:ikebukuro-gashapon-dept} and {spot:abeno-gashapon-dept}, let you check stock online before you go.</li>
  <li><b>Same series, several stores.</b> Popular series often sit in more than one machine or store. If one machine keeps giving duplicates, try another.</li>
  <li><b>Trade or buy singles.</b> Secondhand shops in Akihabara (Tokyo) and Nipponbashi (Osaka) sell individual pieces, including secrets. Often that's cheaper than spinning ten more times.</li>
</ul>

<h2>Best stores for collectors</h2>
<ul>
  <li>{spot:ikebukuro-gashapon-dept}: the biggest Bandai lineup anywhere</li>
  <li>{spot:akiba-gachapon-kaikan}: quirky and hard-to-find picks</li>
  <li>{spot:nipponbashi-gachamori}: collector favorites in Osaka's otaku district</li>
</ul>
""",
        "faq": [
            ("What does シークレット mean on a gachapon machine?", "It means 'secret': the set has a hidden design that isn't shown on the display card, usually marked with a silhouette or a question mark."),
            ("What are the odds of getting a secret gachapon?", "Makers usually don't publish them, and they vary by set. Treat secrets as genuinely rare."),
            ("Where can I buy a single gachapon item I missed?", "Secondhand hobby shops in Akihabara and Nipponbashi sell individual capsule items, including secrets."),
        ],
        "related": ["how-to-use-gachapon", "gachapon-prices", "gachapon-brands-and-stores"],
    },
    {
        "slug": "gachapon-brands-and-stores",
        "emoji": "🏪",
        "title": "Gachapon Brands & Store Chains in Japan: Bandai, #C-pla & More",
        "h1": "Gachapon brands and store chains: who's who",
        "desc": "The big capsule toy makers (Bandai, Takara Tomy Arts, Kitan Club and more) and the store chains you'll see in Japan: Gashapon Department Store, #C-pla, Gachagacha no Mori and others.",
        "lead": "Who makes the toys, and which chains run the giant stores.",
        "body": """
<h2>The makers</h2>
<ul>
  <li><b>Bandai</b> (Gashapon): the biggest name, since 1977. Strong on anime, tokusatsu and game characters, plus detailed miniatures.</li>
  <li><b>Takara Tomy Arts</b> (Gacha): the other giant. Together, Bandai and Takara Tomy Arts were reported in 2021 to hold about 60% of the market. Takara Tomy Arts alone launches about 40 to 60 items a month.</li>
  <li><b>Kitan Club</b>: famous for clever, design-led figures like "Fuchiko on the Cup" and lots of funny animal series.</li>
  <li><b>Smaller makers</b>: dozens of smaller companies, many aimed at adults. Brands like Epoch, Qualia, Toys Spirits and Bushiroad Creative turn up often. Their weird, very Japanese series are often the best souvenirs.</li>
</ul>

<h2>The store chains</h2>
<p>Most mega stores are run by a few chains. Each has its own feel:</p>
<ul>
  <li><b>Gashapon Department Store</b> (ガシャポンのデパート) and Gashapon Bandai Official Shop: run by Bandai Namco. Mostly Bandai products, the latest anime lines and premium machines, and online stock checks at many stores. Flagship: {spot:ikebukuro-gashapon-dept}, Guinness-certified as the world's largest.</li>
  <li><b>#C-pla</b>: a large chain with stores in busy shopping streets and stations, stocking many makers. Flagship: {spot:shibuya-cpla}. Many branches carry city-only items.</li>
  <li><b>Gachagacha no Mori</b> (ガチャガチャの森): another big multi-maker chain with bright, forest-themed stores. Its largest is {spot:umeda-gachamori} in Osaka.</li>
  <li><b>Capsule Rakkyoku</b> (カプセル楽局): a newer chain from GEO, which grew to about 46 stores by mid-2025, mostly in Tokyo.</li>
  <li><b>Independent stores</b> like {spot:akiba-gachapon-kaikan}, a long-running Akihabara favorite, often have the most unusual picks.</li>
</ul>
<p>Rule of thumb: go to a Bandai store if you want a specific anime figure; go to #C-pla or Gachagacha no Mori for variety and Japan-themed souvenirs.</p>
""",
        "faq": [
            ("Who makes gachapon?", "Bandai and Takara Tomy Arts are the two biggest makers. Kitan Club and dozens of smaller companies make many of the quirkier adult-oriented series."),
            ("What is the biggest gachapon store in Japan?", "The Gashapon Department Store in Ikebukuro, Tokyo, has over 3,000 machines (about 3,220 per its official page in 2026) and was certified by Guinness as the world's largest in 2021."),
            ("What is #C-pla?", "#C-pla is a large Japanese chain of capsule toy stores that stocks many makers. Its flagship is in Shibuya."),
        ],
        "related": ["what-is-gachapon", "japan-souvenir-gachapon", "secret-rare-gachapon"],
    },
    {
        "slug": "japan-souvenir-gachapon",
        "emoji": "🎁",
        "title": "Best Gachapon Souvenirs from Japan: Japan-Only Capsule Toys",
        "h1": "Gachapon as souvenirs: the best Japan-only capsule toys",
        "desc": "Why capsule toys make perfect cheap souvenirs from Japan: food miniatures, Showa-retro replicas, city-only and regional limited gacha, plus where to find them and how to pack them.",
        "lead": "Small, cheap, light and very Japanese. Here's what to look for.",
        "body": """
<h2>Why gachapon make great souvenirs</h2>
<p>They're light, they usually cost ¥300–¥500, and many series are only sold in Japan. A handful of capsules makes a better gift than another box of cookies, and they fit in a carry-on.</p>

<h2>What to look for</h2>
<ul>
  <li><b>Food miniatures:</b> tiny sushi, ramen, bento, convenience store snacks and bakery bread, often as keychains or magnets.</li>
  <li><b>Everyday Japan in miniature:</b> vending machines, train station signs, manhole covers, public phones, school chairs and other things you'll see on your trip.</li>
  <li><b>Showa retro:</b> replicas of 1960s–80s household items, lamps and grandma's-house objects. Very popular right now.</li>
  <li><b>Trains and transport:</b> shinkansen, local trains and buses, great for train fans.</li>
  <li><b>Local limited gacha</b> (ご当地ガチャ, <i>go-tōchi</i>): items sold only in one city or region, such as Osaka, Hokkaido or Fukuoka themes. Look for the city name on the card.</li>
  <li><b>Japanese culture:</b> maneki-neko lucky cats, daruma, shrine charms and kimono-themed characters.</li>
</ul>

<h2>Where to find them</h2>
<ul>
  <li><b>Tokyo:</b> {spot:shibuya-cpla} and {spot:harajuku-cpla} have big Japan-themed sections. {spot:asakusa-hanayashiki} is right by Senso-ji.</li>
  <li><b>Osaka:</b> {spot:shinsaibashi-cpla} stocks Osaka-only items; {spot:namba-cpla} sits next to a tax-free counter on the main shopping street.</li>
  <li><b>Kyoto:</b> {spot:kyoto-cpla-teramachi}, near Nishiki Market, carries Kyoto souvenirs.</li>
  <li><b>Sapporo and Fukuoka:</b> {spot:sapporo-cpla-tanukikoji4} has Hokkaido-only items, and {spot:fukuoka-cpla-hakata-sta} has a mentaiko theme.</li>
  <li><b>Last chance at the airport:</b> spend your leftover coins at {area:airports}.</li>
</ul>

<h2>Packing tips</h2>
<ul>
  <li>Keep fragile figures inside their capsules: free bubble wrap.</li>
  <li>Put tiny parts in zip bags with the paper insert, which shows the full set.</li>
  <li>Pack delicate items in your carry-on, padded with clothes.</li>
</ul>
""",
        "faq": [
            ("Are gachapon good souvenirs?", "Yes. They're light, usually ¥300–¥500, and many series are only sold in Japan, including city-only designs."),
            ("What is go-tochi gacha?", "Go-tochi (ご当地) gacha are capsule toys sold only in a certain city or region, usually themed on local food, landmarks or mascots."),
            ("Can I buy gachapon at the airport?", "Yes. Narita, Haneda and Kansai airports all have capsule toy corners, handy for using up leftover coins."),
        ],
        "related": ["gachapon-brands-and-stores", "gachapon-tips-and-etiquette", "gachapon-prices"],
    },
    {
        "slug": "gachapon-tips-and-etiquette",
        "emoji": "🙇",
        "title": "Gachapon Tips & Etiquette: Best Times, Manners, Packing",
        "h1": "Gachapon tips and etiquette for travelers",
        "desc": "When to visit capsule toy stores to avoid crowds, the unwritten rules (capsule recycling, photos, queues), useful Japanese phrases and how to fly home with your haul.",
        "lead": "Beat the crowds, don't annoy the locals, and get everything home in one piece.",
        "body": """
<h2>Best times to go</h2>
<ul>
  <li><b>Weekday mornings</b> are quietest, and machines are often fuller after restocking.</li>
  <li><b>Weekend afternoons</b> are the busiest, especially in Ikebukuro, Akihabara, Shibuya and Umeda.</li>
  <li><b>New release days:</b> big series attract queues. Check {newreleases} so you know what's hot.</li>
  <li><b>Late evening:</b> several stores open until 21:00–23:00, such as {spot:akiba-gashapon-dept} and {spot:fukuoka-cpla-tenjin}. Good after sightseeing.</li>
</ul>

<h2>Gacha manners</h2>
<ul>
  <li>Step away from the machines to open capsules.</li>
  <li>Put empty capsules in the recycling box, never on top of machines.</li>
  <li>If people are waiting, let them have a turn instead of doing ten spins in a row.</li>
  <li>Don't shake or hit a machine that's stuck. Get staff.</li>
  <li>Photograph the machines and your haul, not other customers. Some shops ban photos altogether, so check the signs.</li>
  <li>Change machines are for customers. Don't use them just to break notes for other shopping.</li>
</ul>

<h2>Handy Japanese phrases</h2>
<div class="phrase"><b>Ryōgaeki wa doko desu ka?</b>Where is the change machine? (両替機はどこですか？)</div>
<div class="phrase"><b>Kore wa doko ni arimasu ka?</b>Where can I find this? (show a photo) (これはどこにありますか？)</div>
<div class="phrase"><b>Sumimasen, dete kimasen deshita.</b>Excuse me, nothing came out. (すみません、出てきませんでした。)</div>

<h2>Getting your haul home</h2>
<ul>
  <li>Keep fragile miniatures in their capsules.</li>
  <li>Carry delicate pieces in your carry-on, padded with socks or a scarf.</li>
  <li>Buying a lot? A small hard case or foldable bin stops things getting crushed.</li>
  <li>Capsule toys are ordinary toys for customs purposes in most countries, but check your own country's rules if you're bringing home large quantities.</li>
</ul>
""",
        "faq": [
            ("When is the best time to visit a gachapon store?", "Weekday mornings are quietest. Weekend afternoons are the busiest, especially in Ikebukuro, Akihabara and Umeda."),
            ("Can I take photos in gachapon stores?", "Usually you can photograph machines and your own items, but not other customers. Some shops ban photos, so check the signs."),
            ("What do I do with empty capsules?", "Put them in the store's capsule recycling box. Don't leave them on the machines."),
        ],
        "related": ["how-to-use-gachapon", "japan-souvenir-gachapon", "cashless-gachapon"],
    },
    {
        "slug": "gachapon-new-year-holidays",
        "emoji": "🎍",
        "title": "Gachapon Over New Year in Japan: Holiday Hours & Tips",
        "h1": "Gachapon over New Year in Japan: holiday hours and tips",
        "desc": "Visiting Japan around December 31 and January 1? How capsule toy stores and gacha events handle year-end hours, what is confirmed for 2026-27, and how to plan.",
        "lead": "Most shops stay open but shorten hours on December 31 and January 1. Here is what is confirmed for 2026-27, and how to check the rest.",
        "body": """
<h2>The pattern to expect</h2>
<p>Japan's big shopping complexes rarely close for long at New Year, but they often shorten hours on December 31 and on January 1 (a few close on the 1st), then return to normal hours on January 2 or 3. Gachapon stores inside malls, stations and department stores follow their host building, not their own usual schedule. That is why a store listed as open until 21:00 may close at 18:00 on New Year's Eve.</p>

<h2>Confirmed for 2026-27</h2>
<ul>
  <li><b>Gachagacha Exhibition in Osaka</b> (Namba SkyO, to January 12): closed on January 1. Details on the <a href="/events/gachagacha-exhibition-osaka-2026/">event page</a> page.</li>
  <li><b>Little Toy Kingdom at Kanazawa MZA</b> (to January 12): closes at 15:00 on December 31 and is closed on January 1. See <a href="/events/little-toy-kingdom-kanazawa-mza-2026/">the event page</a>.</li>
  <li><b>Tokyo Station's Ichibangai shopping streets</b> published shortened hours for December 31 to January 3, with times given in a PDF on their notice. Their notice does not cover Tokyo Character Street, so check that shop's own sign or phone before relying on it.</li>
  <li><b>Sunshine City, Ikebukuro</b> (home of the Gashapon Department Store): as relayed by a local tourism site, shops close early on December 31 and open from 11:00 on January 1. We could not confirm the Gashapon Department Store's own times, so treat this as a guide only.</li>
</ul>

<h2>Not yet published</h2>
<p>For most other stores we list, including airport shops, Osaka's Nipponbashi and Umeda stores and Nagoya's Osu shops, no 2026-27 holiday notice was found when we checked on December 21. Last year's pattern at Bandai Namco's Tokyo stores was shortened hours on December 31 and January 1 with a normal reopening on January 2. That is a pattern, not a promise for this year.</p>

<h2>How to plan</h2>
<ul>
  <li>Check the host building's holiday notice (search the mall's name plus 年末年始 営業時間), or look for the sign at the entrance.</li>
  <li>Make January 2 or 3 your main gachapon day; stores are open but can be very busy with New Year shoppers.</li>
  <li>On January 1, airports and big stations are the safest bets for open shops, but verify with the shop first.</li>
  <li>Bring coins: many New Year events and machines are cash only. See the {guide:cashless-gachapon} guide.</li>
  <li>Look for fukubukuro (lucky bags) and limited New Year capsule lines in early January, and check {guide:secret-rare-gachapon} for what to look for.</li>
</ul>

<p>Browse stores by city: {area:tokyo}, {area:osaka}, {area:kyoto}.</p>
""",
        "faq": [
            ("Are gachapon stores open on January 1 in Japan?", "Many are, with shortened hours, but some malls close. Hours follow the building the store is in, so check that building's holiday notice."),
            ("When do stores return to normal hours?", "Usually January 2 or 3. Confirm with the shop, because policies differ by building."),
            ("Are gachapon events open at New Year?", "It varies. The Osaka exhibition and the Kanazawa event are both closed on January 1 this year."),
        ],
        "related": ["gachapon-tips-and-etiquette", "cashless-gachapon", "japan-souvenir-gachapon"],
    },
]

SOURCES = [
    ("Wikipedia: Gashapon", "https://en.wikipedia.org/wiki/Gashapon"),
    ("Nippon.com: Gacha-Gacha, a half-century of capsule toys", "https://www.nippon.com/en/japan-topics/g01212/"),
    ("Takara Tomy: 60th anniversary of gacha in Japan (2025)", "https://takaratomy.co.jp/group_release/pdf/g250217.pdf"),
    ("Real Sound: capsule toy market 2025 (Japan Capsule Toy Association data)", "https://realsound.jp/tech/2026/09/post-2521383.html"),
    ("Impress Watch: Bandai Smart Gashapon (2019)", "https://www.watch.impress.co.jp/docs/news/1180852.html"),
    ("Mynavi News: Gashapon Station W (2022)", "https://news.mynavi.jp/article/20221026-2494119/"),
    ("Bandai Namco Amusement: Namco Points app", "https://bandainamco-am.co.jp/en/others/capsule-toy-store/topics/20250331_topics01.html"),
    ("Gendai Business: capsule toy market and new chains (2025)", "https://gendai.media/articles/-/153616"),
    ("Tokyo Station Ichibangai: year-end hours 2026-27 notice", "https://www.tokyoeki-1bangai.co.jp/news/detail/261211.html"),
    ("Go Ikebukuro: Sunshine City year-end hours 2026-27 (third-party report)", "https://goikebukuro.com/jp/news/sunshine-city-year-end-hours-ikebukuro-2026"),
    ("Bandai Namco Cross Store: 2025-26 year-end hours (last year)", "https://bandainamco-am.co.jp/crossstore/news/important/20251209.html"),
    ("TV Osaka: Gachagacha Exhibition in Osaka", "https://www.tv-osaka.co.jp/event/gacha/"),
    ("Kanazawa MZA: Little Toy Kingdom", "https://www.kmza.jp/mz_event/capsuletoy_event/"),
]
