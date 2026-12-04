# Industry, Built: Part 55, Sports and Live Entertainment

Part 55 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the last of Act IX, *People*. It asks: why are sports leagues allowed to run as cartels,
and who pays for it? It answers with the Sports Broadcasting Act (15 U.S.C. 1291); the Green Bay Packers' reports of their
finances for the years to March 2025 and 2026; Manchester United's Form 20-F for the year to June 2026; the Forms 10-K of
Madison Square Garden Sports (year to June 2026), Atlanta Braves Holdings, TKO, Liberty Media and Live Nation for 2025; the
SEC company facts of fifteen clubs, promoters, ticket sellers, bookmakers and data firms; the BLS's ticket prices and
employment and the Census Bureau's revenue surveys via FRED; the Supreme Court's decision in Murphy v. NCAA; Minnesota's
Department of Revenue on the 2012 stadium law and the House's table of the taxes that followed; Bradbury, Coates and
Humphreys's 2023 survey of stadium studies; beyond America and Europe, the Indian cricket board's announcement of the IPL's
media rights for 2023-2027, HYBE's business report for 2025 and Damai Entertainment's results for the year to March 2026;
and the Works' league and stadium. The answer: because a league sells a contest
that rivals must make together, so the rivals agree rules no other industry could, one seller for the rights, shared money,
caps and drafts; because the law allows it, by statute for television since 1961 and through bargaining with the players for
the rest; and because those rules move money between owners, players, fans and, through stadiums, taxpayers, while beside the
leagues live entertainment earns its profits on fees and sponsors rather than on the stage.

It opens in Green Bay, where the NFL's only publicly owned club received $453.2m of national money in the year to March
2026, reported a net income of $132.5m and holds a reserve of $701m; America's sports teams took in $8.8bn in 1998 and
$41.6bn in 2022. From there it covers:

- Run it: be the commissioner of the Works' thirty-club league and choose one of four rules (share local money, pay the
  television money by results, a cap with a floor, a draft) before seeing what each does; markets from $61m to $417m a
  season and $100m a club of television money. With no rules, records spread 1.79 times as much as luck's, players get 22%
  of revenue and every club profits. Pooling 40% of local revenue leaves the spread at 1.83 but cuts the payroll from
  $1,929m to $1,153m and nearly triples the smallest club's profit; paying half the television money by results tightens the
  table to 1.32 and raises payrolls; a $100m cap with a $70m floor brings it to 0.64; a draft raises the number of different
  champions in forty seasons from 6 to 10;
- a team needs its rivals: Neale's peculiar economics; winning as a relative good (twice the talent wins 67% of games, four
  times 80%); luck's spread, 5.5 points of winning percentage in an 82-game season; the Noll-Scully ratio; thirty firms or
  one;
- media rights: Manchester United's £677.6m (commercial 47%, broadcasting 31%, matchday 23%); the Premier League's £6.7bn
  for four seasons; the Braves' $635.0m from baseball; the regional sports network that failed to pay; Formula One's $3.87bn
  (media 31%, race fees 27%, sponsorship 22%); the UFC's and WWE's media shares of about 60%; the Packers' national revenue
  up $20.6m and $30.3m in two years;
- the cartel's rules: the commissioner's toolkit from the filings; the Knicks' and Rangers' $109.6m of revenue sharing and
  $44.4m of luxury tax; the NBA's tax from $1.00 to $4.75 per dollar over; baseball's $244m threshold taxed at 20%, 30% and
  50%; the invariance principle in the Works; how it is legal;
- closed leagues and open ones: promotion and relegation; Manchester United's wages and transfer amortization at 76% of
  revenue and a £43.0m loss, and losses before tax every year since 2020; UEFA's 70% squad cost rule and the Premier League's
  85% and 115% lines; the Packers' operating profit of $83.7m and the next year's small loss; Formula One's $1.4bn prize fund,
  36% of revenue; in the Works, owners who spend to win pay players half of revenue, and with relegation 16 of 30 clubs expect
  losses;
