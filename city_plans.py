"""Hand-written planning advice for city and neighborhood pages.
Facts come from data/spots.json. When a store's hours, size or status changes there, re-read the matching text here.
CITY_PLANS: city key -> list of (heading, paragraph). DISTRICT_PICK: district slug -> list of (need, answer)."""

CITY_PLANS = {
"Tokyo": [
 ("One stop only", "Make it Ikebukuro. Sunshine City holds the largest gachapon store in Japan and a second big shop, Gachagacha no Mori, in the same complex. The two have more than 4,400 machines between them, and neither needs a detour once you are there."),
 ("With one evening", "Shinjuku and Shibuya work best after dark. #C-pla Adhoc Shinjuku is open until 23:00 and TOYS SPOT PALO in Shibuya until 23:30, while Sunshine City's shops have shut by 21:00. Do Ikebukuro by day and one of these at night, not the other way round."),
 ("With children", "Pick Asakusa. The two shops at Hanayashiki stand in the free-entry zone of an old amusement park, a short walk from Senso-ji, so there is something else to do when the coins run out. They close at 18:00."),
 ("What to skip", "You do not need to cross the city for a particular Bandai line. Every Bandai official shop focuses on the company's new releases, so go to the one nearest your hotel. Travel for the older, stranger stock instead: Akihabara Gachapon Kaikan is the one for that.")],
"Osaka": [
 ("North or south", "Osaka's stores split into two groups, Umeda in the north and Namba to Shinsaibashi in the south. Choose the side you are already visiting. The north has the bigger stores, and the south has more stops on a sightseeing walk."),
 ("One stop only", "Gachagacha no Mori Chayamachi, a five-minute walk from Hankyu Osaka-umeda Station. It fills two floors with 2,400 machines, and staff are on hand to help."),
 ("Late at night", "Gashapon Bandai Official Shop Umeda is listed as open until midnight, later than any other store on our Osaka list. In the south, #C-pla+ in Shinsaibashi goes on until 23:00."),
 ("Paying", "Bring cash for the underground CAPSULE LAB in Namba Walk, which lists itself as cash only. HEP FIVE has change machines and some cashless Smart Gashapon machines.")],
"Kyoto": [
 ("Before or after a train", "The AEON MALL KYOTO stores are the answer. They are five minutes from Kyoto Station's Hachijo Exit, on the south side, and at 1,880 machines they are the biggest in the city. Leave your suitcase in a station locker first."),
 ("In the middle of sightseeing", "Three stores sit within a short walk of each other around Shijo-Kawaramachi: EDION's basement, #C-pla in the Teramachi and Shinkyogoku arcades, and #C-pla on Kawaramachi Street. Add them to Nishiki Market or to a walk to Gion."),
 ("After dinner", "#C-pla Shijo Kawaramachi stays open until 23:00 and #C-pla Teramachi until 22:00."),
 ("In the rain", "EDION connects to Hankyu Kyoto-kawaramachi Station, and the Zest Oike store is inside an underground mall joined to the subway. Neither needs an umbrella.")],
"Yokohama": [
 ("Waterfront or station", "Go to World Porters if you are spending the day at Minato Mirai. It is the larger store by far, about 1,610 machines against 580 at Vivre, and it is five minutes from the Yokohama Air Cabin's Unga Park stop. Go to Vivre if you are only changing trains at Yokohama Station."),
 ("A route that works", "Ride the Air Cabin from Sakuragicho, spin at World Porters, then walk on to the Cup Noodles Museum or the Red Brick Warehouse. Leave the shop for last if you plan to buy a lot, since capsules are bulky to carry around a museum."),
 ("Timing", "Both stores close at 21:00 and follow their mall's holidays. World Porters opens half an hour earlier, at 10:30."),
 ("Is it worth coming from Tokyo?", "Not for gachapon alone, as Ikebukuro is bigger. As part of a day in Yokohama, yes.")],
"Nagoya": [
 ("One stop only", "Osu. The #C-pla there has about 1,400 machines, more than the other two stores on this page put together, and the design borrows from Nagoya's coffee-shop breakfasts. The streets around it are full of anime, vintage and snack shops, so allow half a day."),
 ("In the evening", "Move on to Sakae. The Gashapon Department Store in the Nanairo building is open until 23:00, two hours later than Osu, and both areas are on the Meijo subway line."),
 ("On a port day", "LaLaport Nagoya Minato AQULS is close to Minato-ku Yakusho Station, on the line that ends at Nagoya Port and its aquarium. The store there is the largest of the area's Gashapon Department Stores and has a Bandai official shop inside."),
 ("What to look for", "Capsules based on Tokai brands. The Minato store carried goods from Sugakiya, the local ramen chain, when it opened. These lines come and go, so buy one if you see it.")],
"Fukuoka": [
 ("One stop only", "Canal City Hakata, with around 2,000 machines and a Bandai official shop. It is a seven-minute walk from Gion Station, and the mall has enough food and shops to fill a wet afternoon."),
 ("Between trains", "Two stores are at Hakata Station itself. One is on the 7th floor of the bus terminal beside the Hakata exit. The other is next to the subway ticket gates and open until 23:00, which makes it the last chance before a late train."),
 ("A Tenjin evening", "Gachagacha no Mori and #C-pla are both on the Nishidori side of Tenjin. Start with the first, which closes at 22:00. Then try #C-pla, open an hour longer, before a late bowl of ramen."),
 ("Flying home", "The airport is only two subway stops from Hakata, so use up your coins at the station before you go through the gates.")],
"Sapporo": [
 ("One stop only", "#C-pla in block 2 of the Tanukikoji arcade, with 1,200 machines. Its sister store in block 4 has 1,000. Look there for Hokkaido-only miniatures of local food and wine. The arcade has a roof, so you can walk between them in any weather."),
 ("Three in a row", "Add moyuk SAPPORO, whose basement holds a Gachagacha no Mori with 930 machines. It is also on Tanukikoji and open until 22:00. That gives you more than 3,000 machines without crossing the city."),
 ("Before the airport train", "Tokyu Department Store, two or three minutes from Sapporo Station, has a Bandai shop and a Gashapon Department Store together on the 9th floor. They close at 20:00."),
 ("In winter", "Go in the evening and keep daylight for the snow. Take a cloth bag: capsules on an icy pavement roll a long way.")],
"Hiroshima": [
 ("What to expect", "This is a one-store city on our list. Gashapon Department Store at Hatchobori has 410 machines, about an eighth of what Sunshine City in Tokyo offers. Come because you are in Hiroshima, not for the store alone."),
 ("When to go", "It is open until 23:00, so there is no reason to give it daylight. Spend the day at the Peace Memorial Park or on Miyajima, eat okonomiyaki downtown, and spin afterwards."),
 ("How to find it", "Take a streetcar to Hatchobori and look for the Don Quijote discount store. The machines are on the 7th floor. Don Quijote is a good place to break a note with a small purchase."),
 ("If you are heading east", "Osaka and Kyoto, both on the same Shinkansen route, have much larger stores. Save your bigger budget for there.")],
"Okinawa": [
 ("Which one", "Staying around Kokusai-dori? Go to the store inside the Junkudo bookshop at D-naha, between Makishi and Miebashi stations. It has about 400 machines. The Bandai shop at San-A Naha Main Place has 310, but opens at 9:00 and closes at 22:00, so it suits early starts and late evenings."),
 ("Without a car", "Both are near stops on the Yui Rail, the monorail that also serves Naha Airport. Get off at Omoromachi for Main Place. You can visit one on the way to your flight."),
 ("A plan for a rainy day", "Beach plans fail here in the rainy season and when typhoons pass. Main Place is a full shopping mall, so it can fill two or three hours with children. Check the hours if a typhoon is near, since shops close early."),
 ("Outside Naha", "We have not confirmed a large store beyond Naha. Resort areas on the main island may have a few machines in souvenir shops, but do not plan a trip around them.")],
"Kobe": [
 ("One stop only", "CAPSULE LAB at Nankinmachi, by Chinatown's east gate. Capcom runs it, it has about a thousand machines, and it is the place to look for Monster Hunter and Street Fighter capsules. The machines take coins only."),
 ("Two areas, one walk", "Start at Sannomiya with #C-pla in the Center Gai arcade, which closes at 20:30, earlier than the stores in Motomachi. Continue west through the arcades to Motomachi for Gachagacha no Mori, then finish in Chinatown. It takes about ten minutes on foot without stops."),
 ("If time is short", "Kobe Marui is next to JR Sannomiya Station and has #C-pla on two floors, so you can visit between trains."),
 ("From Osaka", "Kobe is an easy half-day from Osaka. The Capcom store is the reason to come for gachapon, because the #C-pla and Gachagacha no Mori chains have larger branches in Osaka.")],
"Nara": [
 ("Which one", "For a normal day with the deer and Todai-ji, choose Pon! Naramachi, about ten minutes on foot from Kintetsu Nara Station. It has 520 machines, a golden Buddha photo panel outside and a machine that changes foreign currency."),
 ("Watch the clock", "It closes at 18:00 and has irregular holidays. Go before you walk into Naramachi's old streets, not after dinner."),
 ("The bigger store", "#C-pla in the Nara Family mall has 672 machines, but it is at Yamato-Saidaiji, not in the sightseeing area. Kintetsu trains to Kyoto and Osaka both pass through that station, so stop on the way back instead of making a separate trip."),
 ("On a day trip", "If you are based in Osaka or Kyoto, their stores are larger and open later. In Nara, one quick visit is enough.")],
"Kanazawa": [
 ("Arriving by Shinkansen", "Forus is one minute from Kanazawa Station, and its 5th floor has two Bandai Namco stores side by side, about 800 machines in all. You can go before your hotel lets you check in."),
 ("With lunch at Omicho", "The market is opposite M'za, a department store with a Gachagacha no Mori on the 3rd floor. It has 770 machines and a change machine. It closes at 19:30, so treat it as a daytime stop."),
 ("After dinner", "#C-pla at the entrance to Tatemachi Street is open until 22:00, in the middle of the Katamachi restaurant area. It is the smallest of the three, with 526 machines, but some colours are sold only here."),
 ("In one day", "Station, market, then Katamachi makes a natural order, and the loop bus links all three. Kenrokuen Garden and the 21st Century Museum lie between the second and the third.")],
"Sendai": [
 ("One stop only", "#C-pla in the Sendai Blouge building on Ichibancho, with 1,406 machines over two floors. Its hours are not published, so check on the day. If it is shut, another #C-pla with 829 machines is on Clis Road, the arcade that leads back to the station."),
 ("Between trains", "Use the station exits. East for BiVi, with 660 machines and open until 22:00. West for Bandai's shop on the 7th floor of PARCO, with 300 machines and open until 20:00. If you have time for one, take the east side."),
 ("On foot", "From the west exit it is about 15 minutes to Ichibancho, mostly under arcade roofs. That makes the walk pleasant in rain or snow, and you pass food shops selling zunda, the local sweet made of green soybeans."),
 ("On the way north or south", "Sendai is a good place to break a Shinkansen trip between Tokyo and Aomori or Hokkaido. An hour is enough for the BiVi store and a quick lunch.")],
"Airport": [
 ("Best airport for a last spin", "Kansai. GACHA MATSURI on the 4th floor of Terminal 1 opens at 6:30, earlier than the shops in the city, and it is the only one of the three where we have confirmed machines near the gates after security."),
 ("Flying from Haneda", "Go up to the 5th floor of Terminal 3 before you join the security line. Gacha World is open from 10:00 to 21:00, so it is no use for a flight that leaves late at night or early in the morning. Spin when you check in, or do it in the city."),
 ("Flying from Narita", "The best row is in Terminal 2, in the basement corridor between the train gates and departures. You pass it if you come by train, but not by bus. Terminal 1 has Capsule Marche on the 5th floor of the Central Building, open from 5:00 to 23:00."),
 ("How much to keep back", "Three to five ¥100 coins buy one capsule at most machines. Banks and exchange counters usually do not take coins, so this is a better use for them than a drawer at home."),
 ("Packing", "Take the toys out and put the empty capsules in the return bin if there is one. A dozen capsules fill a carry-on, but the toys inside fit in a coat pocket.")],
}

