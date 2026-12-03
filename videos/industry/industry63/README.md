# Industry, Built: Part 63, Due Diligence

Part 63 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the second of Act XI, *The Job*. It asks: with six weeks to decide whether to buy a
company, what do you check? It answers by running a diligence end to end on an invented company, Cusp Software, which
sells practice-management software to dental offices, whose truth the Works knows and whose seller's presentation is
generated from that truth, with real ground under it: the Census Bureau's counts of America's health offices and dental
firms (Statistics of US Businesses, 2022) and dentists' revenue since 1998; Henry Schein's and Patterson's filings on the
real market's incumbent systems and on the Change Healthcare outage of 2024; and, on the public record, HP's purchase of
Autonomy (its offer, its write-down, the High Court's judgment and the damages), Caterpillar's purchase of Siwei,
Microsoft's of aQuantive, and Moeller, Schlingemann and Stulz's measure of acquirers' losses. The answer: ask first what
must be true for the price to be right; then check those things in the ledger and in the world, not in the deck: the
market sized from the bottom up, the revenue by customer, the cohorts and the people who left, the walk from the
presentation's profit to the cash, a downside that decides the debt, and the physical facts (what is really sold, what
is really in the warehouse).

It opens on the data room, the deck and the deadline, and the deck's first page: revenue of $93.9m, up 17%; adjusted
EBITDA of $37.1m, a 39% margin; net revenue retention of 105%; churn of 7%; an addressable market of $8.1bn; an asking
price of 16 times adjusted EBITDA, $593m. Every number on it is true, each is defined to flatter, and three things are
not on it. From there it covers:

- Run it: the seller's deck. Revenue up 18% a year; the three things: one customer pays 21% of revenue and renews in
  2026; the newest offices leave fastest (22% in their first year against 8% for 2021's); a third of adjusted EBITDA is
  not cash ($37.1m becomes $24.1m). How each deck figure hides them, and the equity's return at the asking price in three
  cases (+16%, +5%, -14%);
- what must be true: to earn 20% a year for five years at $593m and sell at 14 times, EBITDA must grow 23% a year, as it
  did in 2021-2025, when 35% of revenue growth came from one customer; the list of what must be true;
- the market: the deck's 678,288 ambulatory health offices at $12,000 against 136,140 dental offices at $6,000: about
  $0.82bn, 0.5% of dentists' $160bn of revenue, of which the company already has 11%; dentists' revenue growing about 4%
  a year; 138 dental firms of 500 or more employees owning 7,899 offices and 10% of the revenue;
- customers: the largest customer's share from 8% to 21%; retention by cohort; first-year churn by cohort against the
  pooled 7%; invented customer calls;
- competitors and unit economics: Henry Schein's practice-management user base of about 95,000 practices and Patterson's
  Eaglesoft; an invented win-loss review; $9,000 to win an office that pays $6,000 a year at a 70% gross margin, a
  2.1-year payback; lifetime margin of 6.6 times the cost at the pooled churn and 2.1 times at the newest cohort's;
- an intermission: the six weeks as a plan, and the deck against the data room at half time;
- quality of earnings: the bridge from $37.1m to $34.3m to $24.1m; 'non-recurring' costs in each of five years; 60% of
  development capitalized; receivable days from 45 to 74, and operating cash about half of adjusted EBITDA;
- the model and the debt: three cases; adjusted EBITDA to 2030; $222m borrowed at six times, $370m of equity, $20m a year
  of interest; debt against a 7.0x covenant, broken in the downside at 8.7x; returns and the highest price for 20% in each
  case ($541m, $410m, $294m);
- risks: one customer, one supplier (Change Healthcare's 2024 outage, from Patterson's 10-K: many dental practices
  could not process insurance claims, and the outage 'has generated litigation'), one regulator, one person;
- the memo: bid up to $400m (10.8 times adjusted EBITDA, 16.6 times cash EBITDA) with no more than 5.0 times of debt,
  conditional on the renewal and the founder; +31%, +19% and +2% in the three cases with the covenant held; what would
  change the recommendation;
- Called it?: HP's August 2011 offer for Autonomy (£25.50 a share, a 64% premium, $11.0bn; '87 per cent gross margins'),
  its $8.8bn write-down in November 2012, the High Court's finding of about $200m of resold hardware (11% of revenue) and
  £740m of damages (July 2025): wrong; Caterpillar's $580m write-off after a physical inventory count at Siwei;
  Microsoft's $6.2bn write-off of the $6.3bn aQuantive; acquirers' 12 cents a dollar, $240bn, lost in 1998-2001. Our
  call: The Home Depot records no goodwill impairment in its 10-K for fiscal 2026, at 90%.

It closes by taking the deck, the seller and the data room away: an industry the films have never covered, a blank
page, and the question Part 64 answers, where to start. The market and the niche's map (Census tables for 2022, the
incumbents' latest filings) and Called it? rest on the latest figures: they are the part's dated chapters (`DATED` in
`manifest.py`), re-rendered at each yearly refresh; the rest is durable.

## Build it

```bash
python -m videos.industry.industry63.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry63 -q l  # the whole part, silent preview
python tools/build.py industry63                           # 1080p30 with narration
python -m videos.industry.labs 63                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_diligence.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p63.py`; the invented company's figures are its
`wk63.*` assumptions), or the Filing Room's extracts (`census_dental.csv`, `fred_diligence.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | The data room | The room, the deck and the deadline; the invented company and its real market; the deck's first page; three things missing; the units; the title |
| 1 | Run it: the seller's deck | Growth; the three things; how each is hidden; the return at the asking price; the lesson |
| 2 | What must be true | The question; the arithmetic; the past; where the growth came from; the list; the lesson |
| 3 | The market | The deck's market; the offices; bottom up; the share; growth; the dental groups; the lesson |
| 4 | Customers | Concentration; cohorts; first-year churn; calls; the lesson |
| 5 | Competitors and unit economics | The map; win-loss; one customer's economics; lifetime value; the lesson |
| — | Intermission | Six weeks as a plan; the deck against the data room |
| 6 | Quality of earnings | The bridge; one-offs; capitalized development; receivables and cash; the lesson |
| 7 | The model and the debt | The cases; EBITDA; the debt; the covenant; the returns; the lesson |
| 8 | Risks | Four single points of failure; Change Healthcare; data and security; people; the lesson |
| 9 | The memo | The page; the terms; the returns at the bid; what would change it; the lesson |
| 10 | Called it? | HP's offer; the write-down; the court; Caterpillar; Microsoft; acquirers' returns; our call |
| — | What must be true | The answer; the deal in its numbers; a blank page for Part 64 |

