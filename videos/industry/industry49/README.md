# Industry, Built: Part 49, The Toll Collectors

Part 49 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the last of Act VIII, *Money*. It asks: who earns a fee every time finance moves, without
lending or investing a dollar? It answers with the 2025 Forms 10-K of CME Group, Intercontinental Exchange, Nasdaq, Cboe,
S&P Global, Moody's, MSCI, Equifax, TransUnion, BNY and State Street, FICO's and FactSet's for their fiscal 2026 and CME's
10-Q to September 2026; the SEC's staff report on rating agencies for 2025; the Financial Crisis Inquiry Commission's report;
a study of the first bond ratings; Moody's Aaa and Baa yields since 1919; the SEC company facts of fourteen listed firms;
the 2025 results of LSEG, Deutsche Börse and HKEX and the results to March 2026 of Japan Exchange Group and India's NSE; and
the Works' toll collectors. The answer: exchanges take a toll on every trade and sell the prices back; clearing houses stand
in the middle and hold the margin; index makers license a list; rating agencies sell a grade to the borrower; bureaus and
score makers sell lenders their own data back; custodians hold the securities for a hundredth of a per cent. Each owns a
standard that everyone uses, that is costly to leave and that rules name, and the toll is collected even when the standard
fails.

It opens with John Moody's *Analyses of Railroad Investments* of April 1909, the first book of letter-graded bond ratings,
sold to investors for about $12. From the 1970s the issuers paid instead; in 2025 S&P's rating business took in $4.7bn and
Moody's $4.1bn, at operating margins near 64%, and three agencies held 93% of all ratings outstanding. From there it covers:

- Run it: raise the price of a data feed that a thousand firms find costly to leave. At 7% a year fifteen years of revenue
  are worth $1,156m, against $919m for holding the price; at 15% half the customers have gone by year 7 and at 25% by year 5,
  because each departure makes leaving easier; without that cascade the best raise would be 10%;
- exchanges: listing, trading, clearing and data; CME's $5.28bn of trading and clearing fees and 64.9% margin; 28.1 million
  contracts a day at about 70 cents; Nasdaq's $2.57bn of rebates to traders and 76% of its net revenue from data, listings,
  indexes and software; ICE's segments; why liquidity keeps trading on one exchange;
- clearing: netting through a central counterparty, which leaves a seventh of the gross owed; CME's $156bn of cash margin and
  $187bn of securities; the default waterfall, from the failed firm's own margin to $22.8bn of calls on the others; the
  interest on the margin;
- market data: CME's data revenue up 13% while volume rose 6%; the data sellers; FactSet's margins;
- index providers: S&P Dow Jones Indices, 69% margin; ETF assets linked to MSCI, $1.72tn to $2.34tn; fees per dollar
  drifting down; at most about $3.83 a year on every $10,000;
- an intermission: Moody's Aaa and Baa yields since 1919 and the gap between them, 5.6 points in 1932, 3.4 in 2008 and 0.47
  in the latest month;
