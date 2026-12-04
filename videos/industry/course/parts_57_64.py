"""Parts 57-64."""

from videos.coursekit import Part

PARTS = [
    Part(
        n=57, level="U", widget="chokepoint", prereq=(15, 17, 27),
        question="Which single factories, countries and sea lanes does the world economy depend on?",
        story="The part opens in Marl, Germany, on 31 March 2012, when a fire at Evonik's CDT plant, the first step to the "
              "polyamide 12 used in cars, solar panels and offshore pipelines, killed two workers. The viewer stops each of "
              "the eight chokepoints in the Works' supply web for ninety days: the resin plant costs about $110bn of cars, the "
              "car-chip plant $96bn, the leading-edge fabs $64bn, while neon, the EUV toolmaker and a sea lane cost nothing, "
              "and four times the stock or half the share makes the resin plant harmless. China mined 99% of primary gallium, "
              "82% of natural graphite and 69% of rare earths in 2025; 72% of the plants making active ingredients for "
              "America's medicines were abroad in 2019. American car assembly fell from 10.6 to 8.9 million a year in 2021, "
              "dealers' stocks to 0.42 months and used-car prices rose 43%; Suez traffic fell from 74 ships a day in 2023 to 39 "
              "in 2025 as the Cape's rose from 49 to 89, and the Panama Canal's drought cut it to 20 a day in January 2024. "
              "China's share of America's imports fell from 21% to 9% while Vietnam's quadrupled in dollars; factory "
              "construction tripled to $250bn. A second source worth $0.9bn a year to its buyer is worth $15.3bn to everyone. "
              "Called it? scores Intel's promise of Ohio production by the end of 2025, slowed instead; the series gives 70% "
              "that Suez averages fewer than 60 ships a day in the second half of 2027.",
        handoff="Part 58, the giants, asks why some companies are in twenty industries at once, and whether that is ever a "
                "good idea.",
        outside="Part 15's chips, Part 17's cars and Part 27's shipping; Economics, Built's parts on networks (Part 63, a "
                "production network and its cascades) and trade wars (Part 66, resilience against cost); Statistics, Built on "
                "simulation.",
        objectives={
            "U": ["Explain why a supply chain is a web, and why a chokepoint several tiers down can be invisible until it fails.",
                  "Explain why the damage from an outage depends on stocks, duration and substitutes more than on size.",
                  "Read a concentration table: which countries and firms hold which stages."],
            "M": ["Simulate a supply web day by day and rank its chokepoints by the value of final goods lost.",
                  "Compute a firm's and society's break-even probability for a second source.",
                  "Read transit, trade, production and price series around a shock."],
            "D": ["Score a company's dated promise against its own later filing, and make a dated, scorable forecast."],
            "I": ["Read mineral, trade and shipping statistics: the USGS's summaries, Census trade by country, PortWatch's transits.",
                  "Read a company's announcement of a plant and its later 10-K for what was built, slowed or cancelled."],
        },
        results=[
            ("Complements", r"y_i(t) = \min_{j \in \text{inputs}(i)} s_{ij}(t)"),
            ("Supply with a stock", r"s_{ij}(t) = 1 - a_{ij}\,\big(1 - y_j(t)\big) + \min\big(g_{ij}(t), K_{ij}(t)\big),\quad K_{ij}(t+1) = K_{ij}(t) - \min(g, K)"),
            ("The value lost", r"L = \sum_t \sum_{f \in \text{final}} v_f\,\big(1 - y_f(t)\big)"),
            ("Private against social", r"\text{buy if } p\,D\,\ell_{\text{own}} > c \quad\text{against}\quad p\,D\,(\ell_{\text{own}} + \ell_{\text{others}}) > c"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 57", "explainer/industry/data/rows_p57.py"),
              ("The Works' world", "explainer/industry/works/world.py"),
              ("The FRED and PortWatch extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=58, level="U", widget="holding", prereq=(3, 5, 47),
        question="Why are some companies in twenty industries at once, and is that ever a good idea?",
        story="The part opens with Meta read as two businesses: its apps earned $102bn of operating income in 2025 while "
              "Reality Labs lost $19.2bn on $2.2bn of sales; over 2020-2025 the apps earned $391bn and Reality Labs lost "
              "$83.6bn, funded without asking anyone. The viewer runs a group of five of the series' businesses for ten "
              "years: standing alone they create $39bn, a head office that picks winners $51bn, one that spends everything "
              "$46bn and one that shares by size almost nothing; with free outside money the group adds nothing, and an "
              "ill-informed head office does worse than none. Sloan's General Motors, the conglomerate discount and selection "
              "(Lang and Stulz; Campa and Kedia), Berkshire's decentralization and float, Danaher's system and spin-offs, "
              "Amazon's cloud earning 57% of segment profit and taking 69% of its long-lived additions, Alphabet's Other "
              "Bets, Alibaba and Sony, the European Commission's four fines on Google and America's search case, pyramids "
              "that give a family control of a company in which it owns 13%, the giants' uses of cash and Apple's $903bn of "
              "buybacks, and the break-ups of GE and Honeywell. Called it? scores GE's 2021 plan and Honeywell's 2025 plan, "
              "both kept; the series gives 60% that Reality Labs loses less in 2027 than in 2026.",
        handoff="Part 59, birth, asks how a new industry begins, and why most of its first companies die before a few "
                "survivors take the market.",
        outside="Part 3's accounts, Part 5's moats and Part 47's buyouts; Economics, Built's parts on the organization of "
                "firms (Part 62: the diversification discount with selection) and industrial organization; Statistics, "
                "Built on selection and causal inference.",
        objectives={
            "U": ["Explain why a group's head office can allocate money better or worse than the stock market.",
                  "Read a company's segment table for who earns and who spends.",
                  "Explain why a measured conglomerate discount need not mean diversification destroys value."],
            "M": ["Value a year's investment against the cost of capital and allocate a pool of cash under four rules.",
                  "Work out a family's control and claim on profits down a pyramid of holdings.",
                  "Compute a company's uses of operating cash: capital spending, buybacks, dividends, acquisitions."],
            "D": ["Score companies' announced break-up dates against their filings, and make a dated, scorable forecast."],
            "I": ["Read segment information in Forms 10-K and 20-F, including inline XBRL, and a company's legal-matters note.",
                  "Read a spin-off's announcement and the separation's record in later filings."],
        },
        results=[
            ("A year's investment", r"V(I) = \frac{a s \left(1 - e^{-I/s}\right) - r I}{r},\quad I^*(r) = s \ln\frac{a}{r}"),
            ("Winner-picking", r"a_i e^{-I_i/s_i} = \lambda \ \ \forall i,\quad \sum_i I_i = \text{pooled cash},\quad \lambda \ge r"),
            ("Standing alone", r"I_i = \begin{cases} I^*(r) & C_i \ge I^*(r) \\ \max\big(C_i,\ I^*(r + w)\big) & \text{otherwise} \end{cases}"),
            ("A pyramid", r"\text{claim} = \prod_k s_k,\quad \text{control while every } s_k > \tfrac12"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 58", "explainer/industry/data/rows_p58.py"),
              ("The Works' group", "explainer/industry/works/group.py"),
              ("The SEC segment and company-facts extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=59, level="U", widget="shakeout", prereq=(4, 7, 47),
        question="How does a new industry begin, and why do most of its first companies die?",
        story="The part opens on launch: in 2025 thirty-seven organizations tried to reach orbit and made 329 attempts, "
              "and one of them, SpaceX, made 52% of the launches and carried 84% of the mass, where in 2015 it made 7 of 87. "
              "The viewer picks five of twenty entrants to a new industry in the Works: the five that survive fifty years "
              "all entered early, none started cheapest, and the cheapest latecomer leaves in year 34; moved to year 2 it "
              "would have taken 93% of the market. Run as a whole industry the Works rises to 50 producers in year 15 and "
              "shakes out to 6, the top four with 92% of output, as Klepper and Simons found for American tyres; early "
              "entrants survive about eight times as often as those of years ten to fourteen. Klepper's scale in process "
              "improvement, the dominant design, first movers' head starts shrinking from 33 years to 3.4 (Agarwal and "
              "Gort), spin-offs and clusters in Detroit, Akron and Silicon Valley, half of new American firms gone in five "
              "years (the Business Dynamics Statistics), launch's cost per kilogram from $65,400 on the Shuttle to $2,600 "
              "on Falcon 9, seven listed newborns losing about $12bn from operations on $2.2bn of revenue, robotaxi fleets "
              "and a robotaxi mile costed at $1.17 against $1.65 driven, and a new medicine category worth $36.5bn to Eli "
              "Lilly in 2025. Called it? scores Rocket Lab's and Joby's own dates, both missed; the series gives 65% that "
              "SpaceX carries more than 75% of the world's payload mass in 2027.",
        handoff="Part 60, decline, follows the other end of the curve: how an industry shrinks, who exits first, and "
                "why the last producers can be the most profitable.",
        outside="Part 4's cost curve, Part 7's S-curves and Part 47's venture capital; Economics, Built's parts on "
                "industrial organization and innovation; Statistics, Built on survival analysis.",
        objectives={
            "U": ["Describe the stages of an industry's life cycle and the shakeout, with the evidence for them.",
                  "Explain why early and large producers get cheaper fastest when process improvement pays per unit.",
                  "Explain why most of a newborn industry's money comes from investors rather than customers."],
            "M": ["Run an industry with entry, learning and exit, and measure survival by entry cohort.",
                  "Compute five-year survival of new firms from counts of firms by age.",
                  "Cost a robotaxi's paid mile from the vehicle, remote help, insurance, energy, upkeep and depot."],
            "D": ["Score companies' own dates for new products against their later filings, and make a dated, "
                  "scorable forecast."],
            "I": ["Read a launch catalogue (GCAT) for attempts, successes and payload by organization.",
                  "Read the Business Dynamics Statistics by firm age, and a newborn's accounts in its Forms 10-K and 20-F."],
        },
        results=[
            ("Demand", r"Q_t = A_t\,p^{-\varepsilon},\quad A_t = \frac{A_{\max}}{1 + e^{-(t - t_m)/\tau}}"),
            ("Process improvement", r"c_{t+1} = \underline{c} + (c_t - \underline{c})\,e^{-\ell \ln(1 + q_t)}"),
            ("Entry", r"\text{enter if } p_t > (1 + m)\,c \ \text{ and } \ q_0 \ge \tfrac12\,s_t \textstyle\sum q"),
            ("A robotaxi mile", r"\frac{\text{vehicle}}{\text{life miles}} + \frac{\text{wage}}{\text{cars per helper} \times \text{paid mph}} + \text{running costs}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 59", "explainer/industry/data/rows_p59.py"),
              ("The Works' life cycle", "explainer/industry/works/lifecycle.py"),
              ("The GCAT, Business Dynamics Statistics and SEC extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=60, level="U", widget="harvest", prereq=(3, 5, 59),
        question="What does a dying industry look like from the inside, and can it be a good business?",
        story="The part opens with two shrinking industries: Altria shipped 126.0 billion cigarettes in America in 2015 and "
              "61.8 billion in 2025, yet its operating income rose from $8.4bn to $9.9bn and it paid $65bn of dividends; "
              "America's newspapers sold $49.4bn of advertising in 2005 and $9.8bn in 2022, and McClatchy, which paid "
              "$4.6bn for Knight Ridder in 2006, wrote off $3.0bn the next year and went bankrupt in 2020. The viewer "
              "owns Larkfield Press, an invented group of regional dailies in the Works whose market shrinks 8% a year, "
              "and chooses before seeing the values: run as usual it is worth $0.40bn, harvested $0.94bn, with a "
              "successor bet $0.98bn, sold to a consolidator that can cut deeper $1.17bn; the faster the decline, the more "
              "the bet is worth. Four shapes of decline (cigarettes, newspaper advertising, department stores, coal) and a "
              "revival (vinyl); why incumbents see it and still fail; newspapers' circulation and advertising, McClatchy, "
              "Gannett and The New York Times's 12.78 million subscribers; Kodak against Fujifilm; a table of nine "
              "declines; Sears, J.C. Penney, Blockbuster and landlines; coal's production, jobs and Peabody's bankruptcy; "
              "the endgame, with Ghemawat and Nalebuff's result that the largest should leave first and Lieberman's "
              "evidence; and the liabilities that outlive a business. Called it? scores the EIA's 2006 coal outlook "
              "(wrong by two-thirds) and Blockbuster's going-concern warning (right); the series gives 65% that US coal "
              "production in 2027 is below 2025's. It closes on U. S. Steel, founded in 1901 and sold to Nippon Steel in June "
              "2025 with a golden share for the US government.",
        handoff="Part 61, one industry in five countries, asks why the same industry looks so different from one "
                "country to the next.",
        outside="Part 3's accounts, Part 5's drained moats and Part 59's life cycle; Economics, Built's parts on industrial "
                "organization and on labour markets and places; Statistics, Built on forecasting.",
        objectives={
            "U": ["Describe the shapes an industry's decline can take, with examples.",
                  "Explain why incumbents that see a decline coming still fail to escape it.",
                  "Explain why debts due at closure keep capacity in a dying industry."],
            "M": ["Value a shrinking business harvested, reinvested and sold, and find when each is best.",
                  "Work out who should leave a shrinking market first when costs are equal and when they are not.",
                  "Compute a decline against its peak, in real terms where it is money."],
            "D": ["Score an official forecast and a company's own warning against what happened, and make a dated, "
                  "scorable forecast."],
            "I": ["Read a company's going-concern warning, bankruptcy filing and retiree and clean-up obligations in its "
                  "filings.",
                  "Read the EIA's outlook tables and the Monthly Energy Review."],
        },
        results=[
            ("A shrinking business", r"\pi_t = m R_0 (1 - d)^t - F_t,\quad V = \sum_{t < T} \frac{\pi_t}{(1 + r)^{t+1}} - \frac{L - S}{(1 + r)^{T+1}}"),
            ("Selling to a consolidator", r"P = V_{\text{own}} + \theta\,(V_{\text{buyer}} - V_{\text{own}})"),
            ("A successor bet", r"V = p\,V_{\text{works}} + (1 - p)\,V_{\text{fails}}"),
            ("Who leaves first", r"T_i = \max\{t : \pi_i^{\text{alone}}(t) \ge 0\},\quad \text{the firm with the smallest } T_i \text{ leaves first}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 60", "explainer/industry/data/rows_p60.py"),
              ("The Works' decline", "explainer/industry/works/decline.py"),
              ("The Pew, EIA, FRED and SEC extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=61, level="U", widget="rulebook", prereq=(11, 47, 57),
        question="Why does the same industry look so different from one country to the next?",
        story="The part opens in Pittsburgh on 20 November 2025, with a president's letter to U. S. Steel appointing a "
              "director through the golden share he holds in a company Japanese owners had bought: why would a market "
              "economy keep such a share? It then "
              "follows one industry, steel, through five countries. In 1992 China made 81 million tonnes; by 2020 "
              "1,065 million, more than the rest of the world, and in 2025 52% of the world's steel; India rose from 18 "
              "million to 165, second only to China, while America, Japan and Germany stayed flat or fell. The viewer runs "
              "Harbour Steel, an invented steelmaker in the Works, priced in dollars, under five rule books: cheap capital and no exit (Japan and Korea) build "
              "capacity rather than profit; subsidized entry by local governments (China) builds more than buyers want, at "
              "prices near cost; licences (India before 1991) make steel scarce at twice its cost and incumbents rich; and "
              "the layoff rules decide who carries the slump. What differs, in the World Bank's numbers (credit, "
              "manufacturing, exports, industrial jobs); America's minimills, from 38% to 71% of its steel, and Nippon "
              "Steel's $14.9bn purchase of U. S. Steel; Germany's boards, half workers by the laws of 1951 and 1976; "
              "POSCO, founded by Korea's state in 1968, and Lane's study of Korea's heavy-industry drive; China's and "
              "India's steel and demand; industrial policy scored against Mill's and Bastable's tests; and incomes "
              "converging while institutions do not. Called it? scores the deal's expected closing date (a year late) and "
              "worldsteel's India forecast (low for 2024, right for 2025); the series gives 65% that India makes more "
              "than 185 million tonnes in 2027.",
        handoff="Part 62 begins Act XI, The Job: the analyst, and how the people who study industries for a living do "
                "their work.",
        outside="Part 11's steel, Part 47's finance and Part 57's chokepoints; Economics, Built's parts on institutions and "
                "industrial policy (Part 66: Mill's and Bastable's tests); Statistics, Built on natural experiments.",
        objectives={
            "U": ["Explain how finance, labour rules, entry and the state shape an industry's capacity, prices and jobs.",
                  "Describe the five countries' steel industries and how each was built.",
                  "Explain the case for and against industrial policy, and the tests it should pass."],
            "M": ["Run one industry under different rule books and compare capacity, utilization, prices and profits.",
                  "Compute a country's share of world output and its income relative to another's, from published series.",
                  "Read a growth forecast against outcomes and compute the required growth for a target."],
            "D": ["Score a deal's announced date and an industry forecast against what happened, and make a dated, "
                  "scorable forecast."],
            "I": ["Read the World Steel Association's yearbooks and the World Bank's indicators by country.",
                  "Read a foreign issuer's Form 20-F history and a merger's announcement and completion filings."],
        },
        results=[
            ("The market", r"p_t = \max\left(c,\ \frac{A_t}{K_t}\right),\quad Q_t = \min\left(K_t,\ \frac{A_t}{c}\right)"),
            ("Investment", r"\frac{\Delta K}{K} = \beta\,\frac{(p - c) - (r + \delta)\,k\,(1 - s)}{(r + \delta)\,k}"),
            ("Layoffs", r"N_t = N_{t-1} - (1 - \phi)\,(N_{t-1} - \lambda Q_t)\ \text{ when demand falls}"),
            ("Catching up", r"\text{relative income} = \frac{y_{i,t}}{y_{\text{US},t}}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 61", "explainer/industry/data/rows_p61.py"),
              ("The Works' regimes", "explainer/industry/works/regimes.py"),
              ("Steel by country (tables) and the World Bank extract", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=62, level="U", widget="quarter", prereq=(3, 7, 44),
        question="Who is paid to understand industries, and how do they actually do it?",
        story="Three jobs, one craft: a broker's analyst writing a first report, a consultant sizing a market in two weeks, "
              "an investor checking one number. The part runs the craft on one company. The Home Depot's sales equal "
              "about a third of what the Census Bureau counts at building-material and garden stores, so the viewer "
              "forecasts each quarter since 2015 three ways, using only what was public before the company reported: from "
              "the filings alone (average miss 2.9%), from the Census data alone (2.7%, and too low after every "
              "acquisition) and from both (1.9%, unbiased), because only the filings show a 53rd week and the companies "
              "bought (SRS, GMS). On the data as published the day before the third quarter of fiscal 2026 was reported, "
              "with only August out, the forecast missed by 1.3%, and the lazy forecast did better. Then the jobs (BLS: "
              "362,000 financial analysts, 898,000 management analysts), the primer and the 10-K's items, the company "
              "model (transactions times ticket: since 2016 the ticket did the growing), scuttlebutt and alternative "
              "data (Indeed's postings against the official job openings), the law (Dirks, Regulation FD, Galleon, an "
              "expert network's doctor), who pays for research (Merrill's e-mails, the $1.4bn settlement of 2003), how "
              "forecasts are scored (an '80%' range that held two times in three; the Brier score; the series' own "
              "calls), and a withdrawn study of machines beating analysts. Called it? confirms Hindenburg's claim about "
              "Nikola's rolling truck from the SEC's complaint, scores the company's own guidance for 2023 (flat; sales "
              "fell 3.0%) and gives 70% that The Home Depot's fourth-quarter sales top $39.1bn.",
        handoff="Part 63 takes the same craft into six weeks and a data room: due diligence before buying a company.",
        outside="Part 3's accounts, Part 7's market sizing and Part 44's investment banks; Economics, Built Part 57 "
                "(nowcasting) and Part 64; Statistics, Built on forecast scoring and calibration.",
        objectives={
            "U": ["Describe the jobs that analyse companies and industries, and how who pays them shapes their work.",
                  "Explain what a first report on an industry contains and where the answers are in a company's filings.",
                  "Explain where the law draws the line between research and insider trading."],
            "M": ["Forecast a company's quarter from public data and its filings, and score the forecast on held-out "
                  "quarters.",
                  "Build a retailer's sales from transactions and ticket, and run scenarios and sensitivities.",
                  "Build a range from past errors and test how often it holds; compute a Brier score."],
            "D": ["Score a short seller's claim and a company's guidance against the record, and make a dated, scorable "
                  "forecast with a probability."],
            "I": ["Read a 10-K's items, an earnings release's guidance and a measure's definition (comparable sales).",
                  "Read an SEC litigation release, a Supreme Court syllabus and a regulation's text."],
        },
        results=[
            ("The data", r"\hat S_t = \frac{S_{t-4}}{D_{t-4}}\cdot\frac{13}{w_{t-4}}\cdot D_t\cdot\frac{w_t}{13}"),
            ("The data and the filings", r"\hat S_t = \rho_{t-4}\,\frac{\rho_{t-1}}{\rho_{t-5}}\,D_t\,\frac{w_t}{13},\quad "
                                         r"\rho = \frac{S}{D}\cdot\frac{13}{w}"),
            ("A retailer's sales", r"S = \text{transactions}\times\text{ticket} + \text{other sales}"),
            ("The Brier score", r"B = \frac{1}{n}\sum_{i=1}^{n}(p_i - o_i)^2"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 62", "explainer/industry/data/rows_p62.py"),
              ("The Works' analyst", "explainer/industry/works/analyst.py"),
              ("Quarterly filings, public series and occupations", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=63, level="U", widget="dataroom", prereq=(3, 7, 47),
        question="Six weeks to decide whether to buy a company: what do you check?",
        story="A buyer gets a data room, a management presentation in which every chart rises, and six weeks. The part runs "
              "a diligence end to end on an invented company, Cusp Software, which sells practice-management software to "
              "dental offices, whose truth the Works knows and whose deck is generated from it: revenue of $93.9m, up 17%; "
              "adjusted EBITDA of $37.1m; net revenue retention of 105%; churn of 7%; an $8.1bn market; an asking price of "
              "16 times, $593m. The price needs EBITDA to grow 23% a year for five years: the past repeating. The market, "
              "sized from the Census Bureau's 136,140 dental offices, is about $0.82bn, and the company already has 11% of "
              "it; 138 large dental groups own 6% of offices. One customer, a dental service organization, pays 21% of "
              "revenue and renews in 2026; each new cohort of offices leaves faster (22% in the first year against 8%); a "
              "customer's lifetime margin falls from 6.6 to 2.1 times its cost; one-offs recur and development is "
              "capitalized, so $37.1m of adjusted EBITDA is $24.1m of cash. With six turns of debt the seller's case earns "
              "16%, the base case 5%, and the downside loses money and breaks the covenant; the memo bids $400m with five "
              "turns. Risks include Change Healthcare's 2024 outage. Called it? scores HP's purchase of Autonomy ($11.0bn "
              "paid, $8.8bn written down, $200m of resold hardware, £740m of damages), Caterpillar's Siwei (a physical "
              "inventory count, $580m), Microsoft's aQuantive and the acquirers' $240bn loss of 1998-2001; the series gives "
              "90% that The Home Depot records no goodwill impairment for fiscal 2026.",
        handoff="Part 64, the last, runs the whole method on an industry the series has not covered, starting from a blank "
                "page.",
        outside="Part 3's accounts, Part 7's market sizing and Part 47's buyouts; Economics, Built Part 59 (market "
                "definition) and its parts on information and contracts; Statistics, Built on survival curves for cohorts.",
        objectives={
            "U": ["Explain what a buyer checks in diligence and why the question is what must be true for the price.",
                  "Explain how a seller's figures can be true and still mislead: pooled churn, retention, adjusted EBITDA.",
                  "Describe the single points of failure: a customer, a supplier, a regulator, a person."],
            "M": ["Size a market from the bottom up from a census count and reconcile it with a top-down figure.",
                  "Compute cohort retention, customer concentration, lifetime value against acquisition cost and a "
                  "quality-of-earnings bridge.",
                  "Run a leveraged buyout in three cases and find the highest price for a hurdle and the safe leverage."],
            "D": ["Write a two-page memo with a price, conditions and what would change the recommendation, and score a "
                  "deal's announced expectations against its outcome."],
            "I": ["Read an offer announcement, an impairment filing and a court judgment on a failed acquisition.",
                  "Read the Census Bureau's Statistics of US Businesses by industry and enterprise size."],
        },
        results=[
            ("What must be true", r"g = \left(\frac{P\,(1+h)^{5}}{m_{\text{exit}}\;E_0}\right)^{1/5} - 1"),
            ("A market, bottom up", r"M = N_{\text{buyers}} \times s_{\text{spend}}"),
            ("A customer's worth", r"\frac{LTV}{CAC} = \frac{a\,\gamma / c}{CAC}"),
            ("The covenant", r"\frac{D_t}{\text{EBITDA}^{\text{adj}}_t} \le \bar L"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 63", "explainer/industry/data/rows_p63.py"),
              ("The Works' diligence", "explainer/industry/works/diligence.py"),
              ("Health offices by industry and size, and dentists' revenue", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=64, level="U", widget="report", prereq=(2, 7, 62),
        question="Can you take apart an industry the series never covered, starting from nothing?",
        story="The last part runs the series' whole method, from a blank page, on an industry it had left out: death care, "
              "the funeral homes and cemeteries through which nearly every one of America's 3.1 million deaths a year "
              "passes. The sweep finds three listed companies (SCI, the largest, with 1,485 funeral homes and 500 "
              "cemeteries; Carriage Services; Matthews International, which makes caskets and urns) and the state's "
              "statistics: the Census Bureau's deaths and projections, its revenue survey and business counts, the BLS's "
              "funeral prices and jobs, and the FTC's Funeral Rule; it records what it could not get. Demand is deaths: "
              "2.51 million in 2011, 3.44 million in the pandemic year to mid-2021, 3.09 million in 2024, and a projected "
              "3.7 million by 2040. Revenue is $22.6bn (2022), but per death, at constant funeral prices, it fell 15% from "
              "2012 to 2019, while funeral prices rose 3.7% a year against 2.8% for all items since 1987. A model funeral "
              "home of 234 funerals a year takes $1.32m, keeps 25% before head office (SCI's funeral homes 21%), has 71% "
              "of its costs fixed and breaks even at 159 funerals; the viewer guesses what more cremation does to it "
              "(at 75% about a third of the profit goes, at 85% three-fifths), and each point of cremation share takes "
              "$52 a funeral. "
              "Forty-six per cent of funeral firms have fewer than five staff, nine large firms take 21% of receipts, and "
              "SCI handles about 11% of deaths at an 11% return on capital. Deaths, not recessions, make the cycle. The "
              "Board's ten rows are filled but one, value added, marked and bounded; the Census Bureau's 2017 projection "
              "of deaths was 19% low in 2021; and the series leaves three calls on deaths, cremation and the Funeral Rule.",
        handoff="This is the last part: the checklist, the Board, the Register and the calls stay in the repository, and the "
                "method is yours to run on the next industry nobody has explained to you.",
        outside="Every earlier part, above all Part 2's map of the economy, Part 7's market sizing and Part 62's analyst; "
                "Economics, Built on industrial organization; Statistics, Built on demography's projections and their "
                "errors.",
        objectives={
            "U": ["Describe how death care works: the process, the segments, preneed, and who owns the funeral homes.",
                  "Explain why the industry's volume is predictable and its revenue per death is not.",
                  "Explain how a report marks what it could not find instead of guessing."],
            "M": ["Divide an industry's revenue by its customers at constant prices from the Census Bureau's survey, its "
                  "deaths and the CPI.",
                  "Build a model funeral home, find its break-even and the effect of a point of cremation share, and lay "
                  "it beside the largest operator's filing.",
                  "Fill the Board's ten rows from primary sources and bound the one that is missing."],
            "D": ["Write a report on an industry the series never covered, with the checklist, the Board, a model company "
                  "and three scored forecasts."],
            "I": ["Read the Census Bureau's population estimates and projections, its Services Annual Survey and its "
                  "Statistics of US Businesses.",
                  "Read a death-care operator's Form 10-K and the FTC's Funeral Rule."],
        },
        results=[
            ("Revenue per death, at constant prices", r"r_t = \frac{R_t / P_t}{D_t}\,P_{2022}"),
            ("The mix", r"\frac{\partial\,\bar p}{\partial s} = -(p_b - p_c)"),
            ("Break-even", r"Q^{*} = \frac{W + F}{\bar p\,(1-m)}"),
            ("The race", r"g_R \approx g_D - \Delta s\,\frac{p_b - p_c}{\bar p}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 64", "explainer/industry/data/rows_p64.py"),
              ("The Works' report", "explainer/industry/works/report.py"),
              ("Deaths, death care's revenue, firms, prices and jobs", "explainer/industry/data/SOURCES.md")),
    ),
]
