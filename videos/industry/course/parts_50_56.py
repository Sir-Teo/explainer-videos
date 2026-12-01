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
]
