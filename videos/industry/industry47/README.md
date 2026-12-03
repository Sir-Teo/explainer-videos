# Industry, Built: Part 47, Private Equity and Venture Capital

Part 47 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the fifth of Act VIII, *Money*. It asks: how do you buy a company with its own money, and
why does anyone let you? It answers with KKR's Forms 10-K for 2015 and 2025; Blackstone's Form 10-K for 2025 and 10-Q to
September 2026; Apollo's, Ares's, Carlyle's and TPG's Forms 10-K for 2025; RJR Nabisco Holdings' Form 10-K for 1993; the
SEC's Private Funds Statistics from Form PF; the Federal Reserve's and Moody's interest rates; the SEC company facts of ten
listed firms; EQT's and CVC's reports for 2025, SoftBank Group's report for the year to March 2026, and the fund counts of
China's and India's regulators; and the Works' buyout. The answer: you borrow most of the price in the company's name, and it repays the debt
from its own cash; the debt multiplies the good years and a recession can take everything; investors let you because, after
fees, buyout funds have often paid them well, though less as the funds grew and in the wrong vintages; the firms earn fees
every year and carry when they sell, and have become lenders and insurers too; and venture capital works the other way: no
debt, many failures, and a few winners that pay for the rest.

It opens with KKR, founded in 1976, whose first fund turned $31 million into $537 million, 17.1 times, and with RJR Nabisco,
the maker of Oreos and Winston cigarettes, bought through a holding company organized in 1988 at KKR's direction and completed
on 28 April 1989; the company paid about $2.1bn of interest in 1991. Blackstone managed $1.27 trillion at the end of 2025 and
$1.37 trillion by September 2026. From there it covers:

- Run it: how much debt? A company with EBITDA of $100m is bought for $1bn. In five calm years, two turns of debt turn the
  owners' money into 1.89 times and seven turns into 2.57 times. With a recession in year three, two turns make 1.36x, six
  make 1.30x and seven break the lenders' covenant in year three and lose everything. At a 30% chance of recession the best
  bet is six turns, just short of the cliff at 6.5;
- the buyout's arithmetic: growth, the multiple and debt repaid; a four-turn deal's $403m of growth and $291m of repaid debt;
  the model in a few rows; each turn of the multiple worth $140m; a smaller gain on a much smaller stake;
- the debt: the layers and who holds them; a default; RJR Nabisco's interest, $2.1bn, $1.43bn and $1.19bn, and its $12.4bn
  of debt in 1993; interest rates since 1980;
- the fund: commitments, two and twenty, the hurdle and the catch-up; a fund that doubles its money gross nets 10.4% a year
  and 1.59x after $130m of fees and $148m of carry, and leaves its investors $960m out of pocket in year five;
- measuring returns: the multiple and the IRR; KKR's 1976 to 1996 funds, the 1986 fund's 13.5x and the 1987 fund's 2.4x;
  Blackstone's BCP IV at 36% a year and BCP V at 8%; KKR's funds since 2002; exits and money waiting to be invested;
- an intermission: 25,155 private equity funds with $7.3tn and 3,616 venture funds with $436bn; Ares from $94bn to $623bn
  and TPG from $114bn to $303bn; a few thousand employees per firm;
- the firms themselves: Blackstone's $8.1bn of management fees against $3.7bn of realized carry; fee-related and
  distributable earnings; $524bn of perpetual capital; KKR's private equity from over 70% of its assets to under 25%; the
  insurers they own;
- venture capital: one simulated fund that loses money; twenty thousand funds with a median of 1.15x and a mean of 1.71x; the
  best company's third of a fund; dilution from 100% to 38% for the founders; a 1x liquidation preference;
- private credit and the insurers: Blackstone's credit business, $443bn, now its largest; Ares's $407bn; Ares Capital's
  income doubling since 2020; Athene's $392bn and Global Atlantic's $219bn; floating rates;
- the landscape, November 2026: assets under management and five-year median margins; Europe's EQT ($305bn) and CVC
  ($232bn) beside Blackstone; SoftBank's Vision Funds, the second turned to a gain by $42.1bn of OpenAI gains in the year to
  March 2026; private equity and venture funds as America's SEC, China's AMAC ($1.69tn and $640bn, October 2026) and India's
  SEBI count them; the firms that publish nothing;
- *Called it?*: KKR's 2015 valuations of five funds against their final results, from -1% to +23%: honest to conservative;
  and this series' call of 60% that Blackstone's assets under management are $1.5 trillion or more at the end of 2027;
