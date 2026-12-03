"""Register rows for Part 51, *Health Insurance and the Drug Channel*.  Checked 2026-12-01.

The 2025 Forms 10-K of UnitedHealth, CVS Health, Cigna, Elevance, Humana, Centene, Molina and Eli Lilly, CVS's for 2021 and
Walgreens' for fiscal 2024 with its 8-K of August 2025; the Senate Finance Committee's 2021 staff report on insulin; the
FTC's two interim staff reports on pharmacy benefit managers (July 2024, January 2025); KFF's 2025 Employer Health Benefits
Survey; MedPAC's March 2026 chapters on Medicare Advantage and Part D; CMS's 2026 open enrollment report and its Office of
the Actuary's April 2010 memorandum on the Affordable Care Act; and the loss-ratio rules in the Code of Federal
Regulations.  Series are the Filing Room's CMS, SEC and World Bank extracts.
"""

from explainer.industry.register import Row, add

C = "2026-12-01"
P = (51,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
UNH = SEC + "731766/000073176626000062/unh-20251231.htm"
CVS = SEC + "64803/000006480326000010/cvs-20251231.htm"
CVS21 = SEC + "64803/000006480322000008/cvs-20211231.htm"
CI = SEC + "1739940/000173994026000006/ci-20251231.htm"
ELV = SEC + "1156039/000115603926000013/elv-20251231.htm"
HUM = SEC + "49071/000004907126000009/hum-20251231.htm"
CNC = SEC + "1071739/000107173926000049/cnc-20251231.htm"
MOH = SEC + "1179929/000117992926000005/moh-20251231.htm"
LLY = SEC + "59478/000005947826000013/lly-20251231.htm"
WBA = SEC + "1618921/000161892124000084/wba-20240831.htm"
WBA8K = SEC + "1618921/000119312525190603/d87240d8k.htm"
SFC = "https://www.finance.senate.gov/imo/media/doc/Grassley-Wyden%20Insulin%20Report%20(FINAL%201).pdf"
SFC_S = ("Senate Finance Committee, staff report, 'Insulin: Examining the Factors Driving the Rising Cost of a Century Old "
         "Drug' (January 2021)")
FTC1 = "https://www.ftc.gov/system/files/ftc_gov/pdf/pharmacy-benefit-managers-staff-report.pdf"
FTC1_S = "FTC, 'Pharmacy Benefit Managers: The Powerful Middlemen Inflating Drug Costs and Squeezing Main Street Pharmacies', interim staff report (July 2024)"
FTC2 = "https://www.ftc.gov/system/files/ftc_gov/pdf/PBM-6b-Second-Interim-Staff-Report.pdf"
FTC2_S = "FTC, 'Specialty Generic Drugs: A Growing Profit Center for Vertically Integrated Pharmacy Benefit Managers', second interim staff report (January 2025)"
KFF = "https://www.kff.org/health-costs/2025-employer-health-benefits-survey/"
KFF_S = "KFF, 2025 Employer Health Benefits Survey, summary of findings"
MA = "https://www.medpac.gov/wp-content/uploads/2026/03/Mar26_Ch12_MedPAC_Report_To_Congress_SEC.pdf"
MA_S = "MedPAC, Report to the Congress: Medicare Payment Policy, March 2026, chapter 12 (the Medicare Advantage program)"
PD = "https://www.medpac.gov/wp-content/uploads/2026/03/Mar26_Ch13_MedPAC_Report_To_Congress_SEC.pdf"
PD_S = "MedPAC, Report to the Congress: Medicare Payment Policy, March 2026, chapter 13 (Part D)"
OEP = "https://www.cms.gov/files/document/health-insurance-exchanges-2026-open-enrollment-report.pdf"
OEP_S = "CMS, Health Insurance Exchanges 2026 Open Enrollment Report"
OACT = "https://www.cms.gov/Research-Statistics-Data-and-Systems/Research/ActuarialStudies/downloads/PPACA_2010-04-22.pdf"
OACT_S = ("CMS Office of the Actuary (Richard S. Foster), 'Estimated Financial Effects of the Patient Protection and Affordable "
          "Care Act, as Amended' (22 April 2010)")
MLR = "https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-B/part-158/subpart-B/section-158.210"
MLR_MA = "https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-B/part-422/subpart-X/section-422.2410"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def k10(key, value, unit, definition, who, url, fact="FY2025"):
    return r(key, value, unit, definition, f"{who}, Form 10-K for 2025", url, fact)


def sfc(key, value, unit, definition, fact):
    return r(key, value, unit, definition, SFC_S, SFC, fact, kind="official")


def ftc(key, value, unit, definition, second=False, fact="2023"):
    return r(key, value, unit, definition, FTC2_S if second else FTC1_S, FTC2 if second else FTC1, fact, kind="official")


def kff(key, value, unit, definition):
    return r(key, value, unit, definition, KFF_S, KFF, "2025", kind="study", note="a survey of employers by a health policy foundation")


def medpac(key, value, unit, definition, fact="2025", part_d=False):
    return r(key, value, unit, definition, PD_S if part_d else MA_S, PD if part_d else MA, fact, kind="official")


def oep(key, value, unit, definition, fact="2026 OEP"):
    return r(key, value, unit, definition, OEP_S, OEP, fact, kind="official")


def oact(key, value, unit, definition):
    return r(key, value, unit, definition, OACT_S, OACT, "2019 projection", kind="official")


add(
    # the hook: insulin, list against net
    sfc("sf51.pen15", 28, "US$ per pen", "Eli Lilly's average net price for a Humalog KwikPen in 2015, as it reported to the Committee", "2015"),
    sfc("sf51.pen18", 24, "US$ per pen", "Lilly's average net price for a Humalog KwikPen in 2018, 'despite the WAC price nearly doubling "
        "during that same period'", "2018"),
    sfc("sf51.wac13", 323.95, "US$", "list price (WAC) of Lilly's Humalog 50-50 KwikPen in 2013", "2013"),
    sfc("sf51.wac17", 530.40, "US$", "list price (WAC) of Lilly's Humalog 50-50 KwikPen in 2017, about 64% more than in 2013", "2017"),
    sfc("sf51.lantus14", 303, "US$", "list price of Sanofi's Lantus SoloStar pens in January 2014", "2014-01"),
    sfc("sf51.lantus19", 404, "US$", "list price of Lantus SoloStar pens in January 2019 (approximately)", "2019-01"),
    sfc("sf51.lantus_net05", 46.92, "US$", "Sanofi's average Lantus net price in 2005 (internal presentation)", "2005"),
    sfc("sf51.lantus_net16", 87.48, "US$", "Sanofi's average Lantus net price in 2016, $32 lower than in 2014", "2016"),
    sfc("sf51.partd", 78.4, "US$ billion", "Medicare Part D spending on insulin before rebates, 2010-2018", "2010-2018"),
    k10("ly51.rev", 65.179, "US$ billion", "Eli Lilly's revenue, 2025", "Eli Lilly", LLY),
    k10("ly51.us", 43.481, "US$ billion", "Lilly's revenue in the United States, 2025", "Eli Lilly", LLY),
    k10("ly51.rebates", 62.135, "US$ billion", "reductions of net sales for sales rebates, discounts and returns (managed care, Medicare, "
        "Medicaid, chargebacks and patient assistance), 2025", "Eli Lilly", LLY),
    k10("ly51.rebates24", 41.452, "US$ billion", "the same reductions of net sales, 2024", "Eli Lilly", LLY, "FY2024"),

    # the loss-ratio rules
    r("law51.large", 85, "percent", "minimum medical loss ratio in the large group market; below it the insurer rebates enrollees",
      "45 CFR 158.210 (Code of Federal Regulations, via eCFR)", MLR, "current", kind="official"),
    r("law51.small", 80, "percent", "minimum medical loss ratio in the small group and individual markets", "45 CFR 158.210 (via eCFR)",
      MLR, "current", kind="official"),
    r("law51.ma", 85, "percent", "minimum medical loss ratio of a Medicare Advantage contract; below it the organization remits the "
      "difference to CMS", "42 CFR 422.2410 (via eCFR)", MLR_MA, "current", kind="official"),

    # UnitedHealth
    k10("uh51.rev", 447.567, "US$ billion", "UnitedHealth Group's consolidated revenues, 2025", "UnitedHealth Group", UNH),
    k10("uh51.mcr", 89.1, "percent", "medical care ratio (medical costs over premium revenue), 2025", "UnitedHealth Group", UNH),
    k10("uh51.mcr24", 85.5, "percent", "medical care ratio, 2024", "UnitedHealth Group", UNH, "FY2024"),
    k10("uh51.mcr23", 83.2, "percent", "medical care ratio, 2023", "UnitedHealth Group", UNH, "FY2023"),
    k10("uh51.ops", 18.964, "US$ billion", "consolidated earnings from operations, 2025", "UnitedHealth Group", UNH),
    k10("uh51.ops24", 32.287, "US$ billion", "consolidated earnings from operations, 2024", "UnitedHealth Group", UNH, "FY2024"),
    k10("uh51.uhc_rev", 344.903, "US$ billion", "UnitedHealthcare's revenues, 2025", "UnitedHealth Group", UNH),
    k10("uh51.uhc_ops", 9.425, "US$ billion", "UnitedHealthcare's earnings from operations, 2025 (15.584 in 2024)", "UnitedHealth Group", UNH),
    k10("uh51.uhc_ops24", 15.584, "US$ billion", "UnitedHealthcare's earnings from operations, 2024", "UnitedHealth Group", UNH, "FY2024"),
    k10("uh51.rx_ops24", 5.836, "US$ billion", "Optum Rx's earnings from operations, 2024", "UnitedHealth Group", UNH, "FY2024"),
    k10("uh51.health_ops24", 7.770, "US$ billion", "Optum Health's earnings from operations, 2024", "UnitedHealth Group", UNH, "FY2024"),
    k10("uh51.health_rev", 101.957, "US$ billion", "Optum Health's revenues, 2025", "UnitedHealth Group", UNH),
    k10("uh51.health_ops", -0.278, "US$ billion", "Optum Health's earnings from operations, 2025 (7.770 in 2024)", "UnitedHealth Group", UNH),
    k10("uh51.insight_rev", 19.417, "US$ billion", "Optum Insight's revenues, 2025", "UnitedHealth Group", UNH),
    k10("uh51.rx_rev", 154.726, "US$ billion", "Optum Rx's revenues, 2025", "UnitedHealth Group", UNH),
    k10("uh51.rx_ops", 7.193, "US$ billion", "Optum Rx's earnings from operations, 2025", "UnitedHealth Group", UNH),
    k10("uh51.elim", 167.956, "US$ billion", "eliminations of revenue between UnitedHealth's own businesses, 2025", "UnitedHealth Group", UNH),
    k10("uh51.optum_elim", 5.480, "US$ billion", "eliminations of revenue between Optum's own businesses, 2025", "UnitedHealth Group", UNH),
    k10("uh51.scripts", 1659, "million", "adjusted scripts fulfilled by Optum Rx, 2025 (1,623 million in 2024)", "UnitedHealth Group", UNH),
    k10("uh51.risk", 8.165, "million", "people served by UnitedHealthcare in risk-based commercial plans, December 2025", "UnitedHealth Group", UNH),
    k10("uh51.fee", 21.485, "million", "people served in fee-based commercial plans (employers who carry the risk themselves)",
        "UnitedHealth Group", UNH),
    k10("uh51.ma", 8.445, "million", "people served in Medicare Advantage", "UnitedHealth Group", UNH),
    k10("uh51.medicaid", 7.380, "million", "people served in Medicaid", "UnitedHealth Group", UNH),
    k10("uh51.medsupp", 4.285, "million", "people served in Medicare Supplement", "UnitedHealth Group", UNH),
    k10("uh51.members", 49.760, "million", "people served by UnitedHealthcare, medical, December 2025", "UnitedHealth Group", UNH),

    # CVS Health
    k10("cv51.hcb", 143.354, "US$ billion", "Health Care Benefits (Aetna) revenues, 2025", "CVS Health", CVS),
    k10("cv51.hcb_aoi", 2.939, "US$ billion", "Health Care Benefits adjusted operating income, 2025 (0.307 in 2024)", "CVS Health", CVS),
    k10("cv51.hs", 190.425, "US$ billion", "Health Services (Caremark and other) revenues, 2025", "CVS Health", CVS),
    k10("cv51.hs_aoi", 7.151, "US$ billion", "Health Services adjusted operating income, 2025", "CVS Health", CVS),
    k10("cv51.pcw", 139.367, "US$ billion", "Pharmacy and Consumer Wellness revenues, 2025", "CVS Health", CVS),
    k10("cv51.pcw_aoi", 6.040, "US$ billion", "Pharmacy and Consumer Wellness adjusted operating income, 2025", "CVS Health", CVS),
    k10("cv51.elim", 71.563, "US$ billion", "intersegment eliminations, 2025", "CVS Health", CVS),
    k10("cv51.claims", 1900.7, "million", "pharmacy claims processed by its benefit manager, 2025 (2,344.3 million in 2023)", "CVS Health", CVS),
    k10("cv51.filled", 1808.8, "million", "prescriptions filled by its pharmacies, 2025", "CVS Health", CVS),
    k10("cv51.retail", 28.5, "percent", "share of total US retail pharmacy prescriptions dispensed by CVS's pharmacies, 2025 (approximately)",
        "CVS Health", CVS),
    k10("cv51.members", 26.591, "million", "medical membership, December 2025", "CVS Health", CVS),
    k10("cv51.stores", 9000, "stores", "approximately 9,000 retail locations, December 2025", "CVS Health", CVS),
    k10("cv51.pbm", 87, "million", "approximately 87 million benefit-manager plan members, December 2025", "CVS Health", CVS),
    r("cv51.stores21", 9900, "stores", "more than 9,900 retail locations, December 2021", "CVS Health, Form 10-K for 2021", CVS21, "FY2021"),
    r("cv51.pbm21", 110, "million", "approximately 110 million benefit-manager plan members, December 2021", "CVS Health, Form 10-K for 2021",
      CVS21, "FY2021"),

    # Cigna
    k10("ci51.ev_rev", 234.953, "US$ billion", "Evernorth Health Services adjusted revenues, 2025", "The Cigna Group", CI),
    k10("ci51.pbs_rev", 132.126, "US$ billion", "Pharmacy Benefit Services adjusted revenues, 2025", "The Cigna Group", CI),
    k10("ci51.pbs_inc", 3.506, "US$ billion", "Pharmacy Benefit Services pre-tax adjusted income from operations, 2025", "The Cigna Group", CI),
    k10("ci51.ev_inc", 7.221, "US$ billion", "Evernorth pre-tax adjusted income from operations, 2025 (margin 3.1%)", "The Cigna Group", CI),
    k10("ci51.claims", 2222, "million", "Evernorth pharmacy claim volume, 2025 (90-day prescriptions counted as three)", "The Cigna Group", CI),
    k10("ci51.mcr", 84.4, "percent", "Cigna Healthcare medical care ratio, 2025", "The Cigna Group", CI),
    k10("ci51.mcr23", 81.3, "percent", "Cigna Healthcare medical care ratio, 2023", "The Cigna Group", CI, "FY2023"),

    # Elevance, Humana, Centene, Molina
    k10("el51.ber", 90.0, "percent", "Elevance's benefit expense ratio, 2025", "Elevance Health", ELV),
    k10("el51.ber23", 87.0, "percent", "Elevance's benefit expense ratio, 2023", "Elevance Health", ELV, "FY2023"),
    k10("el51.members", 45.232, "million", "Elevance's medical membership, December 2025", "Elevance Health", ELV),
    k10("hu51.ma", 5.2493, "million", "Humana's individual Medicare Advantage members, December 2025", "Humana", HUM),
    k10("hu51.ma24", 5.6618, "million", "Humana's individual Medicare Advantage members, December 2024", "Humana", HUM),
    k10("cn51.hbr", 91.9, "percent", "Centene's health benefits ratio, 2025", "Centene", CNC),
    k10("cn51.hbr24", 88.3, "percent", "Centene's health benefits ratio, 2024", "Centene", CNC, "FY2024"),
    k10("cn51.market", 5.5414, "million", "Centene's Marketplace members, December 2025 (4.3821 million a year earlier)", "Centene", CNC),
    k10("cn51.ra_cut", 504, "US$ million", "decrease in Centene's ACA risk adjustment net receivable after CMS's update of July 2025", "Centene", CNC),
    k10("cn51.ra_pay", 545, "US$ million", "Centene's net risk adjustment payable for benefit year 2025", "Centene", CNC),
    k10("cn51.goodwill", 6.723, "US$ billion", "Centene's goodwill impairment, 2025", "Centene", CNC),
    k10("mo51.mcr", 91.7, "percent", "Molina's medical care ratio, 2025", "Molina Healthcare", MOH),
    k10("mo51.mcr24", 89.1, "percent", "Molina's medical care ratio, 2024", "Molina Healthcare", MOH, "FY2024"),
    k10("mo51.work", 2027, "year", "first year of the period (2027 to 2029) over which the 2025 law (the One Big Beautiful Bill Act) requires "
        "states to establish Medicaid work requirements, more frequent redeterminations and cost sharing for the expansion "
        "population", "Molina Healthcare", MOH),
    k10("mo51.ni", 0.472, "US$ billion", "Molina's net income, 2025 (1.179 in 2024)", "Molina Healthcare", MOH),

    # the FTC on benefit managers
    ftc("ft51.top3", 80, "percent", "share of the approximately 6.6 billion prescriptions dispensed by US pharmacies in 2023 that the top "
        "three benefit managers processed ('nearly 80 percent')"),
    ftc("ft51.rx", 6.6, "billion", "prescriptions dispensed by US pharmacies, 2023 (approximately)"),
    ftc("ft51.people", 270, "million", "people whose prescription claims the Big 3 manage (79% of claims)"),
    ftc("ft51.top6", 94, "percent", "share of prescription drug claims managed by the six largest benefit managers"),
    ftc("ft51.rev", 10.0, "US$ billion", "dispensing revenue of the Big 3's affiliated pharmacies on 51 specialty generic drugs, 2017-2021",
        second=True, fact="2017-2021"),
    ftc("ft51.nadac", 2.7, "US$ billion", "the same prescriptions at NADAC, the national average cost to pharmacies", second=True,
        fact="2017-2021"),
    ftc("ft51.excess", 7.3, "US$ billion", "dispensing revenue in excess of NADAC on those drugs", second=True, fact="2017-2021"),

    # employers
    kff("kf51.single", 9325, "US$ a year", "average premium for single coverage, employer plans"),
    kff("kf51.family", 26993, "US$ a year", "average premium for family coverage"),
    kff("kf51.wsingle", 1440, "US$ a year", "average worker contribution for single coverage"),
    kff("kf51.wfamily", 6850, "US$ a year", "average worker contribution for family coverage"),
    kff("kf51.self", 67, "percent", "covered workers in self-funded plans (27% at firms of 10 to 199 workers, 80% at larger firms)"),
    kff("kf51.deduct", 1886, "US$", "average general annual deductible for single coverage, among workers with one"),

    # Medicare Advantage and Part D
    medpac("mp51.share", 55, "percent", "share of eligible Medicare beneficiaries enrolled in Medicare Advantage, 2025"),
    medpac("mp51.share18", 37, "percent", "the same share in 2018", fact="2018"),
    medpac("mp51.enr", 34.9, "million", "Medicare Advantage enrollees, 2025"),
    medpac("mp51.pay", 537, "US$ billion", "Medicare's payments to MA plans, 2025 (not including drug coverage)"),
    medpac("mp51.orgs", 164, "organizations", "MA organizations, 2025 (5,492 plan options)"),
    medpac("mp51.over", 14, "percent", "how much more Medicare will spend for MA enrollees in 2026 than in traditional Medicare", fact="2026"),
    medpac("mp51.over_bn", 76, "US$ billion", "the same, in dollars", fact="2026"),
    medpac("mp51.coding", 14, "percent", "how much higher MA risk scores were than for similar beneficiaries in traditional Medicare, from "
           "coding intensity", fact="2024"),
    medpac("mp51.fav", 11, "percent", "how much favourable selection raises MA payments above traditional Medicare", fact="2026"),
    medpac("mp51.fav_bn", 57, "US$ billion", "the same, in dollars: $57bn of the $76bn", fact="2026"),
    medpac("mp51.pd_enr", 55.8, "million", "Part D enrollees, 2025 (80% of beneficiaries)", part_d=True),
    medpac("mp51.reb14", 16, "US$ billion", "manufacturer rebates in Part D, 2014 (about)", fact="2014", part_d=True),
    medpac("mp51.reb24", 77, "US$ billion", "manufacturer rebates in Part D, 2024 (about); 17% a year", fact="2024", part_d=True),

    # the Marketplace
    oep("oe51.sel", 23.1, "million", "plan selections in the 2026 open enrollment period"),
    oep("oe51.sel25", 24.3, "million", "plan selections in the 2025 period (1.2 million more than 2026)", fact="2025 OEP"),
    oep("oe51.prem", 741, "US$ a month", "average monthly premium before the premium tax credit, all Exchanges (Table 5; the text says $619, "
        "the table's 2025 figure)"),
    oep("oe51.prem25", 619, "US$ a month", "the same, 2025 (Table 5)", fact="2025 OEP"),
    oep("oe51.aptc", 650, "US$ a month", "average premium tax credit among consumers who receive one"),
    oep("oe51.net", 178, "US$ a month", "average premium after the tax credit, all consumers ($113 in 2025)"),
    oep("oe51.new", 3.6, "million", "new consumers in the 2026 period, 13% fewer than in 2025"),

    # Called it?
    oact("oa51.medicare", 60.5, "million", "projected Medicare enrolment in 2019 under the Act"),
    oact("oa51.medicaid", 83.9, "million", "projected Medicaid and CHIP enrolment in 2019 under the Act (63.5 under prior law)"),
    oact("oa51.esi", 164.5, "million", "projected employer-sponsored coverage in 2019 under the Act (165.9 under prior law)"),
    oact("oa51.indiv", 41.6, "million", "projected individual coverage (Exchanges and other) in 2019 under the Act (25.7 under prior law)"),
    oact("oa51.unins", 23.1, "million", "projected uninsured in 2019 under the Act"),
    oact("oa51.unins_prior", 56.9, "million", "projected uninsured in 2019 under prior law"),
    oact("oa51.exch", 16, "million", "people projected to gain coverage through the Exchanges by 2019"),
    oact("oa51.switch", 15, "million", "people with individual policies projected to switch to Exchange plans as well"),

    # pharmacies
    r("wg51.us", 40000, "locations", "approximately 40,000 retail pharmacy locations in the US (the industry)", "Walgreens Boots Alliance, "
      "Form 10-K for fiscal 2024", WBA, "FY2024"),
    r("wg51.close", 1250, "stores", "stores Walgreens expected to close over the next three years: 1,200 to 1,300", "Walgreens Boots Alliance, "
      "Form 10-K for fiscal 2024", WBA, "FY2024", lo=1200, hi=1300),
    r("wg51.price", 11.45, "US$ a share", "cash paid per share when Walgreens was taken private by an affiliate of Sycamore Partners, "
      "28 August 2025", "Walgreens Boots Alliance, Form 8-K of 28 August 2025", WBA8K, "2025-08-28"),

    # the Works
    wk("wk51.mean", 7000, "US$ a year", "average expected cost of care a person in the Works' town", 5000, 10000),
    wk("wk51.sigma", 0.70, "log points", "spread of what people know of their own next year's costs", 0.4, 1.0),
    wk("wk51.admin", 750, "US$ a member", "the plan's administration and margin a year", 500, 1200),
    wk("wk51.risk", 0.50, "share", "value of covering the risk beyond the expected claims, as a share of them", 0.2, 0.8),
    wk("wk51.base", 2000, "US$ a year", "flat value of being covered", 500, 3000),
    wk("wk51.subsidy", 3000, "US$ a year", "the subsidy in Run it", 1000, 6000),
    wk("wk51.coins", 25, "percent", "the patient's coinsurance on a brand-name drug, a share of its list-based price", 15, 40),
    wk("wk51.keep", 10, "percent", "the share of rebates a benefit manager keeps", 0, 30),
    wk("wk51.prompt", 2, "percent", "the maker's discount to the wholesaler for prompt payment", 1, 3),
)
