# Industry, Built: Part 38, Advertising

Part 38 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the third of Act VII, *Information*. It asks: how does attention get a price, and who
collects it? It answers with the Forms 10-K for 2025 of Alphabet, Meta, Amazon, The Trade Desk, Omnicom and AppLovin; the
10-Qs for the third quarter of 2026 of Alphabet, Meta and The Trade Desk; the Forms 20-F of Alibaba, PDD, Baidu and WPP
and the annual results of Tencent and LY Corporation; the SEC company facts of twenty-three platforms,
ad-technology firms, agencies, publishers and billboard owners; the memorandum opinions in *United States v. Google LLC* on
search (5 August 2024), its remedies (2 September 2025) and advertising technology (17 April 2025); Google's announcements
on third-party cookies of 2020 and 2025; Blake, Nosko and Tadelis's eBay experiments; the BLS's advertising prices and
newspaper employment; and the Works' auction and publisher. The answer: by auction, on every page that carries ads, ranked
by bid and quality and priced at the next bid down; every ad earns money now and costs a little attention later; search
sells what people want and feeds sell who they are; on the open web the money passes through many hands. It is collected
by whoever owns the users, the auction and the data to prove an ad worked: today, above all, Google, Meta and Amazon,
and in China, Alibaba, PDD and Tencent.

It opens on the auction behind a search page; on 2025's advertising revenue ($295bn at Google, $196bn at Meta, $69bn at
Amazon, against all of Omnicom's $17.3bn); on Meta's 3.58 billion daily users and $57 of revenue from each; and on the
court's finding that US digital advertising grew from about $20bn in 2008 to over $200bn in 2021. From there it covers:

- Run it: a publisher's ad load. In the Works, an app with 10 million users seeing 400 pages a year, growing 15% and losing
  8% a year with no ads and 2.5% more for each ad slot; ten advertisers bid about $1 a click; the top slot is clicked 4% of
  the time. Posed first as a choice (one slot, three or four, or eight: which earns most over five years?). A thousand
  pages earn $74 with one slot, $118 with three and $129 with eight, while the price of a thousand ads
  falls from $74 to $16. Eight slots earn the most in the first year ($516m) but leave 5 million users; three or four earn
  the most over five years, about $2.3bn;
- the auction: five advertisers ranked by bid times quality; a $3 bid comes third and pays $2.75 a click; the generalized
  second price; revenue per thousand pages from $19 with two bidders to $184 with twenty; a reserve of 60 cents lifting a
  thin market's revenue 6% with 30% of slots empty; Google's paid clicks +6% and cost per click +7% in 2025;
- search: Google Search & other at $175bn, $198bn and $225bn (2023-25), up 12% in the third quarter of 2026; traffic
  acquisition costs of $59.9bn (20.3% of advertising revenue); $26.3bn paid for defaults in 2021, four times its other search
  costs, and about $20bn to Apple in 2022; an 89.2% share of queries; the court's finding of monopoly and its remedy (no sale
  of Chrome; no exclusive contracts; payments still allowed);
- the feed: Meta's advertising at $132bn, $161bn and $196bn, up 26% in the third quarter of 2026; impressions +12% and price
  per ad +9% in 2025; $57 per daily person; the apps' $102bn of operating income against Reality Labs' $19bn loss; YouTube's
  ads from $31.5bn to $40.4bn;
- the open web: an advertiser's dollar through an agency (5 cents), a buying platform (21), data (4) and an exchange (14) to
  the publisher (57); The Trade Desk's $13.4bn of gross spend and $2.9bn of revenue, flat in the third quarter of 2026;
  Google Network's decline; the court's finding of AdX's durable 20% take and Google's 91% of publisher ad servers;
  AppLovin's 76-cent operating margin;
- an intermission: newspaper publishers' employees from 480,000 (1987) to 82,000 (2025); print, television and radio
  advertising prices flat or falling since 2009 while consumer prices rose 57%; internet advertising prices up 39% since
  December 2022;
- does it work?: credit against cause; experiments; eBay's brand ads, whose clicks came back 99.5% through ordinary results;
  its non-brand ads' return of +4,100% by the usual method and -63% by experiment;
- privacy and targeting: targeting in the Works (advertisers' value -24%, the publisher's revenue -4%, advertisers' gain
  halved); Meta's account of Apple's 2021 change;
- agencies and the shop as an ad network: commissions on media; Omnicom's $17.3bn and its merger with Interpublic on 26
  November 2025; the agencies against Alphabet and Meta since 2010; WPP's £13.6bn; Amazon's advertising from $46.9bn to
  $68.6bn;
