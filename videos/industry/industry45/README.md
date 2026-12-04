# Industry, Built: Part 45, Insurance

Part 45 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the third of Act VIII, *Money*. It asks: how does a business that expects to pay out most of
what it takes in last for three centuries? It answers with Lloyd's own account of its origins; Berkshire Hathaway's Form 10-K
for 2025; Progressive's annual reports for 2005, 2010, 2015, 2020 and 2025, its 10-Q to September 2026 and its October 2026
results; Allstate's, RenaissanceRe's, MetLife's and Marsh McLennan's Forms 10-K for 2025; the BLS's producer prices of
insurance premiums and the Federal Reserve's financial accounts; the SEC company facts of twenty-two insurers and brokers;
Munich Re's annual report for 2025, Ping An's results for 2025, the Indian regulator IRDAI's annual report for 2024-25 and
the Japan Post Group's integrated report for 2026; and the Works, the model companies built in code, here an insurer. The answer: by pooling, which turns one person's wild risk into a tame average, except for the catastrophes
that strike everyone at once; by pricing each policy for the chance and size of its claims and its costs; by setting aside a
reserve, a forecast, for what it still owes; by being paid first and investing the float until the claims come; and by keeping
its price when rivals cut theirs, so that it has the capital to grow when the catastrophe comes and prices turn.

It opens in Edward Lloyd's coffee shop by the Thames in the 1680s, where merchants shared the risks of voyages, and in Omaha,
where Berkshire Hathaway's insurers held $176bn of float at the end of 2025, up from $138bn in 2020, made a pre-tax underwriting
profit of $9.5bn and earned $12.5bn after tax on their investments. From there it covers:

- Run it: hold your price. A motor insurer with 250 of premiums on 100 of capital faces three soft years (the market falls to
  82% of a fair price), a catastrophe, and a hard market (up to 118%). Following the market makes about 94 over ten years:
  its combined ratio reaches 133 in the catastrophe year, its capital falls to 33 and it is held back for three years. Keeping
  the whole gap to a fair price makes 349 and meeting the market halfway 381; keeping 70% of it makes 436. The viewer chooses
  first: follow the market (A), meet it halfway (B) or hold an adequate price (C);
- pooling: a 5% chance of a $10,000 claim; the swing of the average from 624% for one driver to 0.6% for a million; a 10%
  shared loss that no pool removes; what is and is not insurable;
- pricing: a $500 pure premium becomes a $694 premium; rating factors; adverse selection, which takes a one-price book of
  careful and risky drivers from $694 to $972; moral hazard and the excess; car and home insurance premiums since 2018;
- reserves: Progressive's direct car liability claims for 2021 paid over five years; the triangle; chain-ladder factors of
  1.87, 1.18, 1.06 and 1.02; a reserve of about $11.4bn by the method against the $13.0bn Progressive holds; first estimates
  moving by -3% to +3%;
- the combined ratio and the float: GEICO's 72.3 cents of claims and 12.4 of costs; the timeline of the float; Progressive's
  combined ratio for thirty years; Berkshire's underwriting profits and the negative cost of its float; a year's income on
  $176bn at 1% to 5%;
- an intermission: life insurers' $11.5 trillion and property insurers' $4.4 trillion of financial assets; 2.9 million jobs;
  premiums since 2018 against prices in general;
- the underwriting cycle: Allstate's 104.5, 94.3 and 85.2; RenaissanceRe's 102.1 to 77.9; Progressive's growth from $46.4bn to
  $83.2bn; rate cuts and a 91.2 in October 2026; why it cycles;
- catastrophe and reinsurance: Allstate's $5bn a year of catastrophe losses; a $500m-excess-of-$500m layer and what it pays;
  RenaissanceRe's $1.09bn from the January 2025 California wildfires and its 25.9% return; Allstate's halt to new home
  insurance in California in 2022;
- life insurance: promises over decades; MetLife's $745bn of assets on $28.4bn of equity, 26 to one; its $49.8bn of premiums
  and $22.6bn of investment income; falling rates and longer lives;
- the landscape, November 2026: premiums; five-year returns on equity, from Aflac's 21% to Lemonade's and Root's losses; the
  brokers, led by Marsh McLennan's $27.0bn; outside America, Lloyd's and, in dollars, Ping An's $77.8bn of insurance revenue
  in 2025 (its property and casualty arm at a combined ratio of 96.8), Munich Re's $68.3bn (73.5 on property-casualty
  reinsurance), LIC's $57.8bn of premiums in the year to March 2025 (55% of India's life premiums and 66% of new individual
  policies) and Japan Post Insurance's $37.3bn of ordinary income in the year to March 2026 (49.8% owned by Japan Post
  Holdings, in which the government holds 38.1%);
