# Industry, Built: Part 53, Professional Services

Part 53 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and [the
syllabus](../SYLLABUS.md)), the fourth of Act IX, *People*. It asks: how does a firm with no assets but its people make its
partners rich? It answers with Clifford Chance LLP's accounts for the year to April 2025, filed at Companies House; the Big
Four networks' own revenue announcements (Deloitte, PwC and EY for fiscal 2026, KPMG for fiscal 2025); Accenture's and Booz
Allen Hamilton's 2026 Forms 10-K; the SEC company facts of sixteen listed professional firms; the PCAOB's record of every
audit report on an American public company since 2017; the BLS's employment, producer prices and occupational pay and the
Census Bureau's revenue survey, via FRED and the BLS; Frey and Osborne's 2013 paper on computerisation; the Supreme Court's
opinion in *Arthur Andersen LLP v. United States*; Cravath's account of its own system; Capgemini's and Nomura Research
Institute's results, the Chinese Institute of CPAs' ranking of accounting firms and China's penalty on PwC Zhong Tian; and
the Works' partnership. The answer: its costs are people, and its partners keep what is left; profit per partner is margin
times rate times utilization times leverage, so the firm lives by keeping many juniors busy under few partners; up-or-out
promotion makes a tournament whose large prize keeps the juniors running; the people who could walk out own the firm and
bear its swings; and as software takes over juniors' work, whoever sets the price keeps the saving.

It opens with Clifford Chance's year to April 2025: £2,413m of revenue and £911m of profit before tax for its members, 543
of them on average, about £1.68m each; the member with the largest share took £7.17m. Its assets were 649 partners, 2,595
associates and other fee earners, 613 trainees and 2,950 support staff. From there it covers:

- Run it: staff the Works' firm of about 400 associates and 100 partners. It hires 82 a year; 85% of associates stay
  each year; 19% of those reaching their eighth year are made partner and the rest leave; partners retire at 5% a year.
  It bills $491m, pays associates $126m and overhead $164m, and leaves $201m, $2.0m a partner, with clients using 85% of
  its hours. The viewer then picks one of five policies before seeing what each does. Over five years of 2% growth in
  demand, profit per partner rises to $2.4m as work fills spare hours; promoting 60% leaves 149 partners at $1.8m;
  promoting 10%, $2.6m; hiring 60 a year runs out of hands, at $2.2m; hiring 120 a year leaves lawyers idle at 72%
  utilization and $1.4m a partner;
- where the fee goes: Clifford Chance's pound, 46p for staff, 15p for other costs and 38p for the members; its pyramid of
  about five lawyers per partner; Maister's identity, a 38% margin times £626k per fee earner times 7.1 fee earners per
  member, gives £1.68m; its revenue by region; revenue per person at Clifford Chance (about $800k a fee earner), EY ($137k)
  and Accenture ($93k);
- four levers: margin, rate, utilization and leverage in the Works; lawyers' producer prices up 3.4 times since December
  1996 against 2.1 times for consumer prices, and 7.4% in the latest year; accountants' and consultants' prices far slower;
  Accenture's 93% utilization; leverage that pays only when there is work;
- up or out: the Cravath system in the firm's own telling; a new hire's 6% odds of partnership in the Works and a prize of
  about $2m a year; how the promotion rule moves both; lawyers' pay from $78,360 at the 10th percentile to $351,600 at the
  90th in May 2025; Accenture's 124,000 promotions and 13% voluntary attrition;
- why partnerships: the assets go home at night; how Clifford Chance's partners vote; the Big Four as networks of national
  firms whose international entities serve no clients; profit for Clifford Chance's members up 9.9% on revenue up 7.5%; the
  listed exceptions;
- an intermission: a quarter-century of American professional jobs, from computer systems design (1.3 to 2.4 million) and
  management consulting (0.7 to 1.9 million) to legal services (1.2 million); their revenue in 2022, every one at least
  double 1998's;
