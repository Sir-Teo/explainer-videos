# Industry, Built: Part 54, Outsourcing and Staffing

Part 54 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the fifth of Act IX, *People*. It asks: how did selling other people's hours across a
border become a two-hundred-billion-dollar export? It answers with Infosys's and Wipro's Forms 20-F for fiscal 2026; the 2025
Forms 10-K of Cognizant, Robert Half, ManpowerGroup, Upwork, Uber and TaskUs; the SEC company facts of twenty-five
outsourcing, staffing, facilities and platform companies; the IMF's balance-of-payments statistics via the World Bank; the
BLS's employment series via FRED and its occupational counts for 2004 and 2025; the H-1B limits in 8 U.S.C. 1184(g); Alan
Blinder's 2007 paper on offshorable jobs; and the Works' bid, delivery firm and staffing agency. The answer: because an hour
of skilled work offshore costs about a quarter of one in America; because firms learned to run hundreds of thousands of
people as a machine for billing person-months; because clients pushed the risk onto them with fixed prices and they learned
to bid; while at home agencies sell a spread on a wage and swing with every cycle; and because a business priced by the head
now has to learn to price outcomes.

It opens with India's exports of computer services: about $5bn in 2000, $23bn in 2005 and $200bn in 2025. Infosys had
328,594 people in March 2026 and $20.2bn of revenue; 256,900 of Cognizant's 351,600 people work in India. From there it
covers:

- Run it: choose a markup, then see how it fares; bid a fixed price for a project whose true effort is 1,000 person-months,
  against three rivals who each add 30% to estimates that are off by about 20%. Matching them wins 24% of the contracts but
  keeps 2.7% on them, and 37% of the wins lose money; a 40% markup earns the most per bid; billed by the hour, the same
  markup keeps 23%. With one bidder the winner keeps 20%, with eight it loses 5%: the winner's curse;
- the arbitrage: the median American software developer earned $135,980 in 2025, against about $31,300 of staff cost for
  each Infosys delivery professional; a blended team costs the Works about $48,600, 64% less; the rupee fell from 45 to 94 to
  the dollar between 2006 and 2026, 3.7% a year; America's income per person is 33 times India's, down from 62 in 2005;
- the delivery machine: Infosys billed 84.4% of its people's available months (81.1% with trainees), did 23.2% of its effort
  onsite and spent $9.7bn on people within its cost of sales; each point of utilization is worth about $240m; Cognizant's
  people by country, its 13.9% voluntary attrition and 110,000 promotions; revenue per person of $61,000 at Infosys and
  $93,000 at Accenture;
- contracts and the climb: 54% of Infosys's revenue from fixed prices and 56% from North America; offshore pay rising 8% a
  year against rates rising 2% would erase the Works' margin in ten years, and a rupee falling at its average pace leaves
  19%; Infosys's revenue grew 5.4% a year from fiscal 2022 to 2026 and its headcount 1.1%; operating margins of 20% at
  Infosys and 16% at Cognizant;
