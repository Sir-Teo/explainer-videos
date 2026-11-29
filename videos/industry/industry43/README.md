# Industry, Built: Part 43, Banks

Part 43 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the first of Act VIII, *Money*. It asks: what does a bank sell, and why can one that was
profitable on Wednesday be gone by Friday? It answers with the FDIC's Quarterly Banking Profile and the Federal Reserve's
H.8, charge-off, interest-rate and deposit-rate series; JPMorgan Chase's Form 10-K for 2025 and 10-Q to September 2026; SVB
Financial Group's Form 10-K for 2022; the Federal Reserve's review of its supervision of Silicon Valley Bank (28 April 2023)
and its press release of 12 March 2023; the FDIC's statement of its insurance limit; Walter Bagehot's *Lombard Street*
(1873); the SEC company facts of seventeen banks; and the Works' bank. The answer: a bank borrows money that its owners can
take back any day and lends it for years; it earns a thin spread, about one per cent of what it owns, multiplied about ten
times by leverage; its main cost, the loans that are never repaid, arrives years after the sale, which is why booms flatter
it; a rise in rates can sink the value of even the safest bonds it owns; and because it cannot pay everyone at once, doubt
becomes a run, unless deposits are insured and a central bank stands ready to lend.

It opens on Silicon Valley Bank, which tripled in size between 2019 and 2021 to about $212bn, said on Wednesday 8 March 2023
that it had sold $21bn of bonds at a loss and needed capital, lost over $40bn of deposits on Thursday, expected $100bn more on
Friday, and was closed that day. From there it covers:

- Run it: grow a bank through a boom. A bank of 100 (60 of loans, 30 of bonds, 10 of cash; 90 of deposits and 10 of equity)
  lends through three boom years; a year's loans lose 0.8% over their life at normal growth, 3.7% at 10% and 13.3% at 30%,
  arriving over six years and multiplied three times by a recession in years 5 and 6. Growing 10% earns the most over ten
  years (19.4 units); growing 30% earns the best return in the boom, about 20%, then loses 62% of its equity in a year and
  is closed in year 6, leaving its owners 4.0 units behind;
- the balance sheet: $26.6 trillion of assets at all insured banks, $14.2 trillion of loans, $2.6 trillion of equity, about
  ten to one; $19.8 trillion of deposits; 17,885 institutions in 1984 and 4,205 now; JPMorgan's $2.5 trillion of deposits,
  58% of them lent;
- the spread: interest earned and paid since 2015; a net interest margin between about 2.3% and 3.5% this century, 3.05% now;
  the central bank's rate against the average savings account; JPMorgan's 1.80% on deposits against a 4.21% policy rate, a
  deposit beta of 0.43; the Works' margin with a loyal and a fickle deposit base;
- credit: charge-offs since 1985, peaking at 3.14% of loans at the end of 2009 and 0.55% now; overdue loans first, charge-offs
  later; provisions of $280bn a year at the end of 2008, set aside in 2020 and released in 2021; JPMorgan's 0.74% and its
  cards' 3.31%;
- return on equity: four quarters' $786bn of interest, $365bn of fees, $645bn of costs, $82bn of credit losses and $90bn of
  taxes and the rest, leaving $333bn; 1.28% on assets times ten is 12.8% on equity; net income by year since 2012;
  JPMorgan's 17%;
- an intermission: deposits and loans since 1973; the federal funds rate since 1954; savers, the bank and borrowers;
- rates: a 1.5% ten-year bond worth 76 at 4.5%; the ten-year yield from 0.62% in July 2020 to 4.80% in October 2023; SVB's
  unrealized loss on held-to-maturity bonds from $1.3bn to $15.2bn against $16.0bn of equity; the loss in the notes, not on
  the balance sheet;
- runs: the Works' queue, in which the first eighteen of twenty depositors are paid in full, the nineteenth in part and the
  last not at all; deposit insurance
  ($250,000 per depositor, per bank, per kind of account); Wachovia's $10bn over eight days and Washington Mutual's $19bn
  over sixteen against SVB's $40bn in one; 94% of its deposits uninsured; Bagehot's rules and the response of 12 March 2023;
- capital: risk weights; the 4.5% minimum, JPMorgan's 11.5% requirement and its 14.6%, about $61bn above it; SVB's 12%,
  with its bond losses uncounted; return on equity by how much equity a bank holds;
