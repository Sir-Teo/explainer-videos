# Industry, Built: Part 39, Media and Streaming

Part 39 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the fourth of Act VII, *Information*. It asks: why did the most profitable arrangement in
entertainment collapse, and has what replaced it ever paid? It answers with Netflix's Forms 10-K for 2012 to 2025, its 10-Q
for the third quarter of 2026 and its letters to shareholders of 2022; Disney's 10-Ks for fiscal 2013 and 2026; the 10-Ks for
2025 of Charter, Comcast, AMC Entertainment and Paramount Skydance; the Forms 8-K completing the purchases of Warner Bros.
Discovery (6 October 2026) and Roku (6 November 2026); the SEC company facts of twenty-three media companies; the BLS's
cable prices, film jobs and broadcast prices; and the Works' studio. The answer: its content is a lottery that pays only
across a slate, sold window by window, and its cash came from a bundle that made every home pay for everything, until
streaming let homes choose. What replaced it has paid for one company, at a scale of three hundred million members; for the
rest the answer has been to merge, and 2026 was the year they did.

It opens on the bundle's reach (ESPN in 99 million homes in 2013; Disney's main channels in about 54 million in 2026), on
Netflix's growth from 30 million paying members in 2012 to 302 million in 2024, and on 2026's deals. From there it covers:

- Run it: green-light a slate. Thirty pitches costing $60m each, money for ten; a title's revenue multiple is lognormal (the
  median title earns 0.55x its cost, the average about 1x; 47% earn under half their cost, 2% over five times). The viewer
  chooses among three rules before seeing what they do: any ten, the ten rated best, or only the five rated best. Picked at
  random the slate returns about 2% a year and loses money in 59 years of 100; picked by judgment with an error as large
  as the spread of outcomes, 63% and 15 years in 100, yet 52% of titles still lose and the biggest title brings in about 30%
  of the year's revenue. The five best-rated return 99% on the money spent but earn $298m a year against $378m for ten,
  because the pitches rated sixth to tenth still earn more than they cost. Better judgment returns up to 115%;
- one film, sold five times: the windows from cinema to library; a $300m film's revenue by window; amortization against
  forecast revenue; Netflix's $17.1bn of content added and $16.4bn amortized in 2025;
- the bundle: two viewers and two channels; the Works' bundle earning 30% more than separate sale with twenty channels and
  60% more with sixty, reaching 81% of viewers; ESPN's $18.6bn; the homes; Charter's video revenue from $16.4bn to $13.7bn
  and its programming costs from $9.7bn to $8.8bn;
- the streamer: Netflix's revenue and operating income since 2010; its margin from 13% (2019) to 29.5% (2025) and 34.6% in
  the third quarter of 2026; 38 cents of each dollar added as content; over 100 million households sharing in 2022; members
  added each year, 41 million in 2024; $2.8m of revenue per employee;
- the old groups: Disney's $102bn (Experiences $39.6bn) and its segment operating income up 12%; Comcast's Media segment
  down 3.8%; Paramount+'s 78.9 million subscribers;
- an intermission: pay-television prices up 136% since 2000 against 100% for all prices; motion picture jobs; television
  stations' prices flat since 2001; Netflix's revenue at 4.5 times the US and Canadian box office;
- cinema and popcorn: the box office from $11.4bn (2019) to $8.7bn (2024); attendance from 1,244 million to 760 million;
  AMC paying 48% of ticket revenue as film rent and spending 20 cents of each food dollar on the food; $12.09 a ticket and
  $7.62 of food per visitor; IMAX; AMC's operating losses since 2020;
- a subscriber's arithmetic: subscribers settle at new subscribers over churn (80 million at 2.5% a month with 2 million
  a month); a subscriber at $15 is worth $1,000, $600 or $300 at churn of 1.5%, 2.5% or 5%; Netflix's $11.57 a month per
  member in 2024; Disney's bundle of Disney+, Hulu and ESPN;
- 2026, the great consolidation: Netflix's agreement for Warner Bros.' studios and HBO (December 2025), Paramount Skydance's
  winning bid (February 2026) and $2.8bn fee to Netflix, completion at $31.02 a share (October), Fox's purchase of Roku
  (November); the five-year margins of buyers and seller;
- the landscape, November 2026: seventeen American companies and China's iQiyi (Form 20-F, in yuan at the Federal
  Reserve's H.10 annual average) by revenue and five-year median margin; a typical year's operating income in dollars; the
  map, with Tencent Video, the BBC, JioStar, Zee, CJ ENM and Toho named but not measured;
- *Called it?*: Netflix's forecasts of +2.5 million members for the first quarter of 2022 and -2.0 million for the second,
  against -0.2 million and -1.0 million; and this series' call of 50% that Netflix's 2027 revenue reaches $57bn;
- paid for by the hit: the answer, and the console under the television: Part 40, video games.

## Build it

