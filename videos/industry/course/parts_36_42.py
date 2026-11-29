"""Parts 36-42."""

from videos.coursekit import Part

PARTS = [
    Part(
        n=36, level="U", widget="saasrun", prereq=(3, 4, 5),
        question="What is a business worth when the second copy costs nothing?",
        story="The part opens on Microsoft's $332bn of revenue and $155bn of operating income in the year to June 2026, with "
              "223,000 employees; licences and devices cost 19 cents to deliver per dollar, services and the cloud 35. The "
              "viewer runs a software company with $200m of ARR and 100 salespeople: a dollar of new subscriptions costs $1.56 "
              "to win and pays back in about two years; with no new hires growth slows from 25% to 13% while the margin climbs "
              "from 23% to 44%; an extra $30m a year split half and half between salespeople and engineers ends with $588m of "
              "ARR, all on engineers with the most cash. Salesforce spends 35 cents a dollar on selling and 14 on engineering; "
              "stock pay reaches 34 cents at Snowflake. Adobe's revenue fell 8% in 2013 as it moved to Creative Cloud, then "
              "grew to $23.8bn, 96% subscriptions. Net revenue retention is 125% at Snowflake; Salesforce holds $72bn of "
              "contracted revenue; Microsoft and Oracle hold $678bn and $638bn, mostly cloud. Microsoft's capital spending "
              "reached $116bn and its gross margin slipped as AI costs real computing; Oracle's free cash flow turned to "
              "-$24bn. Salesforce's $50bn target for fiscal 2026 came in at $41.5bn; the series gives 55% that Microsoft "
              "Cloud reaches $275bn in fiscal 2027.",
        handoff="Part 37, cloud and data centres, follows the money into the buildings where software runs.",
        outside="Fixed and marginal costs; Part 3's accounts and Part 4's cost curve; Part 5's moats; discounting; Economics, "
                "Built's platforms, lock-in and bundling.",
        objectives={
            "U": ["Explain why software's costs are almost all fixed and its largest cost is selling.",
                  "Explain the move from licences to subscriptions and why revenue first falls.",
                  "Explain why retention and lock-in decide what a software company is worth, and how AI changes its costs."],
            "M": ["Compute ARR's change from new business, expansion and churn, and net revenue retention.",
                  "Compute the cost of winning a dollar of new subscriptions, its payback and its lifetime gross profit.",
                  "Compute deferred revenue, remaining performance obligations and the gap between cash flow and profit."],
            "D": ["Read a company's long-range target against its results, and make and state a dated, scorable forecast."],
            "I": ["Read a software company's revenue mix, cost structure and stock pay in its filings.",
                  "Read retention, ARR, backlog and capital spending from software and cloud filings."],
        },
        results=[
            ("ARR's change", r"\\Delta\\text{ARR} = \\text{new} + \\text{expansion} - \\text{churn}"),
            ("Net revenue retention", r"\\text{NRR} = 1 - c + e"),
            ("Payback in months", r"T = 12 \\cdot \\frac{\\text{S\\&M}}{\\text{new ARR} \\times \\text{gross margin}}"),
            ("Lifetime gross profit of $1 of ARR", r"\\sum_{t=0}^{T-1} g\\,\\frac{(1 - c + e)^t}{(1 + r)^t}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 36", "explainer/industry/data/rows_p36.py"),
              ("The software company, its cohorts and the J-curve", "explainer/industry/works/saas.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=37, level="U", widget="cloudbuild", prereq=(4, 13, 36),
        question="How did renting out computers become one of the most profitable businesses ever built, and what does it run on?",
        story="The part opens on Amazon's 2006 annual report describing two odd products, S3 and EC2; in 2015, the first year "
              "AWS was reported alone, it made $1.86bn of the $4.52bn of Amazon's segment operating income on 7% of its sales, "
              "and in 2025 $45.6bn, 57% of Amazon's operating income. The viewer runs a cloud region of 100 MW that must order "
              "capacity a year ahead: building 15% short turns away 14% of demand and ends with 213 MW of demand against 304; "
              "the best buffer, +5%, earns $9.7bn over eight years with a fifth of capacity idle on purpose; servers written "
              "off over four years instead of six cut the margin from 36% to 18%. Amazon changed its servers' life from five "
              "years to six in 2024 and partly back in 2025, citing AI. Pooling: one customer keeps 46% of its capacity busy, "
              "ten thousand 99%. AWS grew 39% and Google Cloud 103% in the third quarter of 2026; Google Cloud's backlog is "
              "$561bn. The five largest builders spent $379bn in their latest years; Amazon's free cash flow fell to $11.2bn. "
              "Data-centre construction reached $96bn a year, two-thirds of all office building; Equinix runs 255 data "
              "centres; Digital Realty's small tenants pay $278 a square foot, its big ones $159. Data centres used 1.5% of US "
              "electricity in 2006 and 4.7% in 2024, with 11.8% forecast for 2030; Microsoft is paying to restart a reactor at "
              "Three Mile Island. CoreWeave went from 70 MW to 850 MW in two years with $21bn of debt and Microsoft as 67% of "
              "its revenue. The EPA's 2007 forecast was too high by about half and LBNL's 2016 forecast too low by more than "
              "half; the series gives 60% that data-centre construction for September 2027 is at least $125bn a year.",
        handoff="Part 38, advertising, follows the business that paid for much of the free internet these halls serve.",
        outside="Fixed costs and utilization from Part 4; electricity from Part 13; software from Part 36; the square-root law "
                "of pooling; depreciation; Economics, Built's menus of prices and its investment under uncertainty.",
        objectives={
            "U": ["Explain why capacity must be built ahead of demand and why the best region runs partly empty.",
                  "Explain why pooling many customers favours the largest clouds.",
                  "Explain why power, not price, now limits the industry, and what the AI build depends on."],
            "M": ["Compute a megawatt's dollar: depreciation of servers and buildings, electricity with PUE, staff and margin.",
                  "Compute how a server's assumed life changes reported profit.",
                  "Compute the utilization a pool of customers allows and a landlord's yield on cost."],
            "D": ["Score official forecasts against later estimates, and make and state a dated, scorable forecast."],
            "I": ["Read cloud segments, capital spending, useful-life changes and backlogs in the filings.",
                  "Read data-centre construction, electricity estimates and landlords' leases from official sources."],
        },
        results=[
            ("Capacity to order", r"K_{t+1} = \\frac{\\mathbb{E}[D_{t+1}]}{u_{\\max}} (1 + b)"),
            ("Power usage effectiveness", r"\\text{PUE} = \\frac{\\text{all power}}{\\text{IT power}}"),
            ("Pooled utilization", r"u_n = \\frac{n}{n + z\\,\\sigma \\sqrt{n}}"),
            ("A landlord's yield", r"y = \\frac{12\\,r\\,\\phi\\,(1 - o)}{c}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 37", "explainer/industry/data/rows_p37.py"),
              ("The cloud region, pooling and a landlord's hall", "explainer/industry/works/cloud.py"),
              ("The SEC, Census and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
]
