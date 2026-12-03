# Industry, Built: Part 46, Asset Management

Part 46 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the fourth of Act VIII, *Money*. It asks: why does a business whose product can be had for
almost nothing still earn margins of 30%? It answers with Vanguard's release on the fiftieth anniversary of its first index
fund and its own account of fifty years of indexing; BlackRock's Form 10-K for 2025 and 10-Q to September 2026; T. Rowe
Price's Forms 10-K for 2022 and 2025 and 10-Q to September 2026; Charles Schwab's and Morgan Stanley's Forms 10-K for 2025;
the Investment Company Institute's 2025 Fact Book; the SEC's Private Funds Statistics from Form PF; Warren Buffett's letter
for 2017; the Federal Reserve's financial accounts; the SEC company facts of eighteen managers and platforms; and the Works'
fund family. The answer: because the fee is a small share of a very large sum, charged every year; because the markets, not
the clients, do most of the growing; because costs barely grow with the assets, so the largest firms are both the cheapest
and the most profitable; because customers move slowly, so a fee once set can be kept for years; and because, as funds
became cheap, the margin moved to the dear products and to whoever owns the relationship with the saver.

It opens on 31 August 1976, when Vanguard's First Index Investment Trust raised $11.3 million against a target of $150
million and met "considerable skepticism"; $10,000 put in at the end of 1976 had become $2.48 million by July 2026, and the
fee fell from 0.43% to 0.03%. BlackRock, which manages $15.5 trillion, kept 29% of its $24.2bn of 2025 revenue as operating
profit, 44% by its own adjusted measure. From there it covers:

- Run it: keep your fee. An active manager with $100bn at 0.60% faces an index rival that halves its fee to 0.05%. Keeping
  the fee loses 3.6% of assets a year and makes $2.9bn over ten years and $6.7bn over twenty; trimming to 0.45% makes $1.6bn
  and $4.7bn; cutting to 0.30% loses money at first and makes $1.3bn over twenty years, with twice the assets. The lowest fee
  that covers its costs is 0.35%; a 30% crash in year three leaves only the keeper comfortably profitable; the customer pays
  $8,186 more over thirty years on $10,000;
- the arithmetic: revenue is assets times a fee; BlackRock's 2025 bridge, from $11.55tn to $14.04tn, six dollars in ten from
  markets; T. Rowe Price's $57bn of outflows and 11% growth; 39.4 basis points; where BlackRock's revenue dollar went; T.
  Rowe Price in 2022, assets down 24%, revenue 15%, operating income 36%;
- beating the market: Sharpe's arithmetic; 5.95% against 5.36% after average fees; $8,855 over thirty years; T. Rowe
  Price's own scorecard, 39% to 46% of its equity funds beating the median index fund; a thousand coin-tossing managers;
  why money still pays;
- indexing: 19% of long-term fund assets in 2010, 51% in 2024; fees from 1.06% to 0.64% (active) and 0.27% to 0.05% (index);
  $13.6bn against $2.5bn for the average fund; BlackRock's institutional index clients, 29% of assets and 6% of fees;
  alternatives, 3% and 17%; securities lending; the five largest fund families, 35% to 57%;
- the ETF: the wrapper, creation and redemption, the price that hugs the basket, the American tax advantage, mutual funds
  against ETFs since 1995, BlackRock's $444bn of ETF inflows in nine months, and the adviser's payment moved to the client;
- an intermission: America's pensions, mutual funds, ETFs and money market funds; $73.9tn in regulated funds worldwide;
  jobs; the jar;
- distribution: the chain from saver to manager; Schwab's $11.9tn and its revenue, half of it interest; Morgan Stanley's
  $7.4tn and about 0.73% on fee-based accounts; advisers' pay; target-date funds as the default; the margin moving along the
  chain;
- hedge funds and alternatives: two and twenty, 4.8% of an 8% year, and a fund of funds at 3.4%; 9,940 hedge funds with
  $5.9tn of investors' money and $13.9tn of assets; BlackRock's alternatives; 25,155 private equity funds (Part 47);
- the owners of everything: funds' share of America's shares, from 3% in 1980 to a quarter; index funds overtaking active
  in 2021; votes, Investor Choice and the SEC's 2025 guidance; pension funds and their consultants;