DISTRICT_PICK = {
"shinjuku": [("Most to choose from", "#C-pla Adhoc Shinjuku, with about 2,200 lines on two floors. The two Subnade shops together have about 1,550 machines."),
 ("Coming out of the rain", "Subnade. The mall connects to Shinjuku and Seibu-Shinjuku stations, and its two shops add up to more than 1,500 machines."),
 ("Character goods and tiny bags", "The original Subnade store is known for Sanrio, Disney and Chiikawa lines and for miniature cosmetics and handbags."),
 ("Before a night out", "Go to Subnade before 21:00, eat in Kabukicho above it, and keep Adhoc for later.")],
"akihabara": [("New anime lines", "The Bandai shops on namco Akihabara's 4th floor, one minute from the JR station. Showcases display the popular new lines."),
 ("Odd things you will not see elsewhere", "Akihabara Gachapon Kaikan. It is a long-running shop with about 500 machines and some 50 new titles a month, many aimed at adults. The owner speaks English."),
 ("Capsules and other anime goods together", "Animate's ANNEX building, where two levels were given over to capsule toys in August 2026."),
 ("Short on time", "Choose between the two ends of the district. The Kaikan is six minutes from the JR station and Bandai's shops are one minute away.")],
"ikebukuro": [("The record-holder", "Gashapon Department Store in Sunshine City, with 3,220 machines. Lines are grouped by series, so look for the sign for yours instead of walking every row."),
 ("The other giant", "Yodobashi's 5th floor opened in June 2026 with about 3,000 machines, almost as many, and sits right at the station's east exit."),
 ("Late arrival", "gashacoco, two minutes from the east exit and open until 22:00. It is reported not to take credit cards, so bring cash."),
 ("How long to allow", "Two hours for the Sunshine City pair, one hour for the station pair. All four in one go is more than 8,900 machines, which is too many for most people.")],
"shibuya-harajuku": [("First-time visitors", "#C-pla Center-gai. It fills three floors and is a short walk from the scramble crossing."),
 ("Waiting for someone at Hachiko", "Dream Capsule is by the Hachiko exit, so it beats standing in the crowd."),
 ("Japan-themed and cute", "#C-pla+ on Takeshita Street in Harajuku. The street is quietest in the morning and very crowded on weekend afternoons.")],
"asakusa-ueno": [("With Senso-ji", "The Hanayashiki pair: 420 machines at the Gashapon Department Store and 300 at Bandai's own shop, both outside the park's paid area."),
 ("Pandas", "Dream Capsule at Ueno Marui keeps panda capsules in stock all year, though the zoo's last giant pandas went back to China in January 2026."),
 ("Before a Shinkansen", "Bandai's shop on Tokyo Character Street, under Tokyo Station, until 20:30. Allow for the walk: the station is large."),
 ("In bad weather", "Start in Ueno. Hours at Hanayashiki can change with the weather.")],
"namba": [("Off the airport train", "Go down to #C-pla in Namba CITY's basement. The mall is part of Nankai Namba Station, where trains from Kansai Airport arrive, and the shop is beside the tax-free counter."),
 ("Osaka souvenirs", "The same store is known for its torii-gate magnets."),
 ("Anime fans", "Nipponbashi. Gachagacha no Mori is on the otaku street, among the figure and model shops."),
 ("Latest closing", "#C-pla+ in the Shinsaibashi-suji arcade, until 23:00.")],
"umeda": [("The biggest", "Gachagacha no Mori Chayamachi, with 2,400 machines. It is open an hour longer, until 22:00, on Fridays and Saturdays."),
 ("Paying without coins", "HEP FIVE, the building with the red Ferris wheel. The 9th floor has cashless Smart Gashapon machines as well as bill changers."),
 ("With a view", "The Bandai shop in the Umeda Sky Building's east tower. More machines are upstairs at the observatory, but you need a ticket for those."),
 ("Last stop of the night", "The OS Building shop is at street level and open until 24:00.")],
}

