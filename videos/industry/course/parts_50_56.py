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
              "care in 2026 is $1.9tn or more. Abroad, Fresenius Helios took in $15.3bn in 2025 and kept 9.8% as operating profit, "
              "and Apollo Hospitals $1.44bn with a 24.4% EBITDA margin; China's public hospitals were under a third of its "
              "hospitals but held 69% of the beds, and Japan's state and public bodies ran a fifth of its hospitals with 30% of "
              "the beds.",
        handoff="Part 51 follows the payers themselves: the insurer that takes the premium, bargains with the hospital and hands "
                "the prescription to a pharmacy benefit manager, and the channel that carries a drug from the factory to the "
                "pharmacy counter. Whose side is the insurer on?",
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
                  "Read the National Health Expenditure Accounts, MedPAC's margins and the BLS's two hospital price indexes.",
                  "Compare hospital groups abroad in dollars, minding their different measures of profit, and read China's and "
                  "Japan's hospital counts by owner."],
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
    Part(
        n=52, level="U", widget="tuitionaid", prereq=(3, 4, 50),
        question="Why does the price of a degree rise faster than almost anything else?",
        story="The part opens with a year at an American public college: $234 of tuition and fees in 1963-64, about $2,349 in "
              "today's money, against $8,125 in 2023-24; private non-profits charged $39,303, or $54,510 with room and board, and "
              "the price index for tuition, school fees and childcare has risen about 16 times since 1978 against 5.4 for all "
              "prices. The viewer prices a class of 1,000 from 6,000 applicants: one price of $52,500 brings in the most money "
              "with a weak class and nobody from a family under $60,000; a $70,000 list with need-based aid brings in $39.5m "
              "with a strong class, 41% of it lower-income, at an average discount of 44%. Public colleges took in $475bn in "
              "2021-22, state money and tuition about equal, and spent 26% of it on instruction, down from 32% in 2009-10; 82% of "
              "new private students got a grant from their college. Baumol's arithmetic doubles teaching's relative price in 35 "
              "years at 2% productivity growth. State appropriations per public student fell from $6,635 to $4,692 after 2008 "
              "and student loans reached $1.78tn. Enrolment peaked at 21.0 million in 2010; for-profit enrolment halved. "
              "Called it? scores NCES's 2014 projection of 23.9 million students in fall 2022 against 18.6 million; the series "
              "gives 65% that tuition prices again outrun all prices in the year to December 2027.",
        handoff="Act IX continues with Part 53, professional services: law, accounting and consulting, industries that sell "
                "expertise by the hour and keep most of their revenue as pay.",
        outside="Part 3's accounts, Part 4's cost curve and Part 50's hospitals; Economics, Built's parts on human capital, "
                "signalling and the economics of education; Statistics, Built on forecasting and on the evaluation of programmes.",
        objectives={
            "U": ["Explain how a high list price with need-based aid lets a college charge each family closer to what it can pay.",
                  "Explain Baumol's cost disease and why spending around teaching has grown faster than teaching.",
                  "Explain how state appropriations, federal aid and student loans divide the bill for a degree."],
            "M": ["Run the Works' college: compare one price with a list price plus need and merit aid on revenue, ability and access.",
                  "Compute a college's discount rate, its revenue per student and teaching's share of its spending from NCES tables.",
                  "Compute teaching's relative price under Baumol's arithmetic for any productivity growth."],
            "D": ["Score an official enrolment projection against the Digest's counts, and make and state a dated, scorable forecast."],
            "I": ["Read NCES's Digest tables on tuition, aid, finances and enrolment, and its Projections of Education Statistics.",
                  "Read education companies' 10-Ks and 20-Fs: enrolment, revenue per student, services agreements and regulation."],
        },
        results=[
            ("Net price with need-based aid", r"p_i = L - \\max(0,\\,L - e\\,y_i) - m\\,\\max(0, z_i)"),
            ("The discount rate", r"d = 1 - \\frac{\\sum_i p_i}{n\\,L}"),
            ("Baumol's relative price", r"\\frac{P_{\\text{teach}}(t)}{P_{\\text{goods}}(t)} = (1 + g)^{t}"),
            ("Revenue per student", r"\\frac{\\text{revenue}}{\\text{fall enrolment}}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 52", "explainer/industry/data/rows_p52.py"),
              ("The Works' college and Baumol", "explainer/industry/works/university.py"),
              ("The NCES, SEC, FRED and World Bank extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=53, level="U", widget="pyramid", prereq=(3, 5, 44),
        question="How does a firm with no assets but its people make its partners rich?",
        story="The part opens with Clifford Chance's accounts at Companies House: £2,413m of revenue in the year to April 2025 and "
              "£911m of profit before tax for 543 members to share, about £1.68m each, the largest share £7.17m, earned by 649 "
              "partners, 2,595 fee earners, 613 trainees and 2,950 support staff. The viewer staffs the Works' firm of 400 "
              "associates and 100 partners: 82 hires a year, 85% staying each year and 19% of eighth-years made partner gives a "
              "new hire 6% odds and a partner about $2.0m, rising to $2.4m as demand fills spare hours; promoting 60% cuts it to "
              "$1.8m and hiring 120 a year to $1.4m. Clifford Chance's pound is 46p of staff, 15p of other costs and 38p for the "
              "members, and Maister's identity, margin x revenue per fee earner x fee earners per member, reproduces its £1.68m. "
              "Lawyers' producer prices have multiplied 3.4 times since 1996 against 2.1 for consumer prices; Accenture's "
              "utilization was 93%. The Big Four took in about $231bn and audit half of America's 7,518 listed operating "
              "companies but 97% of their revenue; Booz Allen's revenue fell 6% with government procurement. Beyond America, "
              "the landscape adds Capgemini, Nomura Research Institute, China's audit ranking for 2023 and the CNY 441m penalty "
              "and six-month suspension of PwC Zhong Tian in 2024. Called it? scores "
              "Frey and Osborne's 2013 probabilities: paralegals (94%) grew 45% by 2025 and accountants (94%) 24%, while "
              "bookkeeping clerks fell 13%; the series gives 60% that paralegal employment in May 2027 exceeds May 2025's 392,880.",
        handoff="Act IX continues with Part 54, outsourcing and staffing: the firms that sell other people's hours across borders "
                "and by the week, with the same pyramid on a larger scale.",
        outside="Part 3's accounts, Part 5's moats and Part 44's investment banks; Economics, Built's contracts part (tournaments, "
                "career concerns) and its organizations part (knowledge hierarchies); Statistics, Built on forecasting and "
                "scoring.",
        objectives={
            "U": ["Explain why a professional firm's costs are mostly people and how its partners are paid from what is left.",
                  "Explain Maister's four levers, margin, rate, utilization and leverage, and why idle hours are expensive.",
                  "Explain up-or-out promotion as a tournament, and why audit is concentrated in four networks."],
            "M": ["Run the Works' partnership: find how hiring and promotion policies change utilization, leverage and profit per partner.",
                  "Compute a law firm's profit per member from its LLP accounts with Maister's identity.",
                  "Compute the Big Four's share of public-company audits by count and by revenue from PCAOB Form AP data."],
            "D": ["Score a published forecast of automation against occupational employment data, and make a dated, scorable forecast."],
            "I": ["Read a UK LLP's accounts at Companies House: members' profit, average members and staff, remuneration notes.",
                  "Read the networks' revenue releases and the consultancies' 10-Ks: utilization, attrition, bookings, customers."],
        },
        results=[
            ("Maister's identity", r"\\frac{\\text{profit}}{\\text{partners}} = \\frac{\\text{profit}}{\\text{revenue}} \\cdot "
                                   r"\\frac{\\text{revenue}}{\\text{hours}} \\cdot \\frac{\\text{hours}}{\\text{lawyers}} \\cdot "
                                   r"\\frac{\\text{lawyers}}{\\text{partners}}"),
            ("Odds of partnership", r"\\Pr(\\text{partner}) = s^{T-1}\\,p"),
            ("Steady-state partners", r"P^{*} = \\frac{p\\,h\\,s^{T-1}}{r}"),
            ("Utilization", r"u = \\min\\left(\\bar{u},\; \\frac{D}{H\\,(A + \\phi P)}\\right)"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 53", "explainer/industry/data/rows_p53.py"),
              ("The Works' partnership", "explainer/industry/works/partnership.py"),
              ("The SEC, FRED, BLS and PCAOB extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=54, level="U", widget="fixedbid", prereq=(5, 36, 53),
        question="How did selling other people's hours across a border become a two-hundred-billion-dollar export?",
        story="The part opens with India's exports of computer services: about $5bn in 2000, $23bn in 2005 and $200bn in 2025, "
              "sold by firms like Infosys, with 328,594 people and $20.2bn of revenue in fiscal 2026, and Cognizant, 256,900 "
              "of whose 351,600 people work in India. The viewer bids a fixed price for a project whose effort four firms "
              "estimate with a 20% error: matching rivals' 30% markup wins a quarter of the contracts but keeps 2.7% on them, "
              "and 37% of the wins lose money, while billing by the hour would keep 23%; with eight bidders the winner loses "
              "on average. An American developer's median pay of $135,980 sets against about $31,300 of staff cost per "
              "Infosys delivery professional, and the rupee fell from 45 to 94 to the dollar in twenty years. Infosys billed "
              "84.4% of its people's available months, did 23.2% of its effort onsite and earned 54% of revenue from fixed "
              "prices; its revenue per employee rose 4.2% a year from fiscal 2022. America caps new H-1B visas at 65,000 a "
              "year plus 20,000, and added a $100,000 fee in 2025. Temporary help jobs fell from 3.16 million in 2022 to 2.53 "
              "million without a recession. Beyond America and India, Randstad and Recruit outsell ManpowerGroup, "
              "Teleperformance outsells Concentrix, and China's Chinasoft International earns 57.9% of its service revenue "
              "from five customers. Called it? scores Blinder's 2007 ranking: computer programmers (index 100) fell 78% "
              "from 2004 to 2025 and telemarketers 86%, while software developers (74) grew 152%; the series gives 70% that "
              "Infosys's revenue per employee rises again in fiscal 2027.",
        handoff="Act IX ends with Part 55, sports and live entertainment: an industry whose product cannot be sent anywhere, run "
                "as a cartel that the law allows.",
        outside="Part 5's moats, Part 36's software and Part 53's professional services; Economics, Built's parts on comparative "
                "advantage, tasks and automation, and auctions (the winner's curse); Statistics, Built on simulation.",
        objectives={
            "U": ["Explain the wage arbitrage behind offshore services and the forces that close it: pay growth, the exchange rate, rates.",
                  "Explain utilization, the onsite and offshore mix and attrition in a delivery firm, and why each matters to margin.",
                  "Explain why temporary staffing is the most cyclical of jobs and how agencies' fixed costs swing their profits."],
            "M": ["Run the Works' bid: find a profitable markup against rivals and measure the winner's curse as bidders increase.",
                  "Compute a blended team's cost and the margin drift as offshore pay rises with and without a falling rupee.",
                  "Run a staffing agency through a recession and find the hours at which it breaks even."],
            "D": ["Score a ranking of offshorable occupations against occupational employment, and make a dated, scorable forecast."],
            "I": ["Read IT services firms' 20-Fs and 10-Ks: utilization, onsite effort, contract mix, geography and headcount.",
                  "Read balance-of-payments service exports, the H-1B statute and the BLS's temporary help series."],
        },
        results=[
            ("A fixed-price bid", r"b_i = \\hat{E}_i\\,c\\,(1 + m_i),\\quad \\hat{E}_i = E\\,e^{\\varepsilon_i},\\ \\varepsilon_i \\sim N(-\\tfrac{\\sigma^2}{2}, \\sigma^2)"),
            ("The winner's margin", r"\\frac{b_{(1)} - E\\,c}{b_{(1)}},\\quad b_{(1)} = \\min_i b_i"),
            ("A blended team's cost", r"C = s\\,C_{\\text{on}} + (1 - s)\\,C_{\\text{off}}"),
            ("An agency's operating profit", r"\\pi = h\\,w\\,(m - \\beta)(1 - v) - F"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 54", "explainer/industry/data/rows_p54.py"),
              ("The Works' bid, delivery firm and agency", "explainer/industry/works/services.py"),
              ("The SEC, FRED, World Bank and BLS extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=55, level="U", widget="commissioner", prereq=(5, 39, 41),
        question="Why are sports leagues allowed to run as cartels, and who pays for it?",
        story="The part opens in Green Bay, where the NFL's only publicly owned club received $453.2m of national money in the "
              "year to March 2026, and with the Sports Broadcasting Act of 1961, which exempts leagues' pooled sales of "
              "television rights from the antitrust laws. The viewer runs the Works' thirty-club league as its commissioner: "
              "sharing 40% of local revenue cuts the payroll by 40% and raises owners' profits but leaves the table's spread "
              "at about 1.8 times luck's, while a cap and a floor bring it to 0.6 and a draft raises the number of different "
              "champions in forty seasons from 6 to 10. Manchester United took in £677.6m in the year to June 2026, spent 76% of it on "
              "wages and transfer amortization and lost £43.0m; the Premier League's domestic rights are worth £6.7bn over "
              "four seasons; the Knicks and Rangers paid $109.6m of revenue sharing and $44.4m of luxury tax; Formula One paid "
              "its teams $1.4bn, 36% of its revenue. Truist Park cost $722m, $392m of it public, while a survey of more than "
              "130 studies finds very limited local effects. Live Nation earned 0.4% on $20.9bn of concerts but 29% on "
              "ticketing and 58% on sponsorship. Beyond America and Europe, India's cricket board sold the Indian Premier "
              "League's media rights for 2023-2027 for INR 48,390 crore, HYBE took KRW 763.9bn from concerts in 2025, almost "
              "as much as from recorded music, and China's Damai kept 52% of its live revenue after direct costs and "
              "marketing. Called it? scores Minnesota's 2012 forecast of the Vikings' stadium "
              "gambling taxes: $94.8m by fiscal 2016 against $56.9m received; the series gives 55% that sports tickets "
              "outpace all prices in 2027.",
        handoff="Act X begins with Part 56, the energy transition: the series reads oil, mining, electricity, chips and cars "
                "as one system being rebuilt at once.",
        outside="Part 5's moats, Part 39's media rights and Part 41's live music; Economics, Built's parts on cartels, "
                "superstars and auctions; Statistics, Built on simulation.",
        objectives={
            "U": ["Explain why a league's product is made jointly by rivals and why that leads clubs to agree rules among themselves.",
                  "Explain how revenue sharing, caps, luxury taxes, drafts and merit payments each move money and balance.",
                  "Explain why open leagues with relegation push clubs to spend, and why closed leagues let owners keep profits."],
            "M": ["Run the Works' league under each rule and measure balance by the Noll-Scully ratio, players' share and profits.",
                  "Turn an economic-impact study's gross figure into net new spending, and price a stadium subsidy as an annuity.",
                  "Read a promoter's segment results and find where the profit is made."],
            "D": ["Score a stadium financing forecast against tax receipts, and make a dated, scorable forecast of ticket prices."],
            "I": ["Read listed clubs' and leagues' owners' filings: revenue mixes, wage bills, transfer amortization and league taxes.",
                  "Read the Sports Broadcasting Act, a collective agreement's payroll tax and a state fiscal note."],
        },
        results=[
            ("A game's odds", r"P(i \text{ beats } j) = \frac{t_i}{t_i + t_j},\quad w_i = \frac{1}{N-1}\sum_{j \ne i} \frac{t_i}{t_i + t_j}"),
            ("A club's revenue", r"R_i = (1 - s)\,m_i (2 w_i)^{\gamma} + \frac{s}{N}\sum_k m_k (2 w_k)^{\gamma} + T\Big(\frac{e}{N} + (1 - e)\frac{w_i}{\sum_k w_k}\Big)"),
            ("The Noll-Scully ratio", r"\text{NS} = \frac{\operatorname{sd}(w)}{0.5/\sqrt{G}}"),
            ("A stadium's net effect", r"\text{net} = g\,(1 - \ell)(1 - \lambda)\,k \quad\text{against}\quad \text{claim} = g\,k"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 55", "explainer/industry/data/rows_p55.py"),
              ("The Works' league and stadium", "explainer/industry/works/league.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=56, level="U", widget="buydown", prereq=(4, 13, 17),
        question="What does it cost to rebuild the energy system, and who is making the equipment?",
        story="The part opens with fifty years of solar modules: $132 a watt in 1975 against 0.54 MW ever installed, $0.12 in "
              "2025 against 2.4 TW, a fall of 24% for every doubling over twenty-two doublings; the EIA's 2010 outlook "
              "expected 19 billion kWh of American solar in 2025, and 393 billion came. The viewer spends $100bn down the "
              "Works' learning curves for offshore wind, grid batteries, electrolysers and small reactors, whose buydowns "
              "total $225bn: split evenly, none reaches parity; concentrated, two can. The world spent about $917bn on modules "
              "since 1975, $631bn of it above today's price. IRENA's costs fell from $408 to $44 per MWh for solar and from "
              "$114 to $33 for onshore wind; DOE's battery packs from $1,415 to $139 per kWh; Vogtle cost $9,647 per kW. A "
              "solar farm's power costs 1.9 times as much at 12% interest as at 4%, gas's 1.4 times. Daqo's polysilicon fell "
              "from $11.48 to $5.25 a kilogram and JinkoSolar lost RMB 9.2bn in 2025, while First Solar sold $1.4bn of "
              "manufacturing credits against $1.6bn of pre-tax profit; GE Vernova lost money on wind as its grid revenue rose "
              "from $4.0bn to $6.6bn. Called it? scores every EIA outlook from 2010 to 2020, all short; the series gives 60% "
              "that American solar exceeds 470 billion kWh in 2026.",
        handoff="Part 57, chokepoints, asks which single factories and narrow straits the world economy, this rebuilt energy "
                "system included, depends on.",
        outside="Part 4's cost curves, Part 13's electricity and Part 17's cars; Economics, Built's parts on climate (Wright's "
                "law, directed technical change) and trade wars; Statistics, Built on regression.",
        objectives={
            "U": ["Explain a learning curve and estimate a learning rate from prices and cumulative output.",
                  "Explain why capital-heavy power is sensitive to interest rates and fuel-heavy power to fuel prices.",
                  "Explain why the cost of the system, firming, wires and connections, grows as panels get cheaper."],
            "M": ["Compute a technology's buydown cost and spend a budget down several learning curves.",
                  "Compute levelized costs at different costs of capital, and the cost of a kilogram of electrolytic hydrogen.",
                  "Read a value chain's prices and losses stage by stage."],
            "D": ["Score a decade of official outlooks against outcomes, and make a dated, scorable forecast."],
            "I": ["Read makers' and utilities' filings: shipments, prices per kilogram and watt, credits sold, segment margins.",
                  "Read a statute's credit amounts and its termination dates, and an energy agency's capacity and generation tables."],
        },
        results=[
            ("Wright's law", r"c(q) = c_0 \left(\frac{q}{q_0}\right)^{-b},\quad b = -\log_2(1 - \ell)"),
            ("The learning investment", r"B = \int_{q_0}^{q^*} \big(c(q) - p\big)\,dq,\quad c(q^*) = p"),
            ("Levelized cost", r"\text{LCOE} = \frac{K\,\frac{r}{1 - (1 + r)^{-T}} + F}{8.76\,\phi} + f"),
            ("Hydrogen", r"h = \frac{P\,e}{1000} + \frac{K\,(\text{CRF} + o)\,e}{8760\,u}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 56", "explainer/industry/data/rows_p56.py"),
              ("The Works' transition", "explainer/industry/works/transition.py"),
              ("The OWID, DOE, EIA, SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
]