- other people's money, borrowed: the answer, and a card tapped at a till: who takes a slice, and why can nobody compete
  them away? (Part 48, payments).

## Build it

```bash
python -m videos.industry.industry47.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry47 -q l  # the whole part, silent preview
python tools/build.py industry47                           # 1080p30 with narration
python -m videos.industry.labs 47                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_buyout.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p47.py`), a transcribed table (`tables.py`: KKR's and
Blackstone's fund records, KKR's 2015 valuations and Form PF's counts) or comes from the Filing Room: the listed managers'
accounts (`sec_pe.csv`) and the interest rates (`fred_pe.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Thirty-one million dollars | KKR's first fund; RJR Nabisco; its interest; Blackstone today; the title |
| 1 | Run it: how much debt? | The company; four ways to pay, and your choice; calm years; a recession; the covenant; results; the sweep; four lessons |
| 2 | The buyout's arithmetic | Three sources; the bridge; the model; the multiple; why borrowing raises the return |
| 3 | The debt | The layers; the lenders; a default; RJR Nabisco's interest; rates since 1980; the lesson |
| 4 | The fund: commitments, fees and carry | The structure; the terms; the J-curve; the split; gross and net; the lesson |
| 5 | Measuring returns | Two yardsticks; KKR's first funds; size; Blackstone's funds; KKR since 2002; exits |
| — | Intermission | Form PF's funds; their money; the firms' growth; their people |
| 6 | The firms themselves | Blackstone's revenue; fee and distributable earnings; perpetual capital; KKR's drift; insurers |
| 7 | Venture capital: the power law | Venture; one fund; many funds; the best company; dilution; preferences; the lesson |
| 8 | Private credit and the insurers | Lending directly; Blackstone's segments; Ares and KKR; a listed lender; insurers; floating rates |
| 9 | The landscape, November 2026 | Assets; margins; Europe's listed firms; SoftBank's Vision Funds; the regulators' counts in America, China and India; the names that publish nothing |
| 10 | Called it? | A valuation is a forecast; KKR's 2015 marks; the score; this series' call; the path; what to watch |
| — | Other people's money, borrowed | The answer; a card tapped at a till (Part 48, payments) |

## What is computed, and from what

`compute.py` reads the Filing Room, the tables and the Register. The Works' buyout is `explainer/industry/works/buyout.py`.
The deal: EBITDA of 100 bought at ten times plus 2% fees; EBITDA grows 7% a year (or falls 25% in year three, then rises 20%
and 10%); 60% of EBITDA is cash before interest; interest is 6% plus one point for each turn of debt above three, on the whole
loan, and saves 25% in tax; all spare cash repays debt; the covenant requires EBITDA of 1.5 times interest; the sale after five
years is at ten times EBITDA (nine after a recession). The expected multiple weights calm years by 70% and a recession by 30%.
The fund: $1bn of commitments; fees of 2% a year for four years and 1% after; equal investments in years one to four, each
sold five years later at twice its cost; a European waterfall with an 8% hurdle compounded on contributions, a full catch-up
and 20% carry. Venture: each of a fund's 25 companies returns nothing with chance 55%, between 0.3x and 2x with chance 30%, and
otherwise a Pareto draw above 2x with index 1.15, capped at 300x. RJR Nabisco's 1991 interest is its 1992 interest divided by
0.68 ("decreased 32% from 1991"). The landscape's margins are medians of pre-tax income over revenue for the last five fiscal
years; EQT's and CVC's are adjusted EBITDA over adjusted revenue for 2025, their own measures. Euros, yuan and rupees are
converted at the Federal Reserve's H.10 averages for 2025 (rows `fx46.*`). SoftBank's Vision Funds are shown before
third-party interests, taxes and expenses, as SoftBank reports them; India's figures are the cumulative net investments of
Category II funds and of Category I venture and angel funds. The landscape and *Called it?* are the part's dated chapters
(`DATED` in `manifest.py`), re-rendered at each yearly refresh.

## Problems and solutions

**1.** *A company with EBITDA of $200m is bought at 9 times, with $1,200m of debt at 8% interest. What do the owners put in
(ignore fees)? After five years EBITDA is $260m, the debt is $700m and the company sells at 9 times. What multiple do the
owners make, and how much came from growth and from debt repaid?*

*Solution.* The price is $1,800m, so the owners put in $600m. The sale brings 260 x 9 = $2,340m, of which $1,640m is the
owners'. That is 2.73x. Growth added 60 x 9 = $540m; debt repaid added 1,200 - 700 = $500m; together the $1,040m gain.

**2.** *A lender's covenant requires EBITDA of at least 2 times interest. A company owes $600m at 9% and earns EBITDA of
$120m. By how much can EBITDA fall before the covenant breaks?*

*Solution.* Interest is $54m, so EBITDA must stay above $108m: a fall of $12m, or 10%. A modest recession breaks it.

**3.** *A fund calls $100m today and returns $250m in six years. What are its multiple and its IRR? If the same $250m came
back in four years?*

*Solution.* The multiple is 2.5x either way. The IRR is 2.5^(1/6) - 1 = 16.5% over six years and 2.5^(1/4) - 1 = 25.7% over
four. The same money back sooner gives a much higher rate.

**4.** *A fund's deals turn $800m into $1,600m. Investors paid in $900m, including $100m of fees. With 20% carry and a full
catch-up after an 8% hurdle that is comfortably met, what do the investors and the manager receive?*

*Solution.* The profit over what investors paid in is 1,600 - 900 = $700m. The manager's carry is 20% of it, $140m; the
investors receive $1,460m, a profit of $560m on $900m, 1.62x, against the deals' 2.0x.

**5.** *An investor puts $50m into a start-up for 25%, with a 1x non-participating preference. What does it receive if the
company sells for $40m, $120m and $400m?*

*Solution.* At $40m it takes everything, $40m. At $120m it takes its $50m back, since 25% would be only $30m. At $400m it
converts and takes 25%, $100m. The preference matters most in the modest outcomes.

## Glossary

- **Leveraged buyout:** buying a company largely with debt that the company itself owes and repays.
- **EBITDA:** earnings before interest, tax, depreciation and amortization; the measure buyouts are priced and lent against.
- **Turns of debt (leverage):** debt as a multiple of EBITDA.
- **Covenant:** a lender's condition, such as a minimum of EBITDA over interest; breaking it hands the lenders control.
- **Limited partner / general partner:** the investors in a fund / the firm that runs it.
- **Commitment and drawdown:** the sum an investor promises / the part the fund calls when it needs it.
- **Carried interest (carry):** the manager's share of a fund's profit, usually 20%, above a hurdle.
- **Hurdle and catch-up:** the return investors receive first (often 8%) / the manager's share after it, until it has 20%.
- **Multiple of money (MOIC, TVPI) / IRR:** money back over money in / the yearly rate of return.
- **J-curve:** a fund's cumulative cash to its investors, below zero for years before it climbs.
- **Vintage:** the year a fund starts investing; funds of the same vintage share the same markets.
- **Perpetual capital:** money with no date to be returned, which pays fees indefinitely.
- **Private credit:** loans made and held by funds rather than banks.
- **Liquidation preference:** a venture investor's right to its money back before others share a sale.

## Lab and interactive

- `python -m videos.industry.labs 47`: the buyout by turns of debt, calm and with a recession; the bridge; RJR Nabisco's
  interest; the fund's gross and net returns and J-curve; KKR's and Blackstone's funds; Form PF; Blackstone's revenue; the
  venture simulation and dilution; private credit; KKR's 2015 marks; and this series' call.
- The interactive (course site): how much debt? Choose the turns of debt, the recession's depth, the covenant, growth, the
  price and the interest rate; see the covenant through the recession and the owners' multiple by turns of debt, calm, with a
  recession and expected.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p47.py`), the tables (`tables.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: KKR & Co.'s Forms 10-K for 2015 and 2025 (private equity fund performance); Blackstone's Form 10-K for 2025
  (fund performance, segments, revenue) and 10-Q to 30 September 2026; the Forms 10-K for 2025 of Apollo, Ares, Carlyle and
  TPG; RJR Nabisco Holdings' Form 10-K for 1993; the company facts of ten listed firms.
- SEC Division of Investment Management, *Private Funds Statistics*, third quarter of 2025 (from Form PF).
- FRED: the federal funds rate, Moody's seasoned Baa corporate bond yield and the 10-year Treasury rate.
- Outside America: EQT AB, Year-end Report 2025; CVC Capital Partners plc, Annual Report & Accounts 2025 (Financial
  Review); SoftBank Group, Consolidated Financial Report for the year ended 31 March 2026; the Asset Management Association
  of China, private fund monthly report for October 2026; SEBI, data relating to Alternative Investment Funds (to 30
  September 2026); the Federal Reserve's H.10 exchange rates.