- the landscape, November 2026: revenue and five-year median margins of eighteen listed American firms; BlackRock, T. Rowe
  Price, Franklin and Invesco since 2019; the private firms; and the leaders outside America from their own annual reports,
  in dollars at the 2025 H.10 averages: UBS's wealth and asset management divisions, Amundi and Schroders for Europe, E Fund
  for China (through GF Securities' accounts), Nomura's investment management division for Japan and HDFC Asset
  Management for India, whose 78% operating margin is the highest on the map;
- *Called it?*: Bogle's index fund, scored right; Buffett's ten-year bet, 125.8% against 2.8% to 87.7%; and this series' call
  of 80% that T. Rowe Price reports net outflows for 2027;
- a small fee on a large sum: the answer; and 1976 again, the year KKR was founded on the opposite idea, which sets up Part
  47, private equity and venture capital.

## Build it

```bash
python -m videos.industry.industry46.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry46 -q l  # the whole part, silent preview
python tools/build.py industry46                           # 1080p30 with narration
python -m videos.industry.labs 46                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_fund.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p46.py`), a transcribed table (`tables.py`: the ICI's
index share, market shares, concentration and expense ratios, BlackRock's fee shares, T. Rowe Price's scorecard and Buffett's
bet year by year) or comes from the Filing Room: the managers' accounts (`sec_am.csv`), the Federal Reserve's series
(`fred_am.csv`) and the BLS's employment series (`fred_ib.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Eleven million dollars | The first index fund; fifty years later; BlackRock; the puzzle; the title |
| 1 | Run it: keep your fee | The firm; the rival; the first year; assets; profits; totals; a crash; the customer; the lesson |
| 2 | The arithmetic: assets times a fee | The formula; BlackRock's bridge; T. Rowe Price's; the fee; the dollar; 2022; the lesson |
| 3 | Beating the market | Sharpe; costs; thirty years; a scorecard; three yardsticks; luck; why people pay |
| 4 | Indexing: scale and a fee near zero | The share; fees; scale; clients; asset classes; lending; concentration; the lesson |
| 5 | The ETF: a better wrapper | The wrapper; the plumbing; the price; tax; growth; flows; advisers |
| — | Intermission | America's pools of savings; the world; jobs; the jar |
| 6 | Distribution: who sells the funds | The chain; Schwab; its cash; Morgan Stanley; advisers; defaults; prices; the lesson |
| 7 | Hedge funds and alternatives | A hedge fund; two and twenty; the take; layers; Form PF; leverage; alternatives |
| 8 | The owners of everything | Funds' share; index against active; one slice of everything; votes; the rules; pensions; the lesson |
| 9 | The landscape, November 2026 | Revenue; margins; growth; the private firms; the leaders of Europe, China, Japan and India |
| 10 | Called it? | Bogle's bet; scored; Buffett's bet; the path; the score; this series' call; the path; what to watch |
| — | A small fee on a large sum | The answer; Part 47, private equity and venture capital |

## What is computed, and from what

`compute.py` reads the Filing Room, the tables and the Register. The Works' fund family is
`explainer/industry/works/fund.py`. The manager starts with $100bn and charges a fee on the assets at the start of each year.
Its funds earn the market's 6% a year before the fee. New money arrives at 3% of assets a year, less 12% of assets for each
percentage point the fee exceeds the index rival's 0.05%. Costs are $0.20bn a year plus 0.15% of assets. Totals are
undiscounted. Luck is a thousand managers each with an even chance of beating the market each year, one simulated draw.
BlackRock's fee per dollar by client type is its share of long-term base fees over its share of long-term assets, times
long-term base fees over long-term assets at the year's end. Morgan Stanley's fee rate is its wealth management asset
management revenue over the average of fee-based assets at the start and end of 2025. Funds' share of America's shares is
mutual funds' and ETFs' corporate equities over all sectors' corporate equities in the Federal Reserve's accounts. The
landscape's margins are medians of operating income (pre-tax income where operating income is not tagged) over revenue for
the last five fiscal years. The managers outside America are shown for their latest fiscal year (2025, or the year to March
2026 for Nomura and HDFC), converted at the Federal Reserve's H.10 annual averages for 2025, each margin on the measure its
report gives: Amundi's gross operating income, Schroders' adjusted operating profit, UBS's divisions' and Nomura's pre-tax
profit, HDFC's operating profit, and E Fund's profit after tax (the only profit GF Securities discloses for it).
Chapters 9 and 10 are marked `DATED` in `manifest.py`: a yearly refresh re-renders them; the rest are durable.

## Problems and solutions

**1.** *A manager runs $200bn at an average fee of 0.40% a year. Its costs are $300m a year plus 0.10% of assets. What are
its revenue, its operating profit and its margin? If markets fall 25%, with no flows, what happens to each?*

*Solution.* Revenue is 200 x 0.40% = $800m; costs are 300 + 200m = $500m; profit $300m, a 37.5% margin. After the fall the
assets are $150bn: revenue $600m, costs 300 + 150 = $450m, profit $150m, a 25% margin. A quarter off the assets halves the
profit, because most of the costs are fixed.

**2.** *Before costs the market returns 7%. Index funds charge 0.05% and active funds 0.65% on average. What do investors in
each earn on average, and what is the difference on $10,000 after 25 years?*

