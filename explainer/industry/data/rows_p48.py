"""Register rows for Part 48, *Payments*.  Checked 2026-11-29.

Visa's Form 10-K for the fiscal year to September 2026 and its own history page; the Forms 10-K for 2025 of Mastercard,
American Express, PayPal, Block and Western Union, and Affirm's for the year to June 2026; the Federal Reserve's debit card
interchange statistics for 2024; the Banco Central do Brasil's annual report on its instant payment system for 2025; and
press reports of the National Payments Corporation of India's monthly and annual UPI statistics.  Series are the Filing
Room's SEC and FRED extracts and the tables in ``tables.py``.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (48,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
V = SEC + "1403161/000140316126000134/v-20260930.htm"
MA = SEC + "1141391/000114139126000013/ma-20251231.htm"
AXP = SEC + "4962/000000496226000080/axp-20251231.htm"
PYPL = SEC + "1633917/000163391726000024/pypl-20251231.htm"
XYZ = SEC + "1512673/000162828026012254/xyz-20251231.htm"
AFRM = SEC + "1820953/000162828026059279/afrm-20260630.htm"
WU = SEC + "1365135/000119312526061340/wu-20251231.htm"
FI = SEC + "798354/000079835426000009/fi-20251231.htm"
FED = "https://www.federalreserve.gov/paymentsystems/regii-average-interchange-fee.htm"
BCB = "https://www.bcb.gov.br/content/estabilidadefinanceira/relatorios_SPI/relatorio_anual_spi_2025.pdf"
VH = "https://corporate.visa.com/en/about-visa/our-history.html"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def vi(key, value, unit, definition, fact="FY2026 (to 2026-09-30)"):
    return r(key, value, unit, definition, "Visa, Form 10-K for the fiscal year to 30 September 2026", V, fact)


def fed(key, value, unit, definition):
    return r(key, value, unit, definition, "Federal Reserve Board, Average Debit Card Interchange Fee by Payment Card Network (Regulation II "
             "data), 2024", FED, "2024", kind="official")


def upi(key, value, unit, definition, url, fact, source="NPCI data as reported in the press"):
    return r(key, value, unit, definition, source, url, fact, kind="press",
             note="the National Payments Corporation of India's published statistics, as reported; NPCI's site serves them only through "
                  "its web application")


add(
    # Visa
    r("vh48.1958", 1958, "year", "'Our journey begins in 1958, the year that Bank of America launched the first consumer credit card program "
      "in the U.S.'; BankAmericard, 'the first card with a revolving credit feature'; in 1976 'BankAmericard becomes Visa'", "Visa, Our "
      "history", VH, "1958", kind="press", note="the company's own account of its origins"),
    r("vh48.1976", 1976, "year", "'BankAmericard becomes Visa' (1976)", "Visa, Our history", VH, "1976", kind="press",
      note="the company's own account of its origins"),
    vi("vi48.rev", 45.903, "US$ billion", "net revenue, fiscal 2026 ($40,000m in 2025; $35,926m in 2024)"),
    vi("vi48.opinc", 28.110, "US$ billion", "operating income, fiscal 2026 ($23,994m in 2025)"),
    vi("vi48.ni", 23.504, "US$ billion", "net income, fiscal 2026"),
    vi("vi48.service", 19.918, "US$ billion", "service revenue, fiscal 2026 (assessed mainly on payments volume)"),
    vi("vi48.dp", 23.374, "US$ billion", "data processing revenue, fiscal 2026"),
    vi("vi48.intl", 15.251, "US$ billion", "international transaction revenue, fiscal 2026"),
    vi("vi48.other", 5.677, "US$ billion", "other revenue, fiscal 2026"),
    vi("vi48.incent", 18.317, "US$ billion", "client incentives (paid to financial institutions, sellers and partners), fiscal 2026"),
    vi("vi48.staff", 34800, "people", "approximately 34,800 employees at 30 September 2026"),
    vi("vi48.capone", 1, "flag", "'Diners Club/Discover (owned by Capital One)' (competition)"),
    vi("vi48.durbin", 1, "flag", "'U.S. Federal Reserve regulations cap U.S. debit IRFs for large issuers'; the Fed is 'proposing further rate "
       "reductions with automatic biennial adjustments' (risk factors)"),
    vi("vi48.eu", 1, "flag", "'EU's Interchange Fee Regulation caps consumer credit and debit IRFs for transactions within the EEA' (risk factors)"),
    vi("vi48.ccca", 1, "flag", "'Congress has reintroduced the Credit Card Competition Act (CCCA), legislation requiring, among other things, "
       "large issuers to offer routing choices for credit transactions' (risk factors)"),

    # Mastercard, American Express
    r("ma48.rev", 32.791, "US$ billion", "net revenue, 2025", "Mastercard, Form 10-K for 2025", MA, "FY2025"),
    r("ma48.opinc", 18.897, "US$ billion", "operating income, 2025 (operating margin 57.6%)", "Mastercard, Form 10-K for 2025", MA, "FY2025"),
    r("ma48.margin", 57.6, "percent", "operating margin, 2025 (55.3% in 2024)", "Mastercard, Form 10-K for 2025", MA, "FY2025"),
    r("ax48.disc", 37.401, "US$ billion", "discount revenue (merchants' fees), 2025 ($35,192m in 2024)", "American Express, Form 10-K for 2025", AXP, "FY2025"),
    r("ax48.cardfees", 9.993, "US$ billion", "net card fees (annual membership fees), 2025", "American Express, Form 10-K for 2025", AXP, "FY2025"),
    r("ax48.nii", 17.364, "US$ billion", "net interest income, 2025", "American Express, Form 10-K for 2025", AXP, "FY2025"),
    r("ax48.rev", 72.229, "US$ billion", "total revenues net of interest expense, 2025", "American Express, Form 10-K for 2025", AXP, "FY2025"),
    r("ax48.rewards", 18.409, "US$ billion", "Card Member rewards expense, 2025 ($16,599m in 2024)", "American Express, Form 10-K for 2025", AXP, "FY2025"),
    r("ax48.services", 6.057, "US$ billion", "Card Member services expense, 2025 (lounges, travel and other benefits)", "American Express, Form 10-K "
      "for 2025", AXP, "FY2025"),

    # PayPal, Block, Affirm, Western Union
    r("pp48.tpv", 1.79, "US$ trillion", "total payment volume, 2025 (up 7%); 25.4 billion payment transactions; 439 million active accounts",
      "PayPal Holdings, Form 10-K for 2025", PYPL, "FY2025"),
    r("pp48.rev", 33.172, "US$ billion", "net revenues, 2025", "PayPal Holdings, Form 10-K for 2025", PYPL, "FY2025"),
    r("pp48.opinc", 6.065, "US$ billion", "operating income, 2025", "PayPal Holdings, Form 10-K for 2025", PYPL, "FY2025"),
    r("pp48.txexp", 0.89, "percent", "transaction expense rate, 2025: costs paid to card networks, banks and others, over total payment volume "
      "(0.93% in 2024)", "PayPal Holdings, Form 10-K for 2025", PYPL, "FY2025"),
    r("bk48.gpv", 250, "US$ billion", "Square gross payment volume, 2025: 5.9 billion sales transactions", "Block, Form 10-K for 2025", XYZ, "FY2025"),
    r("bk48.txns", 5.9, "billion", "Square sales transactions, 2025", "Block, Form 10-K for 2025", XYZ, "FY2025"),
    r("bk48.btc", 8.503, "US$ billion", "bitcoin ecosystem revenue, 2025 (bitcoin ecosystem costs $8,084m)", "Block, Form 10-K for 2025", XYZ, "FY2025"),
    r("bk48.commerce", 11.514, "US$ billion", "commerce enablement revenue, 2025", "Block, Form 10-K for 2025", XYZ, "FY2025"),
    r("bk48.fin", 4.177, "US$ billion", "financial solutions revenue, 2025", "Block, Form 10-K for 2025", XYZ, "FY2025"),
    r("bk48.gp", 10.360, "US$ billion", "gross profit, 2025 (total net revenue $24,194m)", "Block, Form 10-K for 2025", XYZ, "FY2025"),
    r("fi48.clover", 1, "flag", "Fiserv provides 'card issuer processing and network services; payments; e-commerce; merchant acquiring and "
      "processing; and the Clover cloud-based point-of-sale (POS) and business management platform'", "Fiserv, Form 10-K for 2025", FI, "FY2025"),
    r("af48.gmv", 50.2, "US$ billion", "gross merchandise volume, fiscal year to 30 June 2026 ($36.7bn a year earlier; $26.6bn two years earlier)",
      "Affirm Holdings, Form 10-K for the fiscal year to 30 June 2026", AFRM, "FY2026 (to 2026-06-30)"),
    r("af48.gmv25", 36.7, "US$ billion", "gross merchandise volume, fiscal year to 30 June 2025", "Affirm Holdings, Form 10-K for the "
      "fiscal year to 30 June 2026", AFRM, "FY2025 (to 2025-06-30)"),
    r("af48.gmv24", 26.6, "US$ billion", "gross merchandise volume, fiscal year to 30 June 2024", "Affirm Holdings, Form 10-K for the "
      "fiscal year to 30 June 2026", AFRM, "FY2024 (to 2024-06-30)"),
    r("af48.rev", 4.261, "US$ billion", "total revenue, net, fiscal year to 30 June 2026", "Affirm Holdings, Form 10-K for the fiscal year to 30 "
      "June 2026", AFRM, "FY2026 (to 2026-06-30)"),
    r("af48.merch", 1.15, "US$ billion", "merchant network revenue, fiscal year to 30 June 2026 (card network revenue $294m)",
      "Affirm Holdings, Form 10-K for the fiscal year to 30 June 2026", AFRM, "FY2026 (to 2026-06-30)"),
    r("af48.interest", 2.047, "US$ billion", "interest income, fiscal year to 30 June 2026",
      "Affirm Holdings, Form 10-K for the fiscal year to 30 June 2026", AFRM, "FY2026 (to 2026-06-30)"),
    r("af48.gain", 0.597, "US$ billion", "gain on sales of loans, fiscal year to 30 June 2026 (servicing income $173m)",
      "Affirm Holdings, Form 10-K for the fiscal year to 30 June 2026", AFRM, "FY2026 (to 2026-06-30)"),
    r("af48.prov", 0.797, "US$ billion", "provision for credit losses, fiscal year to 30 June 2026",
      "Affirm Holdings, Form 10-K for the fiscal year to 30 June 2026", AFRM, "FY2026 (to 2026-06-30)"),
    r("af48.funding", 0.454, "US$ billion", "funding costs, fiscal year to 30 June 2026",
      "Affirm Holdings, Form 10-K for the fiscal year to 30 June 2026", AFRM, "FY2026 (to 2026-06-30)"),
    r("af48.users", 27.782, "million", "active consumers at 30 June 2026 (23.0 million a year earlier); 7.0 transactions per active consumer",
      "Affirm Holdings, Form 10-K for the fiscal year to 30 June 2026", AFRM, "FY2026 (to 2026-06-30)"),
    r("wu48.principal", 107.4, "US$ billion", "cross-border principal consumers transferred, 2025 ($102.9bn in 2024)", "The Western Union "
      "Company, Form 10-K for 2025", WU, "FY2025"),
    r("wu48.cmt", 3.5074, "US$ billion", "Consumer Money Transfer segment revenues, 2025", "The Western Union Company, Form 10-K for 2025", WU, "FY2025"),
    r("wu48.rev", 4.0507, "US$ billion", "total revenues, 2025 (operating income $757.3m)", "The Western Union Company, Form 10-K for 2025", WU, "FY2025"),

    # the Federal Reserve: debit interchange, 2024
    fed("fd48.exempt", 0.51, "US$", "average interchange fee per debit transaction, issuers exempt from the cap (under $10bn of assets), all "
        "networks, 2024: 1.21% of an average $42.27"),
    fed("fd48.exempt_pct", 1.21, "percent", "exempt issuers' interchange as a share of the average debit transaction, 2024"),
    fed("fd48.covered", 0.23, "US$", "average interchange fee per debit transaction, issuers covered by the cap, all networks, 2024: 0.47% "
        "of an average $48.95"),
    fed("fd48.covered_pct", 0.47, "percent", "covered issuers' interchange as a share of the average debit transaction, 2024"),
    fed("fd48.covered_share", 60.7, "percent", "covered issuers' share of the number of debit transactions, 2024"),

    # instant payments
    r("bc48.dec21", 1.22, "billion", "interbank Pix payments settled by the SPI in December 2021", "Banco Central do Brasil, Relatório Anual do SPI "
      "2025", BCB, "2021-12", kind="official"),
    r("bc48.dec25", 7.10, "billion", "interbank Pix payments settled by the SPI in December 2025 (up about 24% on December 2024)", "Banco Central "
      "do Brasil, Relatório Anual do SPI 2025", BCB, "2025-12", kind="official"),
    r("bc48.value25", 29.61, "R$ trillion", "value settled by the SPI in 2025 (R$80.33 trillion since its launch)", "Banco Central do Brasil, "
      "Relatório Anual do SPI 2025", BCB, "FY2025", kind="official"),
    upi("up48.oct26", 25.47, "billion", "UPI transactions in October 2026 (24.07 billion in September), worth Rs 31.53 lakh crore; about 822 "
        "million a day", "https://inc42.com/buzz/upi-transactions-rise-5-8-mom-to-record-25-47-bn-in-october/", "2026-10"),
    upi("up48.fy23", 84, "billion", "UPI transactions, fiscal year 2022-23", "https://business-standard.com/finance/news/upi-transactions-cross-100-"
        "billion-mark-in-fy24-clock-131-billion-124040100655_1.html", "FY2022-23"),
    upi("up48.fy24", 131, "billion", "UPI transactions, fiscal year 2023-24", "https://business-standard.com/finance/news/upi-transactions-cross-100-"
        "billion-mark-in-fy24-clock-131-billion-124040100655_1.html", "FY2023-24"),
    upi("up48.fy25", 185.8, "billion", "UPI transactions, fiscal year 2024-25 (the RBI's annual report, as reported)",
        "https://www.business-standard.com/finance/news/upi-s-contribution-to-payments-ecosystem-volume-grows-to-83-4-in-fy25-125052900871_1.html",
        "FY2024-25"),
    upi("up48.fy26", 241.6, "billion", "UPI transactions, fiscal year 2025-26 ('over 24,162 crore', the Ministry of Finance, as reported)",
        "https://www.freepressjournal.in/business/upi-transaction-volume-rises-nearly-13000-fold-in-a-decade-to-over-24162-crore-govt", "FY2025-26"),
    Row("up48.target", 50, "percent a year", "Payments Vision 2025 (June 2022), one of its ten expected outcomes: 'UPI to register average "
        "annualised growth of 50% and IMPS / NEFT at 20%' (vision period to December 2025)", "Reserve Bank of India, Payments Vision 2025",
        "https://www.rbi.org.in/Scripts/PublicationVisionDocuments.aspx?Id=1202", "2022-06", "2026-12-03", "official", parts=P),
    upi("up48.mdr", 1, "flag", "a merchant discount rate on select UPI transactions was due from 15 October 2026 and deferred until after Diwali",
        "https://www.freepressjournal.in/business/upi-transactions-fall-18-in-september-to-2407-billion-ahead-of-october-15-mdr-rollout", "2026-10"),

    # the Works
    wk("wk48.acquirer", 0.30, "percent", "the merchant's bank's (acquirer's) margin, a share of each card purchase", 0.10, 0.80),
    wk("wk48.network", 0.15, "percent", "the network's fees, a share of each card purchase", 0.05, 0.30),
    wk("wk48.issuer_cost", 0.60, "percent", "the issuer's costs of running cards, a share of purchases; interchange above it can pay rewards", 0.2, 1.2),
    wk("wk48.m0", 2.5, "percent", "the merchant fee at which half of merchants accept cards", 1.0, 4.0),
    wk("wk48.u0", 30, "percent", "share of spending people put on cards where accepted, with no rewards", 10, 60),
    wk("wk48.u1", 4, "points per 0.1 point", "extra share of spending on cards for each 0.1 point of rewards", 1, 10),
)


# Primary sources added 2026-12-03: the RBI's own count of UPI, and the landscape outside America (the leaders' own reports
# and the People's Bank of China's payment statistics).  Dollar conversions use the 2025 average rates in rows_p46 (fx46.*).
C2 = "2026-12-03"
RBI_PSR = "https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=23813"
ADYEN = "https://www.adyen.com/press-and-media/adyen-publishes-h2-2025-financial-results-3pgu2"
PAYPAY = "https://www.sec.gov/Archives/edgar/data/2080845/000119312526289382/payp-20260331.htm"
PAYTM = "https://paytm.com/document/ir/financial-results/fy2025-26/Paytm_Earning-Release-Q4-FY-2026.pdf"
PBOC = "https://www.pbc.gov.cn/en/3688241/3688663/3688681/5638391/2026030411230367263/2026030411225362669.pdf"


def w(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C2, kind, note=note, parts=P)


def rbi(key, value, unit, definition, fact):
    return w(key, value, unit, definition, "Reserve Bank of India, Payment System Report, December 2025 (published May 2026), "
             "paragraph 2.20", RBI_PSR, fact, kind="official")


add(
    rbi("rbi48.cy21", 38.73, "billion", "UPI transactions in calendar 2021 (3,873 crore; value Rs 72 lakh crore)", "CY2021"),
    rbi("rbi48.cy22", 74.04, "billion", "UPI transactions in calendar 2022 (Annex table: H1 3,194.39 crore plus H2 4,209.58 crore)", "CY2022"),
    rbi("rbi48.cy23", 117.61, "billion", "UPI transactions in calendar 2023 (Annex table: H1 5,183.85 crore plus H2 6,577.03 crore)", "CY2023"),
    rbi("rbi48.cy24", 172.21, "billion", "UPI transactions in calendar 2024 (Annex table: H1 7,897.07 crore plus H2 9,323.73 crore)", "CY2024"),
    rbi("rbi48.cy25", 228.28, "billion", "UPI transactions in calendar 2025 (22,828 crore; value Rs 300 lakh crore; average ticket Rs 1,313)",
        "CY2025"),
    rbi("rbi48.cagr", 55.8, "percent a year", "compound annual growth of UPI transactions by volume, calendar 2021 to 2025 (43% by value)",
        "CY2021-CY2025"),
    w("rbi48.sep26", 24.07, "billion", "UPI transactions in September 2026 (240,683.80 lakh; 245,089.58 lakh in August 2026)",
      "Reserve Bank of India, Payment System Indicators, September 2026 (data provisional)",
      "https://rbi.org.in/Scripts/PSIUserView.aspx?Id=64", "2026-09", kind="official"),
    w("rbi48.sep25", 19.63, "billion", "UPI transactions in September 2025 (196,334.33 lakh), the comparison month in the same release",
      "Reserve Bank of India, Payment System Indicators, September 2026", "https://rbi.org.in/Scripts/PSIUserView.aspx?Id=64", "2025-09",
      kind="official"),
    w("rbi48.fy26", 241.62, "billion", "UPI transactions in fiscal 2025-26, April 2025 to March 2026 (2,416,168.86 lakh)",
      "Reserve Bank of India, Payment System Indicators, September 2026", "https://rbi.org.in/Scripts/PSIUserView.aspx?Id=64",
      "FY2025-26", kind="official"),
    w("ady48.rev", 2364.2, "EUR million", "Adyen net revenue, 2025 (up 18%, 21% at constant currency)", "Adyen, H2 2025 financial results "
      "(press release and shareholder letter)", ADYEN, "FY2025"),
    w("ady48.ebitda", 1245.7, "EUR million", "Adyen EBITDA, 2025: a 53% margin (50% in 2024)", "Adyen, H2 2025 financial results", ADYEN,
      "FY2025"),
    w("ady48.vol", 1394.3, "EUR billion", "Adyen processed volume, 2025 (point-of-sale EUR 311bn)", "Adyen, H2 2025 financial results", ADYEN,
      "FY2025"),
    w("ppy48.rev", 380662, "JPY million", "PayPay total revenue, year to 31 March 2026 (JPY 299,078m a year earlier; 61.5% from payment "
      "settlement services)", "PayPay Corporation, Form 20-F for the year to 31 March 2026", PAYPAY, "FY2026 (to 2026-03-31)"),
    w("ppy48.op", 80082, "JPY million", "PayPay operating profit, year to 31 March 2026", "PayPay Corporation, Form 20-F for the year to 31 "
      "March 2026", PAYPAY, "FY2026 (to 2026-03-31)"),
    w("ppy48.users", 73, "million", "PayPay registered users, 31 March 2026, 'accounting for 78% of smartphone users in Japan'; listed on the "
      "Nasdaq Global Select Market on 12 March 2026", "PayPay Corporation, Form 20-F for the year to 31 March 2026", PAYPAY, "2026-03-31"),
    w("ptm48.rev", 8437, "INR crore", "One 97 Communications (Paytm) revenue from operations, year to 31 March 2026 (up 22%)", "One 97 "
      "Communications, Q4 FY2026 earnings release", PAYTM, "FY2026 (to 2026-03-31)"),
    w("ptm48.ebitda", 502, "INR crore", "Paytm EBITDA, year to 31 March 2026: a 6% margin (a loss of INR 1,506 crore a year earlier); "
      "profit after tax INR 552 crore, its first full year of profit", "One 97 Communications, Q4 FY2026 earnings release", PAYTM,
      "FY2026 (to 2026-03-31)"),
    w("ptm48.pat", 552, "INR crore", "Paytm profit after tax, year to 31 March 2026: 'first full year of profit'", "One 97 Communications, "
      "Q4 FY2026 earnings release", PAYTM, "FY2026 (to 2026-03-31)"),
    w("pbc48.nb_n", 1325.445, "billion", "online payment transactions processed by non-bank payment institutions in China, 2025",
      "People's Bank of China, Payment System Report (2025)", PBOC, "FY2025", kind="official"),
    w("pbc48.nb_val", 337.81, "CNY trillion", "value of those online payments, 2025", "People's Bank of China, Payment System Report (2025)",
      PBOC, "FY2025", kind="official"),
    w("pbc48.unionpay", 380.38, "billion", "transactions processed by the UnionPay interbank payment system, 2025 (RMB 279.41 trillion)",
      "People's Bank of China, Payment System Report (2025)", PBOC, "FY2025", kind="official"),
    w("pbc48.cards", 10.217, "billion", "bank cards in issue in China, end of 2025 (9.521 billion debit; 696 million credit and "
      "debit-credit)", "People's Bank of China, Payment System Report (2025)", PBOC, "2025-12-31", kind="official"),
)
