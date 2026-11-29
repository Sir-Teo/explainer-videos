"""Register rows for Part 43, *Banks*.  Checked 2026-11-29.

JPMorgan Chase's Form 10-K for 2025 and 10-Q to September 2026; SVB Financial Group's Form 10-K for 2022; the Federal
Reserve's *Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank* (28 April 2023); Walter
Bagehot's *Lombard Street* (1873).  Series are the Filing Room's SEC and FRED extracts (the FDIC's Quarterly Banking Profile,
the Federal Reserve's H.8 and charge-off rates).
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (43,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
JPM = SEC + "19617/000162828026008131/jpm-20251231.htm"
JPMQ = SEC + "19617/000162828026069523/jpm-20260930.htm"
SVB = SEC + "719739/000071973923000021/sivb-20221231.htm"
FED = "https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf"
FEDS = ("Board of Governors of the Federal Reserve System, Review of the Federal Reserve's Supervision and Regulation of "
        "Silicon Valley Bank, 28 April 2023")
BAG = "https://www.gutenberg.org/ebooks/4359"
BAGS = "Walter Bagehot, Lombard Street: A Description of the Money Market (1873), Project Gutenberg edition"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def jpm(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "JPMorgan Chase, Form 10-K for 2025", JPM, fact)


def svb(key, value, unit, definition, fact="2022-12-31"):
    return r(key, value, unit, definition, "SVB Financial Group, Form 10-K for 2022 (filed 24 February 2023)", SVB, fact)


def fed(key, value, unit, definition, fact):
    return r(key, value, unit, definition, FEDS, FED, fact, kind="official")


add(
    # Bagehot
    r("bg43.borrowed", 1, "flag", "'There never was so much borrowed money collected in the world as is now collected in London'",
      BAGS, BAG, "1873", kind="study"),
    r("bg43.rule1", 1, "flag", "'First. That these loans should only be made at a very high rate of interest'", BAGS, BAG, "1873", kind="study"),
    r("bg43.rule2", 1, "flag", "'Secondly. That at this rate these advances should be made on all good banking securities, and as "
      "largely as the public ask for them'", BAGS, BAG, "1873", kind="study"),
    r("bg43.freely", 1, "flag", "'the best way for the bank or banks who have the custody of the bank reserve to deal with a drain arising "
      "from internal discredit, is to lend freely'", BAGS, BAG, "1873", kind="study"),

    # JPMorgan Chase
    jpm("jp43.nii", 95.443, "US$ billion", "net interest income, 2025 ($92,583m in 2024, $89,267m in 2023)"),
    jpm("jp43.provision", 14.212, "US$ billion", "provision for credit losses, 2025 ($10,678m in 2024)"),
    jpm("jp43.nco", 9.849, "US$ billion", "net charge-offs, 2025 ($8,638m in 2024), 'predominantly driven by Wholesale and Card Services'"),
    jpm("jp43.nco_rate", 0.74, "percent", "net charge-off rate, 2025 (0.68% in 2024, 0.52% in 2023)"),
    jpm("jp43.card_nco", 3.31, "percent", "Card Services net charge-off rate, 2025"),
    jpm("jp43.roe", 17, "percent", "return on common equity, 2025 (18% in 2024); return on tangible common equity 20%"),
    jpm("jp43.rotce", 20, "percent", "return on tangible common equity, 2025 (22% in 2024)"),
    jpm("jp43.roa", 1.29, "percent", "return on assets, 2025 (1.43% in 2024)"),
    jpm("jp43.overhead", 52, "percent", "overhead ratio (noninterest expense over managed revenue), 2025"),
    jpm("jp43.ltd", 58, "percent", "loans-to-deposits ratio, 2025"),
    jpm("jp43.deposits", 2506.565, "US$ billion", "average total deposits, 2025, at an average rate of 1.80% (2.08% in 2024)"),
    jpm("jp43.dep_rate", 1.80, "percent", "average rate paid on total deposits, 2025 (2.08% in 2024, 1.70% in 2023)"),
    jpm("jp43.dep_rate24", 2.08, "percent", "average rate paid on total deposits, 2024"),
    jpm("jp43.cet1", 14.6, "percent", "Standardized CET1 capital ratio at 31 December 2025, against a requirement including buffers of 11.5%",
        fact="2025-12-31"),
    jpm("jp43.cet1_req", 11.5, "percent", "Standardized CET1 capital ratio requirement including regulatory buffers, 31 December 2025",
        fact="2025-12-31"),
    jpm("jp43.cet1_min", 4.5, "percent", "'All banking institutions are currently required to have a minimum CET1 capital ratio of 4.5% of "
        "risk-weighted assets'", fact="2025-12-31"),
    jpm("jp43.cet1_capital", 288.469, "US$ billion", "CET1 capital at 31 December 2025 ($275,513m a year before)"),
    jpm("jp43.rwa", 1981.692, "US$ billion", "standardized risk-weighted assets at 31 December 2025 ($1,757,460m a year before)"),
    r("jp43.nii_q3", 27.036, "US$ billion", "net interest income, Q3 2026 ($23,966m a year before); first nine months $77,913m ($70,448m)",
      "JPMorgan Chase, Form 10-Q for the quarter to 30 September 2026", JPMQ, "2026Q3"),
    r("jp43.nii_9m", 77.913, "US$ billion", "net interest income, first nine months of 2026", "JPMorgan Chase, Form 10-Q for the quarter "
      "to 30 September 2026", JPMQ, "2026-09-30"),

    # Silicon Valley Bank
    svb("sv43.deposits", 173.1, "US$ billion", "total deposits at 31 December 2022, with stockholders' equity of $16.0bn"),
    svb("sv43.equity", 16.0, "US$ billion", "total SVB Financial stockholders' equity at 31 December 2022"),
    svb("sv43.htm", 91.327, "US$ billion", "held-to-maturity securities at amortized cost, 31 December 2022: gross unrealized losses "
        "$15,160m, fair value $76,169m"),
    svb("sv43.htm_loss", 15.160, "US$ billion", "gross unrealized losses on held-to-maturity securities, 31 December 2022 ($1,343m a year "
        "before)"),
    svb("sv43.htm_loss21", 1.343, "US$ billion", "gross unrealized losses on held-to-maturity securities, 31 December 2021", fact="2021-12-31"),
    svb("sv43.nii200", 3.5, "percent", "'Estimated Percent Increase / (Decrease) in NII' for +200 bps, December 31, 2022 (22.9% at December "
        "31, 2021): a 12-month simulation of 'an instantaneous and sustained parallel shift in market interest rates'"),
    svb("sv43.nii200_21", 22.9, "percent", "estimated increase in 12-month net interest income for +200 bps, December 31, 2021",
        fact="2021-12-31"),
    fed("fr43.outflow", 40, "US$ billion", "'Deposit outflows were over $40 billion on March 9, and management expected $100 billion more the "
        "next day'; the bank was closed on March 10, 2023", "2023-03-09"),
    fed("fr43.expected", 100, "US$ billion", "deposit outflows management expected on 10 March 2023", "2023-03-10"),
    fed("fr43.assets", 212, "US$ billion", "'approximately $212 billion in total assets when it failed in March 2023'; 'Between 2019 and "
        "2021, SVBFG tripled in size'", "2023-03"),
    fed("fr43.uninsured", 94, "percent", "'As of year-end 2022, approximately 94 percent of SVBFG's total deposits were uninsured'", "2022-12-31"),
    fed("fr43.sale", 21, "US$ billion", "available-for-sale securities sold, announced 8 March 2023, 'booking a $1.8 billion after-tax loss' "
        "and 'seeking to raise $2.25 billion'", "2023-03-08"),
    fed("fr43.cet1", 12, "percent", "SVBFG's common equity tier 1 capital ratio ('12 percent'), above its peers'", "2022-12-31"),
    fed("fr43.run_share", 85, "percent", "the outflows of 9 and 10 March (actual and expected) 'represented roughly 85 percent of the bank's "
        "deposit base'", "2023-03-10"),
    fed("fr43.wachovia", 10, "US$ billion", "'the failure of Wachovia in 2008 included about $10 billion in outflows over 8 days'", "2008"),
    fed("fr43.wachovia_days", 8, "days", "days over which Wachovia's 2008 outflows of about $10 billion ran", "2008"),
    fed("fr43.wamu", 19, "US$ billion", "'the failure of Washington Mutual in 2008 included $19 billion over 16 days'", "2008"),
    fed("fr43.wamu_days", 16, "days", "days over which Washington Mutual's 2008 outflows of $19 billion ran", "2008"),
    fed("fr43.htm_duration", 6.2, "years", "'SVBFG's total HTM securities portfolio had a weighted-average duration of 6.2 years', the majority "
        "agency MBS with a maturity of ten years or more", "2022-12-31"),
    fed("fr43.aoci", 1.9, "US$ billion", "'by including the unrealized losses on its AFS securities portfolio, in December 2022 SVBFG's reported "
        "regulatory capital would have been $1.9 billion lower'; a Category IV firm 'Can make a one-time election to opt out of the "
        "requirement to reflect AOCI in regulatory capital'", "2022-12-31"),
    fed("fr43.htm_note", 1, "flag", "'While unrealized losses must be disclosed in financial statements, they do not change the assets' value "
        "on the balance sheet itself'", "2023-04-28"),

    r("fr43.btfp", 1, "flag", "12 March 2023: a new Bank Term Funding Program, 'offering loans of up to one year ... pledging U.S. "
      "Treasuries, agency debt and mortgage-backed securities ... These assets will be valued at par'; and resolutions of Silicon Valley "
      "Bank and Signature Bank 'in a manner that fully protects all depositors, both insured and uninsured'",
      "Board of Governors of the Federal Reserve System, press release of 12 March 2023",
      "https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm", "2023-03-12", kind="official"),
    r("fd43.limit", 250000, "US$", "'FDIC deposit insurance covers $250,000 per depositor, per FDIC-insured bank, for each account ownership "
      "category'", "FDIC, Understanding Deposit Insurance", "https://www.fdic.gov/resources/deposit-insurance/understanding-deposit-insurance",
      "2026-11", kind="official"),
    r("nb43.recessions", 4, "recessions", "American recessions since 1985 by the NBER's monthly peaks and troughs: July 1990 to March 1991, "
      "March to November 2001, December 2007 to June 2009, February to April 2020", "National Bureau of Economic Research, US Business Cycle "
      "Expansions and Contractions", "https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions", "1985-2026",
      kind="official"),

    # the Works
    wk("wk43.growth", 0.10, "a year", "loan growth chosen in the boom, against a normal 4%", 0.0, 0.30),
    wk("wk43.looseness", 0.6, "per point", "how much each point of growth above normal raises a vintage's lifetime loss, relative to its "
       "normal 0.8%", 0.3, 1.0),
    wk("wk43.severity", 3.0, "times", "how much a recession multiplies the losses arriving in its two years", 2.0, 5.0),
    wk("wk43.beta", 0.40, "share", "share of the policy rate paid on deposits (the deposit beta)", 0.2, 0.7),
    wk("wk43.duration_coupon", 0.015, "per year", "coupon of a ten-year bond bought when rates were low", 0.01, 0.03),
    wk("wk43.cash", 8.0, "per 100 of deposits", "cash a bank holds for each 100 of deposits, in the Works' run", 3.0, 15.0),
    wk("wk43.fire_sale", 0.15, "share", "discount on assets sold in a hurry during a run, in the Works", 0.05, 0.30),
)