- *Called it?*: Progressive's goal of a 96 combined ratio, met in 28 of 30 years; its reserve estimates, within 3%; and our
  call of 55% that its 2027 combined ratio is 90 or higher;
- paid first, paying later: the answer; then the float waiting, invested, beside other people's savings, someone paid a fee
  every year to manage it, and a question for Part 46, asset management: what would you make of a fund that promised not
  even to try to beat the market?

## Build it

```bash
python -m videos.industry.industry45.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry45 -q l  # the whole part, silent preview
python tools/build.py industry45                           # 1080p30 with narration
python -m videos.industry.labs 45                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_insurer.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p45.py`), a transcribed table (`tables.py`: Progressive's
underwriting margins since 1996, its claims triangles and RenaissanceRe's combined ratios) or comes from the Filing Room: the
insurers' accounts (`sec_ins.csv`) and the BLS's and Federal Reserve's series (`fred_ins.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | A coffee shop and a float | Lloyd's coffee shop; Berkshire's float; paid twice; the title |
| 1 | Run it: hold your price | The insurer; the market; three books; combined ratios; capital; the best share; the lesson |
| 2 | Pooling: why insurance works | One driver; a growing pool; the curve; a shared catastrophe; what is insurable; the lesson |
| 3 | Pricing: frequency, severity and selection | A premium built; rating factors; adverse selection; moral hazard; premiums; the lesson |
| 4 | Reserves: a forecast on the balance sheet | A year's claims paid slowly; the triangle; the chain ladder; the reserve; revisions; the lesson |
| 5 | The combined ratio and the float | GEICO's dollar; the ratio; the float; Progressive's thirty years; Berkshire; the yield; the lesson |
| — | Intermission | Insurers' assets; jobs; premiums since 2018; the umbrella |
| 6 | The underwriting cycle | Allstate; RenaissanceRe; Progressive's growth; the turn in 2026; why it cycles; the lesson |
| 7 | Catastrophe and reinsurance | Shared losses; the layer; what it pays; the wildfires; leaving California; the lesson |
| 8 | Life insurance: a balance-sheet business | The promise; MetLife's balance sheet; its income; the risks; the lesson |
| 9 | The landscape, November 2026 | Premiums; returns on equity; the brokers; China, Europe, India and Japan in dollars |
| 10 | Called it? | Progressive's goal; thirty years scored; its reserves scored; our call; the path; what to watch |
| — | Paid first, paying later | The answer; the umbrella, the storm and the fee jar; Part 46's question |

Dated chapters, re-rendered at a yearly refresh: the opening, the intermission, 6, 9 and 10 (`DATED` in `manifest.py`); the
rest are durable.

## What is computed, and from what

`compute.py` reads the Filing Room, the tables and the Register. The Works' insurer is `explainer/industry/works/insurer.py`.
In the cycle, claims per unit of exposure start at 0.72 and grow 5% a year; an adequate price is claims over a 72% loss ratio,
which with 25% of costs is a combined ratio of 97. The market's price is the adequate price times 1.00, 0.92, 0.86, 0.82, 0.95,
1.10, 1.18, 1.18, 1.12 and 1.06; the fourth year adds catastrophe claims of 20% of premium. The insurer charges the market's
price plus a chosen share of any gap below the adequate price. Its book grows 3% a year, plus twice the market's excess over
adequate in a hard market, less 1.5% for each 1% it is dearer than the market; a dearer book's claims rise 0.3% for each 1%.
Float of a year's premium earns 4%. Premiums may not exceed three times capital, which starts at 100 against premiums of 250.
Pooling assumes a 5% chance of a claim averaging $10,000 with a coefficient of variation of one; the shared loss has a standard
deviation of 10% of the expected cost. The chain ladder uses volume-weighted factors on the paid triangle. The landscape's
returns are medians of net income over year-end shareholders' equity for 2021-2025. Outside America the measures differ and
are labelled: insurance revenue under IFRS 17 (close to premiums earned) for Ping An and Munich Re, total premium for LIC,
ordinary income (premiums plus investment income) for Japan Post Insurance. They are converted at the Federal Reserve's
average exchange rates over each firm's year: the annual averages for 2025 (AEXUSEU, AEXCHUS), the mean of the monthly
rupee rate (EXINUS) from April 2024 to March 2025 and of the monthly yen rate (EXJPUS) from April 2025 to March 2026.

## Problems and solutions

**1.** *Each driver has a 5% chance of a claim averaging $10,000 (with a standard deviation of $10,000). What is the expected
cost per driver, and how much does the average cost swing, as a share of itself, in a pool of 400 drivers? Of 40,000?*

*Solution.* The expected cost is 0.05 x 10,000 = $500. One driver's standard deviation is the square root of 0.05 x (10,000²
+ 10,000²) - 500² = $3,122. The average of 400 has 3,122 / 20 = $156, or 31%; of 40,000, $15.6, or 3.1%. A hundred times as
many drivers cuts the swing tenfold.

