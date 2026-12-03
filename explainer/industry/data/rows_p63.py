"""Register rows for Part 63, *Due Diligence*.  Checked 2026-12-02.

HP's offer for Autonomy (exhibit 99.1 to its Form 8-K of 19 August 2011), its Form 8-K of 20 November 2012 and Form
10-K for fiscal 2012; the High Court's liability judgment in ACL Netherlands BV v Lynch, [2022] EWHC 1178 (Ch);
Hewlett Packard Enterprise's Form 10-K for fiscal 2025; Caterpillar's Form 8-K of 18 January 2013 and its press release;
Microsoft's Form 8-K of 2 July 2012 and its press release; the abstract of Moeller, Schlingemann and Stulz (2005);
Henry Schein's Form 10-K for 2025 and Patterson Companies' Form 10-K for fiscal 2024; and the Works' diligence, whose
target is invented and whose figures are this series' assumptions.  America's dental and health offices are the Filing
Room's ``census_dental`` (SUSB 2022) and their revenue ``fred_diligence``.
"""

from explainer.industry.register import Row, add

C = "2026-12-02"
P = (63,)
EDGAR = "https://www.sec.gov/Archives/edgar/data/"
HPO = EDGAR + "47217/000110465911047805/a11-24706_1ex99d1.htm"
HPO_S = "HP, announcement of a recommended cash offer for Autonomy, 18 August 2011 (exhibit 99.1 to Form 8-K)"
HPN = EDGAR + "47217/000004721712000033/ex99-1_112012.htm"
HPN_S = "HP, fourth-quarter fiscal 2012 results, 20 November 2012 (exhibit 99.1 to Form 8-K)"
HPK = EDGAR + "47217/000104746912011417/a2211959z10-k.htm"
HPK_S = "Hewlett-Packard, Form 10-K for fiscal 2012"
ACL = "https://caselaw.nationalarchives.gov.uk/ewhc/ch/2022/1178"
ACL_S = "ACL Netherlands BV v Lynch [2022] EWHC 1178 (Ch), judgment of Hildyard J, 17 May 2022"
HPE = EDGAR + "1645590/000164559025000130/hpe-20251031.htm"
HPE_S = "Hewlett Packard Enterprise, Form 10-K for fiscal 2025 (Autonomy-related legal proceedings)"
CAT = EDGAR + "18230/000001823013000041/pressrelease_ex9911.htm"
CAT_S = "Caterpillar, press release of 18 January 2013 (exhibit 99.1 to Form 8-K)"
MSF = EDGAR + "789019/000119312512292236/d376152dex991.htm"
MSF_S = "Microsoft, press release of 2 July 2012 (exhibit 99.1 to Form 8-K)"
MSS = "https://ideas.repec.org/a/bla/jfinan/v60y2005i2p757-782.html"
MSS_S = "Moeller, Schlingemann and Stulz, 'Wealth Destruction on a Massive Scale?', Journal of Finance (2005), abstract"
HS = EDGAR + "1000228/000100022826000013/hsic-20251227.htm"
HS_S = "Henry Schein, Form 10-K for 2025"
PD = EDGAR + "891024/000089102424000008/pdco-20240427.htm"
PD_S = "Patterson Companies, Form 10-K for fiscal 2024"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption (an invented target)", "", "", kind="assumption",
             lo=lo, hi=hi)


