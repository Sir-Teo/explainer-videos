# Industry, Built: Part 40, Video Games

Part 40 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the fifth of Act VII, *Information*. It asks: how did games become one of the biggest
businesses in entertainment, and who takes the 30%? It answers with Take-Two's Forms 10-K for fiscal 2024, 2025 and 2026,
its 10-Q to September 2026 and its Forms 8-K of 9 and 20 November 2026; Electronic Arts' 10-K for fiscal 2026 and its 8-K of
4 August 2026; Activision Blizzard's 8-K of 13 October 2023; Microsoft's 10-K for fiscal 2026; Sony's Form 20-F for the
year to March 2026; Roblox's 10-Q for the third quarter of 2026; the orders in *Epic Games v. Apple* of 10 September 2021
and 30 April 2025; the SEC company facts of twelve games companies, NetEase's Form 20-F among them; Tencent's annual
results, Nintendo's consolidated highlights, Krafton's IR factsheet and CD Projekt's key financial data; the Government of
India's backgrounder on its online gaming law; the BLS's prices for game software, toys and all
consumer goods; and the Works' console. The answer: the console makers sell their boxes near or below cost and take a fee
on every game, because players and developers follow each other and the market tips; the stores, on consoles and phones,
take 30% of copies that cost nothing to deliver; and the publishers have turned their biggest games into services, so that
a few hits, and a few heavy spenders inside them, carry the whole business.

It opens on Grand Theft Auto VI's first day, 19 November 2026: $3.79bn of retail sales by Take-Two's own estimate, 32.5
million copies sold before release, and more than half as much in a day (56%) as all the net bookings of its previous
year. From there it covers:

- Run it: launch a console against a rival at $499 with a 30% fee. First a choice: A, $449, fifty under; B, $499, level;
  C, $549, fifty over. A wins, and the sweep finds no better price. The box costs $500 to make at launch, 8% less each year;
  100 million households; players choose by a logit on price and the log of the library, developers by what a game can
  earn after the fee. The best price is $449: the boxes lose $0.45bn in the first year and earn $2.44bn over seven years,
  the games' fee $6.42bn, $8.85bn in all. $50 under the rival wins 69% of owners and 520 games against 108; level, half;
  $50 over, 31%. At $449 the best fee is 40% ($9.84bn); at 70% the rival ends with six times your games. The richer the
  games, the cheaper the box ($474, $449 and $399 when owners spend $30, $60 and $150 a year). Both levers at once: a $324
  box and a 70% fee, $12.03bn, which the series reads against the other doors real developers have;
- a game's dollar: a $70 game leaves the publisher about $38.50 after a 30% store and 15% for marketing; the Epic Games
  Store's 12% leaves $51.10; a $5m game pays back after 130,000 copies, a $300m game after 7.8 million; Apple's 30%, about
  70% of App Store revenue from games and that 70% from under 10% of customers;
- the console makers: Sony's game sales by kind (digital software up 25%, network services up 40%, hardware down 18% in
  two years); its segment operating income from ¥290bn to ¥463bn; Microsoft's Xbox revenue from $23.5bn to $21.8bn;
  Nintendo's launch year of the Switch 2 (19.86 million sold to March 2026): sales doubled to ¥2,313bn while gross profit
  fell from 61% to 39% of sales and operating profit rose 27%;
- hits and sequels: the Grand Theft Auto series (over 465 million copies shipped, the fifth game over 225 million); the
  Works' slate from Part 39 with sequels, returning 29% a year against 63% for new ideas, with milder bad years (-$18m
  against -$60m) and smaller great ones; Take-Two's net bookings before the launch;
- the game that never ends: live services 71% of Electronic Arts' revenue, recurrent consumer spending 78.1% of
  Take-Two's; Ultimate Team; EA's net bookings of $8.03bn against revenue of $7.53bn; mobile 50.1% of Take-Two's revenue;
- an intermission: game software publishers' prices up 2.5% since 2013 against 45% for all prices; the CPI for toys at 28%
  of their 2000 price; the big publishers' revenue since 2009; GameStop's revenue from $9.6bn to $3.6bn;
- free to play: Roblox's 138 million daily players, 1.3% of whom pay, about $10 a day each; $403m paid to creators in a
  quarter; half the hours in fifty games; its losses;
- the stores and the courts: Apple's anti-steering rules; the 2021 ruling; the 27% commission on purchases through a link;
  a $10 purchase three ways; the April 2025 finding of willful violation and the referral for contempt;
- the buyers: Microsoft's $75.4bn for Activision Blizzard (ten times its sales, 45 years of its operating income);
  Electronic Arts taken private at $210 a share by Saudi Arabia's Public Investment Fund, Silver Lake and Affinity Partners;
  what the buyers got;
