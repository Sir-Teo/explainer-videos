"""Parts 43-49."""

from videos.coursekit import Part

PARTS = [
    Part(
        n=43, level="U", widget="bankboom", prereq=(3, 6),
        question="What does a bank sell, and why can one that was profitable on Wednesday be gone by Friday?",
        story="The part opens on Silicon Valley Bank, which tripled to about $212bn between 2019 and 2021, said on 8 March 2023 "
              "that it had sold $21bn of bonds at a loss, lost over $40bn of deposits on 9 March, expected $100bn more and was "
              "closed on 10 March. The viewer grows a bank of 100 through a boom: a year's loans lose 0.8% over their life at "
              "normal growth and 13.3% at 30%; growing 10% earns the most over ten years (19.4 units), while growing 30% earns "
              "the best return in the boom and is closed in year 6. All insured banks own $26.6 trillion with $2.6 trillion of "
              "equity, about ten to one. A loan creates a deposit and a repayment destroys one (the Bank of England, 2014): "
              "commercial banks' deposits of $19.8 trillion are eight times the $2.5 trillion of notes and coins, and the "
              "reserve requirement has been zero since March 2020. The spread is 3.05% of assets, and JPMorgan paid depositors "
              "1.80% against a 4.21% policy rate, a deposit beta of 0.43; fees were 28.6% of all banks' revenue in 1985, "
              "41.8% at the 2006 peak and 31.3% in 2025, and Fedwire moves $4.6 trillion a day. Charge-offs peaked at 3.14% of "
              "loans at the end of 2009 and are 0.52% now; four quarters' profit of $333bn is a 1.28% return on assets and a "
              "12.8% return on equity. A 1.5% ten-year bond is worth 76 at 4.5%; SVB's unrealized loss on held-to-maturity "
              "bonds rose from $1.3bn to $15.2bn against $16.0bn of equity, and 94% of its deposits were uninsured. The safety "
              "net: 534 failures in 1989 and five in 2023 with $532bn of assets; a $250,000 limit; a fund of $163.5bn, 1.50% "
              "of insured deposits; a $16.3bn special assessment on 114 groups; 32 banks stress-tested, their capital falling "
              "from 12.8% to 11.2%. Banks provide 31% of private credit in America and 99% in China (BIS); the state owns "
              "59% to 82% of China's big four, ICBC's margin fell from 2.11% to 1.28%, and negative rates in Japan and Europe "
              "thinned their banks' returns. Converted at H.10 rates, ICBC's $7.6 trillion of assets is 1.7 times "
              "JPMorgan's, while return on assets runs from 0.41% for Japan's megabanks to 1.38% for India's largest banks. "
              "SVB's forecasts said rising rates would lift its income 22.9% and then 3.5%; the series gives 55% that insured "
              "banks' 2027 profit reaches $350bn.",
        handoff="Part 44, investment banks and markets, follows the other half of finance: raising capital and trading it.",
        outside="Part 3's accounts and Part 6's cycle; Economics, Built's banks (Diamond and Dybvig, Bagehot's lender, deposit "
                "betas and bond losses); Quant, Built's crisis models; the FDIC's and the Federal Reserve's statistics.",
        objectives={
            "U": ["Explain what a bank owns and owes, and why its owners' equity is only about a tenth of its assets.",
                  "Explain how a bank earns its spread, why a low deposit beta is its moat, and why its losses arrive years late.",
                  "Explain how rising rates cut the value of long bonds, and why a bank can be run on even when it reports a profit.",
                  "Explain how a bank's loan creates a deposit, and what deposit insurance, a lender of last resort and capital "
                  "rules each buy and cost."],
            "M": ["Compute return on equity as return on assets times leverage, and take a year's profit apart into its pieces.",
                  "Compute a bond's price at a new interest rate, and a deposit beta from a deposit rate and the policy rate.",
                  "Compute who is paid in a first-come, first-served run with a fire-sale discount, with and without insurance."],
            "D": ["Score a bank's own interest-rate forecasts against what happened, and make and state a dated, scorable forecast."],
            "I": ["Read a bank's net interest income, charge-offs, capital ratios and interest-rate sensitivity in its filings.",
                  "Read the FDIC's Quarterly Banking Profile and the Federal Reserve's H.8 and charge-off series.",
                  "Compare banks across five regions: convert assets and profits at H.10 exchange rates and compute return on "
                  "assets in each bank's own currency; read the BIS's bank share of credit."],
        },
        results=[
            ("Return on equity", r"\\text{ROE} = \\text{ROA} \\times \\frac{\\text{assets}}{\\text{equity}}"),
            ("A vintage's lifetime loss", r"\\ell(g) = \\ell_0 \\left(1 + k \\frac{\\max(0, g - g_0)}{0.01}\\right)"),
            ("A bond's price", r"P = \\sum_{t=1}^{n} \\frac{c}{(1+r)^t} + \\frac{100}{(1+r)^n}"),
            ("The deposit beta", r"\\beta = \\frac{\\Delta\\, \\text{deposit rate}}{\\Delta\\, \\text{policy rate}}"),
        ],
        U=(0, 1, 2, 3, 4, 5, 6, 7, "s09_intermission", 8, 9, 10, 11, 12), I=(13,), D=(14,),
        also=(("The Register's rows for Part 43", "explainer/industry/data/rows_p43.py"),
              ("The bank, the spread, the bond and the run", "explainer/industry/works/bank.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=44, level="U", widget="blockbid", prereq=(3, 43),
        question="What are an investment bank's fees for, and who keeps them?",
        story="The part opens on Goldman Sachs's prospectus of May 1999: a partnership founded in 1869, with $6.3bn of partners' "
              "capital behind $217bn of assets (34 to 1) and a 47% pre-tax return on it, selling shares at $53 with a $2.25 "
              "underwriting fee. The viewer bids for a $500m block, three days of a stock's volume, against rivals at 3% and "
              "sellers who may know bad news, choosing first between a 1%, a 3% and a 5% discount (losing $2.6m a call, making "
              "$3.7m and making $0.4m): the best discount is 2.9%, winning 54% of calls and $6.8m a win, give or take $25m, "
              "with 39% of wins losing money. Goldman's $58.3bn of 2025 revenue was 16% advice and underwriting and 53% markets; "
              "in 1998 the deals were 40%. Since 2001, 93% of mid-sized American IPOs paid exactly 7%; Visa paid 2.8% and "
              "Facebook 1.1%; first-day jumps left $37bn on the table in 1999 against about $3.7bn of fees. Goldman's investment "
              "banking fees went from $14.1bn in 2021 to $6.2bn in 2023; boutiques pay about two-thirds of revenue to staff, "
              "Goldman 32%. Virtu reported one losing day in 1,238. Archegos held $120bn of positions on about $10bn; it paid "
              "Credit Suisse $16m in 2020 and cost it $5.5bn. Leverage fell from 26 to 14.5 to one and return on equity from "
              "32.7% to 15%. Ten firms paid $1.4bn in the 2003 research settlement; AOL's adviser was paid $47.5m of $60m on "
              "completion. In dollars, Deutsche Bank took in $35.5bn, Nomura $14.5bn and CITIC Securities, from its Hong Kong "
              "results, $12.0bn, up 28%, keeping 46% as pre-tax profit in 2025. AOL Time Warner promised about $11bn of EBITDA "
              "and reported $9.1bn and $8.7bn; the series gives 55% that Goldman's 2027 investment banking fees reach $12bn.",
        handoff="Part 45, insurance, asks how to price a promise whose cost is learned last: premiums paid today, claims "
                "unknown for years.",
        outside="Part 43's banks and capital rules; Quant, Built on market making and microstructure; Economics, Built on "
                "information and auctions; Chen and Ritter's 'Seven Percent Solution'; the Federal Reserve's Z.1 accounts.",
        objectives={
            "U": ["Explain the three businesses of an investment bank and how each is paid.",
                  "Explain why an IPO costs a company both the underwriting fee and the first-day jump.",
                  "Explain how a dealer earns the spread, what risk it carries, and why its keenest clients may know more."],
            "M": ["Compute a block bid's chance of winning, its expected profit and risk, and the best discount.",
                  "Compute the cost and risk of unwinding a position at different speeds.",
                  "Compute leverage, return on equity and the compensation ratio from a firm's accounts."],
            "D": ["Score a merger's projected synergies against its results, and make and state a dated, scorable forecast."],
            "I": ["Read a securities firm's segment revenues, VaR and compensation in its Form 10-K.",
                  "Read an IPO prospectus's underwriting discount and a proxy statement's advisory fees."],
        },
        results=[
            ("Chance of winning a block", r"w(d) = 1 - \\Phi\\!\\left(\\frac{d - \\bar r}{s}\\right)"),
            ("Profit if the block is won", r"\\pi = d - \\kappa \\rho - q\\,J\\,\\bar f(T) - z\\,\\sigma_T\\,c\\,\\tfrac{T}{250}"),
            ("Expected profit per call", r"E = w(d)\\,\\pi(d)"),
            ("Return on equity", r"\\text{ROE} = \\text{ROA} \\times \\frac{\\text{assets}}{\\text{equity}}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 44", "explainer/industry/data/rows_p44.py"),
              ("The block trade", "explainer/industry/works/dealer.py"),
              ("Ritter's IPO tables and Goldman's fees", "explainer/industry/data/tables.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=45, level="U", widget="softmarket", prereq=(3, 6, 43),
        question="How does a business that expects to pay out most of what it takes in last for three centuries?",
        story="The part opens in Edward Lloyd's coffee shop by the Thames in the 1680s and in Omaha, where Berkshire Hathaway's "
              "insurers held $176bn of float at the end of 2025, made a $9.5bn underwriting profit and earned $12.5bn on their "
              "investments. The viewer runs a motor insurer as rivals cut prices, choosing first to follow them, meet them halfway "
              "or hold an adequate price: following them makes about 94 over ten years and drops capital to 33 after a "
              "catastrophe; keeping the whole gap to a fair price makes 349 and meeting them halfway 381; keeping 70% of it makes "
              "436. Pooling shrinks one driver's 624% swing to 0.6% across a million, but a shared catastrophe leaves 10%. A "
              "$500 pure premium becomes a $694 premium; adverse selection takes a one-price book from $694 to $972. Progressive's "
              "direct car liability triangle gives chain-ladder factors of 1.87, 1.18, 1.06 and 1.02 and a reserve of $13.0bn; its "
              "first estimates for 2021-2024 moved by -3% to +3%. GEICO's dollar is 72.3 cents of claims and 12.4 of costs; "
              "Progressive's combined ratio met its 96 goal in 28 of 30 years. Allstate went from 104.5 to 85.2; RenaissanceRe "
              "lost $1.09bn to the California wildfires and still earned 25.9%; MetLife holds $745bn on $28bn of equity. Outside "
              "America, in dollars: Ping An's $77.8bn of insurance revenue, Munich Re's $68.3bn, LIC's $57.8bn of premiums (55% "
              "of India's life premiums) and Japan Post Insurance's $37.3bn of ordinary income. Our call gives 55% that "
              "Progressive's 2027 combined ratio is 90 or higher.",
        handoff="Part 46, asset management, follows the savings that insurers, pension funds and families hand to managers for "
                "a fee every year, win or lose, and asks what to make of a fund that promised not even to try to beat the market.",
        outside="Part 6's cycle and Part 43's banks; Economics, Built's information and insurance parts (adverse selection, the "
                "positive-correlation test); Statistics, Built's loss distributions and the law of large numbers.",
        objectives={
            "U": ["Explain why pooling makes insurance possible, and why shared catastrophes break it.",
                  "Explain the combined ratio and the float, and how an insurer can profit even when it pays out most of its premiums.",
                  "Explain the underwriting cycle and why capital, not demand, limits growth in a hard market."],
            "M": ["Compute the swing of a pool's average claim by its size, with and without a shared loss.",
                  "Build a premium from frequency, severity, expenses and a target loss ratio, and show adverse selection's effect.",
                  "Project ultimate losses and a reserve from a paid triangle by the chain ladder."],
            "D": ["Score an insurer's standing goal and its reserve estimates, and make and state a dated, scorable forecast."],
            "I": ["Read combined ratios, float, catastrophe losses and claims-development tables in insurers' filings.",
                  "Read a reinsurance layer and a life insurer's balance sheet."],
        },
        results=[
            ("The swing of a pool's average", r"\\frac{\\sigma_{\\bar X}}{\\mu} = \\sqrt{\\frac{\\sigma^2}{n\\,\\mu^2} + s^2}"),
            ("A premium", r"P = \\frac{p \\times \\bar S}{\\text{target loss ratio}}"),
            ("The combined ratio", r"\\text{CR} = \\frac{\\text{claims} + \\text{expenses}}{\\text{premiums earned}}"),
            ("The chain ladder", r"f_j = \\frac{\\sum_i C_{i,j+1}}{\\sum_i C_{i,j}}, \\quad \\hat C_{i,n} = C_{i,k} \\prod_{j \\ge k} f_j"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 45", "explainer/industry/data/rows_p45.py"),
              ("The cycle, the pool, the triangle and the layer", "explainer/industry/works/insurer.py"),
              ("Progressive's thirty years and its triangles", "explainer/industry/data/tables.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=46, level="U", widget="feewar", prereq=(3, 5, 45),
        question="Why does a business whose product can be had for almost nothing still earn margins of 30%?",
        story="The part opens on 31 August 1976, when Vanguard's first index fund raised $11.3m against a $150m target; $10,000 "
              "put in at the end of 1976 had become $2.48m by July 2026, and the fee fell from 0.43% to 0.03%. BlackRock manages "
              "$15.5tn and kept 29% of its $24.2bn of 2025 revenue as operating profit (44% as adjusted). The viewer runs an active "
              "manager with $100bn at 0.60% as an index rival halves its fee: keeping the fee makes $2.9bn over ten years and "
              "$6.7bn over twenty; trimming to 0.45% makes $1.6bn and $4.7bn; cutting to 0.30% loses money at first, though it "
              "ends with twice the assets. BlackRock's assets grew $2.5tn in 2025, six dollars in ten from markets; T. Rowe Price "
              "lost $57bn of clients' money and still grew 11%. In 2022 its assets fell 24%, revenue 15% and operating income 36%. "
              "By Sharpe's arithmetic and T. Rowe Price's own scorecard, fewer than half of a good firm's equity funds beat the "
              "index over ten years. Index funds went from 19% of America's long-term fund assets in 2010 to 51% in 2024; "
              "BlackRock's institutional index clients bring 29% of its assets and 6% of its fees. ETFs grew to $13.4tn; Schwab "
              "earns half its revenue from interest on clients' cash; two and twenty leaves 4.8% of an 8% year; funds hold a "
              "quarter of America's shares. Buffett's index fund gained 125.8% against 2.8% to 87.7% for five funds of funds. "
              "The series gives 80% that T. Rowe Price reports net outflows for 2027.",
        handoff="Part 47, private equity and venture capital, follows the managers who charge the most of all and buy whole companies.",
        outside="Part 3's accounts, Part 5's moats and Part 45's float; Quant, Built's performance measurement and the Track Record; "
                "Statistics, Built's multiple testing (luck in fund records) and Economics, Built's finance parts.",
        objectives={
            "U": ["Explain why an asset manager's revenue is assets times a fee, and why markets do most of the growing.",
                  "Explain Sharpe's arithmetic: why active management as a whole must trail the index after costs.",
                  "Explain why index funds, ETFs and scale concentrated the industry, and where the margin moved."],
            "M": ["Run a fee war: compare keeping, trimming and cutting a fee over ten and twenty years, with and without a crash.",
                  "Bridge a manager's assets into clients' money, markets, currencies and acquisitions, and compute its fee rate.",
                  "Compute an investor's return after two and twenty and after a fund-of-funds layer."],
            "D": ["Score Bogle's and Buffett's forecasts, and make and state a dated, scorable forecast about a manager's flows."],
            "I": ["Read AUM changes, fee rates, client-type and asset-class fee shares, and performance scorecards in managers' filings.",
                  "Read the Federal Reserve's accounts of funds' assets and the SEC's Form PF statistics."],
        },
        results=[
            ("Revenue", r"\\text{revenue} = \\overline{\\text{AUM}} \\times \\text{fee rate}"),
            ("The assets bridge", r"\\text{AUM}_{t+1} = \\text{AUM}_t + \\text{net flows} + \\text{market} + \\text{FX} + \\text{acquisitions}"),
            ("Sharpe's arithmetic", r"\\bar r_{\\text{active}} = r_{\\text{market}} - c_{\\text{active}} < r_{\\text{market}} - c_{\\text{index}}"),
            ("Two and twenty", r"r_{\\text{net}} = (r - 0.02) - 0.2\\,\\max(0,\\; r - 0.02)"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 46", "explainer/industry/data/rows_p46.py"),
              ("The fund family, luck and fees", "explainer/industry/works/fund.py"),
              ("ICI's series, BlackRock's fee shares, T. Rowe Price's scorecard and Buffett's bet", "explainer/industry/data/tables.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=47, level="U", widget="debtcliff", prereq=(3, 6, 46),
        question="How do you buy a company with its own money, and why does anyone let you?",
        story="The part opens with KKR, founded in 1976, whose first fund turned $31m into $537m, 17.1 times, and with RJR "
              "Nabisco, maker of Oreos and Winston cigarettes, bought by a holding company organized at KKR's direction and "
              "completed on 28 April 1989; the company paid about $2.1bn of interest in 1991. The viewer buys a company with "
              "EBITDA of $100m for $1bn and chooses the debt: in five calm years two turns make 1.89x and seven make 2.57x; with "
              "a recession in year three, two turns make 1.36x, six make 1.30x and seven break the covenant and lose everything; "
              "at a 30% chance of recession the best bet is six turns, just short of the cliff at 6.5. A four-turn deal's gain "
              "is $403m of growth and $291m of debt repaid. A fund that doubles its money gross nets its investors 10.4% a "
              "year, 1.59x, after $130m of fees and $148m of carry, and leaves them $960m out of pocket in year five. KKR's 1986 "
              "fund made 13.5x; its 1987 fund, nine times larger, 2.4x; Blackstone's BCP IV made 36% a year net and BCP V 8%. "
              "Form PF counts 25,155 private equity funds with $7.3tn and 3,616 venture funds with $436bn. Blackstone earned "
              "$8.1bn of management fees and $3.7bn of realized carry; its credit business, $443bn, is its largest. A simulated "
              "venture fund's median return is 1.15x, its mean 1.71x. Abroad, EQT and CVC manage $305bn and $232bn; $42.1bn of "
              "gains on OpenAI turned SoftBank's second Vision Fund to a gain; China's regulator counts $1.69tn in private "
              "equity funds and $640bn in venture funds. KKR's 2015 valuations of five funds proved honest to "
              "conservative (-1% to +23%). The series gives 60% that Blackstone's AUM is $1.5tn or more at the end of 2027.",
        handoff="Part 48, payments, asks who takes a slice when a card is tapped at a till, and why nobody competes them away.",
        outside="Part 3's accounts, Part 6's cycle, Part 45's float and Part 46's fees; Economics, Built's organization part "
                "(buyouts against matched firms) and its finance parts; Quant, Built's performance measurement.",
        objectives={
            "U": ["Explain how a leveraged buyout is financed and why the company, not the buyer, owes the debt.",
                  "Explain the three sources of a buyout's return: growth, the multiple and debt repaid.",
                  "Explain why venture returns follow a power law and what that means for how funds invest."],
            "M": ["Run a buyout through calm years and a recession, find the covenant cliff and the best amount of debt.",
                  "Run a fund's waterfall: fees, the hurdle, the catch-up and carry, gross and net IRR and the J-curve.",
                  "Compute a start-up's dilution through rounds and a 1x liquidation preference's payout."],
            "D": ["Score a fund's reported valuations as forecasts against final results, and make and state a dated, scorable forecast."],
            "I": ["Read fund performance tables (commitments, multiples, gross and net IRRs) in managers' filings.",
                  "Read a manager's revenue (fees, carry), perpetual capital and the SEC's Form PF statistics."],
        },
        results=[
            ("The buyout's gain", r"\\Delta E = (\\text{EBITDA}_T - \\text{EBITDA}_0)\\,m_0 + \\text{EBITDA}_T\\,(m_T - m_0) + (D_0 - D_T) - \\text{fees}"),
            ("The covenant", r"\\frac{\\text{EBITDA}_t}{r(\\ell)\\,D_t} \\ge 1.5"),
            ("Carried interest", r"\\text{carry} = 0.2 \\times \\text{profit, once investors have } C(1.08)^t"),
            ("A 1x preference", r"\\text{investor} = \\max\\big(\\min(V, I),\\; s V\\big)"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 47", "explainer/industry/data/rows_p47.py"),
              ("The buyout, the fund, the power law and the terms", "explainer/industry/works/buyout.py"),
              ("KKR's and Blackstone's fund records, KKR's 2015 marks and Form PF", "explainer/industry/data/tables.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=48, level="U", widget="interchange", prereq=(3, 5, 43),
        question="When you tap a card, who is paid, and why is it so hard to compete with them?",
        story="The part opens with BankAmericard, launched by Bank of America in 1958 and renamed Visa in 1976; Visa's cards "
              "paid $14.6tn in 2025 in 336 billion transactions, and Visa kept $28.1bn of operating income from $45.9bn of net "
              "revenue in fiscal 2026, 61%. The viewer runs a card network and sets the interchange fee: at 0.5% issuers have no "
              "rewards to give and 29% of spending goes on cards; at 3% most merchants refuse and 8% does; the best fee, about "
              "1.57%, puts 53% on cards. A $100 purchase leaves the merchant $97.98; of the $2.02 fee, $0.97 is rewards, $0.60 "
              "the issuer's, $0.30 the acquirer's and $0.15 the network's. Visa's net revenue is about 0.32% of its payments "
              "volume, 13.7 cents a transaction; PayPal's revenue is 1.85% of its volume, of which 0.89% goes out as transaction "
              "expense. America's debit cap holds large banks' interchange at 0.47% of a purchase against 1.21% for exempt banks. "
              "American Express gave 65% of its $37.4bn of merchant fees back as rewards and services; in the Works a cash payer "
              "loses $139 a year to card fees in prices, a rewards card user $42. India's UPI carried 24.07bn payments in "
              "September 2026 by the RBI's count, near Visa's 28bn a month worldwide; Brazil's Pix grew from 1.22bn to 7.10bn "
              "interbank payments a month in four years. Western Union keeps 3.3% of $107bn sent abroad; Affirm's volume rose "
              "from $26.6bn to $50.2bn in two years. Abroad, Adyen kept 53% of $2.67bn of net revenue as EBITDA, PayPay 21% of "
              "$2.55bn as operating profit and Paytm 6% of $0.97bn; China's non-bank firms handled 1,325bn online payments and "
              "UnionPay's interbank system 380bn, against Visa's 336bn. The RBI's 2022 expectation of 50% a year for UPI was "
              "beaten by its own count, 55.8% a year from 2021 to 2025, though yearly growth fell from 91% to 33%. The part "
              "gives 60% that UPI processes 30bn payments in a month of 2027.",
        handoff="Part 49, the toll collectors, asks why a borrower pays for its own credit rating, and why nobody undercuts "
                "the few firms that rate the bonds, keep the indexes and run the exchanges.",
        outside="Part 3's accounts, Part 5's moat and Part 43's banks; Economics, Built's two-sided platform (Armstrong) and "
                "its platform part; Quant, Built's market microstructure.",
        objectives={
            "U": ["Explain the four-party card system and where the merchant's fee goes.",
                  "Explain why interchange is set to balance two sides, and why a single shop cannot refuse it.",
                  "Explain why account-to-account systems such as UPI and Pix grew where states built and subsidized them."],
            "M": ["Run the Works' network: acceptance, usage and card spending by interchange, and find the best fee.",
                  "Split a purchase's fee among the parties, and compute who pays for rewards with and without a cap.",
                  "Compute a network's, a wallet's, a money transmitter's and a lender's take per dollar from their accounts."],
            "D": ["Score a central bank's forecast of a payment system's growth, and make and state a dated, scorable forecast."],
            "I": ["Read a network's revenue lines and client incentives, a closed loop's rewards expense and a lender's revenue.",
                  "Read the Federal Reserve's debit interchange statistics and a central bank's instant payment report."],
        },
        results=[
            ("The merchant's fee", r"f = i + a + n"),
            ("Card spending", r"V(i) = \\underbrace{\\frac{1}{1 + e^{k(f - m_0)}}}_{\\text{acceptance}} \\times \\underbrace{\\min\\big(0.95,\; u_0 + u_1 \\max(0, i - c)\\big)}_{\\text{usage}}"),
            ("Who pays", r"\\text{card user} = S\\,(r - f u),\\qquad \\text{cash payer} = -S f u"),
            ("A take rate", r"\\text{take} = \\frac{\\text{revenue}}{\\text{payments volume}}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 48", "explainer/industry/data/rows_p48.py"),
              ("The card network", "explainer/industry/works/cards.py"),
              ("The card networks and the Fed's debit interchange tables", "explainer/industry/data/tables.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=49, level="U", widget="datafeed", prereq=(5, 44, 46),
        question="Who earns a fee every time finance moves, without lending or investing a dollar?",
        story="The part opens with John Moody's Analyses of Railroad Investments of April 1909, the first book of letter-graded "
              "bond ratings, sold to investors for about $12; from the 1970s issuers paid instead, and in 2025 S&P's ratings "
              "business took in $4.7bn and Moody's $4.1bn, at operating margins near 64%, while three agencies held 93% of all "
              "ratings outstanding. The viewer owns a data feed that a thousand firms find costly to leave and raises its price "
              "every year: at 7% a year fifteen years are worth $1,156m against $919m for holding the price, but at 15% half the "
              "customers are gone by year 7 and at 25% by year 5, because each departure makes leaving easier. CME collected "
              "$5.28bn of clearing and transaction fees in 2025, about 70 cents on each of 28.1 million contracts a day, and kept "
              "64.9% as operating profit; Nasdaq paid $2.57bn of its $8.26bn back to traders as rebates. Netting through a clearing "
              "house leaves a seventh of the gross owed; CME held $156bn of cash margin and $187bn of securities. CME's data revenue "
              "rose 13% while volume rose 6%. MSCI's linked ETF assets rose from $1.72tn to $2.34tn; S&P's index arm kept 69%. "
              "FICO's scores sold to lenders doubled in two years, to $1.42bn. State Street earns about $99 a year on every $1m it "
              "holds. Abroad, HKEX kept 73% of $3.74bn before tax, India's NSE 74% of $2.15bn, Japan Exchange Group 59% of $1.33bn, "
              "Deutsche Börse 47% of $6.81bn and LSEG, mostly a data business now, 22% of $11.85bn. Called it? scores the mortgage "
              "ratings of 2006-07: Moody's downgraded 83% of its 2006 Aaa mortgage tranches, and 76% and 89% of the "
              "investment-grade tranches of 2006 and 2007 went to junk. The part gives 60% that CME's average daily volume is 32 "
              "million contracts or more in 2027.",
        handoff="Part 50, hospitals and doctors, opens Act IX by asking who sets the price of a hospital stay, when the patient "
                "is usually not the one who pays most of it.",
        outside="Part 5's moat, Part 44's markets and Part 46's index funds; Economics, Built's certification and platform parts "
                "and its persuasion part (ratings as information); Quant, Built's market microstructure.",
        objectives={
            "U": ["Explain what exchanges, clearing houses, data vendors, index providers, rating agencies, bureaus and custodians sell.",
                  "Explain the three sources of their moats: everyone uses it, it is costly to leave, rules name it.",
                  "Explain the issuer-pays model of credit ratings and why rating shopping inflates grades."],
            "M": ["Run the Works' feed: find the yearly price rise that maximizes the value of revenue, and the cascade that limits it.",
                  "Compute an exchange's fees from volume and rate per contract, and netting through a central counterparty.",
                  "Compute a toll as a fee rate on assets: index fees and custody fees per dollar."],
            "D": ["Score credit ratings as forecasts against what happened, and make and state a dated, scorable forecast."],
            "I": ["Read exchanges' segment accounts, rebates and default resources, and rating agencies' transaction and recurring revenue.",
                  "Read the SEC's NRSRO staff report and the Financial Crisis Inquiry Commission's record."],
        },
        results=[
            ("A customer leaves when", r"H\\,(p_t - p_{\\text{alt}}) > m_i\\,(1 - \\kappa\\,\\text{share gone})"),
            ("An exchange's fees", r"\\text{fees} = \\text{ADV} \\times \\text{rate per contract} \\times \\text{days}"),
            ("A toll on assets", r"\\text{fee} = A \\times \\frac{b}{10{,}000}"),
            ("Rating shopping", r"\\text{published} = \\max_{k \\le K}(q + \\varepsilon_k),\\quad \\mathbb{E}[\\text{bias}] = \\sigma\\,\\mathbb{E}[\\max_{k \\le K} z_k]"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 49", "explainer/industry/data/rows_p49.py"),
              ("The feed, the venues, clearing and rating shopping", "explainer/industry/works/standard.py"),
              ("CME's volume by product and the SEC's shares of ratings", "explainer/industry/data/tables.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
]