## What is computed, and from what

`compute.py` reads the Register, the Filing Room and the Works' diligence (`explainer/industry/works/diligence.py`). The
invented company has 6,000 offices from before 2021 and a cohort of new offices each year, each office paying $6,000 in
its first year with 4% price rises; each cohort keeps a share after one year (falling from 92% for 2021's to 78% for
2025's, the Register's `wk63.retain_old` and `wk63.retain_new`) and 95% a year after that; and one dental service
organization pays a growing sum (`wk63.dso`). Costs are a 70% gross margin, $9,000 of sales and marketing per office won,
development at 18% of revenue with 60% capitalized (`wk63.capitalized`), overheads at 8%, and 'one-off' costs every year.
The deck pools retention and churn over all customers, adds the one-offs back, and multiplies all ambulatory health
offices by a list price (`wk63.list`). The market bottom up multiplies the Census Bureau's 136,140 dental offices by a
yearly spend (`wk63.spend`). Five years ahead, each case sets the offices won, their first-year retention, price rises,
the large customer's fate and receivable days; adjusted EBITDA keeps the offices' margin and the large customer's 70%;
cash EBITDA subtracts the recurring one-offs and capitalized development. The buyout borrows a multiple of adjusted
EBITDA (`wk63.leverage`) at 9% (`wk63.rate`), pays tax at 25%, sweeps free cash into the debt, tests debt against adjusted
EBITDA (`wk63.covenant`), and sells at 14 times (`wk63.exit`); the equity's return is the internal rate of return, and
the highest price for the hurdle (`wk63.hurdle`) and the safe leverage are found by bisection.

## Problems and solutions

**1.** *A company with adjusted EBITDA of $37.1m is offered at 16 times. To earn 20% a year for five years, all in equity,
and sell at 14 times EBITDA, how fast must EBITDA grow?*

*Solution.* The price is 16 x 37.1 = $593.6m; in five years it must be worth 593.6 x 1.2^5 = $1,477m; at 14 times that
needs EBITDA of $105.5m, which is 37.1 x g^5 with g = (105.5 / 37.1)^(1/5) = 1.232: about 23% a year, as fast as the
company grew in its best years.

**2.** *America had 136,140 dental offices in 2022 and 678,288 ambulatory health care offices. A seller sizes its market as
all of them at $12,000 a year; a buyer as dentists at $6,000. What are the two markets, and what share is $93.9m of each?*