- the landscape, November 2026, in five regions: eleven companies by revenue in dollars and five-year median margin,
  with China's NetEase (twice the size of Electronic Arts, keeping 27 cents of each dollar), Korea's Krafton (40%) and
  Poland's CD Projekt (40%) beside the American filers; the giants by games revenue in dollars at 2025's average rates
  (Tencent $33.6bn, Sony $31.3bn, Microsoft $21.8bn, Nintendo $15.5bn, NetEase $12.8bn, then EA, Take-Two, Roblox,
  Krafton and CD Projekt); India's online games market of INR 232bn ($2.8bn) in 2024, 77% of it from money games, which
  an Act of August 2025 banned from May 2026; operating income in dollars; the map;
- *Called it?*: Take-Two's dates for Grand Theft Auto VI (autumn 2025, then 26 May 2026, then 19 November 2026, which held),
  and our call of 60% that Take-Two's fiscal 2027 net bookings reach $8.2bn;
- paid for by the players who stay: the answer, and a song played through headphones: who is paid for it, and how much?
  Part 41, music, books and creators.

## Build it

```bash
python -m videos.industry.industry40.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry40 -q l  # the whole part, silent preview
python tools/build.py industry40                           # 1080p30 with narration
python -m videos.industry.labs 40                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_console.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p40.py`) or comes from the Filing Room: the companies'
accounts (`sec_games.csv`) and the BLS's series (`fred_games.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Three point eight billion dollars in a day | Grand Theft Auto VI's first day; one day against a year; the series; the buyers; the title |
| 1 | Run it: launch a console | The board; players and developers; A, B or C; fifty dollars; profit by price; where the profit comes from; year by year; richer games; the fee; the lesson |
| 2 | A game's dollar | The split; the Epic Games Store; break-even copies; the App Store; the lesson |
| 3 | The console: boxes and royalties | Sony's sales; its profit; subscriptions; Xbox; Nintendo's launch year; the lesson |
| 4 | Hits and sequels | The franchise; sequels as insurance; waiting for the game; bookings; the lesson |
| 5 | The game that never ends | Live-services shares; Ultimate Team; bookings against revenue; mobile; the lesson |
| — | Intermission | Game prices; toys; the publishers' revenue; the shop that sold discs |
| 6 | Free to play | Payers; spending; creators; concentration; the money; the lesson |
| 7 | The stores and the courts | The rule; the ruling; Apple's response; a $10 purchase; contempt; the lesson |
| 8 | The buyers | Activision Blizzard; Electronic Arts; what the buyers got; the multiple; why |
| 9 | The landscape, November 2026 | Revenue against margin; the giants in dollars; India; operating income in dollars; the map |
| 10 | Called it? | Take-Two's dates; the verdict; our call; what it needs; what to watch |
| — | Paid for by the players who stay | The answer; a song through headphones: Part 41, music, books and creators |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' console is `explainer/industry/works/console.py`. Two
consoles launch together into 100 million households; each year 30% of the households without one decide, choosing your
console, the rival's or none by a logit with utility 0.9 ln(games) - 0.006 x price, against 1.5 for none. An owner spends
$60 a year on games with the launch library of 60, growing with the library to the power 0.3. A year's new games are a
pool that grows with the square root of what a game can expect to earn after the fee (0.2% of a platform's game spending
for four years, against a $30m budget), split between the consoles in proportion to that net revenue cubed. The box costs
$500 at launch and 8% less each year; your profit is the boxes' margin plus your fee on games. The price sweep runs $299
to $699 in steps of $25; the joint search adds fees from 0% to 90%. The sequel comparison reruns Part 39's slate with a
sequel's log median of -0.1 and log spread of 0.6. A game's dollar assumes 15% for marketing; break-even copies divide a
budget by what the publisher keeps. The $10 purchase assumes a card processor's 3%. Margins in the landscape are medians of
the last five fiscal years; Activision Blizzard is left out of the landscape, having been bought in 2023. Foreign
currencies are converted at the Federal Reserve's 2025 average rates (FRED's annual H.10 series: yuan, yen, won, and the
euro); the zloty at the ECB's 2025 average rate against the euro, crossed with the dollar's; India's rupees at 2024's
average (FRED). Tencent's games revenue is its Domestic plus International Games; Sony's is its Game & Network Services
segment; Nintendo's is its whole company; NetEase's is its games and related value-added services. Krafton's and CD
Projekt's five-year margins are from their own reports (2021-2025).

## Problems and solutions

**1.** *A console costs $500 to make and sells for $449; its maker takes 30% of every game sold on it. If an owner spends
$60 a year on games, how many years until the maker has made back the loss on one box?*

