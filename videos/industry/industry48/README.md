# Industry, Built: Part 48, Payments

Part 48 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the sixth of Act VIII, *Money*. It asks: when you tap a card, who is paid, and why is it so
hard to compete with them? It answers with Visa's Form 10-K for fiscal 2026 and its own history page; the 2025 Forms 10-K of
Mastercard, American Express, PayPal, Block, Fiserv and Western Union and Affirm's for the year to June 2026; the Federal
Reserve's debit card interchange statistics for 2024 and its consumer credit and currency series; the Banco Central do
Brasil's annual report on Pix; the Reserve Bank of India's Payments Vision 2025, Payment System Report and monthly payment
system indicators; the People's Bank of China's payment system report for 2025; the reports of Adyen, PayPay and Paytm;
the SEC company facts of eleven listed firms; and the Works' card network. The answer: your own bank takes most of the
shop's fee, the interchange, and pays your rewards out of it; the shop's bank and its processor take a cut; the network
takes a thin slice of trillions of dollars and keeps most of it as profit; a rival needs shops and cardholders at once, and
has neither; and the rivals that have won at scale, India's UPI and Brazil's Pix, were built by the state and kept cheap for
merchants.

It opens with BankAmericard, which Visa's history says Bank of America launched in 1958 and which became Visa in 1976. In
2025 Visa's 5.1 billion cards paid $14.6 trillion in 336 billion transactions, and in fiscal 2026 Visa kept $28.1bn of
operating income from $45.9bn of net revenue, 61%. From there it covers:

- Run it: set the interchange. Issuers turn interchange above their costs into rewards, which bring cardholders; merchants
  refuse cards when the total fee is too high. At 0.5% interchange 29% of spending goes on cards, at 3% only 8%; the best
  fee, about 1.57%, puts 53% on cards;
- a hundred-dollar purchase: the five parties; authorization and settlement; the merchant keeps $97.98; of the $2.02 fee,
  $0.97 is rewards, $0.60 the issuer's, $0.30 the acquirer's and $0.15 the network's; Visa's revenue is about 0.44% of the
  dollars paid on its cards before client incentives and 0.32% after, 13.7 cents a transaction; PayPal's revenue is 1.85%
  of its volume and its transaction expense 0.89%;
- interchange and its regulators: why one shop cannot refuse cards; America's debit cap, Europe's caps and the Credit Card
  Competition Act; covered banks' debit interchange of 0.47% against 1.21% for exempt banks; the networks under the cap; a
  cap in the Works;
- rewards, and who pays for them: American Express's closed loop; its $37.4bn of discount revenue against $18.4bn of rewards
  and $6.1bn of services, 65%; in the Works a household paying cash loses $139 a year to card fees in prices and a rewards
  card user $42; with a cap at 0.5%, both $28;
- the network: payments by network (Visa $14.6tn, Mastercard $8.8tn, American Express $1.9tn); cards and spending per card;
  Visa's revenue lines and $18.3bn of client incentives; operating margins around sixty per cent; why it is hard to copy;
- an intermission: $1.37 trillion of revolving credit, a card interest rate of 21.2%, delinquency from 6.8% in 2009 to 1.5%
  in 2021, and $2.49 trillion of currency, 4.4% of GDP in 1980 and 9.2% in 2021;
- acquirers, processors and wallets: the chain from terminal to network; revenues from PayPal's $33.2bn to Shift4's $4.2bn;
  Square's $250bn in 5.9 billion sales; Block's $8.5bn of bitcoin revenue; tokens; Visa's margin against PayPal's;
- account to account: UPI's 24.07 billion payments in September 2026 (the Reserve Bank's count) against Visa's 28 billion
  a month worldwide; 39 billion to 228 billion a year from 2021 to 2025; Pix's 1.22 to 7.10 billion a month between banks; the deferred UPI fee;
- across borders, and buy now, pay later: Western Union's 3.3% of $107bn sent abroad; Affirm's volume from $26.6bn to
  $50.2bn, its revenue 8.5% of volume, its credit losses and funding costs;
- the landscape, November 2026: revenue and five-year median operating margins of eleven listed American firms; leaders
  abroad in dollars, Adyen ($2.67bn of net revenue in 2025, 53% EBITDA margin), PayPay ($2.55bn in the year to March 2026,
  21% operating margin) and Paytm ($0.97bn, 6% EBITDA margin, its first full year of profit); China's 1,325 billion online
  payments through non-bank firms and UnionPay's 380 billion interbank transactions against Visa's 336 billion; the names
  the charts leave out;
- *Called it?*: the RBI's expectation of 50% a year for UPI to December 2025 against its own count, 55.8% a year from 2021
  to 2025: beaten, though yearly growth fell from 91% in 2022 to 33% in 2025; and our call of 60% that UPI processes 30
  billion payments in a month of 2027;
