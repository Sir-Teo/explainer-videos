# Industry, Built: Part 61, One Industry, Five Countries

Part 61 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the last of Act X, *Systems*. It asks: why does the same industry look so different from
one country to the next? It answers with one industry, steel, in America, Germany, Japan, Korea, China and India: the
World Steel Association's yearbooks and *World Steel in Figures*; the World Bank's indicators for the six economies;
POSCO's Form 20-F; Nippon Steel's and U. S. Steel's merger announcement and completion; Germany's co-determination laws
of 1951 and 1976; worldsteel's October 2024 outlook; the abstracts of Lane (2025), Juhász (2018) and Juhász, Lane and
Rodrik (2024); and the Works' regimes. The answer: the same furnace sits inside different rule books. Where the money
comes from, how workers are treated, who may build and what the state wants decide how much gets built, at what price,
who earns on it and who carries the slumps; states can build an industry on purpose, as Korea's did, though whether it
repays the cost is harder to judge; and while incomes converge, the rule books do not.

It opens on the furnace and the race: China made 81 million tonnes of crude steel in 1992, 1,065 million in 2020 (more
than the rest of the world together) and 961 million in 2025, 52% of the world's; India rose from 18 million to 165
million, second only to China; America, Japan and Germany were flat or lower. From there it covers:

- Run it: one company, five rule books. A steel industry in a fifteen-year building boom followed by a 30% slump, run
  under America's rules (9% capital, easy layoffs, free entry, plants may close), Germany's (7%, harder layoffs),
  Japan's and Korea's (5% capital, jobs for life, capacity only for incumbents, a 10% subsidy, no closing), China's (4%,
  a 25% subsidy, local governments adding plants regardless, no closing) and India's licences (10%, almost no new
  capacity). Under China's rules capacity after the boom averages 1.07 times what buyers would take even at cost (for
  ten years it is more, by up to 26%), the price averages 0.61 against a cost of 0.60, and our company, a quarter of the industry at the start, ends with 4% and loses money; under
  licences capacity is half of demand, the price 1.23, and the incumbent earns a fortune; under Japan's and Korea's the
  company keeps a quarter of a bigger industry, cuts 3% of jobs in the slump (America: 11%) and earns less than its cheap
  capital costs;
- what differs: credit to the private sector at about twice output in America, China and Japan and 44% in India;
  manufacturing at 27% of Korea's output and 25% of China's against 11% of America's; exports at 46% of Korea's output and
  40% of Germany's against 11% of America's; industry's share of jobs falling in the rich countries and rising in China
  and India;
- America: output flat for thirty years while electric furnaces went from 38% to 71% of its steel; Nucor's first mini mill
  (1969) and thin-slab casting (1989); America's rule book; Nippon Steel's $55 a share, $14.9bn purchase of U. S. Steel,
  completed on 18 June 2025;
- Germany: the European Union's largest steelmaker; the 1951 law giving coal and steel boards eleven members, five on each
  side and one more; the 1976 law giving every company with more than 2,000 employees equal numbers of shareholders' and
  workers' members; exports at 40% of output;
- Japan and Korea: POSCO, established by the Korean government on 1 April 1968 and more than 70% state-owned until 1988,
  making 38.6 million tons in 2025; credit, export targets and protection; Lane's finding that Korea's 1973-1979 heavy and
  chemical industry drive promoted the targeted industries and that the gains lasted; Japan's main banks, groups, lifetime
  employment and MITI;
- an intermission: crude steel by country in 1992, 2000, 2010, 2019 and 2025, and coils drawn in proportion;
- China: output and share of the world; state banks and competing local governments, in this series' summary; credit
  from 110% to 194% of output; use at home falling from 954 million tonnes in 2021 to 796 million in 2025 while the mills
  made 961 million;
- India: licences until 1991; output from 18 million tonnes to 165 million, up 10% in 2025; use at home 133, 148 and 160
  million tonnes in 2023-2025; thin credit and a manufacturing share unchanged since 1970;
- industrial policy, scored: the arguments and Mill's and Bastable's tests; Juhász, Lane and Rodrik's 'more positive
  take'; Korea's drive; the Napoleonic blockade's cotton mills, an advantage that faded 'up to the second half of the
  nineteenth century, but not later'; where policy burns money;
- convergence, or not: Korea's income from 32% to 72% of America's (PPP), China's from 4% to 33%, India's from 5% to 13%,
  Japan's down from 81% to 63%; industry's share of jobs converging; institutions not;