*Solution.* The loss is $51; the fee brings 0.3 x 60 = $18 a year, so a little under three years (51 / 18 = 2.8). As the
box gets cheaper to make and the library grows, the maker earns on both, which is why it can start below cost.

**2.** *A $70 game is sold through a store that takes 30%, and its publisher spends 15% of the price on marketing. How many
copies must a $150m game sell to pay back its budget? Through a store taking 12%?*

*Solution.* At 30%: 70 x (1 - 0.30 - 0.15) = $38.50 a copy, so 150m / 38.5 = 3.9 million copies. At 12%: 70 x 0.73 = $51.10
a copy and 2.9 million copies: the store's rate alone moves the break-even by a quarter.

**3.** *A free game has 138 million daily players, 1.3% of whom pay, spending $9.98 a day each. What does it earn a day,
and what per player? If the share who pay rises to 1.5%, by how much does revenue rise?*

*Solution.* 138m x 0.013 = 1.79 million payers; 1.79m x 9.98 = $17.9m a day, or $0.13 per player. At 1.5%, revenue rises
by 0.2/1.3 = 15%, to about $20.7m a day: a small change in the share who pay moves the whole business.

**4.** *Under Apple's 2024 rules a developer paid 27% on a purchase made through a link out of its app, and a card processor
about 3% on its own website. What did a $10 purchase cost the developer through the link, against inside the app? After
the court's 2025 order removed the commission on such purchases?*

*Solution.* Through the link: $2.70 + $0.30 = $3.00, the same as the $3.00 inside the app, so the link saved nothing. After
the order: $0.30, saving $2.70 of every $10 that players can be persuaded to spend outside the app.

**5.** *A publisher booked $2.99bn in the first half of its year and gives an outlook of $8.0bn to $8.2bn for the whole year.
What must the second half bring for the top of the outlook, and how does it compare with the $6.72bn of the whole previous
year?*

*Solution.* 8.2 - 2.99 = $5.21bn, which is 78% of everything booked in the previous twelve months, in six months. Only a very
large launch in the second half makes that plausible, which is why the outlook was set just before one.

## Glossary

- **Platform fee (royalty):** the share of each game's price that a console maker or store keeps.
- **Two-sided market:** a business that serves two groups, here players and developers, each of whom values the other.
- **Tipping:** a market's slide toward one platform once it leads on both sides.
- **Net bookings:** what players committed to spend in a period, before deferring revenue for content still to come.
- **Deferred revenue:** money received for goods or services not yet delivered.
- **Live services:** content, currency and items sold inside a game after its release.
- **Free to play:** a game given away, paid for by the few players who buy inside it.
- **Anti-steering:** a store's rule forbidding apps to tell users about other ways to pay.
- **Sold-in:** copies sold to stores and players, as publishers count units.
- **Take-private:** a purchase of a listed company that ends its listing.

## Lab and interactive

- `python -m videos.industry.labs 40`: the console generation by price and by fee; richer games; both levers; a game's
  dollar and break-even copies; the link; live services; free to play; the platforms; the deals; and this series' call.
- The interactive (course site): launch a console. Set your price, your fee, the rival's price, what owners spend and how
  strongly developers follow the money, and see your profit by price and the games on each console year by year.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p40.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: Take-Two's Forms 10-K for fiscal 2024, 2025 and 2026, its 10-Q to 30 September 2026 and its Forms 8-K of 9 and
  20 November 2026; Electronic Arts' 10-K for fiscal 2026 and Form 8-K of 4 August 2026; Activision Blizzard's Form 8-K of
  13 October 2023; Microsoft's 10-K for fiscal 2026; Sony's Form 20-F for the year to March 2026; Roblox's 10-Q for the
  third quarter of 2026; the company facts of twelve companies.
- *Epic Games, Inc. v. Apple Inc.*, No. 4:20-cv-05640-YGR (N.D. Cal.): the Rule 52 Order of 10 September 2021 and the order
  of 30 April 2025 granting Epic's motion to enforce the injunction (via CourtListener's RECAP archive).
- FRED: the BLS's producer price index for game software publishers, the CPI for toys, and the
  CPI for all items; the Federal Reserve's exchange rates.
- Tencent Holdings, annual results for 2025 (HKEXnews, 18 March 2026); Nintendo, Consolidated Financial Highlights of 8
  May 2026; NetEase, Form 20-F for 2025; KRAFTON, IR factsheet for the first quarter of 2026; CD PROJEKT, key financial
  data; the European Central Bank's zloty reference rate.
- Press Information Bureau, Government of India, *A New Era of Online Gaming Governance* (30 April 2026), on the Promotion
  and Regulation of Online Gaming Act, 2025.