add(
    # HP and Autonomy
    r("hp63.offer", 25.50, "pounds a share", "HP's cash offer for Autonomy", HPO_S, HPO, "2011-08-18"),
    r("hp63.premium", 64, "percent", "the offer's premium to Autonomy's closing price of £15.58 on 17 August 2011", HPO_S,
      HPO, "2011-08-17"),
    r("hp63.equity", 7.091, "billion pounds", "the offer valued Autonomy's fully diluted share capital at about £7,091 "
      "million", HPO_S, HPO, "2011-08-18"),
    r("aut63.rev10", 870, "million dollars", "Autonomy's reported revenue in 2010, 'with adjusted operating margin of 43 "
      "per cent'", HPO_S, HPO, "2010"),
    r("aut63.gm10", 87, "percent", "'a consistent track record of double-digit revenue growth, with 87 per cent gross "
      "margins and 43 per cent operating margins in calendar year 2010'", HPO_S, HPO, "2010"),
    r("aut63.om10", 43, "percent", "Autonomy's adjusted operating margin in 2010, as HP's announcement put it", HPO_S, HPO,
      "2010"),
    r("hp63.consideration", 11.0, "billion dollars", "the total fair value of purchase consideration for Autonomy", HPK_S,
      HPK, "2011-10"),
    r("hp63.impairment", 8.8, "billion dollars", "goodwill and intangible impairment in the fourth quarter of fiscal 2012; "
      "'The majority of this impairment charge is linked to serious accounting improprieties, disclosure failures and "
      "outright misrepresentations at Autonomy Corporation plc that occurred prior to HP's acquisition'", HPN_S, HPN,
      "2012-11-20"),
    r("acl63.hardware", 200, "million dollars", "'pure' hardware bought and resold by Autonomy, 'usually at a loss', over "
      "the Relevant Period (2009 to mid-2011), 'some 11% of total reported revenues', while it presented itself as a "
      "'pure software company'", ACL_S, ACL, "2011", kind="official"),
    r("acl63.hw2010", 105, "million dollars", "pure hardware revenue in 2010 alone", ACL_S, ACL, "2010", kind="official"),
    r("acl63.share", 11, "percent", "pure hardware's share of Autonomy's total reported revenues over the Relevant Period",
      ACL_S, ACL, "2011", kind="official"),
    r("acl63.year", 2022, "year", "the liability judgment of 17 May 2022: 'the Claimants have substantially succeeded in "
      "their claims'", ACL_S, ACL, "2022-05-17", kind="official"),
    r("hpe63.quantum", 740, "million pounds", "the High Court's ruling on damages of 22 July 2025: the Lynch estate owed "
      "£740 million", HPE_S, HPE, "2025-07-22"),
    r("hpe63.sought", 4, "billion dollars", "the losses the claimants sought at the damages trial of February 2024", HPE_S,
      HPE, "2024-02"),
    r("hpe63.total", 1.786, "billion dollars", "the total the claimants are seeking from the Lynch estate, with costs and "
      "interest; HP and HPE share any recovery equally", HPE_S, HPE, "2025-10-31"),
    # Caterpillar and Siwei
    r("cat63.impairment", 580, "million dollars", "Caterpillar's goodwill impairment for ERA Mining Machinery and Siwei, "
      "after 'deliberate, multi-year, coordinated accounting misconduct'", CAT_S, CAT, "2013-01-18"),
    r("cat63.count", 2012, "year", "the misconduct surfaced when 'discrepancies were identified in November 2012 between "
      "the inventory recorded in Siwei's accounting records and the company's actual physical inventory', found by 'a "
      "physical inventory count conducted at Siwei as part of Caterpillar's integration process'", CAT_S, CAT, "2012-11"),
    # Microsoft and aQuantive
    r("msft63.price", 6.3, "billion dollars", "Microsoft's all-cash acquisition of aQuantive, completed 13 August 2007, "
      "'valued at just over $6.3 billion'", MSF_S, MSF, "2007-08-13"),
    r("msft63.impairment", 6.2, "billion dollars", "goodwill impairment in the Online Services Division, 'substantially "
      "the result of the 2007 acquisition of aQuantive', which 'did not accelerate growth to the degree anticipated'",
      MSF_S, MSF, "2012-07-02"),
    # acquirers' returns
    r("mss63.loss", 240, "billion dollars", "'Acquiring-firm shareholders lost 12 cents around acquisition announcements "
      "per dollar spent on acquisitions for a total loss of $240 billion from 1998 through 2001'", MSS_S, MSS,
      "1998-2001", kind="study"),
    r("mss63.cents", 12, "cents per dollar", "loss per dollar spent, 1998-2001", MSS_S, MSS, "1998-2001", kind="study"),
    r("mss63.cents80", 1.6, "cents per dollar", "loss per dollar spent in the 1980s ($7 billion in all)", MSS_S, MSS,
      "1980-1989", kind="study"),
    # the real dental software market's incumbents
    r("hs63.users", 95000, "practices", "Henry Schein's practice-management 'active user base of approximately 95,000 "
      "practices' (Dentrix and others), at 27 December 2025", HS_S, HS, "2025-12-27"),
    r("pd63.change", 2024, "year", "the February 2024 cyberattack on Change Healthcare, 'the largest clearinghouse for "
      "medical claims in the U.S.', a 'vendor partner' whose outage left 'many dental practices being unable to process "
      "insurance claims', 'negatively impacted our business in the fourth quarter of fiscal 2024, and has generated "
      "litigation'", PD_S, PD, "2024-02"),

    # the Works' target and deal (an invented company)
    wk("wk63.ask", 16, "times adjusted EBITDA", "the seller's asking multiple", 12, 20),
    wk("wk63.leverage", 6.0, "times adjusted EBITDA", "debt at the start, as lenders size it", 5.0, 7.0),
    wk("wk63.rate", 9, "percent", "interest on the debt", 7, 11),
    wk("wk63.exit", 14, "times adjusted EBITDA", "the price at which the buyer sells after five years", 10, 16),
    wk("wk63.hurdle", 20, "percent", "the equity's required return", 15, 25),
    wk("wk63.covenant", 7.0, "times adjusted EBITDA", "the most debt the loan allows", 6.5, 8.0),
    wk("wk63.spend", 6.0, "thousand dollars a year", "what a dental office spends on practice-management software", 4.0,
       9.0),
    wk("wk63.list", 12.0, "thousand dollars a year", "the deck's price per office for its market size", 10.0, 15.0),
    wk("wk63.dso", 20, "million dollars", "the target's revenue from one dental service organization in 2025", 15, 25),
    wk("wk63.retain_new", 78, "percent", "the 2025 cohort's first-year retention", 70, 85),
    wk("wk63.retain_old", 92, "percent", "the 2021 cohort's first-year retention", 88, 95),
    wk("wk63.call", 90, "percent", "this series' probability that The Home Depot records no goodwill impairment in its "
       "10-K for fiscal 2026", 80, 95),
    wk("wk63.capitalized", 60, "percent", "the share of development spending capitalized", 40, 70),
)
