"""Register rows for Part 43, *Banks*.  Checked 2026-11-29.

JPMorgan Chase's Form 10-K for 2025 and 10-Q to September 2026; SVB Financial Group's Form 10-K for 2022; the Federal
Reserve's *Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank* (28 April 2023); Walter
Bagehot's *Lombard Street* (1873).  Series are the Filing Room's SEC and FRED extracts (the FDIC's Quarterly Banking Profile,
the Federal Reserve's H.8 and charge-off rates).

Added 2026-12-03 (the second and third blocks): the 2025 annual reports of ICBC, China Construction Bank, the Agricultural
Bank of China and Bank of China and the State Bank of India's for 2025-26; the Forms 20-F of SMFG, KB Financial, Shinhan,
Woori, HDFC Bank and ICICI Bank; BNP Paribas's consolidated financial statements for 2025; the Federal Reserve's H.10
exchange rates on each balance-sheet date (via FRED); the Bank of Japan's and the ECB's policy rates; the FDIC's Quarterly
Banking Profile for the third quarter of 2026, its special assessment rule and its options for deposit insurance reform; the
Federal Reserve's stress-test results of 24 June 2026 and its reserve requirements; the Bank of England's *Money creation in
the modern economy* (2014); the Fedwire Funds Service's annual statistics; and JPMorgan Chase's noninterest revenue by line.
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


# ---- the world's banks, the state's safety net, money and fees (added for the five-region landscape and the chapters
# on deposits, fees, the safety net and banking systems; checked 2026-12-03) ----
D = "2026-12-03"
HK = "https://www.hkexnews.hk/listedco/listconews/sehk/2026/0327/2026032700688.pdf"
CCB = "https://us.ccb.com/eng/attachDir/2026/03/2026032721032634566.pdf"
ABC = "https://vpr.hkma.gov.hk/statics/assets/doc/100235/ar_25/ar_25_eng.pdf"
BOC = "https://vpr.hkma.gov.hk/statics/assets/doc/100011/ar_25/ar_25_eng.pdf"
SMFG = SEC + "1022837/000119312526283871/d118844d20f.htm"
KB = SEC + "1445930/000119312526183398/d79770d20f.htm"
SHG = SEC + "1263043/000119312526168235/d75079d20f.htm"
WF = SEC + "1264136/000119312526168715/d82423d20f.htm"
HDB = SEC + "1144967/000119312526322004/d88195d20f.htm"
IBN = SEC + "1103838/000095010326010820/dp249803_20f.htm"
SBI = ("https://sbi.bank.in/documents/17836/58092042/Annual+Report+FY2026.pdf/0f165880-8752-4d67-6d87-422984f5cc3f"
       "?t=1778164340579")
BNP = ("https://apac.bnpparibas/app/uploads/sites/11/2026/05/consolidated-financial-statements-%E2%80%93-year-ended-"
       "31-december-2025-in-english.pdf")
FRED = "https://fred.stlouisfed.org/series/"
BOJ = "https://www.boj.or.jp/en/mopo/mpmdeci/"
QBP = "https://www.fdic.gov/news/speeches/2026/fdic-quarterly-banking-profile-third-quarter-2026"
SA = "https://www.fdic.gov/news/fact-sheets/special-assessment-final-rule-11-07-23.html"
ODIR = "https://www.fdic.gov/system/files/2024-07/options-deposit-insurance-reform-section-3.pdf"
ST = "https://www.federalreserve.gov/newsevents/pressreleases/bcreg20260624a.htm"
BOE = "https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/2014/money-creation-in-the-modern-economy.pdf"
FW = "https://www.frbservices.org/resources/financial-services/wires/volume-value-stats/annual-stats.html"


def w(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, D, kind, note=note, parts=P, **kw)


def icbc(key, value, unit, definition, fact="2025-12-31"):
    return w(key, value, unit, definition, "Industrial and Commercial Bank of China, 2025 Annual Results Announcement (HKEX, "
             "27 March 2026), 2.1 Financial Data", HK, fact)


def ccb(key, value, unit, definition, fact="2025-12-31"):
    return w(key, value, unit, definition, "China Construction Bank, Announcement of Annual Results 2025 (27 March 2026), "
             "Financial Highlights", CCB, fact)


def abc(key, value, unit, definition, fact="2025-12-31"):
    return w(key, value, unit, definition, "Agricultural Bank of China, Annual Report 2025, Major Financial Data and "
             "Indicators (p.7)", ABC, fact)


def boc(key, value, unit, definition, fact="2025-12-31"):
    return w(key, value, unit, definition, "Bank of China, 2025 Annual Report, Financial Highlights", BOC, fact)


def sbi(key, value, unit, definition, fact="FY2026 (to 2026-03-31)"):
    return w(key, value, unit, definition, "State Bank of India, Annual Report 2025-26 (standalone), Financial Legacy (p.7)",
             SBI, fact)


def fx(key, value, unit, definition, series, fact):
    return w(key, value, unit, definition, f"Federal Reserve H.10 noon buying rate in New York, FRED {series}", FRED + series,
             fact, kind="official")


add(
    # China's big four (RMB million; return on average total assets and net interest margin as each bank reports them)
    icbc("cn43.icbc_assets", 53477773, "RMB million", "total assets, 31 December 2025 (48,821,746 a year before)"),
    icbc("cn43.icbc_profit", 368562, "RMB million", "net profit attributable to equity holders of the parent company, 2025", "FY2025"),
    icbc("cn43.icbc_roa", 0.72, "percent", "return on average total assets, 2025", "FY2025"),
    icbc("cn43.icbc_roa21", 1.02, "percent", "return on average total assets, 2021", "FY2021"),
    icbc("cn43.icbc_nim", 1.28, "percent", "net interest margin, 2025 (1.42 in 2024, 1.61 in 2023, 1.92 in 2022)", "FY2025"),
    icbc("cn43.icbc_nim21", 2.11, "percent", "net interest margin, 2021", "FY2021"),
    icbc("cn43.icbc_state", 69.39, "percent", "ordinary shares held by Central Huijin Investment (34.79%), the Ministry of Finance "
         "(31.14%) and the National Council for Social Security Fund (3.46%), all 'State-owned', at the end of 2025"),
    icbc("cn43.icbc_outlets", 15434, "outlets", "outlets at the end of 2025, with 19,223 self-service banks and 47,017 ATMs"),
    icbc("cn43.icbc_staff", 409758, "employees", "employees at the end of 2025 (4.2.8 Human Resources Management)"),
    ccb("cn43.ccb_assets", 45631818, "RMB million", "total assets, 31 December 2025"),
    ccb("cn43.ccb_profit", 338906, "RMB million", "net profit attributable to equity shareholders of the Bank, 2025", "FY2025"),
    ccb("cn43.ccb_roa", 0.79, "percent", "return on average assets, 2025 (1.04 in 2021)", "FY2025"),
    ccb("cn43.ccb_nim", 1.34, "percent", "net interest margin, 2025 (2.13 in 2021)", "FY2025"),
    ccb("cn43.ccb_state", 59.04, "percent", "shares held by Huijin (54.51% H-shares, 0.10% A-shares) and the Ministry of Finance "
        "(4.43%, A-shares issued to it in 2025)"),
    ccb("cn43.ccb_inject", 105.0, "RMB billion", "A-shares issued to the Ministry of Finance in June 2025 at RMB9.06 a share, 'effectively "
        "replenishing Common Equity Tier 1 capital of the Bank'", "2025-06"),
    abc("cn43.abc_assets", 48784674, "RMB million", "total assets, 31 December 2025"),
    abc("cn43.abc_profit", 291041, "RMB million", "profit for the year attributable to equity holders of the Bank, 2025 (282,083 in 2024)",
        "FY2025"),
    abc("cn43.abc_roa", 0.63, "percent", "return on average total assets, 2025 (0.86 in 2021)", "FY2025"),
    abc("cn43.abc_nim", 1.28, "percent", "net interest margin, 2025 (2.12 in 2021)", "FY2025"),
    abc("cn43.abc_state", 82.15, "percent", "shares held by Huijin (40.14%), the Ministry of Finance (35.29%) and the Social Security "
        "Fund (6.72%), all 'State-owned'"),
    abc("cn43.abc_staff", 457835, "employees", "employees at the end of 2025"),
    boc("cn43.boc_assets", 38358076, "RMB million", "total assets, 31 December 2025"),
    boc("cn43.boc_profit", 243021, "RMB million", "profit attributable to equity holders of the Bank, 2025", "FY2025"),
    boc("cn43.boc_roa", 0.70, "percent", "return on average total assets, 2025 (0.85 in 2021)", "FY2025"),
    boc("cn43.boc_state", 67.23, "percent", "shares held by Huijin (58.59%) and the Ministry of Finance (8.64%, A-shares issued to it "
        "in 2025)"),
    boc("cn43.boc_inject", 165.0, "RMB billion", "A-shares issued to a specific target (the Ministry of Finance) in 2025, a "
        "'replenishment of RMB165 billion in common equity tier 1 capital'", "2025"),

    # Japan, Korea and India where the SEC's company facts lag the latest Form 20-F (local currency)
    w("jp43.smfg_assets", 309203.641, "JPY billion", "total assets, 31 March 2026 (IFRS)", "Sumitomo Mitsui Financial Group, Form 20-F for "
      "the fiscal year to 31 March 2026, Item 3 selected financial data", SMFG, "2026-03-31"),
    w("jp43.smfg_profit", 1137.557, "JPY billion", "profit attributable to shareholders, fiscal year to 31 March 2026 (478.1 a year "
      "before)", "Sumitomo Mitsui Financial Group, Form 20-F for the fiscal year to 31 March 2026", SMFG, "FY to 2026-03-31"),
    w("kr43.kb_assets", 797923, "KRW billion", "total assets, 31 December 2025 (757,846 a year before)", "KB Financial Group, Form 20-F "
      "for 2025, Item 5", KB, "2025-12-31"),
    w("kr43.kb_profit", 5833.162, "KRW billion", "profit attributable to shareholders of the parent company, 2025", "KB Financial Group, "
      "Form 20-F for 2025, consolidated statements of comprehensive income", KB, "FY2025"),
    w("kr43.shg_assets", 786013.485, "KRW billion", "total assets, 31 December 2025", "Shinhan Financial Group, Form 20-F for 2025, "
      "consolidated statements of financial position", SHG, "2025-12-31"),
    w("kr43.shg_profit", 4971.561, "KRW billion", "profit attributable to equity holders of Shinhan Financial Group, 2025",
      "Shinhan Financial Group, Form 20-F for 2025", SHG, "FY2025"),
    w("kr43.wf_assets", 601457, "KRW billion", "total assets, 31 December 2025 (525,753 a year before)", "Woori Financial Group, Form "
      "20-F for 2025, Item 5", WF, "2025-12-31"),
    w("kr43.wf_profit", 3124.346, "KRW billion", "net income attributable to shareholders, 2025", "Woori Financial Group, Form 20-F for "
      "2025", WF, "FY2025"),
    w("in43.hdb_assets", 52621.1932, "INR billion", "total assets, 31 March 2026 (US GAAP; US$560.8bn at Rs. 93.83)", "HDFC Bank, Form "
      "20-F for the fiscal year to 31 March 2026, selected financial data", HDB, "2026-03-31"),
    w("in43.hdb_profit", 704.7934, "INR billion", "net income attributable to HDFC Bank Limited, fiscal 2026", "HDFC Bank, Form 20-F for "
      "the fiscal year to 31 March 2026", HDB, "FY to 2026-03-31"),
    w("in43.ibn_assets", 29145.0, "INR billion", "consolidated total assets at year-end fiscal 2026 (Indian GAAP)", "ICICI Bank, Form "
      "20-F for the fiscal year to 31 March 2026, Business Overview", IBN, "2026-03-31"),
    w("in43.ibn_profit", 542.1, "INR billion", "consolidated net profit after minority interest, fiscal 2026", "ICICI Bank, Form 20-F "
      "for the fiscal year to 31 March 2026, Business Overview", IBN, "FY to 2026-03-31"),
    sbi("in43.sbi_assets", 76230.12, "INR billion", "total assets, 31 March 2026 (Rs 76,23,012 crore)", "2026-03-31"),
    sbi("in43.sbi_profit", 800.32, "INR billion", "net profit, fiscal 2025-26 (Rs 80,032 crore)"),
    sbi("in43.sbi_roa", 1.12, "percent", "return on assets, FY2026 (1.10 FY2025, 1.04 FY2024, 0.96 FY2023)"),
    sbi("in43.sbi_roa22", 0.67, "percent", "return on assets, FY2022", "FY2022"),
    sbi("in43.sbi_npa", 1.49, "percent", "gross non-performing assets as a share of gross advances, 31 March 2026", "2026-03-31"),
    sbi("in43.sbi_npa21", 4.98, "percent", "gross non-performing assets as a share of gross advances, 31 March 2021", "2021-03-31"),
    sbi("in43.sbi_branches", 23265, "branches", "domestic branches, 2025-26 (17,170 in 2016-17)", "2026-03-31"),
    w("in43.sbi_gov", 55.03, "percent", "percentage of the shareholding of the Government of India, 31 March 2026 (56.92% a year before)",
      "State Bank of India, Annual Report 2025-26, Basel III disclosures (l)", SBI, "2026-03-31"),

    # Europe: BNP Paribas does not file with the SEC
    w("eu43.bnp_assets", 2792.981, "EUR billion", "total assets, 31 December 2025", "BNP Paribas, Consolidated financial statements, year "
      "ended 31 December 2025, balance sheet", BNP, "2025-12-31"),
    w("eu43.bnp_profit", 12.225, "EUR billion", "net income attributable to equity holders, 2025 (11.688 in 2024)", "BNP Paribas, "
      "Consolidated financial statements, year ended 31 December 2025, profit and loss account", BNP, "FY2025"),

    # H.10 rates on the balance-sheet dates
    fx("fx43.cny", 6.9931, "yuan per dollar", "on 31 December 2025", "DEXCHUS", "2025-12-31"),
    fx("fx43.eur", 1.1736, "dollars per euro", "on 31 December 2025", "DEXUSEU", "2025-12-31"),
    fx("fx43.gbp", 1.3447, "dollars per pound", "on 31 December 2025", "DEXUSUK", "2025-12-31"),
    fx("fx43.krw", 1444.55, "won per dollar", "on 31 December 2025", "DEXKOUS", "2025-12-31"),
    fx("fx43.jpy", 159.08, "yen per dollar", "on 31 March 2026", "DEXJPUS", "2026-03-31"),
    fx("fx43.inr", 93.83, "rupees per dollar", "on 31 March 2026 (the rate HDFC Bank's Form 20-F uses for its convenience "
       "translation)", "DEXINUS", "2026-03-31"),

    # central banks' rates
    w("boj43.neg", -0.1, "percent", "'The Bank will apply a negative interest rate of minus 0.1 percent to current accounts that "
      "financial institutions hold at the Bank' (decided 29 January 2016)", "Bank of Japan, Introduction of 'Quantitative and Qualitative "
      "Monetary Easing with a Negative Interest Rate', 29 January 2016", BOJ + "mpr_2016/k160129a.pdf", "2016-01-29", kind="official"),
    w("boj43.end", 0.1, "percent", "'The Bank will encourage the uncollateralized overnight call rate to remain at around 0 to 0.1 "
      "percent' (19 March 2024), ending the negative interest rate", "Bank of Japan, Changes in the Monetary Policy Framework, 19 March "
      "2024", BOJ + "state_2024/k240319a.htm", "2024-03-19", kind="official"),
    w("boj43.rate", 1.25, "percent", "'The Bank will encourage the uncollateralized overnight call rate to remain at around 1.25 "
      "percent' (30 October 2026; raised from 1.0 on 18 September 2026)", "Bank of Japan, Statement on Monetary Policy, 30 October 2026",
      BOJ + "mpr_2026/k261030a.pdf", "2026-10-30", kind="official"),
    w("ecb43.neg", -0.5, "percent", "the ECB's deposit facility rate, negative from 11 June 2014 (-0.10) to 27 July 2022, at its lowest "
      "-0.50 from 18 September 2019", "European Central Bank deposit facility rate, FRED ECBDFR", FRED + "ECBDFR", "2014-06 to 2022-07",
      kind="official"),
    w("ecb43.rate", 2.50, "percent", "the ECB's deposit facility rate from 16 September 2026", "European Central Bank deposit facility "
      "rate, FRED ECBDFR", FRED + "ECBDFR", "2026-12-02", kind="official"),

    # the safety net
    w("fd43.dif", 163.5, "US$ billion", "balance of the Deposit Insurance Fund, 30 September 2026, 'up $2.4 billion from the second "
      "quarter'; assessment revenue added $3.0 billion", "FDIC, Quarterly Banking Profile, third quarter 2026 (statement)", QBP,
      "2026-09-30", kind="official"),
    w("fd43.ratio", 1.50, "percent", "the DIF reserve ratio, the fund over estimated insured deposits, 30 September 2026", "FDIC, Quarterly "
      "Banking Profile, third quarter 2026", QBP, "2026-09-30", kind="official"),
    w("fd43.problem", 39, "banks", "banks on the 'Problem Bank List' (CAMELS composite rating of 4 or 5), 30 September 2026", "FDIC, "
      "Quarterly Banking Profile, third quarter 2026", QBP, "2026-09-30", kind="official"),
    w("fd43.special", 16.3, "US$ billion", "estimated cost of the failures of Silicon Valley Bank and Signature Bank 'attributable to the "
      "protection of uninsured depositors', recovered by a special assessment", "FDIC, Special Assessment Final Rule fact sheet (16 "
      "November 2023)", SA, "2023-11-16", kind="official"),
    w("fd43.special_orgs", 114, "banking organizations", "organizations subject to the special assessment (48 over $50bn, 66 between $5bn "
      "and $50bn; none under $5bn)", "FDIC, Special Assessment Final Rule fact sheet", SA, "2023-11-16", kind="official"),
    w("fd43.special_bp", 13.4, "basis points a year", "annual rate of the special assessment, for an anticipated eight quarterly periods",
      "FDIC, Special Assessment Final Rule fact sheet", SA, "2023-11-16", kind="official"),
    w("fd43.limit1934", 2500, "US$", "the first deposit insurance limit, from 1 January 1934; Congress has raised it seven times, to "
      "$100,000 in 1980 and $250,000 in 2008 (permanent in 2010)", "FDIC, Options for Deposit Insurance Reform (2023), section 3",
      ODIR, "1934", kind="official"),
    w("fd43.limit1980", 100000, "US$", "the deposit insurance limit set in 1980", "FDIC, Options for Deposit Insurance Reform, section 3",
      ODIR, "1980", kind="official"),
    w("st43.banks", 32, "banks", "large banks in the Federal Reserve's 2026 stress test", "Board of Governors of the Federal Reserve System, "
      "press release of 24 June 2026", ST, "2026-06-24", kind="official"),
    w("st43.losses", 708, "US$ billion", "'more than $708 billion in total losses under this year's hypothetical scenario'", "Federal "
      "Reserve, press release of 24 June 2026", ST, "2026-06-24", kind="official"),
    w("st43.cet1_start", 12.8, "percent", "the 32 banks' aggregate CET1 ratio, fourth quarter of 2025", "Federal Reserve, press release of "
      "24 June 2026", ST, "2025Q4", kind="official"),
    w("st43.cet1_min", 11.2, "percent", "the projected minimum aggregate CET1 ratio under the severely adverse scenario", "Federal Reserve, "
      "press release of 24 June 2026", ST, "2026-06-24", kind="official"),

    # money
    w("boe43.quote", 1, "flag", "'Whenever a bank makes a loan, it simultaneously creates a matching deposit in the borrower's bank "
      "account, thereby creating new money'", "Michael McLeay, Amar Radia and Ryland Thomas, 'Money creation in the modern economy', Bank "
      "of England Quarterly Bulletin 2014 Q1", BOE, "2014", kind="study"),
    w("boe43.repay", 1, "flag", "'Just as taking out a new loan creates money, the repayment of bank loans destroys money'", "McLeay, Radia "
      "and Thomas, Bank of England Quarterly Bulletin 2014 Q1", BOE, "2014", kind="study"),
    w("fr43.reserve_zero", 0, "percent", "'the Board reduced reserve requirement ratios to zero percent effective March 26, 2020. This "
      "action eliminated reserve requirements for all depository institutions'", "Board of Governors of the Federal Reserve System, "
      "Reserve Requirements", "https://www.federalreserve.gov/monetarypolicy/reservereq.htm", "2020-03-26", kind="official"),

    # payments and fees
    w("fw43.value", 1148.267, "US$ trillion", "value of transfers originated on the Fedwire Funds Service, 2025 (217,296,700 transfers)",
      "Federal Reserve Financial Services, Fedwire Funds Service annual statistics (updated 26 January 2026)", FW, "2025", kind="official"),
    w("fw43.daily", 4.593, "US$ trillion", "average daily value of Fedwire Funds transfers, 2025", "Federal Reserve Financial Services, "
      "Fedwire Funds Service annual statistics", FW, "2025", kind="official"),
    w("fw43.count", 217.2967, "million", "Fedwire Funds transfers originated, 2025 (869,187 a day)", "Federal Reserve Financial Services, "
      "Fedwire Funds Service annual statistics", FW, "2025", kind="official"),
    jpm("jp43.nonint", 87.004, "US$ billion", "noninterest revenue, 2025 (net interest income $95,443m; total net revenue $182,447m)"),
    jpm("jp43.revenue", 182.447, "US$ billion", "total net revenue, 2025"),
    jpm("jp43.fee_am", 20.327, "US$ billion", "asset management fees, 2025"),
    jpm("jp43.fee_ib", 9.735, "US$ billion", "investment banking fees, 2025 (advisory $3,497m, equity underwriting $1,732m, debt "
        "underwriting $4,506m)"),
    jpm("jp43.fee_lending", 9.093, "US$ billion", "lending- and deposit-related fees, 2025"),
    jpm("jp43.fee_comm", 8.539, "US$ billion", "commissions and other fees, 2025"),
    jpm("jp43.fee_card", 4.720, "US$ billion", "card income, 2025 ($5,497m in 2024)"),
    jpm("jp43.staff", 318512, "employees", "employees globally at 31 December 2025, 58% of them in the US", fact="2025-12-31"),
)

add(
    w("fd43.assess_q", 3.0, "US$ billion", "assessment revenue added to the Deposit Insurance Fund in the third quarter of 2026", "FDIC, "
      "Quarterly Banking Profile, third quarter 2026 (statement)", QBP, "2026Q3", kind="official"),
    wk("wk43.example", 100000, "US$", "the size of the loan in the chapter's worked example of how a loan makes a deposit", 10000, 1000000),
)