- rating agencies: their history from 1909; issuer pays; S&P's and Moody's revenue and margins through the cycle; the SEC's
  shares (S&P 49.6%, Moody's 31.4%, Fitch 12.4%); the rules that name them; rating shopping in the Works;
- credit bureaus and scores: lenders' data sold back; Equifax, TransUnion and FICO; FICO's scores sold to lenders, $0.71bn to
  $1.42bn in two years, and its 90% segment margin;
- custody and the moats: BNY's $59.3tn and State Street's $53.8tn; about $99 a year on every $1m; the three moats;
- the landscape, December 2026: revenue and five-year median pre-tax margins of fourteen listed American firms; exchange
  groups abroad in dollars, with what each kept before tax: LSEG $11.85bn (22%, or 37% before writing off the data business
  it bought), Deutsche Börse $6.81bn (47%), HKEX $3.74bn (73%), Japan Exchange Group $1.33bn (59%) and NSE $2.15bn (74%),
  against CME's $6.52bn (82%); the names that publish no figures we can use;
- *Called it?*: the mortgage ratings of 2006 and 2007 (Moody's downgraded 83% of its 2006 Aaa tranches; 76% and 89% of the
  investment-grade tranches of 2006 and 2007 went to junk): badly wrong; and our call of 60% that CME's average
  daily volume is 32 million contracts or more in 2027;
- a fee every time money moves: the answer, and a question for Part 50, hospitals and doctors: who sets the price of a
  hospital stay, and why is it so hard to find out in advance?

## Build it

```bash
python -m videos.industry.industry49.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry49 -q l  # the whole part, silent preview
python tools/build.py industry49                           # 1080p30 with narration
python -m videos.industry.labs 49                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_standard.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p49.py`), a transcribed table (`tables.py`: CME's volume
by product line and the SEC's shares of ratings outstanding) or comes from the Filing Room: the listed firms' accounts
(`sec_tolls.csv`) and Moody's yields (`fred_tolls.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Twelve dollars a book | Moody's 1909 manual; who pays; the agencies today; other tolls; the title |
| 1 | Run it: raise the price of a data feed | The rules; customers by raise; revenue; the best raise; the cascade; the lesson |
| 2 | Exchanges | What they sell; CME's revenue; volume; the rate per contract; Nasdaq's rebates; ICE; liquidity; the lesson |
| 3 | Clearing: the counterparty in the middle | The web and the hub; netting; margin; the default waterfall; interest; the lesson |
| 4 | Market data: the feed nobody can trade without | Why data sells; CME's data; the sellers; FactSet; the lesson |
| 5 | Index providers: a list, licensed | The idea; S&P's indexes; MSCI; the rate; the toll; the lesson |
| — | Intermission | Moody's Aaa and Baa yields; the gap; the latest month |
| 6 | Rating agencies | The history; revenue; the cycle; shares; the licence; rating shopping; the lesson |
| 7 | Credit bureaus and scores | The loop; revenue; FICO's lenders; consumers; margins; the lesson |
| 8 | Custody, and why the moats hold | What custodians do; their size; the fee; its growth; three moats; the lesson |
| 9 | The landscape, December 2026 | Revenue; margins; exchange groups abroad; names without figures |
| 10 | Called it? | A rating as a forecast; the volume; the score; the verdict; our call; the path |
| — | A fee every time money moves | The answer; Act IX and Part 50 |

## What is computed, and from what

`compute.py` reads the Filing Room, the tables and the Register. The Works' toll collectors are
`explainer/industry/works/standard.py`. The feed: 1,000 customers pay $100 thousand a year; a rival charges $60 thousand;
each customer's one-off cost of leaving is lognormal with a median of $800 thousand and a spread of 0.8; a customer leaves
when three years of the price gap exceed its cost, which falls by half the share of customers already gone (so departures
cascade within a year); the owner's revenue is discounted at 8% over fifteen years. The venues: a trader's cost is the fee
plus a spread of 1 / (1 + 4 x share), and traders move toward the cheaper venue by a logit of scale 0.05. Clearing nets 400
random trades among ten dealers pair by pair and through a central counterparty. Rating shopping: each agency sees the true
quality plus normal noise and the issuer publishes the best of K grades. CME's trading days are its futures and options
fees over volume times rate per contract. Index and custody fee rates are fees over assets: upper bounds, since the fees
also come from other funds and the assets include some only administered. The landscape's margins are medians of pre-tax
income over revenue for the last five fiscal years; ICE's and Nasdaq's are on revenue before rebates and fees passed on.
The exchange groups abroad are converted at the Federal Reserve's 2025 average rates (US$1.3192 a pound, US$1.1306 a euro,
HK$7.7956, ¥149.57 and ₹87.15 a dollar; JPX's and NSE's years to March 2026 use the calendar-year rate), and their margins
are profit before tax over each group's own top line: LSEG's total income excluding recoveries, Deutsche Börse's net
revenue, HKEX's revenue and other income, JPX's operating revenue and NSE's consolidated total income. CME's, for
comparison, is its latest year's.

## Problems and solutions

**1.** *An exchange trades 20 million contracts a day for 250 days a year at an average fee of $0.80. Its other revenue is
$1bn and its costs are $2.5bn. What are its revenue and operating margin? If volume falls 20% and costs do not, what then?*

*Solution.* Fees are 20m x 0.80 x 250 = $4.0bn, so revenue is $5.0bn and operating profit $2.5bn: a 50% margin. With 20%
less volume, fees are $3.2bn, revenue $4.2bn and profit $1.7bn: 40%. Fixed costs make the margin swing with volume.

**2.** *Three dealers trade: A owes B $100m, B owes C $80m and C owes A $60m. What is owed in gross, after netting pair by
pair, and through a clearing house?*

*Solution.* Gross is $240m. Each pair has only one trade, so pairwise netting changes nothing: still $240m. Through a clearing
house each nets against all: A is owed 60 and owes 100, so pays 40; B receives 100 and pays 80, so receives 20; C receives 80
and pays 60, so receives 20. Only $40m changes hands.

