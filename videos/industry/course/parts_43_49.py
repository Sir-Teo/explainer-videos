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
              "equity, about ten to one; their spread is 3.05% of assets, and JPMorgan paid depositors 1.80% against a "
              "4.21% policy rate, a deposit beta of 0.43. Charge-offs peaked at 3.14% of loans at the end of 2009 and are "
              "0.55% now; four quarters' profit of $333bn is a 1.28% return on assets and a 12.8% return on equity. A 1.5% "
              "ten-year bond is worth 76 at 4.5%; SVB's unrealized loss on held-to-maturity bonds rose from $1.3bn to $15.2bn "
              "against $16.0bn of equity, and 94% of its deposits were uninsured. Its forecasts said rising rates would lift "
              "its income 22.9% and then 3.5%; the series gives 55% that insured banks' 2027 profit reaches $350bn.",
        handoff="Part 44, investment banks and markets, follows the other half of finance: raising capital and trading it.",
        outside="Part 3's accounts and Part 6's cycle; Economics, Built's banks (Diamond and Dybvig, Bagehot's lender, deposit "
                "betas and bond losses); Quant, Built's crisis models; the FDIC's and the Federal Reserve's statistics.",
        objectives={
            "U": ["Explain what a bank owns and owes, and why its owners' equity is only about a tenth of its assets.",
                  "Explain how a bank earns its spread, why a low deposit beta is its moat, and why its losses arrive years late.",
                  "Explain how rising rates cut the value of long bonds, and why a bank can be run on even when it reports a profit."],
            "M": ["Compute return on equity as return on assets times leverage, and take a year's profit apart into its pieces.",
                  "Compute a bond's price at a new interest rate, and a deposit beta from a deposit rate and the policy rate.",
                  "Compute who is paid in a first-come, first-served run with a fire-sale discount, with and without insurance."],
            "D": ["Score a bank's own interest-rate forecasts against what happened, and make and state a dated, scorable forecast."],
            "I": ["Read a bank's net interest income, charge-offs, capital ratios and interest-rate sensitivity in its filings.",
                  "Read the FDIC's Quarterly Banking Profile and the Federal Reserve's H.8 and charge-off series."],
        },
        results=[
            ("Return on equity", r"\\text{ROE} = \\text{ROA} \\times \\frac{\\text{assets}}{\\text{equity}}"),
            ("A vintage's lifetime loss", r"\\ell(g) = \\ell_0 \\left(1 + k \\frac{\\max(0, g - g_0)}{0.01}\\right)"),
            ("A bond's price", r"P = \\sum_{t=1}^{n} \\frac{c}{(1+r)^t} + \\frac{100}{(1+r)^n}"),
            ("The deposit beta", r"\\beta = \\frac{\\Delta\\, \\text{deposit rate}}{\\Delta\\, \\text{policy rate}}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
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
              "sellers who may know bad news: the best discount is 2.9%, winning 54% of calls and $6.8m a win, give or take $25m, "
              "with 39% of wins losing money. Goldman's $58.3bn of 2025 revenue was 16% advice and underwriting and 53% markets; "
              "in 1998 the deals were 40%. Since 2001, 93% of mid-sized American IPOs paid exactly 7%; Visa paid 2.8% and "
              "Facebook 1.1%; first-day jumps left $37bn on the table in 1999 against about $3.7bn of fees. Goldman's investment "
              "banking fees went from $14.1bn in 2021 to $6.2bn in 2023; boutiques pay about two-thirds of revenue to staff, "
              "Goldman 32%. Virtu reported one losing day in 1,238. Archegos held $120bn of positions on about $10bn; it paid "
              "Credit Suisse $16m in 2020 and cost it $5.5bn. Leverage fell from 26 to 14.5 to one and return on equity from "
              "32.7% to 15%. Ten firms paid $1.4bn in the 2003 research settlement; AOL's adviser was paid $47.5m of $60m on "
              "completion. AOL Time Warner promised about $11bn of EBITDA and reported $9.1bn and $8.7bn; the series gives 55% "
              "that Goldman's 2027 investment banking fees reach $12bn.",
        handoff="Part 45, insurance, turns to a business that is paid first and learns its costs later.",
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
]