- visas and politics: the H-1B cap by fiscal year (65,000, raised to 115,000 and 195,000 around 2000, and 65,000 since 2004,
  plus 20,000 for American master's graduates); the $100,000 fee of September 2025, and what it would do to the Works' margin
  if every onsite engineer carried it; universities and non-profit research institutes are exempt from the cap;
- an intermission: computer-services exports since 2000 for Ireland, India, the United States, China, Israel and smaller
  exporters; India's share of the world's, 12.7% in 2005 and 13.9% in 2024;
- call centres and back offices: American business-support jobs from 0.78 to 0.62 million since 2000; the listed process
  outsourcers' revenue and margins; customer service representatives up 28% since 2004 all the same;
- staffing agencies: the spread on an hour in the Works; temporary help jobs through three recessions, and down from 3.16 to
  2.53 million since 2022 without one; Robert Half's 39% gross margin against 39.9% of selling and overhead in 2025;
  ManpowerGroup's 16.7%; the Works' agency through a downturn; Insperity's employer-of-record model;
- platforms, cleaners and the machines: Upwork's $4.0bn of gross services volume and 18.7% take rate against agencies'
  spreads; Uber and DoorDash; Aramark and ABM at 2-3% margins; a business priced by the head;
- the landscape, December 2026: revenue and five-year median margins of twenty-three companies; the decline of the old
  infrastructure outsourcers, DXC and Kyndryl; exports by country; beyond America and India, Randstad (EUR 23.1bn of revenue
  in 2025), Recruit (JPY 3,697bn in the year to March 2026, Indeed and staffing in Japan, Europe, America and Australia),
  both larger than ManpowerGroup, Teleperformance (EUR 10.2bn, larger than Concentrix) and Chinasoft International (CNY
  17.0bn, 78,030 people, 57.9% of service revenue from five customers); the map;
- *Called it?*: Blinder's 2007 ranking scored against the BLS's counts for 2004 and 2025: computer programmers -78%,
  telemarketers -86%, data entry keyers -59%, but software developers +152% and accountants +46%; and this series' call of
  70% that Infosys's revenue per employee rises again in fiscal 2027;
- hours across a border: the answer, what to carry away, and Part 55's question: how can rivals agree to share their
  television money, and who pays for it?

## Build it

```bash
python -m videos.industry.industry54.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry54 -q l  # the whole part, silent preview
python tools/build.py industry54                           # 1080p30 with narration
python -m videos.industry.labs 54                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_services.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p54.py`) or comes from the Filing Room: the companies'
accounts (`sec_out.csv`), the employment, recession and exchange-rate series (`fred_out.csv`), service exports and incomes by
country (`wb_out.csv`), the occupations Blinder ranked (`bls_offshore.csv`) and the Federal Reserve's H.10 monthly exchange rates
(`fred_banks.csv`), averaged over each foreign firm's fiscal year.

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Two hundred billion dollars of hours | India's exports; Infosys and Cognizant; what is sold; the title |
| 1 | Run it: bid a fixed price | The project; one contract; markups; the winner's curse; time and materials; vaguer work; the lesson |
| 2 | The arbitrage | Pay; the American ladder; the blended team; the rupee; incomes; the lesson |
| 3 | The delivery machine | People; utilization; a point of it; one person's year; costs; where people work; churn; two pyramids; the lesson |
| 4 | Contracts, and the climb | Geography and fixed prices; the margin drift; the rupee; revenue per head; two firms; margins; the lesson |
| 5 | Visas and politics | The cap; the lottery; the fee; the fee in the Works; onsite and offshore; the lesson |
| — | Intermission | Computer-services exports since 2000; India's share; smaller exporters |
| 6 | Call centres and back offices | What is sold; American jobs; the firms; the Philippines; margins; customer service jobs; the lesson |
| 7 | Staffing agencies | The spread; temporary jobs through recessions; their share; margins; two agencies; the Works' downturn; employers of record; the lesson |
| 8 | Platforms, cleaners and the machines | Upwork; the middleman's cut; Uber and DoorDash; facilities; the machines; the lesson |
| 9 | The landscape, December 2026 | Revenue; margins; the old outsourcers; exports by country; beyond America and India; the map |
| 10 | Called it? | Blinder's claim; his index; the score; the verdict; two jobs that grew; this series' call; what to watch |
| — | Hours across a border | The answer; what to carry away; Part 55's question |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' services firms are `explainer/industry/works/services.py`. In
the bid, a project's true effort is 1,000 person-months at $5,000 each; each of four firms estimates it with a lognormal error
of spread 20%, unbiased in level, and bids its estimate times cost times one plus its markup; the lowest bid wins and pays the
true cost; 20,000 contracts are simulated on common random numbers. The delivery firm bills $90 an hour onsite and $30
offshore for 1,800 hours a year at Infosys's utilization and onsite share, and pays $110,000 a year onsite and $30,000
offshore; its drift raises offshore pay 8% a year in rupees, rates 2% a year, and lets the rupee fall at its average pace
from 2006 to 2026. The agency bills pay plus 65%, pays 12% of pay in taxes and benefits, spends 15% of gross profit on
commissions and $850m a year on offices and recruiters. Every number of the Works is an assumption with a range in the
Register. Staff cost per delivery professional divides Infosys's employee costs within cost of sales by its delivery staff;
revenue per person divides revenue by year-end (Infosys) or average (Accenture) headcount; occupational counts map Blinder's
2000 codes to their 2018 successors; margins are medians of pre-tax income over revenue for the last five fiscal years.

## Problems and solutions

**1.** *You estimate a project at 800 person-months, which cost you $6,000 each, and bid with a 25% markup. What do you bid?
If the true effort is 1,000 person-months, what is your margin? If it really is 800?*

*Solution.* 800 x 6,000 x 1.25 = $6.0m. At 1,000 person-months the work costs $6.0m, so the margin is zero. At 800 it costs
$4.8m and the margin is 1.2 / 6.0 = 20%. A fixed-price bidder's margin depends entirely on how good its estimate was.

