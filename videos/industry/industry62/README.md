# Industry, Built: Part 62, The Analyst

Part 62 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the first of Act XI, *The Job*. It asks: who is paid to understand industries, and how
do they actually do it? It answers with one company and the trade around it: The Home Depot's Forms 10-Q and 10-K and its
earnings releases; the Census Bureau's monthly sales at building-material and garden stores, as revised and as they stood
on 16 November 2026; the Bureau of Labor Statistics' occupational employment and wages for May 2025; Indeed's job
postings and the official job openings; the SEC's releases on the 2003 research settlement, Merrill Lynch and Henry
Blodget, Galleon, CR Intrinsic and Nikola; Regulation FD; the Supreme Court in *Dirks* (1983) and *Salman* (2016);
Hindenburg Research's report on Nikola; the abstracts of Michaely and Womack (1999) and Hong and Kubik (2003); the record
of Kim, Muhn and Nikolaev's withdrawn working paper; and the Works' analyst. The answer: a few hundred thousand people in
America analyse companies for banks and funds, with many more consultants and researchers beside them, told apart mostly
by who pays them; they share one craft (read the filings and the public data, talk to the people around a company, build
a model, write down a forecast and score it); public data and the filings together beat either alone; the law protects
the digging, not the leak; and machines make the work faster, which makes the rules of evidence matter more.

It opens on three jobs and one quarter: by the day before The Home Depot reported its third quarter of fiscal 2026, the
Census Bureau had published only August's sales at building-material stores. From August alone, last year's pattern and
the filings, the Works forecast $43.96bn; the company reported $43.40bn, a miss of 1.3%, and the lazy forecast (last year
grown at last quarter's rate) missed by only 0.7%. One quarter proves nothing. From there it covers:

- Run it: forecast the quarter. The Home Depot's 2,359 stores and $164.7bn of sales in fiscal 2025, equal to about a
  third of the Census series; the ratio of the two, which jumps in a 14-week quarter and for good after SRS (bought June
  2024, $6.4bn of sales that year); three forecasters, each shown only what was public before the report, and a pause for the viewer to pick
  one before the scores: the filings alone (average miss 2.9% over 47 quarters since 2015), the data alone (2.7%, too low after every acquisition) and both
  (1.9%, unbiased); the misses quarter by quarter through the pandemic; and the company's own guidance against what
  happened (fiscal 2023: about flat, then -3.0%; 2024: about 1%, then 4.5% with SRS; 2025: 2.8%, then 3.2%; 2026: 2.5-4.5%,
  then about 4.5% by November);
- the jobs: the BLS's May 2025 counts (900,000 market research analysts and marketing specialists, 898,000 management
  analysts, 362,000 financial and investment analysts, 262,000 data scientists, 64,000 credit analysts, 39,000 reporters,
  18,000 economists) and median wages (financial analysts $102,740 against $50,980 for all jobs); the seven jobs and who
  pays each; the filings, data and people they all read;
- the primer: what an initiation contains; the films' fifteen-item checklist, modelled on it; where the answers are in a
  10-K; what The Home Depot's annual reports told the forecaster (a 53rd week worth $2.5bn; SRS's $6.4bn; GMS bought for
  $5.5bn; $6.3bn of acquired sales in fiscal 2025); and comparable sales against total sales (fiscal 2024: -1.8% against
  +4.5%), with the definition read first;
- the company model: 1,601.5 million transactions at an average ticket of $90.56 (fiscal 2025); since 2016 transactions up
  4% and the ticket up 50%; the model on one page; fiscal 2026 scenarios (+0.9%, +4.3%, +7.1%) against the guidance; and
  the sensitivities;
- primary research and alternative data: Fisher's scuttlebutt; channel checks, visits, shows and expert calls; satellites,
  card receipts, app traffic, job postings and shipping records; Indeed's postings against the official job openings
  (correlation 0.96, and sooner); what alternative data cannot see;
- an intermission: the last ten quarters, forecast and reported, and every miss since 2015 as a dot;
- expert networks and the law: Raymond Dirks and Equity Funding; the line between digging and insider trading; Regulation
  FD; the doctor and the expert network behind the SEC's $276m CR Intrinsic case; Galleon (Rajaratnam's 11 years and
  $92.8m penalty); *Salman*;
- who pays for research: the sell side's conflict; Merrill's e-mails ('nothin'; 'This has been a disaster'); the 2003
  settlement (ten firms, about $1.4bn, research walled off from banking); Michaely and Womack's and Hong and Kubik's
  findings; four habits for a reader;
- how forecasts are scored: size, bias and calibration; an '80%' range of past misses (-2.9% to +3.3%) that held in only
  67% of later quarters; a typical miss of 2.4% with the quarter's data and 4.5% a quarter ahead; the films' own calls
  (more than sixty, due from 2027) and the Brier score;
- machines, and the method: the 2024 paper reporting that a language model beat analysts at calling earnings changes, and
  its withdrawal on 20 February 2025; what a model does and does not do; the films' method as an eight-step procedure;
  the Register's rows;
