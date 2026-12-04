# Industry, Built: Part 44, Investment Banks and Markets

Part 44 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the second of Act VIII, *Money*. It asks: what are an investment bank's fees for, and who
keeps them? It answers with the Goldman Sachs Group's prospectus of May 1999, its Forms 10-K for 2007, 2008 and 2025 and its
10-Q to September 2026; Morgan Stanley's 10-K for 2025; Virtu Financial's registration statement of March 2014 and 10-K for
2025; the Credit Suisse Special Committee's report on Archegos (July 2021); the SEC's release on the 2003 research settlement;
America Online and Time Warner's joint proxy statement of May 2000 and AOL Time Warner's 10-K for 2002; Jay Ritter's IPO
statistics; the Federal Reserve's financial accounts and the BLS's employment series; the SEC company facts of seventeen
firms; CITIC Securities' 2025 annual results, filed in Hong Kong; and the Works' dealer, one of the model companies the
series builds in code. The answer: the fees pay for advice, sold by senior people and paid mostly when deals close; for
underwriting, at seven per cent on a mid-sized listing, with a first-day jump that usually costs the company more; for
immediacy, a dealer buying now what a client cannot sell now and carrying the risk of what it is left holding; and for
financing, lending to traders, steady until a client fails. Of the money, the people keep between a third and two-thirds, a
smaller share than before 2008, when the firms borrowed more and paid more.

It opens on Goldman Sachs in 1998, still a partnership, with $6.3bn of partners' capital behind $217bn of assets (34 to 1)
and a pre-tax return of 47% on that capital, selling shares to the public in May 1999 at $53, of which $2.25 went to the
banks that sold them. From there it covers:

- Run it: buy a block. A fund must sell $500m of shares, three days of the stock's volume, for one price. Rivals bid about 3%
  below the market; 30% of sellers know of a 4% fall to come; the dealer sells the block back at a fifth of each day's
  volume over fifteen days. The viewer chooses a bid first: A, 1% below the market; B, 3%, the rivals' average; or C, 5%.
  A wins almost every block and loses $2.6m a call; C rarely wins and makes $0.4m; B makes $3.7m. The best discount is
  2.9%: it wins 54% of the calls and makes $6.8m when it wins, give or take $25m, with 39% of the blocks won losing money,
  and $3.7m a call on average;
- three businesses: advice, underwriting and markets; Goldman's $58.3bn of 2025 revenue by business (16% advice and
  underwriting, 53% markets, 29% asset and wealth management), against 40% from deals in 1998; Morgan Stanley's $33.1bn from
  institutional securities and $31.8bn from wealth management;
- the underwriting fee: how an IPO is sold; the share of American IPOs paying exactly 7%, from 3% in 1980 to 82% in 1999 and
  93% of mid-sized deals since 2001; Visa's 2.8%, GM's 0.75%, Facebook's 1.1%, Uber's 1.3% and Goldman's own 4.2%; average
  first-day jumps by year (71% in 1999); money left on the table against fees ($37.1bn against about $3.7bn in 1999);
- advice: how a merger adviser is paid; Goldman's investment banking fees from $7.1bn in 2017 to $14.1bn in 2021, $6.2bn in
  2023 and $9.5bn in the first nine months of 2026; advice against underwriting; the boutiques' pay at about two-thirds of
  revenue against Goldman's 32%;
- making markets: the quote and the spread; inventory; Goldman's trading and financing revenue; a $90m average daily
  value-at-risk and no day in 2025 beyond it; Virtu's one losing day in 1,238 and its $3.5m of revenue per employee;
- an intermission: American companies' shares and bonds since 1980; the dealers' balance sheets, $6.5tn in 2007, $3.8tn
  after the crisis, $7.2tn now; securities jobs from 490 thousand to 1.18 million;
- prime brokerage: lending money and shares to funds against margin; Goldman's equities financing from $5.1bn to $7.2bn, and
  $9.2bn in nine months of 2026; Archegos's $120bn of positions on about $10bn; Credit Suisse's $20m limit and $530m
  exposure, $16m of revenue in 2020 and a $5.5bn loss; seven prime brokers;
- after 2008: Goldman's leverage from 34 to 26 to 14.5 to one; its return on equity from 32.7% in 2007 to 15.0% in 2025;
  revenue that did not pass 2007's until 2021; pay from 49% of revenue (1998, as if a corporation) to 44% (2007) to 32%
  (2025), and per employee from $661k to $399k;
- conflicts of interest: one firm on several sides of the same shares; the 2003 settlement with ten firms, about $1.4bn;
  separating research from banking; AOL's adviser paid $47.5m of its $60m fee only on completion;