**2.** *A team does 25% of its work onsite at $120,000 a person-year and 75% offshore at $35,000. What does a blended
person-year cost, and how much less is that than an American developer at $140,000?*

*Solution.* 0.25 x 120,000 + 0.75 x 35,000 = 30,000 + 26,250 = $56,250, about 60% less than $140,000. The onsite quarter costs
more than the offshore three-quarters put together.

**3.** *A firm bills $70,000 a delivery person a year and pays $50,000. If its costs rise 5% a year in dollars and its rates
2%, what is its gross margin after five years?*

*Solution.* Costs become 50,000 x 1.05^5, about $63,800; revenue 70,000 x 1.02^5, about $77,300. The margin falls from 28.6%
to (77,300 - 63,800) / 77,300, about 17%. Three points a year of difference eats almost half the margin in five years.

**4.** *A firm with $20bn of revenue bills 84% of its people's available time. If it raises utilization to 86% with the same
people and rates, how much more does it earn?*

*Solution.* Revenue rises in proportion to billed time: 20bn x 86 / 84, about $20.48bn, or $476m more. Since its people cost
the same either way, nearly all of it is profit.

**5.** *An agency bills $66 an hour for a worker it pays $40, pays 12% of pay in taxes and benefits, spends 15% of gross profit
on commissions, and has $850m a year of fixed costs. How many hours must it bill to break even?*

*Solution.* Gross profit is 66 - 40 x 1.12 = $21.20 an hour, and after commissions 21.20 x 0.85 = $18.02. Break-even is
850m / 18.02, about 47 million hours. At 60 million hours it makes money; a recession that cuts hours by a quarter puts it
below break-even.

## Glossary

- **Offshore / onsite:** work done in the provider's own country / at the client's premises.
- **Utilization / the bench:** the share of people's available time that is billed / people between projects, paid but not
  billed.
- **Time and materials / fixed price:** billing by the hour or person-month, the client bearing the risk of the effort /
  one price for the job, the provider bearing it.
- **Winner's curse:** in a competitive bid, the winner tends to be the bidder who most underestimated the cost.
- **Managed services:** running a client's systems or processes for years.
- **Business process outsourcing (BPO):** running a client's customer service, back office or other processes.
- **H-1B:** the American temporary work visa for specialty occupations, capped at 65,000 new visas a year plus 20,000.
- **Temporary help / staffing agency:** workers employed by an agency and placed with clients / the agency itself, which
  bills the client the worker's pay plus a markup.
- **Professional employer organization:** a firm that becomes the co-employer of a small company's staff and runs payroll,
  benefits and compliance.
- **Take rate:** the share of what passes through a platform that the platform keeps.
- **Offshorability index:** Blinder's 0-100 ranking of how easily an occupation's work can be done from abroad.

## Lab and interactive

- `python -m videos.industry.labs 54`: India's exports; the Works' bid by markup and number of bidders; time and materials;
  pay and the rupee; Infosys's and Cognizant's delivery figures; the margin drift; the H-1B cap and fee; temporary help and
  the agencies; the Works' agency through a downturn; Upwork; Blinder scored; and this series' call.
- The interactive (course site): bid a fixed price. Choose your markup, your rivals', how far off estimates are and how many
  firms bid; see your win rate and profit per bid across markups, and the margins on the contracts you win.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p54.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: Infosys's and Wipro's Forms 20-F for fiscal 2026; the 2025 Forms 10-K of Cognizant, Robert Half, ManpowerGroup,
  Upwork, Uber and TaskUs; the company facts of twenty-five companies.
- IMF balance-of-payments statistics and the World Development Indicators, via the World Bank.
- BLS: Current Employment Statistics via FRED; Occupational Employment and Wage Statistics, May 2004 and May 2025. Federal
  Reserve H.10 and the NBER recession indicator, via FRED.
- 8 U.S.C. 1184(g).
- Blinder, 'How Many U.S. Jobs Might Be Offshorable?', CEPS Working Paper 142 (March 2007).
- Randstad, 'FY 2025: perform and transform' (February 2026); Recruit Holdings, 'Recruit Holdings Announces Full-Year 2025'
  (15 May 2026); Teleperformance, FY 2025 results presentation (26 February 2026); Chinasoft International, annual results
  announcement for 2025 (HKEX, 26 March 2026).