- Called it?: Hindenburg's claim that Nikola's truck was filmed rolling down a hill (confirmed by the SEC's complaint;
  Nikola paid $125m, its founder was convicted, it went bankrupt): right; The Home Depot's guidance for fiscal 2023 (about
  flat; sales fell 3.0%): wrong. Our call: The Home Depot's fourth-quarter sales above $39.1bn, at 70%.

It closes on a data room and a seller's deck, the six weeks Part 63 begins with. The cold open's quarter, the intermission's
last ten quarters and Called it? rest on the latest figures: they are the part's dated chapters (`DATED` in
`manifest.py`), re-rendered at each yearly refresh.

## Build it

```bash
python -m videos.industry.industry62.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry62 -q l  # the whole part, silent preview
python tools/build.py industry62                           # 1080p30 with narration
python -m videos.industry.labs 62                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_analyst.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p62.py`), a transcribed table
(`explainer/industry/data/tables.py`: `hd.transactions`, `hd.ticket`), or the Filing Room's extracts (`sec_analyst.csv`,
`fred_analyst.csv`, `bls_analysts.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Three jobs, one craft | Three jobs; the craft; one quarter and the ragged edge; the forecast and the lazy one; what the film measures; the questions; the title |
| 1 | Run it: forecast the quarter | The company; the ratio to the stores' sales; three forecasters, and a pause to pick one; the score; the misses; the company's guidance; the lesson |
| 2 | The jobs | How many; the pay; who pays; what they all read; the lesson |
| 3 | The primer | An initiation; the checklist; the 10-K's items; what the filings told; comparable sales; the lesson |
| 4 | The company model | Transactions times ticket; since 2016; the model on one page; scenarios; sensitivities; the lesson |
| 5 | Primary research and alternative data | Scuttlebutt; the methods; alternative data; postings against openings; what it cannot see; the lesson |
| — | Intermission | The last ten quarters; every miss as a dot; the numbers |
| 6 | Expert networks and the law | Dirks; the line; Regulation FD; the doctor; Galleon; Salman; the lesson |
| 7 | Who pays for research | The conflict; the e-mails; the 2003 settlement; the studies; a reader's habits; the lesson |
| 8 | How forecasts are scored | Size, bias, calibration; ranges; the horizon; our own calls; the Brier score; the lesson |
| 9 | Machines, and the method | The study; its withdrawal; what a model does; the method; the Register; the lesson |
| 10 | Called it? | Hindenburg's report; the hill; what followed; the verdict; the company's guidance; our call; what to watch |
| — | One craft | The answer; five numbers; a data room and a seller's deck, the puzzle of Part 63 |

## What is computed, and from what

`compute.py` reads the Register, the tables and the Filing Room. The Works' analyst is
`explainer/industry/works/analyst.py`. Each fiscal quarter of The Home Depot (and Lowe's) carries its net sales and its
*driver*: the Census Bureau's not-seasonally-adjusted sales at building-material and garden stores (NAICS 444) summed over
the three calendar months the quarter mostly covers. Weeks are counted from the quarter's dates, so a 53-week year's last
quarter has 14. The filings-alone forecaster grows last year's quarter (per week) at the latest quarter's year-on-year
rate; the data-alone forecaster applies last year's ratio of sales to driver (per thirteen weeks) to this quarter's driver;
the data-and-filings forecaster multiplies that ratio by its latest year-on-year change, which picks up an acquisition one
quarter after it closes. Every forecast uses only quarters reported before it; the back-test uses today's revised Census
data, and the opening nowcast the data as published on 16 November 2026 (ALFRED), with missing months filled from the
latest month and the same months' change a year earlier. Ranges are quantiles of the forecaster's past errors; their
coverage is tested with each range built only from the twenty quarters before it. The fourth-quarter call forecasts the
driver itself from the latest three months' year-on-year growth; its error is the root mean square of that two-step
forecast's back-test, and its probability assumes a normal error. The company model multiplies customer transactions by
the average ticket and adds the sales outside them (HD Supply, SRS and GMS); its fiscal 2026 cases are this series'
assumptions, each with a range in the Register.

## Problems and solutions

**1.** *In the third quarter of fiscal 2025 The Home Depot sold $41.35bn while the stores' series summed to $128.6bn. For
the third quarter of fiscal 2026 August and September summed to $88.5bn and October was missing; October 2025 was 5.0%
above September 2025. Forecast the quarter with the data-alone method.*

*Solution.* Last year's ratio is 41.35 / 128.6 = 0.3215. October 2026 is estimated as September's $43.9bn times 1.050 =
$46.1bn, so the driver is about $134.6bn. The forecast is 0.3215 x 134.6 = $43.3bn, against $43.40bn reported: close,
though the method has no way to see that GMS had been bought in September 2025.

**2.** *The Home Depot's fourth quarter of fiscal 2024 had 14 weeks and $39.7bn of sales; the company said the extra week
added about $2.5bn. What were the quarter's sales on a thirteen-week basis, two ways?*

*Solution.* Subtracting the company's figure: 39.7 - 2.5 = $37.2bn. Scaling by weeks: 39.7 x 13/14 = $36.9bn. They differ
because the extra week, at the end of January, was not an average week; a forecaster that counts weeks gets most of the
way, and the filings give the rest.

**3.** *In fiscal 2016 The Home Depot had 1,544.0 million transactions at $60.35; in fiscal 2025, 1,601.5 million at
$90.56. How much of the growth in store sales came from the ticket?*

*Solution.* Store sales rose from $93.2bn to $145.0bn. In logarithms the growth is ln(145.0 / 93.2) = 0.442, of which
ln(1,601.5 / 1,544.0) = 0.037 is transactions and ln(90.56 / 60.35) = 0.406 is the ticket: about 92% from the ticket.

**4.** *A forecaster's '80%' ranges held in 18 of 27 quarters. If they really held 80% of the time, how likely is a record
that bad or worse?*

*Solution.* The expected number is 0.8 x 27 = 21.6. The binomial probability of 18 or fewer is about 7%: unlikely, though
not impossible. The ranges are probably too narrow, which is the usual finding when ranges are built from a calm past.

**5.** *Three calls were made at 70%, 65% and 60%; the first and third came true. What is the Brier score, and how does it
compare with saying 50% every time?*

*Solution.* (0.3² + 0.65² + 0.4²) / 3 = (0.09 + 0.4225 + 0.16) / 3 = 0.224, slightly better than the 0.25 of a forecaster
who always says 50%. Three calls say almost nothing; a record needs dozens.

## Glossary

- **Sell side:** analysts at banks and brokers whose research goes to investors, paid for out of trading and banking.
- **Buy side:** analysts at funds who decide what the fund buys and sells.
- **Initiation:** the first report when an analyst starts covering a company.
- **Consensus:** the average of analysts' forecasts, compiled and sold by data vendors.
- **Guidance:** a company's own forecast of its year, usually given with its results.
- **Comparable sales:** sales at stores and websites open more than a year, against the same weeks a year earlier.
- **Nowcast:** a forecast of a period already under way or just ended, before its official figure is published.
- **Ragged edge:** the latest months of a data series that are not yet published when a forecast is made.
- **Channel check:** asking distributors and dealers how a company's products are selling.
- **Alternative data:** data about a business that is not in its filings: card receipts, satellite pictures, job postings.
- **Expert network:** a firm that arranges paid calls between investors and people who know an industry.
- **Material non-public information:** news that would move a price and has not been made public.
- **Regulation FD:** the SEC's rule that a company telling material news to some investors must tell everyone.
- **Calibration:** whether a forecaster's stated probabilities and ranges come true as often as they claim.
- **Brier score:** the average squared gap between forecast probabilities and outcomes (1 or 0).

## Lab and interactive

- `python -m videos.industry.labs 62`: the three forecasters' scores for The Home Depot and Lowe's; the ragged-edge
  nowcast; the ranges and their coverage; the typical miss with and without the quarter's data; the fourth-quarter
  forecast and its probability; the fiscal 2026 cases; the jobs; the series' calls; and the week count's effect.
- The interactive (course site): forecast The Home Depot's quarter yourself. Choose what the forecaster reads, whether it
  counts the weeks, and how its range is built; see the forecasts against what was reported, the misses with their
  ranges, and how often the range held.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p62.py`), the tables (`tables.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: The Home Depot's Forms 10-K for fiscal 2018-2025, Forms 10-Q, and earnings releases of 21 February 2023, 20
  February 2024, 25 February 2025, 24 February 2026 and 17 November 2026; Lowe's Forms 10-Q and 10-K; Nikola's Form 10-K
  for 2022 and Form 8-K of 19 February 2025.
- US Census Bureau, monthly retail trade (MRTSSM444USN), via FRED and ALFRED; Indeed Hiring Lab (IHLIDXUS) and the BLS's
  JOLTS (JTSJOL), via FRED.
- US Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2019 and May 2025.
- SEC: press releases 2003-54, 2011-233, 2012-237, 2021-141 and 2021-267; Litigation Release No. 18115; the complaint in
  SEC v. Milton (2021); Regulation FD (17 CFR 243.100).
- *Dirks v. SEC*, 463 U.S. 646 (1983); *Salman v. United States*, 580 U.S. 39 (2016).
- Hindenburg Research, 'Nikola: How to Parlay An Ocean of Lies Into a Partnership With the Largest Auto OEM in America'
  (10 September 2020).
- Michaely and Womack, Review of Financial Studies (1999); Hong and Kubik, Journal of Finance (2003): abstracts via RePEc.
  Kim, Muhn and Nikolaev, arXiv:2407.17866 (withdrawn 20 February 2025). Brier, Monthly Weather Review (1950).
- Fisher, *Common Stocks and Uncommon Profits* (1958); Koller, Goedhart and Wessels, *Valuation*; Mauboussin and
  Rappaport, *Expectations Investing*.