- the landscape, November 2026: five kinds of firm, with Nomura, Deutsche Bank and CITIC Securities from abroad; pay
  against pre-tax margin for fifteen firms (CITIC Securities, 2025 only: 25% of revenue to staff, 46% kept, in a year when
  daily trading in China's shares and funds rose 70%); revenue in dollars, from Morgan Stanley's $70.6bn and Goldman's
  $58.3bn to Deutsche Bank's $35.5bn (the whole bank), Nomura's $14.5bn and CITIC Securities' $12.0bn (up 28%); the big
  banks' investment banks;
- *Called it?*: AOL and Time Warner's promise of about $11bn of EBITDA in the first full year, against $9.1bn and $8.7bn and
  a $98.7bn net loss in 2002; and our call of 55% that Goldman's investment banking fees for 2027 reach $12bn;
- what the fees are for: the answer; then a row of houses and a storm at sea, premiums paid and claims unknown, which sets
  up Part 45, insurance.

## Build it

```bash
python -m videos.industry.industry44.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry44 -q l  # the whole part, silent preview
python tools/build.py industry44                           # 1080p30 with narration
python -m videos.industry.labs 44                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_dealer.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p44.py`), a transcribed table (`tables.py`: Ritter's
IPO series and Goldman's fees) or comes from the Filing Room: the firms' accounts (`sec_ib.csv`) and the Federal Reserve's
and BLS's series (`fred_ib.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | The last partnership | Goldman in 1998; its IPO and fee; then and now; the title |
| 1 | Run it: buy a block | The call; rivals; choose a bid (A, B or C); after you buy; how fast to sell; the best bid; the risk; the lesson |
| 2 | Three businesses under one roof | Advice, underwriting, markets; Goldman's revenue; the mix; 1998; Morgan Stanley; the lesson |
| 3 | The underwriting fee | How an IPO is sold; exactly 7%; big deals; the first-day jump; left on the table; the lesson |
| 4 | Advice: fees through the cycle | A merger's advisers; Goldman's fees; advice against underwriting; the boutiques; people; the lesson |
| 5 | Making markets | The quote; inventory; trading and financing; value-at-risk; the machines; the lesson |
| — | Intermission | Corporate shares and bonds; the dealers' balance sheets; securities jobs |
| 6 | Prime brokerage: lending to funds | How it works; its growth; Archegos's leverage; the warnings; the price; the brokers; the lesson |
| 7 | After 2008: leverage, returns and pay | Leverage; return on equity; revenue; the pay ratio; pay per head; the lesson |
| 8 | Conflicts of interest | Four roles; the 2003 settlement; the rules; fees on completion; the lesson |
| 9 | The landscape, November 2026 | Five kinds of firm; pay against margin; revenue in dollars; the big banks |
| 10 | Called it? | AOL Time Warner's promise; the outcome; the verdict; our call; the path; what to watch |
| — | What the fees are for | The answer; a storm and a promise whose cost comes last: Part 45, insurance |

Dated chapters, re-rendered at a yearly refresh: 4, 6, 7, 9 and 10 (`DATED` in `manifest.py`); the rest are durable.

## What is computed, and from what

`compute.py` reads the Filing Room, the tables and the Register. The Works' dealer is `explainer/industry/works/dealer.py`,
and everything in it is in per cent of the block's value. The best rival's discount is normal with a mean of 3% and a
standard deviation of one point, so a discount of d wins with probability 1 - Phi((d - 3%) / 1%). The block is three days of
volume; sold at a participation rate p it takes ceil(3 / p) days, in equal slices. Selling pushes the price down by 2% times
p. The market moves 2% a day, so the standard deviation of the move on the remaining inventory is 2% times the square root of
the sum of the squared fractions held each day. With probability 30% the seller knew bad news, and the price falls 4% over
five days, so each slice sold on day t has lost 4% times min(t, 5) / 5. Capital is a 99% value-at-risk (2.326 standard
deviations) at a 15% annual cost for the days held. The profit if the dealer wins is the discount less impact, the expected
news loss and the capital charge; its standard deviation adds the spread between informed and uninformed sellers. The
landscape's margins are medians of pre-tax income over revenue net of interest expense for the last five fiscal years;
pay ratios are compensation over the same revenue for the latest year. CITIC Securities reports under Hong Kong standards,
with interest and fee expenses among its operating expenses; its revenue here is total revenue and other income less
interest expenses, to match the American firms' net revenues, and its margin and pay ratio are 2025's alone. Revenue in
dollars uses 2025's average rates from the Federal Reserve's annual series (euros 1.1306 dollars; 149.57 yen and 7.1875 yuan
to the dollar); Nomura's year to March 2026 is converted at 2025's rate. Fees on IPOs are each year's proceeds-weighted mean
gross spread times its proceeds, an estimate.

## Problems and solutions

**1.** *A company raises $100m in an IPO with a 7% gross spread, and the shares close 20% above the offer price on the first
day. What did the listing cost the company?*

*Solution.* The fee is $7m. The shares sold for $100m were worth $120m at the first close, so $20m was left on the table.
Together, $27m: the first-day jump cost almost three times the fee.

**2.** *Rivals' discounts are normal with mean 3% and standard deviation 1%. You bid at a 2% discount on a $500m block, and
expect costs of 1.54% if you win. What is your chance of winning, your expected profit if you win and your expected profit
per call?*

*Solution.* The chance is 1 - Phi((2 - 3) / 1) = Phi(1) = 0.84. If you win you expect 2% - 1.54% = 0.46% of $500m, $2.3m;
per call, 0.84 x $2.3m = $1.9m. At the best discount, about 2.9%, you win less often (54%) but expect $3.7m a call.

**3.** *A securities firm has $1,800bn of assets and $125bn of equity and earns 0.95% on its assets. What is its return on
equity? What would it be with 2007's leverage of 26 to one?*

*Solution.* Leverage is 1,800 / 125 = 14.4, so the return on equity is 0.95% x 14.4 = 13.7%. At 26 to one it would be 24.7%:
most of the fall in returns since 2007 is the fall in leverage.

**4.** *Evercore paid $2.50bn of its $3.86bn of revenue to its people in 2025; Goldman Sachs paid $18.9bn of $58.3bn. Compute
both ratios. How much more would Goldman have paid at Evercore's ratio?*

*Solution.* 2.50 / 3.86 = 65%; 18.9 / 58.3 = 32%. At 65%, Goldman would have paid 0.65 x 58.3 = $37.8bn, $18.9bn more: most of
its pre-tax profit. A boutique's revenue pays its people; a bank's also pays for its capital.

**5.** *Archegos held $120bn of positions on $10bn of its own money. By how much did its holdings have to fall to wipe it out?
It paid Credit Suisse $16m in 2020, and cost it $5.5bn. How many years of that revenue was the loss?*

*Solution.* 10 / 120 = 8.3%. And 5,500 / 16 = 344 years. A small steady fee against a rare, enormous loss is the shape of
every risk a dealer or a lender sells.

## Glossary

- **Underwriting:** buying new securities from an issuer and reselling them to investors.
- **Gross spread:** the underwriters' fee, as a share of the money raised.
- **Money left on the table:** the first day's closing price less the offer price, times the shares sold.
- **Advisory fee:** a fee for advice on a merger or sale, mostly payable if the deal closes.
- **Market maker (dealer):** a firm that quotes prices to buy and to sell, and holds the difference in inventory.
- **Bid-ask spread:** the gap between the price at which a dealer buys and the price at which it sells.
- **FICC:** fixed income, currencies and commodities.
- **Prime brokerage:** lending cash and securities to hedge funds, and holding their collateral.
- **Margin:** collateral a borrower posts against a loan or a position.
- **Value-at-risk (VaR):** a loss a trading book should exceed only rarely, at a stated confidence and horizon.
- **Compensation ratio:** pay and benefits over net revenues.
- **Synergies:** the savings and new revenue a merger is expected to produce.

## Lab and interactive

- `python -m videos.industry.labs 44`: the block bid; Goldman in 1998 and now; the IPO fee and pop; advisory fees and the
  boutiques; VaR and Virtu; Archegos; leverage, returns and pay; the 2003 settlement; AOL Time Warner; and this series' call.
- The interactive (course site): bid for a block. Choose your discount, how fast you sell the shares back, the rivals'
  bids, how many sellers know bad news and how far the price falls; see your expected profit by discount and the spread of
  outcomes if you win.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p44.py`), the tables (`tables.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: the Goldman Sachs Group's prospectus of 3 May 1999 (Form 424B4), Forms 10-K for 2007, 2008, 2019, 2022 and 2025
  and 10-Q to 30 September 2026; Morgan Stanley's 10-K for 2025; Virtu Financial's Form S-1 of 10 March 2014 and 10-K for 2025;
  the Credit Suisse Group Special Committee's Report on Archegos Capital Management (Form 6-K, 29 July 2021); America Online
  and Time Warner's joint proxy statement-prospectus (Form S-4/A, 19 May 2000); AOL Time Warner's 10-K for 2002; the company
  facts of seventeen firms.
- HKEXnews: CITIC Securities Company Limited, Annual Results Announcement for the year ended 31 December 2025 (26 March
  2026): the consolidated statement of profit or loss (p. 142), the market in 2025 (p. 25) and its rank (p. 33).
- U.S. Securities and Exchange Commission, press release 2003-54 (28 April 2003).
- Jay R. Ritter, Initial Public Offerings: Updated Statistics and Underwriting Statistics, University of Florida (2025-2026).
- FRED: the Federal Reserve's financial accounts (nonfinancial corporate equities and debt securities; security brokers and
  dealers' financial assets), the BLS's employment in securities, commodity contracts and other financial investments, and
  the Federal Reserve's annual exchange rates (AEXUSEU, AEXJPUS, AEXCHUS).