- the landscape, November 2026: twenty companies by revenue and five-year median margin; three sellers' $560bn; a typical
  year's operating income in dollars; the large sellers beyond America in their latest year, in dollars: Alibaba's
  customer management revenue ($48.4bn, 34% of its revenue, some of it commissions), PDD's online marketing ($30.3bn, 50%),
  Tencent's marketing services ($20.2bn, up 19%), Baidu's online marketing ($9.4bn, down 16% since 2023 'primarily due to
  our ongoing AI transformation'), LY Corporation's media business ($4.9bn; internet advertising now half of Japan's
  ¥8.06 trillion of advertising, by Dentsu's count) and WPP ($17.9bn of revenue, 2.8 cents of operating profit a dollar);
  the map, with Alibaba, PDD and LY added;
- *Called it?*: Google's 2020 plan to end third-party cookies in Chrome within two years, against its 2025 decisions to keep
  them and retire most replacements; and our call of 55% that Google Search & other revenue reaches $280bn in 2027;
  what to watch;
- attention, auctioned: the answer, and Part 39's question: if a streaming service already charges you every month, why
  would it want to sell your evening to advertisers as well?

The landscape covers four of the five regions the series follows: America; China (Alibaba, PDD, Tencent and Baidu
measured, ByteDance named); Europe (WPP measured; Publicis and Havas named); and Japan (LY Corporation measured, Dentsu
named). India is not yet measured. The landscape and *Called it?* are the dated chapters, re-rendered at each yearly
refresh; the rest are durable.

## Build it

```bash
python -m videos.industry.industry38.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry38 -q l  # the whole part, silent preview
python tools/build.py industry38                           # 1080p30 with narration
python -m videos.industry.labs 38                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_ads.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p38.py`) or comes from the Filing Room: the companies'
accounts (`sec_ads.csv`) and the BLS's series (`fred_ads.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | The auction you never see | A search page's auction; 2025's advertising revenue; Meta's users; the old media and the new; the title |
| 1 | Run it: a publisher's ad load | The app; who buys its pages; what a page earns; the first year; the users; five years; the lesson |
| 2 | The auction | The bids; the ranking; the prices; competition; a reserve; Google's clicks and prices |
| 3 | Search: selling intent | Revenue; this year; traffic acquisition; defaults and Apple; the cost of the doors; the ruling; the remedy |
| 4 | The feed: selling attention | The feed; Meta's revenue; impressions times price; per person; margins; history; YouTube |
| 5 | The open web and its middlemen | The dollar's chain; The Trade Desk; Google Network; the ad-tech ruling; AppLovin; two kinds |
| — | Intermission | Newspaper jobs; print, TV and radio prices; internet prices |
| 6 | Does it work? | Credit and cause; experiments; eBay's brand ads; return by method; the lesson |
| 7 | Privacy and targeting | Matching; the Works with and without; who gains; Apple's change; the lesson |
| 8 | Agencies and the shop as an ad network | The agency model; Omnicom; agencies against platforms; the merger; retail media; Amazon |
| 9 | The landscape, November 2026 | Revenue against margin; three sellers; operating income in dollars; beyond America; the map |
| 10 | Called it? | Google's cookie plan; what happened; our call; what to watch |
| — | Attention, auctioned | The answer; Part 39's question |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' advertising is `explainer/industry/works/ads.py`. Each page
view runs a generalized second-price auction among ten advertisers whose value of a click is lognormal (median $1, log
standard deviation 0.6), multiplied by a lognormal match with the viewer (0.8) and a lognormal ad quality (0.3); with
targeting each bids its value for this viewer, without it its value for an average viewer. Ads are ranked by bid times
quality; each winner pays, per click, the next ad's score divided by its own quality, at least the reserve; slot k is clicked
4% x 0.6^k of the time times the ad's quality. Revenue per page is averaged over 4,000 auctions. The publisher starts with 10
million users seeing 400 pages a year; each year users grow by 15%, less 8% and 2.5% for each ad slot. The open web's chain
applies, in turn, an assumed 5% agency fee, The Trade Desk's revenue over its gross spend (21.6%), an assumed 5% for data
and verification, and the court's 20% for Google's exchange. Margins in the landscape are medians of the last five fiscal
years. The 2026 estimate for Google Search & other adds to the first nine months the fourth quarter of 2025 grown at the
third quarter's rate. The table beyond America shows each company's latest fiscal year in dollars, as each reports its
advertising (Alibaba: customer management revenue, which includes some commissions; PDD: online marketing services and
others; Tencent: marketing services; Baidu: online marketing services; LY: the media business, mainly advertising; WPP:
all revenue), with its share of the company's revenue; yuan at the H.10 averages for 2025 (7.1875) and, for Alibaba, April
2025 to March 2026 (7.1002); LY's yen at the average for April 2025 to March 2026 (150.74); WPP's pounds at the 2025
average ($1.3192).

## Problems and solutions

**1.** *Three advertisers bid $4, $3 and $5 a click; their ads' qualities are 0.5, 1.0 and 0.4. There are two slots. Who
wins which slot, and what does each pay per click under the generalized second price?*

*Solution.* Scores (bid x quality): 2.0, 3.0 and 2.0. The $3 bidder is first (3.0); the other two tie at 2.0, so say the $4
bidder is second. First pays 2.0 / 1.0 = $2.00; second pays the third score over its quality, 2.0 / 0.5 = $4.00, its whole
bid, because the tie leaves no room.

**2.** *A feed shows 12% more ads at a 9% higher average price. By how much does its advertising revenue grow? If next year
impressions grow 10% and revenue 25%, what happened to the price?*

*Solution.* 1.12 x 1.09 - 1 = 22.1%. Price: 1.25 / 1.10 - 1 = 13.6% higher.

**3.** *An app has 10 million users who see 400 pages a year. With three ad slots a thousand pages earn $118; with six,
$128. Users grow 15% a year, lose 8%, and lose another 2.5% per slot. Compare the first year's revenue and the users left
after five years.*

*Solution.* First year: 10m x 400 x $0.118 = $472m against $512m with six slots. Users: (1 + 0.15 - 0.08 - 0.075)^5 =
0.975 for three slots, so 9.75 million; (1 + 0.15 - 0.08 - 0.15)^5 = 0.659 for six, so 6.6 million.

**4.** *An advertiser spends $1 on the open web. Its agency keeps 5%; the buying platform 21.6% of the rest; data and
verification 5% of what remains; the exchange 20% of that. How much reaches the website?*

*Solution.* 0.95 x 0.784 x 0.95 x 0.80 = $0.566: about 57 cents.

**5.** *Google's search revenue was $187.0bn in the first nine months of 2026, against $161.5bn a year before, and $224.5bn
for all of 2025. If the fourth quarter grows as the third did (12%), what is 2026's total, and what growth does $280bn in
2027 need?*

*Solution.* Fourth quarter of 2025: 224.5 - 161.5 = $63.0bn; times 1.12 = $70.6bn. 2026: 187.0 + 70.6 = $257.6bn. 2027 needs
280 / 257.6 - 1 = 8.7%.

## Glossary

- **Impression:** one showing of an ad. **CPM:** the price of a thousand impressions.
- **Click-through rate:** the share of impressions that are clicked.
- **Quality score:** a platform's estimate of how likely an ad is to be clicked or to satisfy users.
- **Generalized second price:** an auction for several slots in which each winner pays what it needed to keep its place.
- **Reserve price:** the lowest price the seller will accept.
- **Ad load:** how many ads a page or feed carries.
- **Traffic acquisition costs (TAC):** what a search engine pays partners that send it searches or show its ads.
- **Walled garden:** a platform that owns its users, its data and its auction.
- **Open web:** websites outside the large platforms, whose ads are bought through intermediaries.
- **Programmatic buying:** ads bought by software, in auctions held while a page loads.
- **Buying platform (demand-side platform):** software that bids in many auctions for advertisers.
- **Exchange:** the marketplace that runs auctions for publishers' ad space.
- **Third-party cookie:** a file that lets an ad firm recognise the same browser on different websites.
- **Retail media:** advertising sold by a shop on its own pages.

## Lab and interactive

- `python -m videos.industry.labs 38`: the Works' app by ad load; one auction; competition and a reserve; targeting; the
  chain of takes; the platforms' revenue and traffic costs; eBay's experiment; newspaper jobs; and the film's call.
- The interactive (course site): run an app that lives on ads. Set the ad slots per page, the number of bidders, a reserve,
  how much ads annoy users and whether advertisers can target, and see users and revenue over five years and the best ad
  load.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p38.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: the Forms 10-K for 2025 of Alphabet, Meta Platforms, Amazon.com, The Trade Desk, Omnicom Group and AppLovin;
  the 10-Qs for the third quarter of 2026 of Alphabet, Meta Platforms and The Trade Desk; the company facts of twenty-three
  companies; the Forms 20-F for 2025 of PDD Holdings, Baidu and WPP, and Alibaba Group's for the year to March 2026.
- Tencent Holdings, annual results announcement for 2025 (HKEX, 18 March 2026); LY Corporation, results for the fiscal
  year ended March 31, 2026 (IFRS), which also gives Dentsu's figures for Japan's advertising spending.
- *United States v. Google LLC*, No. 20-cv-3010 (D.D.C.): Memorandum Opinion (5 August 2024) and Memorandum Opinion on
  remedies (2 September 2025); *United States v. Google LLC*, No. 1:23-cv-108 (E.D. Va.): Memorandum Opinion (17 April
  2025); via CourtListener.
- Google: 'Building a more private web' (Chromium Blog, 14 January 2020); 'Next steps for Privacy Sandbox and tracking
  protections in Chrome' (22 April 2025); 'Update on plans for Privacy Sandbox technologies' (17 October 2025).
- Blake, Nosko and Tadelis, 'Consumer Heterogeneity and Paid Search Effectiveness: A Large Scale Field Experiment', NBER
  Working Paper 20171 (2014).
- FRED: the BLS's producer price indexes for advertising space and time (print, broadcast television, radio, internet) and
  advertising agencies, the CPI, and the employment of newspaper publishers; the Federal Reserve's H.10 yuan, yen and
  pound rates.
