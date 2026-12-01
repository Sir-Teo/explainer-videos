"""Parts 50-56."""

from videos.coursekit import Part

PARTS = [
    Part(
        n=50, level="U", widget="hospitalboard", prereq=(3, 20, 45),
        question="Why does nobody know what a hospital stay costs, including the hospital?",
        story="The part opens in Dallas in December 1929, where Baylor University Hospital's new administrator found that many of "
              "its unpaid bills were schoolteachers' and offered them 21 days of care for 50 cents a month, paid in advance; about "
              "75% joined, and the plan grew into Blue Cross. In 2024 Americans spent $5.28tn on health, $15,474 a person and 18% "
              "of GDP, and paid 2.5% of their $1.63tn of hospital bills themselves, against 8.8% in 1970. The viewer runs a "
              "300-bed hospital that keeps 2.6 cents of each dollar: Medicare, Medicaid and the uninsured are served at a loss and "
              "private insurers at a profit, and wages that rise 5% a year against public prices that rise 2.6% and 1% turn the "
              "margin to -10% in five years. Raising private prices 6% a year is the best answer; 10% a year drives insurers to "
              "steer patients away; closing a maternity unit that loses $5.1m restores the margin once. HCA's list prices came to "
              "about $663bn in 2025, ten times its costs of care, against $75.6bn collected. MedPAC put hospitals' all-payer margin "
              "at 6.5% and their traditional Medicare margin at -12.1%. Two government price indexes split since 1992: the one "
              "that follows patients and private insurers rose 5.5 times, the one that counts every payer 2.5 times. Called it? "
              "scores CMS's 2016 projection: spending grew 5.78% a year against 5.8% forecast, but health's share of GDP reached "
              "18.0% rather than 20.1%, because the economy grew faster in dollars. The series gives 60% that American hospital "
              "care in 2026 is $1.9tn or more.",
        handoff="Part 51 follows the payers themselves: health insurers, the managers of drug benefits and the channel that carries "
                "a prescription from the factory to the pharmacy counter.",
        outside="Part 3's accounts, Part 20's drugs, Part 21's devices and Part 45's insurers; Economics, Built's social insurance "
                "part (health insurance, the Oregon lottery) and its public finance parts; Statistics, Built's survival analysis.",
        objectives={
            "U": ["Explain the triangle of patient, provider and payer, and why the patient rarely sees a price.",
                  "Explain the chargemaster, negotiated rates and public fee schedules, and why one stay has many prices.",
                  "Explain why a hospital's margin depends on its mix of payers, and what it can do when wages outrun prices."],
            "M": ["Run the Works' hospital: compute a year's margin by payer, the loss of a service line and five years of budget.",
                  "Compare paying by the day, the case, the service and the head, and the length of stay each rewards.",
                  "Compute charges from costs and a cost-to-charges ratio, and costs and revenue per bed and per admission."],
            "D": ["Score a ten-year forecast of health spending against the national accounts, and make and state a dated, "
                  "scorable forecast."],
            "I": ["Read a hospital company's 10-K: revenue by payer, costs, capacity, uncompensated care and the cost-to-charges ratio.",
                  "Read the National Health Expenditure Accounts, MedPAC's margins and the BLS's two hospital price indexes."],
        },
        results=[
            ("A hospital's margin", r"m = \\frac{\\sum_k s_k\\,p_k - c}{\\sum_k s_k\\,p_k},\\quad c = w\\,L + x + \\frac{F}{N}"),
            ("Charges from costs", r"\\text{charges} = \\frac{\\text{cost of care}}{\\text{cost-to-charges ratio}}"),
            ("Profit a case, paid by the day or by the case", r"\\pi_{\\text{day}} = (r - w)\\,L - x - \\tfrac{F}{N},\\quad \\pi_{\\text{case}} = P - w\\,L - x - \\tfrac{F}{N}"),
            ("A forecast of a ratio", r"\\frac{H_T}{Y_T} = \\frac{H_0}{Y_0}\\left(\\frac{1 + g_H}{1 + g_Y}\\right)^{T}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 50", "explainer/industry/data/rows_p50.py"),
              ("The hospital, its payers and its budget", "explainer/industry/works/hospital.py"),
              ("The CMS, SEC, FRED and World Bank extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=51, level="U", widget="planpool", prereq=(20, 45, 50),
        question="Where does the money go between the premium and the pill?",
        story="The part opens with Eli Lilly telling the Senate Finance Committee that it kept about $28 for a Humalog KwikPen in "
              "2015 and about $24 in 2018, while the pen's list price nearly doubled; in 2025 Lilly reported $65.2bn of revenue "
              "after $62.1bn of rebates, discounts and returns, about 49 cents of each list-price dollar. The viewer prices a "
              "health plan for a town of 20,000 people that must all be charged the same: at the town's average cost of $7,752, "
              "61% buy and they cost $9,958, and repricing each year to the buyers' cost settles at $12,118 with 35% insured; a "
              "$3,000 subsidy holds 74% at $9,151, and when it ends the market falls back. UnitedHealth paid out 89.1% of its "
              "$352bn of premiums in 2025, up from 83.2% in 2023, and kept 4.2 cents per revenue dollar; the law requires 80% or "
              "85%. Risk adjustment moves money between plans, and MedPAC estimates Medicare pays its private plans 14% ($76bn) "
              "more than traditional Medicare in 2026. Two-thirds of covered workers are in self-funded plans. Three benefit "
              "managers processed nearly 80% of 6.6 billion prescriptions; Part D rebates rose from $16bn to $77bn in a decade. "
              "Holding a maker's net at $100 and raising the rebate from 0 to 70% lifts the list price from $102 to $357 and the "
              "patient's coinsurance from $27 to $92. UnitedHealth's businesses sold $173bn to one another. Called it? scores "
              "the CMS actuary's 2010 forecast: right about Medicare and Medicaid, but the Exchanges drew 9.8 million people in "
              "2019 against 31 million forecast, and 31.9 million stayed uninsured against 23.1 million. The series gives 60% "
              "that the uninsured number 30 million or more in 2026.",
        handoff="Act IX continues with Part 52, education: schools and universities, an industry paid for mostly by governments, "
                "families and students' future earnings.",
        outside="Part 20's drug makers, Part 33's wholesalers, Part 45's insurers and Part 50's hospitals; Economics, Built's "
                "information part (adverse selection, the death spiral) and its social insurance part; Statistics, Built on "
                "risk scores and prediction.",
        objectives={
            "U": ["Explain why one premium for everyone attracts the people who need cover most, and what holds the healthy in.",
                  "Explain an insurer's medical care ratio, the loss-ratio floors and why margins are a few per cent.",
                  "Explain what a pharmacy benefit manager does and how rebates tie its income to list prices."],
            "M": ["Run the Works' plan: find where premiums settle, with and without a subsidy, penalty, deductible or narrow network.",
                  "Compute risk adjustment transfers and the money moved by coding intensity.",
                  "Follow one pack through the channel and show who gains from a higher list price at the same net price."],
            "D": ["Score a forecast of insurance coverage against the national accounts, and make and state a dated, scorable forecast."],
            "I": ["Read insurers' 10-Ks: premiums, medical costs, membership by funding, segment eliminations.",
                  "Read the FTC's benefit-manager reports, MedPAC's Medicare Advantage and Part D chapters and CMS's enrolment report."],
        },
        results=[
            ("The medical care ratio", r"\\text{MCR} = \\frac{\\text{medical costs}}{\\text{premiums}} \\ge 80\\% \\text{ or } 85\\%"),
            ("Equilibrium under community rating", r"P^{*} = AC(P^{*}) = \\mathbb{E}[c \\mid v(c) + \\text{penalty} \\ge P^{*} - s]"),
            ("Risk adjustment", r"T_j = (r_j - 1)\\,\\bar{P}\\,n_j,\\quad r_j = \\frac{\\bar{c}_j}{\\bar{c}}"),
            ("List price at a fixed net", r"L = \\frac{N}{1 - d - \\rho},\\quad \\text{patient} = k\\,(1+m)\\,L"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 51", "explainer/industry/data/rows_p51.py"),
              ("The health plan and risk adjustment", "explainer/industry/works/healthplan.py"),
              ("The drug channel", "explainer/industry/works/rx.py"),
              ("The CMS, SEC and World Bank extracts", "explainer/industry/data/SOURCES.md")),
    ),
]
