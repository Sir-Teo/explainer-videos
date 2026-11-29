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
]