**3.** *An index provider charges 3 hundredths of a per cent a year on $2 trillion of funds that track it. What does it earn?
If the funds grow 25% and it cuts its rate to 2.6 hundredths, does its revenue rise or fall?*

*Solution.* $2tn x 0.0003 = $600m. After: $2.5tn x 0.00026 = $650m, up about 8% despite the lower rate. Asset growth can
more than pay for fee cuts.

**4.** *An issuer can ask any of three rating agencies, each of which gives a grade with an error of plus or minus one notch,
equally likely and independent. If it publishes only the best grade, how often is the published grade too high by a notch?*

*Solution.* The best of three is too low only if all three err downward: (1/2)^3 = 1/8. So it is one notch too high 7 times in
8. With one agency, half the time.

**5.** *A data feed costs $100k a year and a rival $60k. A customer weighs three years of savings against a one-off cost of
leaving of $300k. At what price does it leave? If the owner raises the price 10% a year, in which year does that happen?*

*Solution.* It leaves when 3 x (p - 60) > 300, so when p > $160k. At 10% a year the price is 100 x 1.1^t, which passes 160
when t > ln 1.6 / ln 1.1 = 4.9: in year 5, when the price is about $161k.

## Glossary

- **Exchange:** a market with rules where securities or contracts are listed and traded.
- **Average daily volume (ADV) / rate per contract:** contracts traded on an average day / the average fee on each.
- **Rebate (maker-taker):** a payment by a stock exchange to traders who post orders, funded by fees on those who take them.
- **Clearing house (central counterparty):** the buyer to every seller and seller to every buyer.
- **Netting:** offsetting what is owed against what is due, so that only the difference is paid.
- **Margin (performance bond) / guaranty fund:** collateral posted against positions / a fund the members pay into to cover
  a failed member's losses.
- **Market data:** prices and trades sold by the exchanges that produce them.
- **Index provider:** a firm that sets the rules of a list of securities and licenses it to the funds that track it.
- **Credit rating / NRSRO:** an agency's grade of a borrower's ability to repay / an agency registered with the SEC.
- **Issuer pays:** the borrower pays for its own rating, as it has since the 1970s.
- **Investment grade / junk:** ratings of Baa3 or BBB- and above / below.
- **Rating shopping:** asking several agencies and publishing only the best grade.
- **Credit bureau / score:** a firm that keeps people's credit files / a number computed from a file.
- **Custodian:** a bank that holds securities for investors, settles trades and keeps funds' books.

## Lab and interactive

- `python -m videos.industry.labs 49`: the feed by yearly raise and its cliff; two venues; CME's revenue, volume and rate;
  Nasdaq's rebates; netting and CME's margin and default resources; market data; index fees; Moody's yields; the rating
  agencies, their shares and rating shopping; FICO's scores; custody fees; the 2006-07 mortgage ratings scored; and this
  series' call.
- The interactive (course site): raise the price of a data feed. Choose the yearly rise, the cost of leaving, how much each
  departure eases the rest, the rival's price, the years a customer weighs and the spread of costs; see the customers who
  stay and the value of fifteen years' revenue by yearly rise.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p49.py`), the tables (`tables.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: the 2025 Forms 10-K of CME Group, Intercontinental Exchange, Nasdaq, Cboe, S&P Global, Moody's, MSCI, Equifax,
  TransUnion, BNY and State Street; FICO's for the year to September 2026 and FactSet's for the year to August 2026; CME's
  10-Q to September 2026; the company facts of fourteen listed firms.
- SEC Office of Credit Ratings, *Staff Report on Nationally Recognized Statistical Rating Organizations* (2025).
- Financial Crisis Inquiry Commission, *The Financial Crisis Inquiry Report* (2011), pp. xxv and 222-224.
- Bernstein, Frydman and Hilt, 'The Value of Ratings: Evidence from their Introduction in Securities Markets' (2024).
- FRED: Moody's seasoned Aaa and Baa corporate bond yields; the Federal Reserve's H.10 annual average exchange rates.
- London Stock Exchange Group, preliminary results for 2025 (26 February 2026); Deutsche Börse Group, full-year 2025
  company release (12 February 2026); Hong Kong Exchanges and Clearing, consolidated financial statements for 2025;
  Japan Exchange Group, consolidated results for the year ended 31 March 2026; National Stock Exchange of India, Q4 FY2026
  press release and investor presentation (5 May 2026).