```bash
python -m videos.industry.industry39.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry39 -q l  # the whole part, silent preview
python tools/build.py industry39                           # 1080p30 with narration
python -m videos.industry.labs 39                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_studio.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p39.py`) or comes from the Filing Room: the companies'
accounts (`sec_media.csv`) and the BLS's series (`fred_media.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | The bundle and the binge | The bundle's reach then and now; Netflix's members; 2026's deals; the title |
| 1 | Run it: green-light a slate | The pitches; the spread of returns; the choice; any ten; the ten best; the five best; what judgment is worth; the hit; the lesson |
| 2 | One film, sold five times | The windows; revenue by window; amortization; a streamer's content |
| 3 | The bundle | Two viewers; the Works' bundle; who buys; sport; the homes; Charter; the lesson |
| 4 | The streamer | Revenue and profit; margins; content spending; the latest quarter; sharing; members added; people; the lesson |
| 5 | The old groups in the new business | Disney's revenue; the parks; Disney's profit; Comcast; Paramount+; the lesson |
| — | Intermission | Pay-television prices; film jobs; television stations; a streamer against the cinemas |
| 6 | Cinema and popcorn | The box office; attendance; the ticket; the counter; per visitor; IMAX; AMC's profits |
| 7 | A subscriber's arithmetic | The bath; where a service settles; what a subscriber is worth; Netflix's number; bundles again |
| 8 | 2026: the great consolidation | Warner Bros.' two bidders; the fee; Roku; the margins; why |
| 9 | The landscape, November 2026 | Revenue against margin; operating income in dollars; the map |
| 10 | Called it? | Netflix's 2022 forecasts; what followed; this series' call; what to watch |
| — | Paid for by the hit | The answer; Part 40, video games |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' studio is `explainer/industry/works/studio.py`. Each year
thirty pitches arrive; a title's revenue as a multiple of its $60m cost is lognormal with log median -0.6 and log spread
1.1; the studio rates each pitch with a normal error of log spread 2.0 and makes the ten it rates best (or ten at random,
or the ten that will earn most). Results average 4,000 simulated years. The film's windows are this series' assumed shares
(cinema 35%, home 12%, pay television and streaming 30%, free television 8%, library 15%); amortization follows the
individual-film-forecast method. The bundle gives 4,000 viewers channels worth nothing with probability 0.7 and otherwise
an exponential amount with mean $10 a month, and compares the best single-channel prices with the best bundle price. A
service's steady state is new subscribers over monthly churn; lifetime revenue is price over churn. Netflix's revenue per
member divides its 2024 revenue by the average of its members at the ends of 2023 and 2024. Margins in the landscape are
medians of the last five fiscal years. The 2026 estimate of Netflix's revenue adds to the first nine months the fourth
quarter of 2025 grown at the third quarter's rate.

## Problems and solutions

**1.** *A title's revenue multiple is lognormal with log median -0.6 and log spread 1.1. What are the median and the mean
multiple, and why does the gap matter to a studio?*

*Solution.* Median e^-0.6 = 0.55; mean e^(-0.6 + 1.21/2) = e^0.005 = 1.005. The typical title loses 45% of its cost, but the
few hits lift the average to break-even: a studio needs enough titles a year for the hits to arrive.

**2.** *A film costs $200m and is forecast to earn $231m in its first year, $24m in its third and $45m in its fifth. How
much of its cost is charged each year under the individual-film-forecast method?*

*Solution.* Total forecast $300m. Year one: 200 x 231/300 = $154m; year three: 200 x 24/300 = $16m; year five: 200 x 45/300 =
$30m. If the forecast falls later, the unamortized cost is written down.

**3.** *Two viewers value a sports channel at $9 and $1 and a news channel at $1 and $9. What do the channels earn sold
separately at the best prices, and as a bundle?*

*Solution.* Separately: at $9 each channel sells to one viewer, $18 in all (at $1 each, $4). Together at $10 both buy: $20.

**4.** *A service signs 2 million subscribers a month and 2.5% of its subscribers leave each month. Where does it settle?
If it cuts churn to 2%, and each subscriber pays $15 a month, what happens to its subscribers and to a subscriber's lifetime
revenue?*

*Solution.* 2 / 0.025 = 80 million; at 2%, 100 million. Lifetime revenue rises from 15 / 0.025 = $600 to 15 / 0.02 = $750.

**5.** *AMC took in $2,653m from tickets and paid $1,275m in film rent; it sold $1,671m of food and drink that cost $327m.
What share of the ticket went to the studios, and what did each dollar at the counter leave after the food?*

*Solution.* 1,275 / 2,653 = 48% to the studios. Counter: 1 - 327 / 1,671 = 80 cents a dollar.

## Glossary

- **Bundle:** channels sold only together, at one price.
- **Affiliate fee:** what a distributor pays a channel per subscriber, whether watched or not.
- **Window:** a period in which a film is sold through one kind of outlet before the next.
- **Amortization of content:** charging a film's or series' cost against the revenue it earns over time.
- **Slate:** a studio's set of titles for a year.
- **Churn:** the share of subscribers who cancel in a period.
- **Lifetime revenue:** what a subscriber pays before leaving.
- **Film rent:** the share of ticket revenue a cinema pays the studio.
- **Paid net additions:** new paying members less those who left.
- **Termination fee:** a payment due when one party ends a merger agreement.

## Lab and interactive

- `python -m videos.industry.labs 39`: the slate by judgment and chance; the spread of returns; windows; the bundle; a
  subscriber's arithmetic; Netflix's members and margins; the bundle's reach; the cinema's split; 2026's deals; and this
  series' call.
- The interactive (course site): green-light a slate. Set the pitches, the titles you can make, how unpredictable hits are,
  the median title's multiple and your judgment, and see your titles best to worst against a random slate, and the return
  by judgment.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p39.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: Netflix's Forms 10-K for 2012, 2015, 2018, 2021, 2024 and 2025, its 10-Q for the third quarter of 2026 and its
  letters to shareholders of 20 January, 19 April and 19 July 2022 (Forms 8-K, exhibit 99.1); Disney's Forms 10-K for fiscal
  2013 and 2026; the 10-Ks for 2025 of Charter, Comcast, AMC Entertainment and Paramount Skydance; the Forms 8-K of Warner
  Bros. Discovery (6 October 2026) and Roku (6 November 2026); the company facts of twenty-three companies.
- FRED: the BLS's CPI for cable, satellite and live streaming television and for all items, employment in motion picture
  and video industries, and the producer price index for television broadcasting stations.