- an intermission: the price index of admission to sporting events at 239 (December 1997 = 100) against 209 for all prices,
  faster in 17 of 27 years; spectator sports jobs, 270,000 in 1990, 593,000 in 2026, and 254,000 at the 2020 low;
- the players' share: free agency and agents; the Works' players' share under each rule, from 13% to 55%; Manchester United's
  staff costs down from £364.7m to £302.0m; how a transfer fee is amortized; the Braves' player salary budget;
- stadiums: Truist Park's $722m, $392m of it public, about $25.5m a year over the lease at 5%; The Battery Atlanta's $97.4m of
  revenue to the club; the Works' economic-impact study, whose net is a fifth of its claim; a survey of more than 130 studies;
  Minnesota's pull-tab forecast;
- concerts, fights and tickets: Live Nation's 159 million fans and 346 million fee-bearing tickets; concerts' $20.9bn of
  revenue at a 0.4% operating margin against 29% on ticketing and 58% on sponsorship; revenue from $11.5bn in 2019 to $1.9bn
  in 2020 and $25.2bn in 2025; the UFC's 57% and WWE's 52% adjusted EBITDA margins; the Census's teams, promoters and
  performing arts companies; the antitrust suit;
- the landscape in December 2026: revenue and median pre-tax margins of fifteen listed companies; betting since Murphy v.
  NCAA (2018), with Flutter at $16.4bn and DraftKings from $0.6bn to $6.1bn; beyond America and Europe, the Indian Premier
  League's media rights for 2023-2027, sold by the cricket board for INR 48,390 crore (about $1.2bn a season at 2022's
  rates, more than half the Premier League's $2.2bn a season), HYBE's concert revenue in Korea (KRW 763.9bn in 2025, almost
  equal to its recorded music and more than twice 2023's) and Damai's live business in China (CNY 2.28bn in the year to
  March 2026, 52% kept after direct costs and marketing); the map, with Asia's leagues;
- Called it?: Minnesota's Department of Revenue forecast in May 2012 that the stadium law's electronic pull-tabs would lift
  lawful gambling taxes from a $36.9m base by $35.2m in fiscal 2013 and $57.9m a year after, to a $94.8m target by 2016.
  Receipts were $37.0m, $43.7m, $49.5m and $56.9m, 60% of the target, and had not reached it by 2020: wrong, by a wide margin.
  Our call: from December 2026 to December 2027 the price index for admission to sporting events will rise more
  than all prices, at 55%.

## Build it

```bash
python -m videos.industry.industry55.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry55 -q l  # the whole part, silent preview
python tools/build.py industry55                           # 1080p30 with narration
python -m videos.industry.labs 55                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_league.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p55.py`) or comes from the Filing Room: the companies'
accounts (`sec_sport.csv`) and the price, employment, revenue and recession series (`fred_sport.csv`). Rupees, won, yuan
and pounds are converted at the Federal Reserve's H.10 monthly rates (`fred_banks.csv`), averaged over the year named.

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | A cartel, by Act of Congress | The Packers; the statute; America's teams' revenue; what is sold; the title |
| 1 | Run it: be the commissioner | The markets; no rules; sharing; paying by results; a cap and a floor; the draft; the lesson |
| 2 | A team needs its rivals | Neale's paradox; winning is relative; luck; the Noll-Scully ratio; one firm or thirty; the lesson |
| 3 | Media rights | Manchester United; the Premier League; the Braves; the channel that failed; Formula One; TKO; the Packers; the lesson |
| 4 | The cartel's rules | The toolkit; revenue sharing and the luxury tax; the NBA's tax; baseball's tax; invariance; the law; the lesson |
| 5 | Closed leagues and open ones | Two ladders; Manchester United's costs; its losses; squad cost rules; the Packers; Formula One; the Works; the lesson |
| — | Intermission | The price of a seat; year by year; jobs in spectator sports |
| 6 | The players' share | Bound, free, bargained; the Works' share by rule; Manchester United's staff; transfer fees; the Braves' budget; the lesson |
| 7 | Stadiums | Truist Park; its cost a year; The Battery; an impact study against the net; the evidence; Minnesota; the lesson |
| 8 | Concerts, fights and tickets | Live Nation's scale; revenue and profit by business; the pandemic; TKO; the Census; the antitrust suit; the lesson |
| 9 | The landscape, December 2026 | Revenue; margins; betting since 2018; beyond America and Europe; the map |
| 10 | Called it? | The forecast; the receipts; the gap; the verdict; our call; what to watch |
| — | Rivals who share | The answer; what to carry away; Part 56's question |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' league is `explainer/industry/works/league.py`. Thirty clubs
have markets at evenly spaced quantiles of a lognormal with a median of $160m and a spread of 0.45 (local revenue a season at
a .500 record); a club's local revenue is its market times (2w)^0.8, where w is its winning percentage; it beats a rival with
probability t / (t + t'), where t is talent bought at $1m a unit; television brings $100m a club, a share split equally and
the rest by winning percentage; a share of local revenue may be pooled and split equally; running costs are half of what a
club would take in at .500. Each owner chooses talent to maximize profit, or, when spending to win, spends until profit
(plus any patron's subsidy) is zero; the equilibrium is found by damped best responses. In an open league a club loses $150m
if it is relegated, with a smooth chance of finishing in the bottom three. Balance is the Noll-Scully ratio: the standard
deviation of winning percentages over 0.5 / sqrt(82). The draft simulation plays forty seasons in which a quarter of the
talent arrives each season as rookies, to the worst club first or in proportion to spending. The stadium study takes $100m of
spending, a 1.6 multiplier, a 60% local share and 50% leakage; the annuity uses 5% over 30 years. Every number of the Works
is an assumption with a range in the Register. Margins are medians of pre-tax income over revenue for the last three fiscal
years; ticket inflation is December to December.

## Problems and solutions

**1.** *A league pools 40% of each club's local revenue and splits the pool equally among 30 clubs, whose local revenues total
$5,000m. What does a club with $300m of local revenue pay in, take out and gain or lose on balance? A club with $80m?*

*Solution.* The pool is 0.4 x 5,000 = $2,000m, so each club takes out $66.7m. The big club pays in 0.4 x 300 = $120m and is a
net payer of $53.3m; the small club pays $32m and gains $34.7m. Each now keeps only 60 cents of every extra dollar its own
wins bring in, which is why sharing lowers what every club will pay for talent.

**2.** *A baseball club's payroll for the tax is $260m against a $244m threshold. What tax does it owe in its first year over,
and in its third consecutive year? An NBA team is one full bracket ($5.685m) over the tax line in 2025-26: what does it owe?*

*Solution.* The excess is $16m: 20% is $3.2m in a first year and 50% is $8.0m in a third (below $20m over, no surcharge). The
NBA team pays $1.00 for every dollar in the first bracket, $5.685m, on top of the salaries themselves.

**3.** *In a season of 82 games the winning percentages of 30 clubs have a standard deviation of 0.11. What is the Noll-Scully
ratio? With the same spread in a 162-game season?*

*Solution.* Luck alone gives 0.5 / sqrt(82), about 0.055, so the ratio is 0.11 / 0.055, about 2.0. Over 162 games luck gives
0.5 / sqrt(162), about 0.039, so the same spread is 2.8 times luck's: longer seasons make the same table look less balanced,
because luck evens out.

**4.** *A city puts $400m into a stadium, borrowed at 5% over 30 years. A study says the stadium brings $150m a year of
spending and, with a 1.5 multiplier, $225m of activity. If 70% of that spending would have happened in the city anyway and
half the rest leaves at once, what is the net effect, and how does it compare with the cost a year?*

*Solution.* The cost a year is 400 x 0.05 / (1 - 1.05^-30), about $26.0m. The net new spending is 150 x 0.3 x 0.5 = $22.5m,
and with the multiplier $33.8m of activity. The city's extra tax revenue is only a fraction of that, so it does not come
close to $26m a year.

**5.** *A club pays an £80m transfer fee for a player on a five-year contract and sells the player after two years for £50m. What is
the yearly amortization, and what profit or loss does the sale book?*

*Solution.* £80m over five years is £16m a year. After two years the registration is carried at 80 - 32 = £48m, so selling for
£50m books a profit of £2m, although the club got back £30m less than it paid.

## Glossary

- **Closed league / open league:** a league whose members are fixed, joined only by the owners' vote / one with promotion
  and relegation between divisions.
- **Pooled media rights:** the league selling its members' broadcast rights as one; exempt from the American antitrust laws
  for football, baseball, basketball and hockey since 1961.
- **Revenue sharing:** clubs paying part of their revenue into a pool split among all of them.
- **Salary cap (hard, soft) / floor:** the most a club may spend on players (with no exceptions, or with some) / the least.
- **Luxury tax / competitive balance tax:** a tax on payroll above a line, paid to the league and the other clubs.
- **Draft:** the annual allocation of new players, the worst clubs choosing first.
- **Noll-Scully ratio:** the spread of a league's winning percentages over the spread luck alone would give.
- **Invariance principle:** the finding that, in simple models, sharing revenue changes payrolls and profits but not how
  talent is distributed.
- **Squad cost rule:** a cap on wages, transfer fees and agents' fees as a share of a club's revenue.
- **Amortization of player registrations:** a transfer fee booked as an asset and written off over the player's contract.
- **Regional sports network:** a cable channel paying clubs to show their games in their home region.
- **Economic-impact study:** an estimate of the spending a venue brings, usually gross of substitution and leakage.
- **Substitution / leakage:** local spending that only moves from one place in the area to another / money that leaves the
  area at once.
- **Adjusted operating income (AOI) / adjusted EBITDA:** company-defined measures of operating profit before some non-cash
  and one-off items.

## Lab and interactive

- `python -m videos.industry.labs 55`: the Packers; teams' revenue; the Works' league under seven sets of rules; the draft;
  luck; the revenue mixes; the leagues' taxes; closed and open leagues; the price of a seat; Truist Park and the impact study;
  Live Nation's businesses; Minnesota's forecast scored; and our call.
- The interactive (course site): be the commissioner. Pool local revenue, pay television money by results, set a cap and a
  floor, let owners spend to win and add relegation; see the table, each club's profit, the players' share and the
  Noll-Scully ratio.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p55.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- 15 U.S.C. 1291, the Sports Broadcasting Act (Pub. L. 87-331, 1961); Murphy v. NCAA, No. 16-476 (2018), via Cornell's Legal
  Information Institute.
- The Green Bay Packers' reports of their finances, packers.com, July 2025 and July 2026.
- SEC EDGAR: Manchester United's Form 20-F for the year to June 2026; the Forms 10-K of Madison Square Garden Sports (year to
  June 2026), Atlanta Braves Holdings, TKO, Liberty Media and Live Nation for 2025; the company facts of fifteen companies.
- BLS consumer prices and employment, Census Bureau Service Annual Survey and the NBER recession indicator, via FRED.
- Minnesota Department of Revenue, Analysis of H.F. 2958 Conference Committee Report, 10 May 2012; Minnesota House Fiscal
  Analysis, 'Lawful Gambling Tax Receipt Detail', October 2021.
- Bradbury, Coates and Humphreys, 'The impact of professional sports franchises and venues on local economies: a
  comprehensive survey', Journal of Economic Surveys 37(4), 2023.
- Board of Control for Cricket in India, media advisory, 'BCCI announces the successful bidders for acquiring the Media
  Rights for the Indian Premier League Seasons 2023-2027', 15 June 2022 (bcci.tv).
- HYBE Co., Ltd., business report (사업보고서) for 2025, filed on the Financial Supervisory Service's DART, 20 March 2026,
  section II.4, sales by product.
- Damai Entertainment Holdings (formerly Alibaba Pictures Group), annual results announcement for the year ended 31 March
  2026, HKEX, 27 May 2026.