- audit: four firms signed the audits of half of America's 7,518 listed operating companies in fiscal 2024, but 97% of their
  revenue and 93% of the 1,597 with $1bn or more; the share since 2017; audit as a third of the networks' revenue; Arthur
  Andersen's indictment in March 2002 and the Supreme Court's reversal in 2005;
- consulting and the government: Accenture's revenue from $23bn in fiscal 2010 to $74.2bn in fiscal 2026, half consulting and
  half managed services, $84.5bn of bookings, a 15.4% operating margin; Booz Allen's 98% government revenue and its 6% fall
  in the year to March 2026; listed consultancies' margins, with Exponent's 25%;
- law, and the base of the pyramid: lawyers' pay spread; lawyers' offices' revenue from $139bn in 1998 to $343bn in 2022,
  mostly from price; paralegals up and clerks and legal secretaries down since 2013; in the Works, software doing 30% of
  junior work cuts profit per partner to $2.15m under hourly billing and lifts it to $2.98m under fixed fees; the networks'
  AI bets;
- the landscape, December 2026: the Big Four's $231bn of revenue and 1.6 million people; sixteen listed firms' revenue and
  five-year median margins; beyond America, Capgemini (EUR 22.5bn of revenue in 2025, two-thirds of its people offshore),
  Clifford Chance, Nomura Research Institute (JPY 815bn in the year to March 2026, its operating margin cut from 17.6% to
  7.2% by goodwill written down in Australia and North America), China's ranking for 2023 (EY Hua Ming first, Lixin level
  with Deloitte's and KPMG's Chinese firms) and the CNY 441m penalty and six-month suspension of PwC Zhong Tian in September
  2024 over Evergrande; India as the place where much of the work is done (Accenture's largest workforce), left to Part 54;
  the map of partnerships that publish nothing;
- *Called it?*: Frey and Osborne's 2013 probabilities, scored against the BLS's counts for May 2013 and May 2025: right about
  clerks and secretaries, wrong so far about paralegals (94%, up 45%), accountants (94%, up 24%) and tax preparers; and this
  series' call of 60% that paralegal employment in May 2027 exceeds May 2025's 392,880;
- a partnership of people: the answer, what to carry away, and Part 54's question: how did selling people's hours across a
  border become an export?

## Build it

```bash
python -m videos.industry.industry53.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry53 -q l  # the whole part, silent preview
python tools/build.py industry53                           # 1080p30 with narration
python -m videos.industry.labs 53                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_partnership.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p53.py`) or comes from the Filing Room: the listed
firms' accounts (`sec_pro.csv`), the employment, price, revenue and exchange-rate series (`fred_pro.csv`), occupational
employment and pay (`bls_oes.csv`), the audit counts (`pcaob_ap.csv`) and the Federal Reserve's H.10 monthly exchange rates
(`fred_banks.csv`), averaged over each foreign firm's fiscal year.

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Nine hundred and eleven million pounds | Clifford Chance's year; its members; its people; the title |
| 1 | Run it: staff a pyramid | The firm; one class's funnel; the accounts; five policies; the paths; demand and the ceiling; the lesson |
| 2 | Where the fee goes | The pound; the pyramid; Maister's identity; regions; revenue per person compared; the lesson |
| 3 | Four levers | The formula; rate; prices since 2006; utilization; leverage; the lesson |
| 4 | Up or out | Cravath; the odds; the prize; the rule; pay; Accenture's scale; the lesson |
| 5 | Why partnerships | Assets that go home; votes; networks; the swing; the listed exceptions; the lesson |
| — | Intermission | Twenty-five years of professional jobs; revenue in 2022 and 1998 |
| 6 | Audit: four firms | What audit is; counts; by revenue; the trend; the mix; Andersen; the lesson |
| 7 | Consulting, and the government | Accenture's growth and split; Booz Allen's fall and why; margins; the lesson |
| 8 | Law, and the base of the pyramid | Pay spread; the industry; jobs since 2013; the Works with software; who keeps the saving; the bets; the lesson |
| 9 | The landscape, December 2026 | The Big Four's revenue and people; listed firms' revenue and margins; beyond America; the map |
| 10 | Called it? | The 2013 forecast; its probabilities; the score; the verdict; this series' call; the path; what would move it |
| — | A partnership of people | The answer; what to carry away; Part 54's question |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' partnership is `explainer/industry/works/partnership.py`:
associates are hired into the bottom of a pyramid of eight annual cohorts; 85% stay each year; in the eighth year a share
are made partner and the rest leave; partners retire at 5% a year. Every lawyer has a target of 1,900 billable hours
(partners three-quarters of that); clients' demand starts at 85% of the steady firm's target hours and grows 2% a year; the
firm bills what is demanded, up to 92% of target hours, at $450 an hour for a first-year associate rising $40 a year and
$1,100 for a partner. Associates are paid $250,000 rising $25,000 a year; every lawyer carries $330,000 of offices, support
staff and systems; the partners share the rest. The automation experiment removes 30% of the first three years' work and
hires 30% fewer associates; under a fixed fee the firm keeps the revenue. Every number of the Works is an assumption with a
range in the Register. Clifford Chance's figures were read from the scanned accounts, page by page; its dollar comparison
uses the average dollar-pound rate of its financial year. Audit counts group the PCAOB's firm names into networks, take the
latest Form AP for each audit report of an operating company and weight fiscal-2024 issuers by their calendar-2024 revenue in
the SEC's XBRL frames. The landscape's margins are medians of pre-tax income over revenue for the last five fiscal years.