*Solution.* 678,288 x $12,000 = $8.14bn, of which $93.9m is 1.2%. 136,140 x $6,000 = $0.82bn, of which it is 11.5%. One
market leaves room to grow for ever; the other says growth must come from rivals.

**3.** *An office costs $9,000 to win and pays $6,000 a year at a 70% gross margin. What is its lifetime margin against
the cost of winning it at a yearly churn of 7%? Of 22%?*

*Solution.* The yearly margin is $4,200. At 7% churn an office stays 1/0.07 = 14.3 years: $60,000, 6.7 times the cost.
At 22% it stays 4.5 years: $19,100, 2.1 times. The same customer is worth three times less.

**4.** *Adjusted EBITDA is $37.1m, including the add-back of $2.8m of 'one-off' costs that have come every year for five
years; $10.1m of development was capitalized. What is the cash EBITDA, and what multiple of it is a $400m bid?*

*Solution.* 37.1 - 2.8 - 10.1 = $24.2m. A $400m bid is 10.8 times adjusted EBITDA but 400 / 24.2 = 16.5 times cash
EBITDA: in cash terms a full price, however low it looks against the deck.

**5.** *Debt of $222m is 6.0 times adjusted EBITDA of $37.1m. If losing a customer cuts adjusted EBITDA to $25.9m and the
debt, unpaid, grows to $224m, what is the ratio against a 7.0x covenant? What debt at the start would keep it at 7.0x?*

*Solution.* 224 / 25.9 = 8.6x: broken. To stay at 7.0x the debt must not exceed 7.0 x 25.9 = $181m in the bad year,
about 4.9 times the starting EBITDA, which is why the memo borrows no more than 5 times.

## Glossary

- **Data room:** the documents a seller makes available to bidders, now usually online.
- **Management presentation:** the seller's account of the business, prepared with its bankers.
- **Adjusted EBITDA:** earnings before interest, tax, depreciation and amortization, with items the seller calls unusual
  added back.
- **Cash EBITDA:** this part's name for EBITDA less recurring one-offs and capitalized development.
- **Net revenue retention:** this year's revenue from last year's customers, against their revenue last year.
- **Cohort:** the customers won in one period, followed together over time.
- **Customer acquisition cost (CAC):** sales and marketing spending per new customer.
- **Lifetime value (LTV):** the margin a customer earns over the time it stays.
- **Quality of earnings:** an accountant's review of how much of reported profit is recurring and cash.
- **Capitalized development:** spending on software recorded as an asset and written off over years, not expensed.
- **Leverage:** debt as a multiple of EBITDA.
- **Covenant:** a condition in a loan, such as a limit on leverage, whose breach lets the lenders act.
- **Internal rate of return (IRR):** the yearly return that makes an investment's cash flows worth zero.
- **Dental service organization (DSO):** a company that owns or runs many dental practices.
- **Goodwill impairment:** a write-down of the part of a purchase price above the assets' value, when it is no longer
  supported.

## Lab and interactive

- `python -m videos.industry.labs 63`: the deck; the market bottom up; the dental groups; concentration and cohorts; unit
  economics; the quality-of-earnings bridge; what the price needs; the three cases at the ask; the memo; HP and Autonomy;
  and the downside with the large customer renewed.
- The interactive (course site): run the data room yourself. Choose the price, the debt, the large customer's fate, the
  offices won each year and how long new ones stay; see adjusted and cash EBITDA, the debt against the covenant, and the
  equity's return.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p63.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- US Census Bureau, Statistics of US Businesses 2022 (6-digit NAICS, by enterprise size); Services Annual Survey via FRED
  (REVEF6212ALLEST, REVEF621ALLEST).
- SEC EDGAR: HP's Form 8-K of 19 August 2011 (the offer announcement), Form 8-K of 20 November 2012 and Form 10-K for
  fiscal 2012; Hewlett Packard Enterprise's Form 10-K for fiscal 2025; Caterpillar's Form 8-K of 18 January 2013;
  Microsoft's Form 8-K of 2 July 2012; Henry Schein's Form 10-K for 2025; Patterson Companies' Form 10-K for fiscal 2024.
- ACL Netherlands BV v Lynch [2022] EWHC 1178 (Ch), judgment of Hildyard J, 17 May 2022.
- Moeller, Schlingemann and Stulz, 'Wealth Destruction on a Massive Scale? A Study of Acquiring-Firm Returns in the
  Recent Merger Wave', Journal of Finance (2005): abstract via RePEc.
- Bruner, *Deals from Hell*; Koller, Goedhart and Wessels, *Valuation*, on synergies; Rosenbaum and Pearl, *Investment
  Banking*, on the sale process.