**2.** *Claims happen to 4% of policies and average $12,000. An insurer wants claims to be 70% of the premium and spends 25% of
it on costs. What does it charge, and what is left as margin?*

*Solution.* The pure premium is 0.04 x 12,000 = $480; the premium is 480 / 0.70 = $686. Costs take $171, leaving $34, or 5%,
before the income on the float.

**3.** *A paid triangle reads 100, 160, 176 for the oldest year; 120, 190 for the next; and 140 for the newest. Project each
year's final cost by the chain ladder, and the reserve.*

*Solution.* The factors are (160 + 190) / (100 + 120) = 1.591 and 176 / 160 = 1.10. The middle year ends at 190 x 1.10 = 209;
the newest at 140 x 1.591 x 1.10 = 245. The reserve is 0 + 19 + 105 = 124, most of it for the newest year.

**4.** *An insurer writes 1,000 of premium at a loss ratio of 70% and an expense ratio of 28%, holds float equal to a year's
premium at 4% and has 400 of capital. What are its combined ratio and its pre-tax return on capital?*

*Solution.* The combined ratio is 98, an underwriting profit of 20. The float earns 40. Together 60 on 400 of capital, 15% before
tax. At a combined ratio of 103 it would still earn 10 on the 400, 2.5%: the float can carry a small underwriting loss.

**5.** *A reinsurer covers $500m excess of $500m. What does it pay on storms costing the insurer $300m, $800m and $1.8bn, and
what does the insurer keep?*

*Solution.* It pays 0, 300 and 500; the insurer keeps 300, 500 and 1,300. Above the layer the insurer is exposed again, which
is why insurers buy several layers or catastrophe bonds.

## Glossary

- **Premium:** what the customer pays for the policy, in advance.
- **Pure premium:** the expected claims per policy: the chance of a claim times its average size.
- **Loss ratio / expense ratio / combined ratio:** claims, costs, and the two together, per 100 of premium.
- **Float:** premiums held for claims not yet paid, invested until then.
- **Reserve:** the estimate of claims still owed, including those not yet reported.
- **Claims triangle (development):** each year's claims by the years since, from which reserves are forecast.
- **Chain ladder:** projecting each year's final cost from how older years' totals grew.
- **Adverse selection:** the risks an insurer prices too low staying and the ones it prices too high leaving.
- **Moral hazard:** the insured taking less care because they are insured.
- **Underwriting cycle:** prices swinging between too low (soft market) and too high (hard market).
- **Reinsurance layer:** cover for losses between two amounts, such as $500m excess of $500m.
- **Annuity:** an income paid for life in return for a sum paid now.

## Lab and interactive

- `python -m videos.industry.labs 45`: the cycle by the share of the gap kept; pooling; a premium; the chain ladder; GEICO,
  Allstate and RenaissanceRe; a layer; MetLife; Progressive's goal; Ping An, Munich Re, LIC and Japan Post Insurance in
  dollars; and our call.
- The interactive (course site): hold your price. Choose how much of the gap to a fair price to keep while rivals cut, how
  quickly customers leave, how much worse a dear book becomes, the catastrophe and claims inflation; see your premiums and
  capital against an insurer that follows the market.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p45.py`), the tables (`tables.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: Berkshire Hathaway's Form 10-K for 2025; the Progressive Corporation's annual reports (Exhibit 13 to Forms 10-K)
  for 2005, 2010, 2015, 2020 and 2025, its Form 10-Q to 30 September 2026 and its October 2026 results (Form 8-K, 18 November
  2026); the Forms 10-K for 2025 of Allstate, RenaissanceRe, MetLife and Marsh McLennan; the company facts of twenty-two firms.
- Lloyd's, Our history (lloyds.com), the market's own account of its origins.
- Munich Re, Group Annual Report 2025 (key figures, p. 2); Ping An Insurance (Group) Company of China, Announcement of Audited
  Results for the Year Ended December 31, 2025 (HKEX, 26 March 2026; pp. 10 and 204); Insurance Regulatory and Development
  Authority of India, Annual Report 2024-25 (Table I.9); Japan Post Group, Integrated Report 2026 (Structure of the Japan Post
  Group; Business Overview, p. 11).
- FRED: the BLS's producer price indexes for private passenger auto, homeowner's and commercial auto insurance premiums, the
  CPI-U and employment in insurance carriers and related activities; the Federal Reserve's financial accounts for property and
  casualty and for life insurance companies; the Federal Reserve's exchange rates (AEXUSEU, AEXCHUS, EXJPUS, EXINUS).