# /best/ index: how to choose (written by hand)
BEST_INTRO = [
 ("Biggest is not always best", "A store with 3,000 machines is fun once. It is also slow: most people look at every row before they spend a coin. If you have less than an hour, a store with 500 to 800 machines near your next stop is the better choice."),
 ("Closing time decides more than size", "Stores inside malls and department stores usually shut at 20:00 or 21:00, with the building. Street-level shops and arcades are the ones open until 22:00 or 23:00. Plan the mall store for the afternoon and the street shop for after dinner."),
 ("Station stores save the most time", "You pass Kyoto, Hakata, Sendai or Kanazawa Station anyway. A store there costs you ten minutes, while the biggest store in the same city may cost you an hour with the train."),
 ("Match the chain to the toy", "Bandai's shops and the Gashapon Department Stores are strongest for anime. #C-pla has more food miniatures, Japan-themed capsules and its own originals. Gachagacha no Mori is a good bet for Sanrio, Chiikawa and tiny everyday objects."),
]
GUIDES_INTRO = [
 ("Never tried one?", "Read the step-by-step page first, then the price page. Together they take about five minutes and cover what goes wrong on a first try: not enough coins, or a handle that will not turn."),
 ("Only have a card?", "Go straight to the cashless page. Some machines take IC cards or QR payments, but they are the minority, so you will still want a few ¥100 coins."),
 ("Chasing one toy?", "Start with the secret items page to learn how to read the machine card, then use the brands page to see which chain is likely to stock the line."),
 ("Buying for people at home?", "The souvenirs page covers what is light, flat and clearly Japanese. The etiquette page has the part on getting it all home."),
]