- Called it?: the merger's expected close in the second or third quarter of 2024 (closed June 2025: wrong by about a
  year); worldsteel's 8.0% for India's demand in 2024 and 2025 (11.4% and 8.0%: too low, then right). This series' call:
  India will make more than 185 million tonnes of crude steel in 2027, at 65%.

## Build it

```bash
python -m videos.industry.industry61.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry61 -q l  # the whole part, silent preview
python tools/build.py industry61                           # 1080p30 with narration
python -m videos.industry.labs 61                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_regimes.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p61.py`, with earlier parts' rows reused by key), a
transcribed table (`explainer/industry/data/tables.py`: `worldsteel.us_long`, `worldsteel.japan`, `worldsteel.korea`,
`worldsteel.india`, `worldsteel.germany`, with Part 11's `worldsteel.china`, `worldsteel.world`, `worldsteel.eaf_share` and
`worldsteel.china_asu`), or the Filing Room's World Bank extract (`wb_regimes.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Same furnace, five industries | The furnace; China against the world; the others; 2025; the units; the questions; the title |
| 1 | Run it: one company, five rule books | The market; the rule books; capacity; prices; jobs; the company; the lesson |
| 2 | What differs | Four levers; credit; credit over time; manufacturing; exports; industry's jobs; the lesson |
| 3 | America | Output; electric furnaces; Nucor; America's rule book; Nippon Steel's purchase; a reading; the lesson |
| 4 | Germany | Output; the 1951 board; the 1976 law; what it changes; exports; jobs; the lesson |
| 5 | Japan and Korea | Output; POSCO; how the state did it; Lane's study; Japan's system; credit; Run it; the lesson |
| — | Intermission | Steel by country in five years; a reading; coils in proportion |
| 6 | China | Output; share of the world; how; credit; use at home; Run it; the lesson |
| 7 | India | Output; licences and 1991; use at home; money; jobs and income; Run it; the lesson |
| 8 | Industrial policy, scored | The arguments; the tests; the new evidence; Korea; the blockade; where it burns money; the lesson |
| 9 | Convergence, or not | Incomes; multiples; industry's share of jobs; moving rule books; what does not converge; the lesson |
| 10 | Called it? | The deal's date; worldsteel's India forecast; what happened; the verdict; this series' call; what to watch |
| — | Same furnace, different countries | The answer; five numbers; Act XI |

## What is computed, and from what

`compute.py` reads the Register, the tables and the Filing Room. The Works' regimes are
`explainer/industry/works/regimes.py`. Demand for steel is Q = A(t)/p: A grows 8% a year for fifteen years, falls 30%,
then grows 1% a year. The industry sells everything it can make when the clearing price A/K is above the variable cost c;
otherwise the price is c and capacity stands idle. Capacity is added in proportion to the margin over the user cost of
capital, (r + depreciation) x unit cost x (1 - subsidy): by incumbents always (by a fixed small amount under licences), by
entrants under free entry, and by entrants plus a fixed yearly push under subsidized entry. Capacity wears out at 4% a
year, and idle capacity closes faster where exit is allowed. Jobs follow output up; on the way down a share of the cut
cannot be made within the year, and the workers kept on cost wages. The incumbent company starts with a quarter of
capacity, grows with the incumbents and is diluted by entrants; its profit is its share of the margin less the cost of
capital on its capacity, plus subsidies, discounted at its own rule book's rate. Shares of the world divide by
worldsteel's world total; incomes relative to America's divide GDP per person at constant 2021 PPP dollars.

## Problems and solutions

**1.** *A unit of steelmaking capacity costs 2 and wears out at 4% a year. What margin over variable cost must a ton earn
to justify new capacity when capital costs 9%? When it costs 4% and the state pays a quarter of the plant?*

*Solution.* The user cost is (r + d) x k x (1 - s). At 9% with no subsidy: 0.13 x 2 = 0.26. At 4% with a 25% subsidy:
0.08 x 2 x 0.75 = 0.12, less than half. A mill that would not be built in America at a margin of 0.2 would be built under
China's rules, which is how capacity runs ahead of demand.

**2.** *China made 960.8 million tonnes of crude steel in 2025 and the world 1,849 million. What was China's share, and
what was the rest of the world's output?*