*Solution.* By Sharpe's arithmetic, active investors as a group earn the market before costs, so 6.35% after them; index
investors 6.95%. After 25 years, $10,000 becomes 10,000 x 1.0695^25 = $53,640 against 10,000 x 1.0635^25 = $46,600: about
$7,000 apart, for the same market.

**3.** *A hedge fund charges 2% of assets and 20% of the gain after the management fee. What does its investor keep in years
when the fund earns 15%, 5% and -5% before fees? What share of the gross return do the fees take in the 5% year?*

*Solution.* At 15%: 13% after the 2%, less 2.6% of performance fee, 10.4%. At 5%: 3% less 0.6%, 2.4%. At -5%: -7%, with no
performance fee. In the 5% year the fees take 2.6 of the 5 points, 52%.

**4.** *Of 2,000 fund managers with no skill, each with an even chance of beating the market each year, how many would be
expected to beat it five years running? Eight years running? What does that say about a five-year record?*

*Solution.* 2,000 / 2^5 = 62.5 and 2,000 / 2^8 = 7.8. Some sixty managers would have a perfect five-year record by luck
alone, so a five-year record among thousands of funds says little about skill.

**5.** *A manager's assets start the year at $1,000bn. Clients withdraw a net $40bn, markets add $150bn and a weaker dollar
adds $10bn. What are its assets at the year's end, and what share of the change came from clients?*

*Solution.* 1,000 - 40 + 150 + 10 = $1,120bn, up 12%. The clients' contribution to the $120bn change was -$40bn: the firm
grew while losing customers, which is why assets under management alone can flatter an active manager.

## Glossary

- **Assets under management (AUM):** the money a manager invests for its clients; the base of its fees.
- **Expense ratio / fee rate:** the fund's yearly costs, or the manager's fees, as a share of assets.
- **Basis point:** a hundredth of a per cent; 0.39% is 39 basis points.
- **Net flows:** clients' money in less money out, separate from what markets do to the assets.
- **Index fund:** a fund that holds the securities of an index in proportion, without trying to beat it.
- **Active management:** choosing securities to try to beat a benchmark.
- **ETF (exchange-traded fund):** a fund whose shares trade on an exchange all day; big dealers create and redeem shares.
- **Authorized participant:** a dealer that creates or redeems an ETF's shares by exchanging baskets of securities.
- **Securities lending:** lending a fund's shares to borrowers, usually short sellers, for a fee.
- **Two and twenty:** a hedge fund's 2% management fee on assets and 20% performance fee on gains.
- **Fund of funds:** a fund that invests in other funds and charges its own fee on top.
- **Target-date fund:** a fund that moves from shares to bonds as a chosen retirement date approaches.
- **Fee-based account:** an advisory account that pays a yearly fee on its assets rather than commissions.

## Lab and interactive

- `python -m videos.industry.labs 46`: the fee war over ten and twenty years and with a crash; the customer's side;
  BlackRock's and T. Rowe Price's bridges; 2022; Sharpe; the scorecard; luck; index share and fees; ETFs; Schwab and Morgan
  Stanley; two and twenty; Form PF; funds' share of America's shares; Buffett's bet; and this series' call.
- The interactive (course site): keep your fee. Choose your fee, how quickly customers leave, the market's return, new money,
  fixed and variable costs and a crash; see your assets and profits over twenty years against a manager that keeps 0.60%.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p46.py`), the tables (`tables.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: BlackRock's Form 10-K for 2025 and 10-Q to 30 September 2026; T. Rowe Price Group's Forms 10-K for 2022 and
  2025 and 10-Q to 30 September 2026; the Charles Schwab Corporation's and Morgan Stanley's Forms 10-K for 2025; Franklin
  Resources' Form 10-K for fiscal 2020 (Legg Mason); the company facts of eighteen managers and platforms.
- Vanguard: news release of 31 August 2026 (the fiftieth anniversary of Vanguard 500 Index Fund) and *50 years, 50 facts:
  indexing since 1976* (the company's own accounts).
- Investment Company Institute, *2025 Investment Company Fact Book* (the fund industry's association).
- SEC Division of Investment Management, *Private Funds Statistics*, third quarter of 2025 (from Form PF).
- Berkshire Hathaway, Chairman's letter for 2017 (the bet's final scorecard).
- Outside America: UBS Group's fourth quarter 2025 report; Amundi's Universal Registration Document 2025; Schroders' Annual
  Report and Accounts 2025; Nomura Holdings' Form 20-F for the year to March 2026; GF Securities' 2025 Annual Report (E
  Fund, an associate); HDFC Asset Management's results release of 16 April 2026; the Federal Reserve's H.10 exchange
  rates.
- FRED: the Federal Reserve's financial accounts for mutual funds, ETFs, money market funds, pension funds, corporate equities
  and households; the BLS's employment in securities, funds and investments.