## Problems and solutions

**1.** *A firm's margin is 35%, it bills $900,000 a year for each lawyer and it has six lawyers, partners included, for every
partner. What is profit per partner? If leverage falls to five lawyers per partner, and the firm raises its margin to 40%,
what then?*

*Solution.* 0.35 x 900,000 x 6 = $1.89m. With five lawyers per partner and a 40% margin it is 0.40 x 900,000 x 5 = $1.8m:
five more points of margin do not quite make up for one less lawyer per partner.

**2.** *A firm has 400 associates with targets of 1,900 billable hours at an average of $600 an hour, and 100 partners. Its
clients' demand falls, and utilization drops from 85% to 75% of target hours. Pay and offices cost the same. How much
does profit per partner fall?*

*Solution.* The lost hours are 400 x 1,900 x 0.10 = 76,000, worth 76,000 x 600 = $45.6m of revenue; since costs do not
change, profit falls by the same amount, $456,000 per partner. Idle time comes straight out of the partners' pockets.

**3.** *A firm hires 100 associates a year. 80% stay each year; after nine years as associates (eight chances to leave), 25%
of those remaining are made partner. Partners retire at 4% a year. What are a new hire's odds of partnership, and how many
partners does the firm have in its steady state?*

*Solution.* 0.8 to the power 8 is about 0.168, so 16.8% reach the decision and 4.2% become partners. Each year about 100 x
0.168 x 0.25 = 4.2 are made partner; in a steady state that equals retirements, 0.04 x P, so P = 4.2 / 0.04, about 105.

**4.** *Ten listed companies have revenues of $100bn, $50bn, $20bn, $10bn and $5bn (audited by Big Four firms) and $1bn each
(the other five, audited by smaller firms). What share of the companies, and of their revenue, do the Big Four audit?*

*Solution.* Five of ten, 50%, by count; $185bn of $190bn, about 97%, by revenue. The same pattern holds in the PCAOB's data:
small firms audit many small companies, and the Big Four audit nearly all the large ones.

**5.** *A matter needs 100 junior hours, billed at $400 and costing the firm $150 each, and 20 partner hours at $1,000.
Software cuts the junior hours by 40%. What does the client pay, and what does the firm earn above its junior costs, if it
bills by the hour? If it charges a fixed fee equal to the old bill?*

