# Industry, Built: Part 64, The Report

Part 64, the last of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), and the third of Act XI, *The Job*. It asks: can you take apart an industry the series
never covered, starting from nothing? It answers by doing it, from a blank page, in the order the series works: the
sweep of sources, the Register, the unit and the process, demand, where the money goes, a model company laid beside the
filings, the Map with its date, the state and the risks, what is changing, the Board, and forecasts with dates on them.
The industry is death care, the funeral homes, cemeteries and crematories through which nearly every one of America's
3.1 million deaths a year passes, and its ground is primary: the Census Bureau's population estimates and projections
(deaths since 2011, and the projections of 2017 and 2023), its Services Annual Survey (the industry's revenue since 1998)
and its Statistics of US Businesses (firms and homes by size, 2022); the Bureau of Labor Statistics' consumer price index
for funeral expenses since 1987 and its occupational counts for May 2025; the Forms 10-K of Service Corporation
International, Carriage Services and Matthews International; and the FTC's Funeral Rule with its notices in the Federal
Register. The answer: yes, with public sources, for everything but a few marked gaps; death care's volume can be counted
years ahead, while what each death brings in has been falling, and a business of mostly fixed costs lives on that
volume.

It opens on a blank page, the five candidates the series' plan had named (shipbuilding, funeral services, farm-equipment
dealers, the lottery, testing and inspection), and the choice: about 3.1 million deaths a year, $22.6bn of revenue
(2022), 15,375 funeral homes. From there it covers:

- the sweep: three listed companies (SCI, the largest, with 1,485 funeral homes and 500 cemeteries at the end of 2025;
  Carriage Services with 155; Matthews International, which makes caskets, urns and memorials), the official statistics,
  what could not be had (the trade associations' members-only cremation statistics, detailed death records, private
  accounts) and the 32 rows of the Register this part adds;
- the unit and the process: a death, the call and the transfer, the arrangement, preparation, the service, burial or the
  ashes returned; four segments (funeral homes, cemeteries and crematories, merchandise, preneed); one funeral, $5,823 at
  SCI and $5,924 at Carriage in 2025, with cremations, 64.4% of SCI's funerals, bringing in less; five dates (1962, SCI's
  founding on shared 'clusters'; 1994, the Funeral Rule in its present form; 1999, SCI's retreat from buying funeral homes
  whose prices had driven returns down; 2021, the pandemic; 2022, the FTC's review);
- demand: 2.51 million deaths in the year to June 2011, 2.85 million in 2019 (about 1.9% more each year), 3.44 million in
  2021 and 3.46 million in 2022, 3.09 million in 2024; the 2023 projection's 3.2 million in 2030 and 3.7 million in 2040,
  about 1.2% a year from 2024, as the post-war generations age; why the forecast is good for a nation and impossible for a
  person;
- the Dollar and the costs: funeral homes' revenue from $10.2bn (1998) to $16.9bn (2022), cemeteries' $5.7bn; revenue per
  death at constant funeral prices from $6,373 (2012) to $5,402 (2019), 15% less; about 201 deaths a year per funeral home
  and 234 funerals per SCI home, under one a day; a funeral home's dollar (22 cents of merchandise, 28 of staff, 25 of
  building and vehicles, 25 left), checked against payroll's 26 cents in the Census tables and SCI's 21% funeral gross
  margin; the jobs, from 31,090 funeral attendants (median $35,680) to 2,970 crematory operators;