- a slice of every purchase: the answer, and Part 49, the toll collectors.

## Build it

```bash
python -m videos.industry.industry48.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry48 -q l  # the whole part, silent preview
python tools/build.py industry48                           # 1080p30 with narration
python -m videos.industry.labs 48                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_cards.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p48.py`), a transcribed table (`tables.py`: Visa's
network comparison and the Federal Reserve's debit interchange by network) or comes from the Filing Room: the listed firms'
accounts (`sec_cards.csv`) and the credit and currency series (`fred_cards.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | A card nobody holds | BankAmericard; the chicken and the egg; Visa's scale; its profit; the title |
| 1 | Run it: set the interchange | The rules; acceptance; usage; card spending and the best fee; three fees; the lesson |
| 2 | A hundred-dollar purchase | Five parties; authorization; the fee; where it goes; Visa's take; PayPal's; the lesson |
| 3 | Interchange and its regulators | Why shops cannot refuse; the rules; the debit cap; by network; a cap in the Works; the lesson |
| 4 | Rewards, and who pays for them | The closed loop; American Express's revenue; what it gives back; who pays; a cap; the lesson |
| 5 | The network | Payments by network; cards; Visa's revenue; margins; the moat; the lesson |
| — | Intermission | Revolving credit; the interest rate; delinquency; currency; currency over GDP |
| 6 | Acquirers, processors and wallets | The chain; revenues; Square; Block; wallets; margins; the lesson |
| 7 | Account to account: UPI and Pix | How it works; a month; years; Pix; the fee; against cards; the lesson |
| 8 | Across borders, and buy now, pay later | Crossing a border; Western Union; take rates; pay in four; Affirm's growth; its money; the lesson |
| 9 | The landscape, November 2026 | Revenue; margins; leaders abroad; China; names the charts leave out |
| 10 | Called it? | The RBI's forecast; the score by calendar year; the verdict; our call; the path; what to watch |
| — | A slice of every purchase | The answer; Part 49, the toll collectors |

## What is computed, and from what

`compute.py` reads the Filing Room, the tables and the Register. The Works' card network is
`explainer/industry/works/cards.py`. The merchant pays interchange plus the acquirer's 0.30% and the network's 0.15%; the share
of merchants accepting cards is logistic in that fee, half at 2.5% and falling steeply around it (a slope of 250 per unit of
fee); the issuer's costs are 0.60% of purchases and anything above is paid as rewards; people put 30% of their spending on
cards where accepted with no rewards, and four points more for each 0.1 point of rewards, up to 95%; card spending is
acceptance times usage, and the best interchange maximizes it. Who pays: shops raise prices by their fee times the card share
of their sales, for everyone; a card user gets rewards back. Visa's take is its fiscal 2026 revenue (before and after client
incentives) over its calendar 2025 payments volume, a rough ratio. UPI's monthly comparison divides Visa's and Mastercard's
yearly transactions by twelve. The landscape's margins are medians of operating income over revenue for the last five fiscal
years; American Express reports no operating income and is left out of them. Adyen's, PayPay's and Paytm's figures are
converted at the Federal Reserve's 2025 average rates (US$1.1306 a euro, ¥149.57 and ₹87.15 a dollar), so PayPay's and
Paytm's years to March 2026 use a calendar-year rate; their margins use the measure each reports (EBITDA for Adyen and
Paytm, operating profit for PayPay). UPI's yearly counts sum the RBI's half-yearly figures, and its growth in *Called it?*
compares calendar years.

## Problems and solutions

**1.** *A $50 purchase carries interchange of 1.8%, an acquirer's margin of 0.25% and a network fee of 0.13%. The issuer's
costs are 0.7% of the purchase and it pays the rest of the interchange as rewards. What does the merchant receive, and what
does each party get?*

*Solution.* The fee is 1.8 + 0.25 + 0.13 = 2.18%, $1.09, so the merchant receives $48.91. Interchange is $0.90: $0.55 of
rewards (1.1%) and $0.35 for the issuer. The acquirer gets $0.125 and the network $0.065.

**2.** *A network's revenue is $40bn before $10bn of incentives to banks and merchants. Its cards carry $10 trillion of
payments in 200 billion transactions. What does it earn per dollar and per transaction?*

*Solution.* Net revenue is $30bn: 0.30% of payments after incentives and 0.40% before. Per transaction, $30bn over 200
billion is 15 cents.

**3.** *In 2024 exempt banks received 1.21% of an average $42.27 debit purchase and covered banks 0.47% of an average $48.95.
How much is that per transaction, and how much less does a covered bank with a billion debit transactions a year earn than
it would at the exempt rate on its own purchases?*

*Solution.* About $0.51 and $0.23. At 1.21% of $48.95 a covered bank would get $0.59 a transaction; at 0.47% it gets $0.23,
about $0.36 less, or some $360m a year on a billion transactions.

**4.** *A shop sells $1m a year, 60% of it by card at a 2% fee, and raises its prices just enough to cover the fees. About
how much do prices rise? What does it cost a cash customer who spends $5,000 there, and a card customer whose card pays 1.5%
in rewards?*

*Solution.* The fees are $12,000, 1.2% of sales, so prices rise about 1.2% (a little more, 1.215%, since the fee is also
paid on the higher prices). The cash customer pays about $60 more a year. The card customer pays $60 more and gets $75 of
rewards: $15 ahead, paid for by the cash customers.

**5.** *UPI processed 25.47 billion payments in October 2026. If monthly volume grows 18% a year, when does it first reach
30 billion? At 10% a year? What growth does this series' call need by December 2027?*

*Solution.* 30/25.47 = 1.178. At 18% a year that takes ln 1.178 / ln 1.18 = 0.99 years, about October 2027. At 10% it takes
1.7 years, about July 2028. Reaching 30 billion within the fourteen months to December 2027 needs 1.178^(12/14) - 1, about
15% a year, before any festival-month bump.

## Glossary

- **Interchange:** the fee the merchant's bank pays the cardholder's bank on each card purchase, set by the network.
- **Issuer / acquirer:** the bank that gives the cardholder the card / the bank that signs up the merchant and collects its
  card payments.
- **Merchant discount (merchant service charge):** the merchant's whole fee: interchange, the network's fees and the
  acquirer's margin.
- **Four-party and three-party (closed-loop) networks:** Visa and Mastercard connect separate issuers and acquirers;
  American Express mostly plays all three roles itself.
- **Client incentives:** payments a network makes to banks and merchants to choose it, deducted from its revenue.
- **Authorization, clearing and settlement:** the yes or no at the till / the exchange of transaction details / the movement
  of the money, usually the next day.
- **Debit cap (Regulation II):** the Federal Reserve's limit on debit interchange for banks with $10bn of assets or more.
- **Processor:** the company that turns a payment into network messages for the merchant or the issuer.
- **Token:** a stand-in card number stored in a phone wallet, so the merchant never sees the real card.
- **Account-to-account payment:** money moved directly between bank accounts, as with UPI and Pix, with no card network.
- **Take rate:** revenue over the volume of payments a firm handles.
- **Gross merchandise volume (GMV):** the value of purchases a buy-now-pay-later lender finances.

## Lab and interactive

- `python -m videos.industry.labs 48`: the Works' network by interchange; the $100 purchase; Visa's and PayPal's take rates;
  the debit cap; American Express's rewards; who pays; Visa's revenue lines and margins; credit and currency; UPI, Pix,
  Western Union and Affirm; the RBI's forecast scored; and this series' call.
- The interactive (course site): set the interchange. Choose the interchange, merchants' tolerance, the issuer's costs,
  baseline card use and the other fees; see acceptance, card use and card spending by interchange, the best fee, a $100
  purchase split five ways, and what a card user and a cash payer each pay a year.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p48.py`), the tables (`tables.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: Visa's Form 10-K for the fiscal year to 30 September 2026 (revenue, client incentives, risk factors, the
  network comparison for calendar 2025); the 2025 Forms 10-K of Mastercard, American Express, PayPal, Block, Fiserv and
  Western Union; Affirm's Form 10-K for the year to 30 June 2026; the company facts of eleven listed firms.
- Federal Reserve Board: average debit card interchange fee by payment card network, 2024 (Regulation II); FRED's revolving
  consumer credit, credit card interest and delinquency rates, currency in circulation and GDP.
- Banco Central do Brasil, *Relatório Anual do SPI 2025* (Pix).
- Visa, *Our history* (the company's own account of BankAmericard).
- Reserve Bank of India: *Payments Vision 2025* (June 2022, section 3.6); *Payment System Report, December 2025* (UPI by
  half-year, 2021 to 2025, and the 55.8% growth rate); *Payment System Indicators, September 2026*.
- People's Bank of China, *Payment System Report (2025)* (non-bank online payments, UnionPay, bank cards).
- Adyen, H2 2025 financial results; PayPay Corporation, Form 20-F for the year to 31 March 2026; One 97 Communications
  (Paytm), Q4 FY2026 earnings release; converted at the Federal Reserve's 2025 average exchange rates (H.10).
- NPCI's UPI count for October 2026, the fiscal-year counts the lab prints, and the deferral of the UPI merchant fee, as
  reported by Inc42, Business Standard, The Free Press Journal and Outlook Business (NPCI's own site could not be read).