*Solution.* Before: the bill is 40,000 + 20,000 = $60,000 and the firm keeps 60,000 - 15,000 = $45,000. By the hour after
the change: the bill is 24,000 + 20,000 = $44,000 and the firm keeps 44,000 - 9,000 = $35,000; the client saves $16,000. At
a fixed fee of $60,000: the client pays the same and the firm keeps 60,000 - 9,000 = $51,000. Whoever sets the price keeps
the saving.

## Glossary

- **Partner / equity partner / member:** an owner of the firm who shares its profit / a partner with a share of profit (some
  partners are paid salaries) / the legal term for a partner of a limited liability partnership (LLP).
- **Associate / fee earner / trainee:** a salaried lawyer / anyone whose time is billed to clients / a lawyer in training.
- **Leverage:** lawyers (or professionals) per partner.
- **Utilization:** the share of available or target hours that are billed to clients.
- **Realization:** the share of hours recorded that clients actually pay for, after write-downs and discounts.
- **Profit per partner (PEP):** profit shared by the equity partners, divided by their number.
- **Up or out / tournament:** promotion to partner by a deadline, with those not promoted expected to leave / a contest in
  which a few winners take a large prize.
- **Audit opinion:** an auditor's signed view of whether a company's accounts give a fair picture.
- **PCAOB / Form AP:** the American regulator of public-company auditors / its form naming who signed each audit report.
- **Network (the Big Four):** independent national firms that share a name, standards and a coordinating entity that serves
  no clients.
- **Managed services:** running a client's systems or processes for years, as against a consulting project with an end.
- **Fixed fee / value pricing:** a price for the matter or outcome rather than for the hours it takes.

## Lab and interactive

- `python -m videos.industry.labs 53`: Clifford Chance's year; the Works' firm, its five-year policies and its tournament;
  Clifford Chance's pound and Maister's identity; revenue per person; prices since 1996; lawyers' pay; audit shares;
  Accenture and Booz Allen; lawyers' offices' revenue; the automation experiment; the Big Four; Frey and Osborne scored; and
  this series' call.
- The interactive (course site): staff a pyramid. Choose hires a year, the share of finalists made partner, the growth of
  demand and rises in rates; see profit per partner over ten years against the steady firm, and the pyramid in year ten.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p53.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- Clifford Chance LLP, annual report and financial statements for the year ended 30 April 2025 (Companies House, OC323571).
- Deloitte Global, 'Deloitte reports FY2026 revenue' (24 September 2026); PwC, *Global Annual Review 2026*; EY, FY26 global
  revenue release (October 2026); KPMG International, releases of 17 December 2024 and 16 December 2025.
- SEC EDGAR: Accenture's Form 10-K for fiscal 2026; Booz Allen Hamilton's Form 10-K for the year to 31 March 2026; the
  company facts of sixteen listed firms; XBRL frames of calendar-2024 revenue.
- PCAOB, Form AP data.
- BLS: Current Employment Statistics, producer price indexes and the CPI via FRED; Occupational Employment and Wage
  Statistics, May 2013, 2019, 2024 and 2025. Census Bureau, Services Annual Survey, via FRED. Federal Reserve H.10, via FRED.
- Frey and Osborne, 'The Future of Employment: How Susceptible are Jobs to Computerisation?' (2013).
- *Arthur Andersen LLP v. United States*, 544 U.S. 696 (2005).
- Cravath, Swaine & Moore, 'The System's History'.
- Capgemini SE, 'Full-year 2025 results' (13 February 2026); Nomura Research Institute, consolidated financial results for
  the year to 31 March 2026 (24 April 2026).
- Chinese Institute of Certified Public Accountants, ranking of accounting firms for 2023 (26 November 2024); China
  Securities Regulatory Commission and Ministry of Finance, announcements on PwC Zhong Tian (13 September 2024).

