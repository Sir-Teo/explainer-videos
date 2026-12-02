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
]