*Solution.* 960.8 / 1,849 = 52%. The rest of the world made 1,849 - 961 = 888 million tonnes: China alone made more than
all other countries together.

**3.** *India made 164.9 million tonnes in 2025. What yearly growth takes it above 185 million in 2027? It grew 6% in 2024
and 10% in 2025.*

*Solution.* (185 / 164.9)^(1/2) = 1.0592: about 5.9% a year, below either of the last two years' growth. Hence the series'
65%: the target needs only that growth does not slow sharply.

**4.** *An industry employs 100 workers. Output falls 20%, so it wants 80. If 60% of a desired layoff cannot be made within
the year, how many does it keep, and what does keeping them cost at a wage of 0.1 each?*

*Solution.* It wants to cut 20 but can cut only 40% of that, 8, so it keeps 92, 12 more than it needs. They cost
12 x 0.1 = 1.2 a year in wages: the firm, not the workers, carries that part of the slump.

**5.** *South Korea's GDP per person was 14,378 dollars in 1990 and 55,697 in 2025 (PPP, 2021 dollars); America's 44,384
and 76,931. By how much did Korea close the gap?*

*Solution.* Korea's income was 14,378 / 44,384 = 32% of America's in 1990 and 55,697 / 76,931 = 72% in 2025. It closed 40
points of the gap in 35 years, and its income per person rose 3.9-fold while America's rose 1.7-fold.

## Glossary

- **Rule book:** this part's name for a country's mix of finance, labour rules, entry and state action.
- **Cost of capital:** what lenders and owners require for money tied up in a business.
- **User cost of capital:** the yearly cost of owning a unit of capacity: interest plus wear, less any subsidy.
- **Co-determination (Mitbestimmung):** Germany's laws giving workers seats on companies' supervisory boards.
- **Main bank:** in Japan, the bank that lends most to a firm, watches it and rescues it in trouble.
- **Industrial policy:** a state's deliberate effort to grow particular industries.
- **Infant industry:** an industry that may become competitive if protected while it learns.
- **Mill's and Bastable's tests:** an infant industry must come to stand alone (Mill), and its later gains must repay
  the cost of protecting it (Bastable).
- **Licence raj:** India's system, until 1991, of licences to build, expand or make new products.
- **Apparent steel use:** production plus imports minus exports of finished steel: what a country uses.
- **Purchasing power parity (PPP):** comparing incomes at prices adjusted for what money buys in each country.

## Lab and interactive

- `python -m videos.industry.labs 61`: steel by country; Run it's five rule books (capacity, utilization, price, jobs,
  profit, share); the six economies' credit, manufacturing, exports and industrial jobs; incomes against America's;
  America's electric furnaces; the deal's date and worldsteel's forecast; and this series' call.
- The interactive (course site): run a steel industry under your own rule book. Choose who may add capacity, the cost of
  capital, how hard layoffs are, the state's share of new plants, local governments' push and whether idle plants may
  close; see capacity against demand, the price, jobs cut in the slump and the company's share and profit.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p61.py`), the tables (`tables.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- World Steel Association: Steel Statistical Yearbooks 2002, 2011 and 2020; World Steel in Figures 2022, 2024 and 2026;
  Short Range Outlook, 14 October 2024.
- World Bank, World Development Indicators: FS.AST.PRVT.GD.ZS, NV.IND.MANF.ZS, SL.IND.EMPL.ZS, NE.EXP.GNFS.ZS,
  NY.GDP.PCAP.PP.KD.
- SEC EDGAR: POSCO Holdings' Form 20-F for 2025; U. S. Steel's Forms 8-K of 18 December 2023 (with the joint press
  release) and 18 June 2025.
- Montan-Mitbestimmungsgesetz (1951), section 4; Mitbestimmungsgesetz (1976), sections 1 and 7 (gesetze-im-internet.de).
- Lane, 'Manufacturing Revolutions: Industrial Policy and Industrialization in South Korea', Quarterly Journal of
  Economics (2025); Juhász, 'Temporary Protection and Technology Adoption: Evidence from the Napoleonic Blockade', American
  Economic Review (2018); Juhász, Lane and Rodrik, 'The New Economics of Industrial Policy', Annual Review of Economics
  (2024): abstracts via RePEc.
- Hall and Soskice (eds), *Varieties of Capitalism* (2001); Johnson, *MITI and the Japanese Miracle* (1982); Amsden, *Asia's
  Next Giant* (1989); Studwell, *How Asia Works* (2013).