- the landscape, November 2026: four kinds of bank; seventeen banks by assets and five-year median return on assets; net
  income in 2025; the long tail;
- *Called it?*: SVB's own forecasts that a two-point rise in rates would lift its net interest income by 22.9% (end of 2021)
  and 3.5% (end of 2022), scored against its failure; and this series' call of 55% that insured banks' 2027 net income
  reaches $350bn;
- what a bank sells: the answer, and Part 44, investment banks and markets.

## Build it

```bash
python -m videos.industry.industry43.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry43 -q l  # the whole part, silent preview
python tools/build.py industry43                           # 1080p30 with narration
python -m videos.industry.labs 43                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_bank.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p43.py`) or comes from the Filing Room: the banks'
accounts (`sec_banks.csv`) and the FDIC's and the Federal Reserve's series (`fred_banks.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Gone by Friday | SVB's growth; three days in March 2023; Bagehot; the title |
| 1 | Run it: grow through a boom | The bank; losses by growth; seasoning; return on equity; capital; ten years' profit; the lesson |
| 2 | The balance sheet | All insured banks; leverage; fewer banks; JPMorgan's deposits; the lesson |
| 3 | The spread and the deposit franchise | Interest earned and paid; the margin; the deposit beta; the Works' margin; the lesson |
| 4 | Credit: the losses that come later | A loan's life; charge-offs since 1985; overdue first; provisions; cards; the lesson |
| 5 | Return on equity | Four quarters taken apart; ROA times leverage; profit by year; JPMorgan; the lesson |
| — | Intermission | Deposits and loans since 1973; the federal funds rate; savers to borrowers |
| 6 | Rates: the bonds that lost their value | A bond; its price by rate; the ten-year yield; SVB's losses; carried at cost; the lesson |
| 7 | Runs: why it ends in a day | The queue; the fire sale; insurance; the speed of runs; uninsured deposits; Bagehot; the lesson |
| 8 | Capital: the rules on the cushion | Risk weights; the ladder; SVB's ratio; the trade-off; the lesson |
| 9 | The landscape, November 2026 | Four kinds of bank; size against return on assets; profits; the long tail |
| 10 | Called it? | SVB's forecasts; the verdict; this series' call; the path; what to watch |
| — | Other people's money | The answer; Part 44, investment banks and markets |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' bank is `explainer/industry/works/bank.py`. It starts with
60 of loans earning 6%, 30 of bonds earning 3.5% and 10 of cash earning the 4% policy rate, paid for by deposits that cost
40% of the policy rate and 10 of equity. Running costs are 2.2% of assets a year and fees 0.8%. Each year 15% of the loans
are repaid and replaced, and the book grows at the chosen rate for three years, 4% for one, falls 2% a year in the two
recession years and grows 4% after. A year's new loans lose 0.8% over their life at 4% growth, plus 60% of that for each
point of growth above it; the losses arrive 2%, 10%, 23%, 30%, 22% and 13% in the six years after the loans are made, and
are tripled in the recession. Profit is taxed at 21%; 70% is paid out while equity is at least 10% of risk-weighted assets
(loans at 100%, bonds at 20%). Below 4.5% the bank is closed and its owners collect nothing more. The net interest margin
in the spread chapter is the FDIC's quarterly net interest income, times four, over total assets. The Works' margin assumes
60% of assets in loans at the policy rate plus 1.5 points and the rest at the policy rate, with 85% of assets funded by
deposits. The run pays twenty depositors in order from 8 of cash and 100 of other assets sold at 85% of their value. A
bond's price is its payments discounted at the new rate. Return on assets in the landscape is net income over total assets
at the year-end, the median of 2021 to 2025.

## Problems and solutions

**1.** *A bank has 100 of assets and 10 of equity, and earns 1.2% on its assets. What is its return on equity? If it then
loses 3% of its assets, what share of its equity is gone?*

*Solution.* 1.2% x 100 / 10 = 12% a year. A loss of 3 takes equity from 10 to 7: 30% of the owners' money, from a loss of 3%
of the assets. Leverage multiplies losses as it multiplies profits.

**2.** *The central bank raises its rate from 0.1% to 5.3%, and a bank raises what it pays on deposits from 0.05% to 2.1%.
What is its deposit beta, and roughly how much does each point of the rise widen its spread if deposits fund 85 of every 100
of its assets, earning the policy rate?*

*Solution.* (2.1 - 0.05) / (5.3 - 0.1) = 2.05 / 5.2 = 0.39. On each point, the bank keeps 0.61 of a point on 85 of every 100
of assets: about 0.52 points of assets. A bank whose depositors demand a beta of 0.7 keeps only 0.3 of a point, about 0.26.

**3.** *A bank paid 100 for a five-year bond paying 2 a year when rates were 2%. Rates rise to 5%. What is the bond worth?
A thirty-year bond paying 2?*

*Solution.* Five years: 2 x (1 - 1.05^-5) / 0.05 + 100 / 1.05^5 = 8.66 + 78.35 = 87.0, a loss of 13%. Thirty years: about
53.9, a loss of 46%. Both will be repaid in full at maturity; the loss is real only if the bank must sell first.

**4.** *A bank owes 100 to twenty depositors of 5 each. It has 10 of cash and other assets worth 95 that fetch 80% if sold in
a hurry. All twenty ask for their money at once and are paid in order. Who is paid? What changes if every deposit is
insured?*

*Solution.* The bank can raise 10 + 0.8 x 95 = 86. The first seventeen are paid 85 in full, the eighteenth gets the last 1
(20% of their 5), and the last two get nothing, although the bank's assets at full value (105) exceed its deposits. With
insurance every depositor is paid in full whatever happens, so no one gains by being first, and the run need not start.

**5.** *Insured banks earned $255.7bn in the first three quarters of 2026 and $84.9bn in the third. If the fourth quarter
matches the third, what is 2026's net income, and what growth does 2027 need to reach $350bn?*

*Solution.* 255.7 + 84.9 = $340.6bn; 350 / 340.6 = 1.028, so about 2.8% growth. That is less than the 16% by which the first
three quarters of 2026 beat 2025's, which is why the series gives the call better than even odds, but a rise in credit
losses or a fall in the spread would undo it.

## Glossary

- **Deposit:** money lent to a bank that the depositor may take back, usually at any time.
- **Net interest income (margin):** interest earned less interest paid (as a share of assets).
- **Deposit beta:** the share of a change in the central bank's rate that a bank passes on to its depositors.
- **Charge-off:** a loan written off as uncollectable.
- **Provision for credit losses:** an expense set aside for the losses a bank expects on its loans.
- **Return on assets / equity:** profit over total assets / over the owners' equity.
- **Leverage:** assets over equity.
- **Held to maturity:** bonds a bank says it will keep until repaid, carried at what it paid for them.
- **Risk-weighted assets:** assets weighted by how risky the rules judge them to be.
- **CET1 ratio:** common equity over risk-weighted assets.
- **Run:** many depositors withdrawing at once for fear the bank cannot pay them all.
- **Lender of last resort:** a central bank lending to sound banks against good collateral in a panic.

## Lab and interactive

- `python -m videos.industry.labs 43`: the Works' bank through a boom; the balance sheet, spread, credit losses and return on
  equity of all insured banks; a bond's price; SVB's losses; the run; capital; the largest banks; and this series' call.
- The interactive (course site): grow a bank through a boom. Choose the growth, how much looser lending raises losses, how
  hard the recession bites, how loyal the depositors are and how much profit is paid out, and see the bank's return on
  equity and capital year by year, and whether it survives.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p43.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: JPMorgan Chase's Form 10-K for 2025 and 10-Q to 30 September 2026; SVB Financial Group's Form 10-K for 2022 (and
  its 2021 figures as reported there); the company facts of seventeen banks.
- Board of Governors of the Federal Reserve System, *Review of the Federal Reserve's Supervision and Regulation of Silicon
  Valley Bank*, 28 April 2023; press release of 12 March 2023 (the Bank Term Funding Program and the protection of all
  depositors).
- FDIC, *Understanding Deposit Insurance*; FRED: the FDIC's Quarterly Banking Profile (assets, equity, interest income and
  expense, noninterest income and expense, provisions, net income, institutions), the national rate on savings deposits, the
  Federal Reserve's H.8 deposits and loans, charge-off and delinquency rates, the effective federal funds rate and the
  ten-year Treasury yield.
- National Bureau of Economic Research, US business cycle expansions and contractions.
- Walter Bagehot, *Lombard Street: A Description of the Money Market* (1873), Project Gutenberg.