- the model company: a funeral home of 234 funerals, 64.4% cremations, $9.0k a burial and $3.8k a cremation, six staff
  and $330k of building and vehicles: $1.32m of revenue, 25% kept before head office; laid beside SCI and Carriage; 71% of
  its costs fixed and a break-even at 159 funerals; Run it: guess how much profit goes if cremations rise to 75% and
  85% (about 30% and 60%); what it leaves out (preneed, cemeteries, insurers' commissions, clusters);
- an intermission: funeral prices since 1987 (3.7% a year against 2.8% for all items) and the Funeral Rule's general
  price list, item by item, by telephone on request; one candidate explanation of the gap, Baumol's cost disease,
  named and left untested for want of public cost data;
- structure, returns and the Map: 10,725 firms owning 15,375 funeral homes, 46% of them with fewer than five staff; nine
  firms of 500 or more employees with 14% of homes and 21% of receipts; SCI handling about 11% of deaths; 14 large
  cemetery firms with 39% of cemeteries' receipts; SCI's return on capital, a ten-year median of 11% (15% in 2021); its
  history of buying and stopping, in its own words;
- the state, the cycle and the risks: the FTC's 2022 notice and 2023 workshop on online price lists, and no amended rule
  by December 2026; SCI's revenue up 28% from 2019 to 2021, then gross profit down 13% in 2022; revenue still growing
  through the financial crisis; a $17.0bn preneed backlog partly held in trusts invested in markets; five risks ranked;
- what is changing: cremation (64.4% at SCI, up half a point; 60.8% at Carriage); each point of cremation share costs the
  model $52 a funeral; the race to 2040 (deaths +1.2% a year against cremation's -0.5%: about +0.7% a year of revenue at
  today's prices); the past fell faster than cremation alone explains, and the public data cannot say why; the largest
  operator's answer in its own words;
- the Board: ten rows, nine filled from primary sources, one gap (value added) bounded between payroll ($6.3bn) and
  receipts ($23.7bn); the fifteen items of the coverage checklist, each in a chapter; how death care reads against the
  rest;
- Called it?: the Census Bureau's 2017 projection of deaths, about 4% low before the pandemic, 19% low in 2021 and 7% low
  in 2024; the 2023 projection 5.7% low for 2024; our three calls: deaths above 3.1 million in the year to June
  2027 (60%), SCI's cremation rate above 64.6% in 2026 (75%), no amended Funeral Rule as a final rule in 2027 (85%); what
  this report cannot know;
- the outro: death care in five lines and five numbers; the series in four (64 parts, the Register's rows, the Filing
  Room's extracts, our own calls); the template; the end: the next blank page is the viewer's.

Structure and the Map, the state and the risks, what is changing, and Called it? rest on the latest filings, counts and
notices: they are the part's dated chapters (`DATED` in `manifest.py`), re-rendered at each yearly refresh; the rest is
durable.

## Build it

```bash
python -m videos.industry.industry64.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry64 -q l  # the whole part, silent preview
python tools/build.py industry64                           # 1080p30 with narration
python -m videos.industry.labs 64                          # the lab
python -m explainer.industry.works.report                  # the template, blank
python -m pytest tests/industry                            # the Register and the Works (test_report.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p64.py`; the model funeral home's figures are its
`wk64.*` assumptions), or the Filing Room's extracts (`census_deaths.csv`, `fred_deathcare.csv`, `census_deathcare.csv`,
`bls_funeral.csv`, `sec_deathcare.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | A blank page | The method; the candidates; the choice; the rules; the title |
| 1 | The choice and the sweep | The filings; the official statistics; what could not be had; the Register; the lesson |
| 2 | The unit and the process | Six steps; four segments; the unit; five dates; the lesson |
| 3 | Demand: the deaths | Counted; the pandemic; projected; a forecast for a nation; the lesson |
| 4 | The Dollar and the costs | Revenue; revenue per death; funerals per home; a funeral home's dollar; the jobs; the lesson |
| 5 | The model company | Inputs; a year; against the filings; fixed costs and break-even; what it leaves out; the lesson |
| — | Intermission | The price of a funeral; the general price list |
| 6 | Structure, returns and the Map | Firms by size; the Map, dated; cemeteries; returns; the history; the lesson |
| 7 | The state, the cycle and the risks | The rule; the cycle; deaths not recessions; the trusts; five risks; the lesson |
| 8 | What is changing | Cremation; the mix; the race; the past; the operator's answer; the lesson |
| 9 | The Board | Ten rows; the gap; the checklist; the reading; the lesson |
| 10 | Called it, and three forecasts | The 2017 projection; the 2023 projection; three calls; what cannot be known; the lesson |
| — | Sixty-four parts | Death care in five lines; five numbers; the series; the template; the end |

## What is computed, and from what

`compute.py` reads the Register, the Filing Room and the Works' report (`explainer/industry/works/report.py`). Deaths are
the Census Bureau's components of change (Vintage 2020 for 2011-2020, Vintage 2024 for 2021-2024), each the year to 30
June, and its projected deaths of 2017 and 2023 (main series). Revenue is the Services Annual Survey's for funeral homes
(NAICS 81221) and cemeteries and crematories (81222); revenue per death divides funeral homes' revenue, deflated by the
CPI for funeral expenses to 2022's prices, by the year's deaths. Structure is the Statistics of US Businesses for 2022 by
enterprise employment size; SCI's share of deaths divides its comparable funerals of 2025 by the deaths of the year to
June 2024. SCI's margins, capital intensity and return on capital (operating income after a 25% tax, over debt plus
equity) come from its company facts. The model funeral home (`Home`) takes SCI's funerals per location and cremation rate,
and our prices, merchandise share, staff, wage and fixed costs (`wk64.*`); `home` returns its year, `mix` what a
point of cremation share does to revenue per funeral and `volume_needed` the funerals that offset it. The race to 2040
grows deaths from the 2024 estimate to the 2023 projection for 2040 and takes away the mix effect of a cremation share
rising 0.5 points a year. The Board is a `Report` with ten rows and the fifteen checklist items, each mapped to the
chapter that covers it.

## Problems and solutions

**1.** *Funeral homes took in $13.0bn in 2012 and $14.4bn in 2019; 2.50 million and 2.85 million Americans died in those
years. The CPI for funeral expenses was 293.8 in 2012, 337.9 in 2019 and 360.2 in 2022. What did funeral homes take in
per death, at 2022's funeral prices, in each year?*

*Solution.* 2012: 13.004bn / 2.5015m = $5,198, times 360.2 / 293.8 = $6,373. 2019: 14.43bn / 2.847m = $5,068, times
360.2 / 337.9 = $5,402. Each death brought in 15% less funeral at constant prices, while the number of deaths rose 14%.

**2.** *A funeral home handles 234 funerals a year, 64.4% of them cremations at $3.8k each and the rest burials at $9.0k.
It buys merchandise worth 22% of revenue, employs six people at $62k and spends $330k on its building and vehicles. What
are its revenue, profit and margin?*

*Solution.* Per funeral: 0.356 x 9.0 + 0.644 x 3.8 = $5.65k; revenue 234 x 5.65 = $1.32m. Costs: 0.22 x 1.32 = $0.29m of
merchandise, $0.37m of staff and $0.33m fixed, $0.99m in all. Profit $0.33m, 25% of revenue, before head office, tax
and any return on the building.

**3.** *For the same home, how many funerals a year does it need to break even? By how much does profit fall if it loses
a tenth of its funerals?*

*Solution.* Each funeral leaves 5.65 x (1 - 0.22) = $4.41k after merchandise; staff and building cost $702k, so the
break-even is 702 / 4.41 = 159 funerals. A tenth fewer (23) loses 23 x 4.41 = $103k, 31% of the $330k profit: three
times the fall in volume.

**4.** *Each point of cremation share moves one funeral in a hundred from $9.0k to $3.8k. What does it do to revenue per
funeral, and how many more funerals offset it? If deaths grow 1.2% a year and cremation rises half a point a year, how
fast does revenue grow at today's prices?*

*Solution.* 0.01 x (9.0 - 3.8) = $52 less per funeral, 0.92% of $5,651; the home needs 1 / (1 - 0.0092) - 1 = 0.93% more
funerals. Half a point a year costs about 0.46% a year, so revenue grows about 1.18 - 0.46 = 0.7% a year: the deaths win,
narrowly.

**5.** *In 2017 the Census Bureau projected 2,780,803 deaths for 2021 and 2,878,325 for 2024; its estimates later counted
3,438,423 and 3,086,925. By how much was the projection off? And if the industry's value added is not published, but its
payroll was $6.27bn and its receipts $23.66bn, what can a report say?*

*Solution.* 2,780,803 / 3,438,423 - 1 = -19.1% in 2021, and 2,878,325 / 3,086,925 - 1 = -6.8% in 2024: the ageing was in
the projection, the pandemic could not be. Value added is the receipts less what is bought from other firms, so it lies
between the payroll and the receipts: at least $6.3bn and less than $23.7bn. A report marks the row as a gap and gives the
bounds rather than a guess.

## Glossary

- **Death care:** funeral homes and funeral services (NAICS 812210) with cemeteries and crematories (812220).
- **At need, preneed:** a funeral arranged after a death, or bought years before it, the money held in trust or in an
  insurance policy until it is used.
- **Preneed backlog:** funerals and cemetery property sold ahead of need and not yet delivered.
- **Comparable cremation rate:** the share of a firm's funerals that are cremations, at locations it owned in both years.
- **Direct cremation:** a cremation without a viewing or ceremony; immediate burial is its counterpart.
- **General price list:** the itemized price list the FTC's Funeral Rule requires a funeral home to give.
- **Cluster:** funeral homes in one city that share preparation, vehicles, staff and offices.
- **Perpetual care trust:** money set aside to maintain a cemetery after its graves are sold.
- **Population estimates and projections:** the Census Bureau's count of the population and its components (births,
  deaths, migration) for past years, and its forecast of them for future years.
- **The Board:** the series' ten rows for comparing industries (SYLLABUS 2.6).
- **The coverage checklist:** the fifteen things every part of the series lets a viewer say about an industry (SYLLABUS
  1.1).

## Lab and interactive

- `python -m videos.industry.labs 64`: deaths, estimated and projected; revenue and revenue per death at constant prices;
  funeral prices; firms by size and the largest operator's share; the model funeral home, its break-even and the mix;
  the Board's ten rows; and the 2017 projection's misses.
- The interactive (course site): run a funeral home, then run the race to 2040. Set its funerals, the cremation share,
  the price of each kind of service and its fixed costs; see its profit and break-even; then set how fast cremation rises
  and see whether projected deaths outrun it.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p64.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- US Census Bureau: national and state population estimates, Vintages 2020 and 2024 (components of change); the 2017 and
  2023 National Population Projections (projected deaths, main series); the Services Annual Survey via FRED
  (REVEF81221ALLEST, REVEF81222ALLEST); Statistics of US Businesses 2022 (6-digit NAICS, by enterprise size).
- US Bureau of Labor Statistics: CPI-U for funeral expenses (CUUR0000SEGD02) and all items (CUUR0000SA0); Occupational
  Employment and Wage Statistics, May 2025.
- SEC EDGAR: Service Corporation International's Form 10-K for 2025 and company facts; Carriage Services' Form 10-K for
  2025; Matthews International's Form 10-K for fiscal 2026.
- Federal Trade Commission: the Funeral Rule, 16 CFR Part 453 (eCFR); Federal Register, 'Funeral Industry Practices
  Rule', advance notice of proposed rulemaking, 2 November 2022, and 'Public Workshop Examining Potential Amendments to
  the Funeral Rule', 23 May 2023; the Federal Register's search of the FTC's documents, 2 December 2026.
- Mitford, *The American Way of Death*, the classic outsider's account of the industry; Porter, *Competitive Strategy*,
  on fragmented industries and consolidation.
