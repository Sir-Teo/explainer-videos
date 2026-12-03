"""Called it? (SYLLABUS §2.10): dated forecasts about each industry, other people's and this series' own.

Other people's calls are taken from dated primary documents (or the best surviving record of one) and shown with what
happened.  The series' own calls are logged with the date made, the rule that will score them and the date they come
due; a refresh scores the ones that have come due (SYLLABUS §7, phase 3).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Call:
    part: int
    who: str
    made: str          # ISO date (or month) the call was made
    claim: str
    source: str
    outcome: str = ""  # what happened, with its source; empty while pending
    rule: str = ""     # for the series' own calls: how it will be scored
    due: str = ""      # when it can be scored
    ours: bool = False


CALLS = [
    Call(1, "Steve Ballmer, chief executive of Microsoft", "2007-04",
         "\"There's no chance that the iPhone is going to get any significant market share. No chance.\"",
         "USA Today CEO Forum, 2007-04-29, as quoted by MacRumors 2007-04-30",
         outcome="Apple's share of smartphone shipments was 19.7% in 2025 (IDC) and its iPhone sales $254.1bn in "
                 "fiscal 2026 (10-K): about a fifth of the phones and most of the industry's profit"),
    Call(1, "Industry, Built", "2026-11-23",
         "Smartphone shipments worldwide in calendar 2026 will be below 1.15 billion (2025: 1.26 billion).",
         "This series, Part 1, chapter 15; reasoning: IDC's -7.4% in Q2 and Counterpoint's -20% in Q3 2026",
         rule="IDC's first full-year release for 2026 (preliminary figure); true if below 1,150 million",
         due="2027-01", ours=True),
    Call(2, "Wassily Leontief", "1983",
         "\"The role of humans as the most important factor of production is bound to diminish in the same way that "
         "the role of horses in agricultural production was first diminished and then eliminated by the introduction "
         "of tractors.\"", "Leontief (1983), in The Long-Term Impact of Technology on Employment and Unemployment, "
                          "National Academy of Engineering, p. 3",
         outcome="US payroll employment rose from 90.3 million (1983) to 158.4 million (2025) (BLS via FRED); the "
                 "work moved between industries rather than disappearing, so far"),
    Call(2, "Industry, Built", "2026-11-23",
         "In 2030, health care and social assistance will employ more people than manufacturing and retail trade "
         "combined (2025: 23.3 million against 28.1 million). Probability: 40%.",
         "This series, Part 2, chapter 18; health care added about 0.78 million jobs in 2025, manufacturing and "
         "retail were flat",
         rule="BLS Current Employment Statistics annual averages for 2030: CES6562000001 against MANEMP + USTRADE",
         due="2031-02", ours=True),
    Call(3, "Bethany McLean, Fortune", "2001-03-05",
         "\"How exactly does Enron make its money?\" Enron trades at about 55 times earnings, earns about 7% on its "
         "invested capital, and its operating cash flow fell to $100 million in the first nine months of 2000.",
         "Fortune, \"Is Enron Overpriced?\", 5 March 2001",
         outcome="Enron restated 1997-2000 net income down by $591m (Form 8-K, 8 November 2001) and filed for "
                 "chapter 11 on 2 December 2001 (Form 8-K, 17 December 2001)"),
    Call(3, "Industry, Built", "2026-11-23",
         "Microsoft's free cash flow in fiscal 2027 (operating cash flow less additions to property and equipment) "
         "will be below fiscal 2026's $67.0bn, while its operating income rises above fiscal 2026's $155.2bn. "
         "Probability: 65%.",
         "This series, Part 3, chapter 14; Q1 FY2027 free cash $18.6bn against $25.7bn a year earlier; capex "
         "guidance about $170bn including finance leases",
         rule="Microsoft Form 10-K FY2027, cash-flow statement and income statement: both conditions must hold",
         due="2027-08", ours=True),
    Call(4, "International Energy Agency", "2010-05-11",
         "World solar photovoltaic capacity \"could reach\" 200 GW in 2020, 900 GW in 2030 and 2,000 GW in 2040.",
         "IEA, Technology Roadmap: Solar Photovoltaic Energy (2010), foldout",
         outcome="721 GW were installed by 2020 and 2,397 GW by 2025 (IRENA, via Our World in Data): the roadmap's "
                 "2040 figure was passed fifteen years early"),
    Call(4, "Industry, Built", "2026-11-23",
         "In at least one calendar month of 2027, US utility-scale solar plants will generate more electricity than "
         "US coal plants (electric power sector). Probability: 55%.",
         "This series, Part 4, chapter 12; EIA's November 2026 outlook puts April-June 2027 at 126.0 TWh of solar "
         "against 135.0 TWh of coal, and solar's spring peak meets coal's spring maintenance",
         rule="EIA Electric Power Monthly, net generation by source, electric power sector, final 2027 data: true if "
              "utility-scale solar exceeds coal in any month of 2027",
         due="2028-03", ours=True),
    Call(5, "Warren Buffett, Berkshire Hathaway", "2008-02",
         "Airlines are \"the worst sort of business\": they grow fast, need capital to grow, \"and then earn little or "
         "no money\"; \"a durable competitive advantage has proven elusive ever since the days of the Wright "
         "Brothers.\"", "Berkshire Hathaway, letter to shareholders for 2007, p. 8",
         outcome="Damodaran's figures for US airlines, 2015-2025: return on capital averaged 6.5% a year against an "
                 "average cost of capital of 6.0%: high after consolidation (14-19% in 2015-2019), losses in 2020 "
                 "and 2021, about 8% since"),
    Call(5, "Industry, Built", "2026-11-24",
         "At least seven of the ten US industries with the highest return on capital in Aswath Damodaran's table "
         "for 2025 will be among the twenty highest in his table for 2028. Probability: 75%.",
         "This series, Part 5, chapter 16; in his tables for 2015-2025, seven or more of a year's top ten were in the "
         "top twenty three years later in 7 of 8 windows",
         rule="Damodaran's 'Excess Returns (EVA) by industry, US companies' for 2028, published January 2029: count "
              "the 2025 top ten (by return on capital) among the 2028 top twenty; a renamed or dropped industry "
              "counts as a miss",
         due="2029-01", ours=True),
    Call(6, "Intel (Pat Gelsinger, chief executive)", "2021-03-23",
         "\"IDM 2.0\": Intel would build its way back to leadership, starting with an estimated $20 billion for two "
         "new chip factories in Arizona, announced in the middle of the 2021 chip shortage.",
         "Intel press release, 23 March 2021",
         outcome="Intel's capital spending rose from $14.3bn (2020) to $25.8bn (2023); its operating income fell from "
                 "$19.5bn (2021) to a loss of $11.7bn (2024), and it cut spending to $14.6bn in 2025 (Forms 10-K)"),
    Call(6, "Industry, Built", "2026-11-24",
         "Before the end of 2028, Micron will report a quarter whose revenue is at least 25% below its highest "
         "earlier quarter (so far $54.2bn, the quarter to 3 September 2026). Probability: 55%.",
         "This series, Part 6, chapter 16; after each of Micron's four earlier peaks since 2010, quarterly revenue "
         "fell by 21%, 37%, 43% and 57% within two years; spending was 3.2 times depreciation in fiscal 2026",
         rule="Micron's Forms 10-Q and 10-K: for every fiscal quarter ending on or before 31 December 2028, compare "
              "its three-month revenue with the highest of all earlier quarters; true if any is 25% or more below",
         due="2029-01", ours=True),
    Call(7, "Beverage Marketing Corporation", "2025-05",
         "US bottled water consumption per person (47.3 gallons in 2024) will reach about 50 gallons 'by the end of "
         "this decade or the start of the next'.",
         "Beverage Marketing Corporation, news release, May 2025",
         outcome="pending: 46.4 gallons in 2023, 47.3 in 2024 (the same release)"),
    Call(7, "Industry, Built", "2026-11-24",
         "The Census Bureau's shipments of US bottled water manufacturers for 2026 will be above $7.5bn (2024: $7.46bn). "
         "Probability: 65%.",
         "This series, Part 7, chapter 14; reasoning: volume growing about 2% a year (Beverage Marketing), producer "
         "prices flat since 2023, against a series that fell from $8.7bn to $7.2bn in 2023",
         rule="the Annual Integrated Economic Survey's first published figure for 2026 (FRED AIES312112RCTUS); true if "
              "above 7,500,000 thousand dollars",
         due="2028-06", ours=True),
    Call(8, "M. King Hubbert, Shell Development Company", "1956-03",
         "US crude oil production 'must culminate at about 1965' if the ultimate is 150 billion barrels, or 'about "
         "1970' if it is 200 billion; world production would peak 'at about the year 2000'.",
         "Hubbert, 'Nuclear Energy and the Fossil Fuels', American Petroleum Institute, San Antonio, March 1956",
         outcome="US production peaked in 1970 at 9.64m b/d and fell to 5.0m b/d in 2008; shale then took it to 13.66m "
                 "b/d in 2025, and cumulative output passed 258bn barrels. World crude output reached 84.5m b/d in "
                 "2025 (EIA). Right on the date of the US peak, wrong on the ultimate and on the world."),
    Call(8, "Industry, Built", "2026-11-24",
         "Brent crude will average less than $90 a barrel in 2027 (EIA's November 2026 forecast: $86). Probability: 60%.",
         "This series, Part 8, chapter 16; reasoning: shut-ins down from 10.9m b/d (May) to 2.5m (October), demand "
         "recovering, stocks to be rebuilt; against: the strait's flows remain at risk, and stocks are low",
         rule="EIA's annual average Europe Brent spot price FOB for 2027 (series RBRTE), as first published; true if "
              "below $90.00",
         due="2028-01", ours=True),
    Call(9, "Paul Ehrlich (with John Harte and John Holdren)", "1980-09-29",
         "A basket of $200 each of chromium, copper, nickel, tin and tungsten, bought in 1980, would be worth more, after "
         "inflation, in 1990: the metals would grow scarcer.",
         "Paul Sabin, The Bet (Yale, 2013); the wager with Julian Simon was formalized on 29 September 1980",
         outcome="All five real prices fell; in October 1990 Ehrlich mailed Simon a cheque for $576.07. On USGS's yearly "
                 "unit values the basket fell to about $625 in 1980 dollars; over every ten-year window from 1900-1910 to "
                 "2009-2019, Ehrlich would have won 61% of the time."),
    Call(9, "Industry, Built", "2026-11-24",
         "Escondida will produce less than 1,100 thousand tonnes of copper in BHP's fiscal year to June 2027 (FY2025: "
         "1,305 kt; FY2026 guidance 1,150-1,250 kt). Probability: 75%.",
         "This series, Part 9, chapter 14; reasoning: the feed grade falls from 1.02% to about 0.85% in FY2026 and BHP's "
         "medium-term outlook is 900-1,000 kt a year for FY2027-FY2031; against: leaching and higher throughput beat "
         "expectations in FY2025",
         rule="BHP's operational review or annual report for the year to 30 June 2027: Escondida copper production, 100% "
              "basis; true if below 1,100 kt",
         due="2027-08", ours=True),
    Call(10, "Paul Ehrlich", "1968",
         "\"The battle to feed all of humanity is over.\" The Population Bomb predicted that hundreds of millions of "
         "people would starve to death in the coming decades, whatever crash programmes were started.",
         "Paul R. Ehrlich, The Population Bomb (Ballantine, 1968); Smithsonian Magazine (January 2018)",
         outcome="Food supply per person rose: the world's from about 2,180 kilocalories a day in 1961 to about 3,010 in "
                 "2024, India's from about 2,060 to 2,720 and China's from about 1,430 to 3,500 (FAO via Our World in "
                 "Data), while the world's population more than doubled. Famines still struck, but nothing on the "
                 "predicted scale."),
    Call(10, "Industry, Built", "2026-11-27",
         "In USDA's next food dollar release (covering 2026), the farm share of the US food dollar for 2026 will be "
         "higher than for 2025 in the same release (12.6 cents in the November 2026 release). Probability: 70%.",
         "This series, Part 10, chapter 14; reasoning: the world prices of maize, wheat, soybeans and beef averaged 5-18% "
         "more in January-September 2026 than a year earlier, and the farm share has moved with farm prices; against: "
         "the shift of spending to restaurants, and revisions",
         rule="USDA ERS Food Dollar Series, release covering 2026 (expected late 2027): all-food farm share, 2026 against "
              "2025 in that same release; true if 2026 is higher",
         due="2027-12", ours=True),
    Call(11, "World Steel Association, Short Range Outlooks", "2022-10",
         "Each October, a forecast of China's steel demand for the year ahead: flat in 2023 (October 2022), flat in 2024 "
         "(October 2023), down 1.0% in 2025 (October 2024), down 1.0% in 2026 (October 2025).",
         "worldsteel press releases of 19 October 2022, 17 October 2023, 14 October 2024 and 13 October 2025",
         outcome="China's apparent steel use fell 2.3% in 2023, 5.4% in 2024 and 7.1% in 2025 (World Steel in Figures "
                 "2026; worldsteel itself cites 'a 7.1% contraction' for 2025 in April 2026): each year-ahead forecast was "
                 "too high, and in October 2026 the 2026 forecast was cut to -2.0%"),
    Call(11, "Industry, Built", "2026-11-27",
         "When worldsteel publishes China's steel demand for 2026 (its April 2027 Short Range Outlook), it will show a "
         "fall of more than 2.0%, the figure it forecast in October 2026. Probability: 70%.",
         "This series, Part 11, chapter 14; reasoning: the October forecasts were too high three years running, and "
         "China's crude steel output was 2.8% lower in January-October 2026 than a year before (worldsteel, 24 November "
         "2026); against: exports and manufacturing holding up, and revisions",
         rule="worldsteel Short Range Outlook, April 2027: the change in China's steel demand (apparent use of finished "
              "steel) in 2026; true if below -2.0%", due="2027-04", ours=True),
    Call(12, "US Energy Information Administration, Annual Energy Outlook 2005", "2005-02",
         "Projections for 2025: US net imports of LNG rising from 0.4 trillion cubic feet (2003) to 6.4; bulk chemical "
         "output growing 1.0% a year (1.7% in AEO2004); agricultural chemicals, nitrogen fertilizers included, 0.6% a "
         "year (cut from 1.3%) because of 'increased competition from foreign suppliers due to relatively high U.S. "
         "natural gas prices'.", "EIA, Annual Energy Outlook 2005 (DOE/EIA-0383(2005))",
         outcome="America exported 5.5 trillion cubic feet of LNG in 2025 (EIA); US ammonia output grew 2.3% a year, "
                 "2003-2025 (USGS); the Federal Reserve's index of basic chemicals 0.5% a year, plastics and resins 0.0%, "
                 "all chemicals -0.1%: right that bulk chemicals would grow slowly, wrong about the gas that would "
                 "bring fertilizer back"),
    Call(12, "Industry, Built", "2026-11-27",
         "Germany's chemical output (Eurostat, manufacture of chemicals, C20, seasonally and calendar adjusted, "
         "2021 = 100) will average below 79.8 in 2027, at least 20% below its 2021 level. Probability: 75%.",
         "This series, Part 12, chapter 13; reasoning: European gas at about eight times America's in September 2026, "
         "the index at 77.0 that month and closures announced (Dow's Böhlen cracker by the end of 2027); against: "
         "a fall in gas prices, a recovery in demand, revisions",
         rule="Eurostat sts_inpr_m, C20, Germany, SCA, I21: the mean of the twelve monthly values for 2027 as first "
              "published in full; true if below 79.8",
         due="2028-03", ours=True),
    Call(13, "US Energy Information Administration, Annual Energy Outlook 2005", "2005-02",
         "Total US electricity consumption, purchases and on-site generation, rising from 3,657 billion kWh in 2003 to "
         "5,467 billion in 2025 (1.8% a year), led by 'rapid growth in electricity use for computers, office equipment, "
         "and a variety of electrical appliances'.", "EIA, Annual Energy Outlook 2005 (DOE/EIA-0383(2005))",
         outcome="US electricity end use was 4,195 billion kWh in 2025 (EIA, Monthly Energy Review, Table 7.6): growth of "
                 "0.6% a year, and sales were flat from 2007 to 2021; growth returned from 2022, with data centres"),
    Call(13, "Industry, Built", "2026-11-27",
         "US retail sales of electricity in 2027 will be more than 1.5% above 2026's. Probability: 65%.",
         "This series, Part 13, chapter 13; reasoning: sales grew 2.6% in 2024, 2.1% in 2025 and 2.0% in January-August "
         "2026 (EIA), with data centres' use projected at 325-580 TWh by 2028 (LBNL for DOE) and utilities' capital "
         "spending rising; against: weather, a slowdown, efficiency, delays in connecting new load",
         rule="EIA, Monthly Energy Review, Table 7.6, total retail sales (ESTCPUS), the first annual figures for 2027 and "
              "2026 as published together; true if 2027 exceeds 2026 by more than 1.5%",
         due="2028-03", ours=True),
    Call(14, "US Environmental Protection Agency", "1989-02",
         "\"One-third of the nation's landfills will be full by 1991\"; \"we're running out of space to bury it in "
         "existing landfills\".", "EPA, The Solid Waste Dilemma: An Agenda for Action (EPA/530-SW-89-019, February 1989)",
         outcome="Small landfills did close: 7,924 in 1988, 1,908 in 2009 (EPA, 2009 Facts and Figures, which found that "
                 "'at the national level, capacity does not appear to be a problem'). But the tonnage landfilled stayed "
                 "near 140 million tons a year to 2018 (EPA), in fewer, larger, lined landfills; in 2025 Waste "
                 "Management reported about 38 years of permitted life and Republic as much airspace at the end of the "
                 "year as at the start (Forms 10-K)"),
    Call(14, "Industry, Built", "2026-11-27",
         "The US consumer price index for water and sewerage maintenance will average more than 4.0% higher in 2027 "
         "than in 2026. Probability: 70%.",
         "This series, Part 14, chapter 13; reasoning: the index has never fallen since 1953, rose 4.2-5.2% a year in "
         "2022-2025 and 4.9% in January-September 2026 over a year earlier (BLS), with $625bn of drinking water and "
         "$630bn of clean water needs (EPA) to be paid through bills; against: lower general inflation, as in "
         "2017-2021 when it rose 3.1-3.7% a year",
         rule="BLS, CPI-U, US city average, not seasonally adjusted, CUUR0000SEHG01: the annual average for 2027 against "
              "2026's as first published together; true if more than 4.0% higher",
         due="2028-01", ours=True),
    Call(15, "Gordon E. Moore, Fairchild Semiconductor", "1965-04-19",
         "\"The complexity for minimum component costs has increased at a rate of roughly a factor of two per year ... "
         "by 1975, the number of components per integrated circuit for minimum cost will be 65,000.\"",
         "G. E. Moore, 'Cramming more components onto integrated circuits', Electronics 38 (8), 19 April 1965",
         outcome="In 1975 Moore plotted a 16,384-bit charge-coupled memory chip at the complexity the annual doubling "
                 "predicted, and revised the slope to a doubling every two years ('Progress in Digital Integrated "
                 "Electronics', IEDM 1975); transistors per microprocessor then doubled about every 2.0 years from 1971 "
                 "to 2021 (Rupp, via Our World in Data)"),
    Call(15, "World Semiconductor Trade Statistics (WSTS)", "2025-12",
         "World semiconductor sales in 2026 of $975.5 billion, up 26.3% ('Global Semiconductor Market Approaches $1T in "
         "2026'), with memory at $294.8 billion.", "WSTS, Autumn 2025 forecast (released December 2025)",
         outcome="Sales were $702 billion in the first half of 2026 (WSTS) and $517.7 billion in the third quarter (SIA, "
                 "3 November 2026): $1.22 trillion by September. WSTS raised its 2026 forecast to $1,511 billion in May "
                 "and $1,655 billion in August 2026; its May forecast for memory was $803.9 billion"),
    Call(15, "Industry, Built", "2026-11-27",
         "World semiconductor sales in 2026, as WSTS first reports the full year, will be more than $1.8 trillion. "
         "Probability: 65%.",
         "This series, Part 15, chapter 13; reasoning: $1,219.7 billion was sold by September (WSTS's first half plus "
         "SIA's third quarter), so the fourth quarter needs about $580 billion, 12% more than the third, after growth of "
         "more than 20% a quarter for three quarters (SIA); against: memory booms end abruptly, and buyers who stocked "
         "up early stop ordering",
         rule="WSTS's first release of world semiconductor sales for the calendar year 2026 (its Q4 release, or SIA's "
              "annual release of WSTS data); true if above $1,800 billion",
         due="2027-03", ours=True),
    Call(16, "Howard Lutnick, US Secretary of Commerce", "2025-04-06",
         "\"The army of millions and millions of human beings screwing in little- little screws to make iPhones, that "
         "kind of thing is going to come to America. It's going to be automated.\"",
         "CBS News, transcript of Face the Nation with Margaret Brennan, 6 April 2025",
         outcome="US imports of smartphones were $52.4bn in 2025 against $51.5bn in 2024 (UN Comtrade, HS 851713), from "
                 "China $23.7bn (2024: $41.7bn) and from India $22.1bn (2024: $7.0bn); US employment in computer and "
                 "electronic products manufacturing averaged 1.00 million in 2025 against 1.03 million in 2024 (BLS). "
                 "Not so far: assembly moved to India, not to America"),
    Call(16, "Industry, Built", "2026-11-27",
         "India will supply more than half of the United States' smartphone imports, by value, in calendar 2026. "
         "Probability: 55%.",
         "This series, Part 16, chapter 13; reasoning: India supplied 58% from January to August 2026 (UN Comtrade), but "
         "in September-December 2025 China supplied most of the launch months; if those months repeat, the year ends near "
         "50.1%",
         rule="UN Comtrade, reporter United States, imports, HS 851713, annual 2026: partner India over partner World, as "
              "first published; true if above 50%",
         due="2027-06", ours=True),
    Call(17, "Tesla Motors", "2016-05-04",
         "\"we have decided to advance our 500,000 total unit build plan (combined for Model S, Model X, and Model 3) to "
         "2018, two years earlier than previously planned\"",
         "Tesla Motors, First Quarter 2016 Update (Form 8-K, Exhibit 99.1, filed 4 May 2016)",
         outcome="Tesla produced 254,530 vehicles in 2018 and 509,737 in 2020 (Forms 10-K): the plan was met on its "
                 "original date, two years after the accelerated one"),
    Call(17, "US Energy Information Administration", "2017-01",
         "Battery electric and plug-in hybrid vehicles would be 3.7% of new US light-vehicle sales in 2020 and 8.4% in "
         "2025 (Annual Energy Outlook 2017, Reference case)",
         "EIA, Annual Energy Outlook 2017, supplement table 39",
         outcome="2.3% in 2020 and 10% in 2025 (IEA, Global EV Outlook 2026): too high early, too low late, close in the end"),
    Call(17, "China's Ministry of Industry and Information Technology, NDRC and MOST", "2017-04-06",
         "New energy vehicle production and sales of 2 million a year by 2020; above 20% of vehicle production and sales by "
         "2025 (restated by the State Council in October 2020 as 'about 20%' of new vehicle sales)",
         "汽车产业中长期发展规划 (工信部联装〔2017〕53号); 新能源汽车产业发展规划（2021—2035年） (国办发〔2020〕39号)",
         outcome="1.37 million in 2020 and 47.9% of sales in 2025 (CAAM, via the China Securities Journal and Xinhua): short "
                 "at first, then more than twice the target"),
    Call(17, "Industry, Built", "2026-11-27",
         "The electric share of new cars sold worldwide in 2026, as the IEA counts it, will be below 32%, the figure a "
         "logistic curve fitted to 2021-2025 points to (2025: 25%). Probability: 65%.",
         "This series, Part 17, chapter 15; reasoning: China is already above half of sales, the US repealed its tax "
         "credits in 2025, and the fitted curve ran ahead of the actual figure for 2025",
         rule="IEA, Global EV Outlook 2027 (or its data explorer), world electric car sales share for 2026 as first "
              "published; true if below 32%",
         due="2027-06", ours=True),
    Call(18, "The Boeing Company", "2006-02",
         "\"In early 2004, we received the initial launch order for the 787 ... Entry into service is targeted for 2008.\"",
         "The Boeing Company, Form 10-K 2005",
         outcome="\"We delivered the first 787-8 airplane in September 2011\" (Form 10-K 2011): three years late"),
    Call(18, "The Boeing Company", "2014-02",
         "\"In November 2013 we launched the 777X and first delivery is expected in 2020.\"",
         "The Boeing Company, Form 10-K 2013",
         outcome="Not delivered by November 2026; 'We continue to expect first delivery of the 777-9 to occur in 2027' (Form "
                 "10-Q, third quarter of 2026), after reach-forward losses of $3.5bn in 2024 and $4.9bn in 2025"),
    Call(18, "Industry, Built", "2026-11-27",
         "Boeing will deliver its first 777-9 to a customer by 31 December 2027, as it now expects. Probability: 55%.",
         "This series, Part 18, chapter 13; reasoning: Boeing's last two new-model targets slipped three and seven years, "
         "but this one is a year away, with the final phases of flight testing expected to be approved by the end of 2026 "
         "and an engine durability fix still to certify",
         rule="The Boeing Company, Form 10-K 2027: true if it reports one or more 777X (777-9) deliveries in 2027 or a first "
              "777-9 delivery dated in 2027",
         due="2028-02", ours=True),
    Call(19, "International Federation of Robotics", "2022-10-13",
         "\"global robot installations are expected to grow by 10% to almost 570,000 units in 2022 ... From 2022 to 2025, "
         "average annual growth rates in the medium to upper single-digit range are forecast\"",
         "IFR press release, 13 October 2022 (World Robotics 2022)",
         outcome="552,946 robots installed in 2022 (IFR, 24 September 2024), 3% short; 'more than 600,000' in 2025 (IFR, 24 "
                 "September 2026), below the 660,000 to 740,000 the growth range implied"),
    Call(19, "International Federation of Robotics", "2024-09-24",
         "\"Global robot installations are expected to level off at 541,000 units\" in 2024",
         "IFR press release, 24 September 2024 (World Robotics 2024)",
         outcome="About 542,000 installed in 2024 (IFR via the AI Index Report 2026): right on"),
    Call(19, "Industry, Built", "2026-11-27",
         "World installations of industrial robots in 2026 will come in below the IFR's forecast of 655,000. Probability: 55%.",
         "This series, Part 19, chapter 11; reasoning: the IFR's medium-term forecast of 2022 ran high and Japan and Germany "
         "bought fewer robots in 2025, but its one-year forecasts have been close and China's installations rose 20%",
         rule="IFR, World Robotics press release of autumn 2027: world installations in 2026 as first published; true if "
              "below 655,000",
         due="2027-10", ours=True),
    Call(20, "Eli Lilly and Company", "2025-02-06",
         "\"2025 guidance issued with revenue in the range of $58.0 billion to $61.0 billion\"",
         "Eli Lilly and Company, Form 8-K of 6 February 2025 (Exhibit 99, fourth-quarter 2024 results)",
         outcome="Revenue of $65.179bn in 2025 (Form 10-K 2025), 6.9% above the top of the range"),
    Call(20, "Eli Lilly and Company", "2026-02-04",
         "\"2026 guidance issued with revenue in the range of $80 billion to $83 billion\"",
         "Eli Lilly and Company, Form 8-K of 4 February 2026 (Exhibit 99, fourth-quarter 2025 results)",
         outcome="Pending; raised to $91.0 billion to $92.0 billion on 29 October 2026 (Form 8-K, Exhibit 99), after "
                 "third-quarter revenue of $24.397bn, up 39%"),
    Call(20, "Industry, Built", "2026-11-27",
         "Eli Lilly's revenue for 2026 will be at least $92.0 billion, the top of its raised range. Probability: 55%.",
         "This series, Part 20, chapter 12; reasoning: Lilly beat the top of its 2025 range by 7% and has raised its 2026 "
         "range twice, but a raise in late October leaves one quarter to surprise and its realized US prices are falling",
         rule="Eli Lilly and Company, Form 8-K with its fourth-quarter 2026 results or Form 10-K 2026: total revenue for 2026 "
              "as first reported; true if $92.0 billion or more",
         due="2027-02", ours=True),
    Call(21, "Intuitive Surgical", "2025-01-23",
         "\"The Company expects worldwide da Vinci procedures to increase approximately 13% to 16% in 2025\"",
         "Intuitive Surgical, Inc., Form 8-K of 23 January 2025 (Exhibit 99.1, fourth-quarter 2024 results)",
         outcome="Approximately 18% growth, 3,153,000 procedures (Form 10-K 2025): above the top of the range"),
    Call(21, "Intuitive Surgical", "2026-01-22",
         "\"Worldwide da Vinci procedure growth of approximately 13% to 15% in 2026\"",
         "Intuitive Surgical, Inc., Form 8-K of 22 January 2026 (Exhibit 99.1, fourth-quarter 2025 results)",
         outcome="Pending; narrowed to 14% to 15% on 20 October 2026, 'closer to the midpoint', after nine months at about "
                 "15% and a third quarter at about 14%"),
    Call(21, "Industry, Built", "2026-11-27",
         "Intuitive will report worldwide da Vinci procedure growth of 15% or more for 2026. Probability: 45%.",
         "This series, Part 21, chapter 11; reasoning: nine months grew about 15% and Intuitive beat its 2025 range, but the "
         "third quarter slowed to 14% and the company points to the middle of a 14-15% range",
         rule="Intuitive Surgical, Form 8-K with its fourth-quarter 2026 results (January 2027): worldwide da Vinci procedure "
              "growth for 2026 as it reports it; true if 15% or more",
         due="2027-01", ours=True),
    Call(22, "The Procter & Gamble Company", "2024-07-30",
         "\"The Company expects organic sales growth in the range of three to five percent\" for fiscal 2025",
         "The Procter & Gamble Company, Form 8-K of 30 July 2024 (Exhibit 99.1)",
         outcome="Organic sales up 2% in fiscal 2025 (Form 10-K for fiscal 2025): below the bottom of the range"),
    Call(22, "The Procter & Gamble Company", "2025-07-29",
         "\"The Company expects organic sales growth in the range of flat to up four percent\" for fiscal 2026",
         "The Procter & Gamble Company, Form 8-K of 29 July 2025 (Exhibit 99.1)",
         outcome="Organic sales up 1% in fiscal 2026 (Form 10-K for fiscal 2026): inside the range, in its lower half"),
    Call(22, "The Procter & Gamble Company", "2026-07-29",
         "\"The Company also expects organic sales growth in the range of one to three percent\" for fiscal 2027",
         "The Procter & Gamble Company, Form 8-K of 29 July 2026 (Exhibit 99.1)",
         outcome="Pending; first quarter of fiscal 2027 up 4% organically, guidance maintained (Form 8-K of 22 October 2026)"),
    Call(22, "Industry, Built", "2026-11-27",
         "P&G's organic sales growth for fiscal 2027 will be 3% or more, the top of its range. Probability: 40%.",
         "This series, Part 22, chapter 10; reasoning: a 4% first quarter with volume back, but about $1 billion after tax "
         "of higher costs, a forecast left unchanged, and two years at or below the lower part of its range",
         rule="The Procter & Gamble Company, Form 8-K with its fiscal 2027 results or Form 10-K for fiscal 2027: organic "
              "sales growth for the year as reported; true if 3% or more",
         due="2027-08", ours=True),
    Call(23, "Industria de Diseño Textil (Inditex)", "2026-03",
         "\"For 2026, Inditex expects a stable gross margin (+/-50 bps)\", against 58.3% in FY2025",
         "Inditex, FY2025 results (to 31 January 2026)",
         outcome="Pending; gross margin of 58.7% in 1H2026, 40 basis points above 1H2025, guidance repeated (interim 1H2026 "
                 "results)"),
    Call(23, "Industry, Built", "2026-11-27",
         "Inditex's gross margin for FY2026, the year to January 2027, will be 58.5% or more. Probability: 55%.",
         "This series, Part 23, chapter 11; reasoning: the first half ran at 58.7%, up 40 basis points, and the second half "
         "needs about 58.3% if its sales grow as the first half's did, about last year's 58.2%; but the second half holds "
         "the winter sale, whose quarter ran at 54.8% last year, and 58.5% sits near the top of the guidance",
         rule="Inditex, FY2026 results (March 2027): gross margin for the year as reported; true if 58.5% or more",
         due="2027-03", ours=True),
    Call(24, "California High-Speed Rail Authority", "2008-11",
         "The backbone from Los Angeles and Anaheim to San Francisco 'is expected to cost about $33 billion, in 2008 dollars'",
         "California High-Speed Rail Authority, Business Plan, November 2008",
         outcome="The 2026 Business Plan puts Phase 1 at $126.1 billion by a cheaper route, finished in 2039 with full service "
                 "in 2040, and the full buildout as first designed at about $231.3 billion in today's dollars; the first "
                 "stretch, Merced to Bakersfield, at $35.7 billion, finished in 2032"),
    Call(24, "California High-Speed Rail Authority", "2026-06",
         "Merced to Bakersfield: completion in 2032, 2033 the first full year of service",
         "California High-Speed Rail Authority, 2026 Business Plan",
         outcome="Pending; the 2026 plan moved completion back a year; 81 of 119 Central Valley miles built and ready for rail"),
    Call(24, "Industry, Built", "2026-11-27",
         "California's high-speed trains will not carry fare-paying passengers between Merced and Bakersfield before 1 "
         "January 2034. Probability: 70%.",
         "This series, Part 24, chapter 10; reasoning: about one large project in ten is on schedule (Flyvbjerg); the "
         "segment was moved back a year in 2026; track, electrification and trains were still to be procured; against: 81 "
         "of 119 miles of guideway built",
         rule="The California High-Speed Rail Authority's own reports at the end of 2033: true if no fare-paying passenger "
              "service between Merced and Bakersfield has begun before 1 January 2034",
         due="2034-01", ours=True),
    Call(25, "D.R. Horton", "2025-10-28",
         "For fiscal 2026: consolidated revenues of $33.5 billion to $35.0 billion and 86,000 to 88,000 homes closed",
         "D.R. Horton, Inc., Form 8-K of 28 October 2025",
         outcome="Missed: 84,202 homes closed and consolidated revenues of $33.0 billion in fiscal 2026 (Form 8-K of 29 October "
                 "2026); fiscal 2027 guided to 79,000-84,000 homes and $30-32 billion"),
    Call(25, "Fannie Mae", "2026-02",
         "Total single-family mortgage originations will increase from about $1.94 trillion in 2025 'by approximately 24%' "
         "in 2026, to about $2.41 trillion, refinancings from $560 billion to $917 billion",
         "Fannie Mae, Form 10-K for 2025",
         outcome="Pending; the thirty-year rate averaged about 6.1% in the first quarter of 2026, then rose above 7% in October "
                 "(Freddie Mac via FRED)"),
    Call(25, "Industry, Built", "2026-11-27",
         "D.R. Horton will close fewer than 81,500 homes in fiscal 2027, the year to 30 September 2027, the middle of its "
         "own guided range. Probability: 60%.",
         "This series, Part 25, chapter 9; reasoning: it closed 84,202 homes in fiscal 2026, below the bottom of its range; "
         "fourth-quarter orders fell 7% to 18,619; the thirty-year rate passed 7% in October 2026; against: the range was "
         "already cut, and it held its volume in a year it called challenging",
         rule="D.R. Horton's fiscal 2027 results (Form 8-K, October 2027): homes closed as reported; true if fewer than 81,500",
         due="2027-10", ours=True),
    Call(26, "The We Company (WeWork)", "2019-08-14",
         "'Among the approximately 255 million potential members across our 280 target cities globally, we estimate a total "
         "opportunity of $3.0 trillion'",
         "The We Company, Form S-1 of 14 August 2019",
         outcome="Its revenue was $2.6-3.5 billion a year from 2019 to 2022, with a net loss every year; WeWork Inc. filed for "
                 "Chapter 11 on 6 November 2023 (Forms 10-K via SEC company facts; Form 8-K of 7 November 2023)"),
    Call(26, "BXP", "2026-02",
         "'we remain on track to achieve occupancy improvements by year-end 2026, consistent with the targets outlined at our "
         "September 2025 Investor Day' (86.7% occupied at the end of 2025)",
         "BXP, Inc., Form 10-K for 2025",
         outcome="Pending; 89.4% occupied and 91.9% leased at 30 September 2026, the fourth quarterly gain in a row (Form 8-K of "
                 "27 October 2026)"),
    Call(26, "Industry, Built", "2026-11-27",
         "BXP's total portfolio occupancy will be 91.0% or more at 31 December 2027. Probability: 55%.",
         "This series, Part 26, chapter 10; reasoning: 91.9% was already leased in September 2026, occupancy had risen four "
         "quarters running and new office construction had 'effectively halted'; against: occupancy fell every year from 2019 "
         "to 2025, San Francisco was 77% let, and tenants leaving at the end of their leases or a weaker economy could undo it",
         rule="BXP's results for 2027 (Form 8-K or 10-K, early 2028): total (in-service) portfolio occupancy at 31 December "
              "2027 as reported; true if 91.0% or more",
         due="2028-01", ours=True),
    Call(27, "ZIM Integrated Shipping Services", "2026-08-19",
         "Full-year 2026 Adjusted EBITDA between $2.0 billion and $2.4 billion (no guidance had been given in March because of "
         "the proposed sale to Hapag-Lloyd)",
         "ZIM, second-quarter 2026 results (Form 6-K of 19 August 2026)",
         outcome="Raised to $2.7-3.0 billion on 6 October and $3.3-3.5 billion on 18 November 2026 (Forms 6-K); the year's "
                 "outcome comes with ZIM's or Hapag-Lloyd's results for 2026"),
    Call(27, "Alphaliner, as quoted by ZIM", "2021-12-31",
         "Container shipping demand 'projected to increase by 6.7%' against fleet growth of 4.5% in 2021, 'therefore the "
         "increase in ship capacity is expected to be less than the increase in demand for container shipping for a second "
         "consecutive year'",
         "ZIM Integrated Shipping Services, Form 20-F for 2021",
         outcome="The boom's orders arrived: fleet growth of 10.3% in 2024 and 7.3% in 2025 against demand growth of 3.5% in "
                 "2025 (Alphaliner via ZIM's Form 20-F for 2025); ZIM's average freight fell from $3,240 a TEU in 2022 to "
                 "$1,203 in 2023"),
    Call(27, "Industry, Built", "2026-11-27",
         "Hapag-Lloyd's purchase of ZIM will be completed by 30 June 2027. Probability: 60%.",
         "This series, Part 27, chapter 10; reasoning: agreed on 16 February 2026, approved by ZIM's shareholders on 30 April "
         "and targeted to close in the first quarter of 2027, leaving a quarter to spare; against: the State of Israel's "
         "Special State Share, the termination of the original application and the need to file a new one",
         rule="Hapag-Lloyd's or ZIM's announcements: true if the acquisition is completed on or before 30 June 2027",
         due="2027-07", ours=True),
    Call(28, "The United States Congress", "1978-10-24",
         "The Airline Deregulation Act: 'to encourage, develop, and attain an air transportation system which relies on "
         "competitive market forces to determine the quality, variety, and price of air services'",
         "Public Law 95-504, 92 Stat. 1705",
         outcome="On price, delivered: American airline fares fell 43% after inflation from 2000 to 2025 (BLS CPI) and "
                 "boardings reached 983 million in 2024 (BTS). The airlines kept about three cents of each dollar of revenue "
                 "over 2009-2025, and four carriers took 87% of the revenue of eight listed American airlines in 2025 "
                 "(Forms 10-K)"),
    Call(28, "Delta Air Lines", "2026-01-13",
         "Full-year 2026 earnings per share of $6.50 to $7.50, about 20% more than in 2025 (repeated in July)",
         "Delta Air Lines, results release of 13 January 2026 (Form 8-K)",
         outcome="Cut to $5.10-5.60 on 9 October 2026, 'absorbing a $6 billion increase in fuel costs' after the Strait of "
                 "Hormuz closed; the year's outcome comes with Delta's results in January 2027"),
    Call(28, "Industry, Built", "2026-11-27",
         "The price of kerosene-type jet fuel on the US Gulf Coast will average more than $3.00 a gallon over 2027. "
         "Probability: 40%.",
         "This series, Part 28, chapter 9; reasoning: it averaged $3.25 in the first eight months of 2026 with the Strait of "
         "Hormuz all but shut, and $3.72 in August; against: it averaged $2.12 in 2025, disruptions end, high prices bring out "
         "supply, and Frontline expects the Middle East's production to be restored",
         rule="The EIA's monthly Gulf Coast kerosene-type jet fuel price (FRED: MJFUELUSGULF), the mean of January to December "
              "2027 as first published; true if above $3.00",
         due="2028-02", ours=True),
    Call(29, "The United States Congress", "1980-10-14",
         "The Staggers Rail Act: 'The purpose of this Act is to provide for the restoration, maintenance, and improvement of "
         "the physical facilities and financial stability of the rail system of the United States'",
         "Public Law 96-448, 94 Stat. 1895",
         outcome="Financial stability, achieved: the four large American railways' operating ratios fell from about 75% in "
                 "2009 to 59.8-67.9% in 2025 (Forms 10-K), against truckload carriers' 97-100%; rail prices after inflation "
                 "fell 32% from 1981 to 2001 and in 2025 were 13% below 1981's (BLS PPI and CPI)"),
    Call(29, "Aurora Innovation", "2022-03",
         "'We plan to initially launch Aurora Horizon, our driverless trucking product, in late 2023 in Texas'",
         "Aurora Innovation, Form 10-K for 2021",
         outcome="Launched in April 2025 with Hirschbach and Uber Freight (Form 10-K for 2025); 500,000 driverless miles by "
                 "September 2026 and 20+ driverless trucks built; Aurora now aims 'to exit 2027 with more than 1,000 "
                 "driverless trucks in operation' (third-quarter 2026 letter), to be scored in 2028"),
    Call(29, "Industry, Built", "2026-11-27",
         "Union Pacific will complete its acquisition of Norfolk Southern on or before 31 December 2027. Probability: 40%.",
         "This series, Part 29, chapter 10; reasoning: both companies' shareholders approved in November 2025, the Surface "
         "Transportation Board accepted the revised application on 28 May 2026 and adopted a procedural schedule on 18 August, "
         "and the companies expect completion 'in the second half of 2027'; against: the first application was rejected as "
         "incomplete, parties moved to dismiss, and a review of this size with conditions to negotiate can run past 2027",
         rule="Union Pacific's or Norfolk Southern's announcements: true if the acquisition is completed on or before "
              "31 December 2027",
         due="2028-01", ours=True),
    Call(30, "DISH Network", "2020-02",
         "'we committed to offer 5G broadband service to at least 70% of the U.S. population and to have deployed a core "
         "network no later than June 14, 2023' (600 MHz licences), as it set out to become a fourth national network",
         "DISH Network, Form 10-K for 2019",
         outcome="The build-out requirements were met, but in August 2025 EchoStar (formerly DISH) 'terminated our deployment of "
                 "our 5G Network', sold spectrum to AT&T for $22.65bn (closed 28 July 2026) and to SpaceX for about $20bn, "
                 "and moved its customers onto AT&T's network (EchoStar, Form 10-K for 2025; AT&T, 10-Q for 2026 Q3)"),
    Call(30, "Industry, Built", "2026-11-27",
         "Comcast will report fewer total domestic broadband customers at 31 December 2027 than at 31 December 2026. "
         "Probability: 80%.",
         "This series, Part 30, chapter 10; reasoning: it lost 411,000 in 2024 and 711,000 in 2025, its 2026 filings attribute "
         "lower broadband revenue to fewer customers and lower rates, and fixed wireless and fibre keep adding homes; against: "
         "new pricing and bundles with its mobile service could stop the loss",
         rule="Comcast's Form 10-K for 2027: total domestic broadband customers at the two year-ends as reported; unscored if "
              "Comcast no longer reports the figure",
         due="2028-02", ours=True),
    Call(31, "Kroger", "2021-03",
         "'The future success of the digital business will also depend on the efficiency and cost effectiveness of "
         "fulfilling orders across our modalities, whether in store, in pickup-only locations, and through customer "
         "fulfillment centers powered by Ocado'",
         "Kroger, Form 10-K for fiscal 2020",
         outcome="In January 2026 Kroger closed its automated fulfillment centers in Pleasant Prairie, Frederick and Groveland, "
                 "which 'had not met operational or financial expectations', cancelled the Charlotte site and recorded $2.5bn "
                 "of impairment and related charges; it will deliver online orders 'using our store footprint, third-party "
                 "delivery providers and automated fulfillment facilities where applicable' (Form 10-K for fiscal 2025)"),
    Call(31, "Industry, Built", "2026-11-28",
         "Costco will report more than 87.0 million paid members at the end of its 2027 fiscal year. Probability: 55%.",
         "This series, Part 31, chapter 10; reasoning: paid members rose from 76.2 million (2024) to 81.0 million (2025) and "
         "84.1 million (2026), so it needs 2.9 million more, a little less than the 3.1 million it added last year; renewals are 92.3% in the US and "
         "Canada and new warehouses keep opening; against: the yearly gain slowed from 4.8 million to 3.1 million, and a "
         "weaker economy or a fee rise could slow it further",
         rule="Costco's Form 10-K for fiscal 2027: paid members at the fiscal year-end as reported; true if above 87.0 million",
         due="2027-10", ours=True),
    Call(32, "ContextLogic (Wish)", "2020-11-20",
         "'We have become one of the largest and fastest growing global ecommerce platforms, connecting more than 100 million "
         "monthly active users ... in over 100 countries to over 500,000 merchants'",
         "ContextLogic, Form S-1 of 20 November 2020",
         outcome="Revenue fell from $2.54bn in 2020 to $0.29bn in 2023; 'MAUs decreased approximately 68%' in 2022, which it "
                 "attributed 'primarily' to 'our decision to significantly reduce our digital advertising expenditures'; in "
                 "2024 it sold substantially all its operating assets to Qoo10 for $162m (Forms 10-K for 2020-2024). Its sales "
                 "and marketing had cost 91% of revenue in 2018 and 78% in 2019"),
    Call(32, "Industry, Built", "2026-11-28",
         "The Census Bureau's first estimate of e-commerce's share of US retail sales for the fourth quarter of 2027 will be "
         "19.0% or more. Probability: 45%.",
         "This series, Part 32, chapter 10; reasoning: the share has climbed steadily since 2022 and was 17.9% in the third "
         "quarter of 2026, up 0.8 points in a year; against: it needs 1.1 points in five quarters, a little faster than that, "
         "and imports have become dearer since the de minimis exemption ended in 2025",
         rule="The Census Bureau's quarterly e-commerce report (FRED: ECOMPCTSA, seasonally adjusted), the first published "
              "value for 2027 Q4; true if 19.0 or more",
         due="2028-02", ours=True),
    Call(33, "Chemdex", "1999-07",
         "'The life sciences research products industry is particularly well suited for business-to-business e-commerce "
         "because of its high degree of fragmentation and because of the inefficiencies inherent in its traditional "
         "paper-based purchasing process'; the Chemdex Marketplace 'will appeal to suppliers as being less costly than "
         "traditional distribution'",
         "Chemdex, prospectus (Form 424B4), July 1999",
         outcome="'In December 2000 the Board of Directors concluded that the Chemdex Marketplace would be discontinued', "
                 "citing 'revenue and gross margin growth below expectations' and the need to keep investing cash; customer "
                 "shutdowns were to be completed by 31 March 2001, and the net loss from continuing operations was $93.5m in "
                 "2000 (Ventro, Form 10-K for 2000). The distributors it set out to bypass remain"),
    Call(33, "Industry, Built", "2026-11-28",
         "Mitsui & Co. will report profit attributable to owners of the parent of at least ¥1,050bn for its year to 31 March "
         "2027. Probability: 55%.",
         "This series, Part 33, chapter 10; reasoning: it earned ¥574.9bn in the first half and needs ¥475.1bn in the second, "
         "and it raised its forecast from ¥920bn in May to ¥1,050bn in November; against: more than half its core operating "
         "cash flow comes from metals, mines and energy, so a fall in commodity prices would cut the second half",
         rule="Mitsui & Co.'s consolidated financial results for the year ended 31 March 2027: profit for the year attributable "
              "to owners of the parent as first reported; true if ¥1,050bn or more",
         due="2027-05", ours=True),
    Call(34, "DoorDash", "2020-12",
         "'We have a history of net losses, we anticipate increasing expenses in the future, and we may not be able to "
         "maintain or increase profitability in the future'; it lost $667m in 2019 on $885m of revenue",
         "DoorDash, prospectus (Form 424B4), December 2020",
         outcome="Losses continued through 2023 ($1.37bn in 2022, $558m in 2023); it made $123m in 2024 and $935m in 2025, on "
                 "revenue of $13.7bn and $102bn of Marketplace orders (Forms 10-K for 2021-2025). The warning was fair, and "
                 "so was the bet: profit came, at about a cent per dollar of orders"),
    Call(34, "Industry, Built", "2026-11-28",
         "McDonald's will report at least 50,000 restaurants at 31 December 2027, its stated target. Probability: 25%.",
         "This series, Part 34, chapter 10; reasoning: it had 45,356 at the end of 2025 after adding 1,655 in 2024 and 1,879 "
         "in 2025, and expects about 2,100 net additions in 2026, which would leave about 2,544 for 2027 alone, more than in "
         "any recent year; for: it calls the plan the fastest unit growth in its history and has been accelerating",
         rule="McDonald's Form 10-K for 2027: total restaurants at 31 December 2027 as reported; true if 50,000 or more",
         due="2028-02", ours=True),
    Call(35, "Booking Holdings", "2021-02",
         "'We expect to continue to see severely reduced new travel and restaurant reservation bookings as compared to 2019 "
         "levels for the foreseeable future'; its goodwill test assumed that OpenTable and KAYAK 'would not return to the 2019 "
         "level of profitability within the next five years'",
         "Booking Holdings, Form 10-K for 2020",
         outcome="Room nights fell from 845 million in 2019 to 355 million in 2020, then recovered to 591 million in 2021 and 896 "
                 "million in 2022, above 2019; 1,049 million in 2023 ('up about 24% versus 2019') and 1,235 million in 2025, with "
                 "revenue of $26.9bn against $15.1bn in 2019 (Forms 10-K for 2023 and 2025). The foreseeable future lasted "
                 "about a year"),
    Call(35, "Industry, Built", "2026-11-28",
         "Booking Holdings will report at least 1,400 million room nights for 2027. Probability: 35%.",
         "This series, Part 35, chapter 10; reasoning: room nights grew 9.1% in 2024 and 8.0% in 2025 but 6.0% in the first "
         "nine months of 2026 (1,007 million against 951 million), which puts 2026 near 1,308 million and leaves 7.0% to grow "
         "in 2027, faster than this year; for: flights, alternative accommodation and Asia are growing faster than the whole",
         rule="Booking Holdings' Form 10-K for 2027: room nights for the year as reported; true if 1,400 million or more",
         due="2028-02", ours=True),
    Call(36, "Salesforce", "2021-09",
         "'$50B+ FY26 Target': revenue of more than $50bn for the year to January 2026, set at its investor day of September "
         "2021 and restated in September 2022 as '$50B FY26 Target', '17% CAGR', with a foreign-exchange headwind of about $2bn",
         "Salesforce, investor-day presentations, Forms 8-K of 24 September 2021 and 21 September 2022",
         outcome="Revenue for the year to January 2026 was $41.5bn, about 17% short; growth slowed from 25% in the year to "
                 "January 2022 to about 10%, while the operating margin rose from 2% to 20% as sales and marketing fell from "
                 "45 to 35 cents a dollar (Form 10-K for fiscal 2026; SEC company facts)"),
    Call(36, "Industry, Built", "2026-11-28",
         "Microsoft will report Microsoft Cloud revenue of at least $275bn for fiscal 2027 (the year to 30 June 2027). "
         "Probability: 55%.",
         "This series, Part 36, chapter 10; reasoning: Microsoft Cloud revenue was $214.4bn in fiscal 2026, up 27%, and "
         "$63.9bn in the first quarter of fiscal 2027, up 30%; reaching $275bn needs 28.3% for the year, so 27.7% in the other "
         "three quarters; against: data-centre capacity and power limit how fast AI services can be sold, and the comparison "
         "base grows each quarter",
         rule="Microsoft's Form 10-K for fiscal 2027: Microsoft Cloud revenue as reported; true if $275bn or more",
         due="2027-08", ours=True),
    Call(37, "US Environmental Protection Agency", "2007-08",
         "'Under current efficiency trends, national energy consumption by servers and data centers could nearly double again "
         "in another five years (i.e., by 2011) to more than 100 billion kWh'",
         "US EPA, Report to Congress on Server and Data Center Energy Efficiency, August 2007",
         outcome="Lawrence Berkeley National Laboratory's 2016 report estimated 70 billion kWh in 2014, with use up about 4% from "
                 "2010 to 2014 against 24% from 2005 to 2010: the forecast was too high by about half, as virtualization, "
                 "efficiency and large cloud halls held use flat (LBNL, United States Data Center Energy Usage Report, 2016)"),
    Call(37, "Lawrence Berkeley National Laboratory", "2016-06",
         "'Based on current trend estimates, U.S. data centers are projected to consume approximately 73 billion kWh in 2020'",
         "LBNL, United States Data Center Energy Usage Report (LBNL-1005775), June 2016",
         outcome="The laboratory's 2025 Update (June 2026) says use 'grew from roughly 60-80 TWh around 2017 to approximately "
                 "150-200 TWh by 2023' and estimates 192 TWh, 4.7% of US electricity, in 2024: the plateau held for a few "
                 "years, then accelerated computing and AI more than doubled use; the trend forecast was too low by more than "
                 "half"),
    Call(37, "Industry, Built", "2026-11-29",
         "The Census Bureau's first published estimate of the value of private data-centre construction put in place for "
         "September 2027 will be at least $125bn at a seasonally adjusted annual rate. Probability: 60%.",
         "This series, Part 37, chapter 10; reasoning: the estimate was $96.5bn for September 2026 against $50.7bn a year "
         "before; reaching $125bn needs 30% more, far less than the last year's growth, and the clouds' backlogs and spending "
         "plans point up; against: power and grid connections limit how fast halls can be built and filled, and the AI build "
         "could pause",
         rule="Census Bureau, Value of Private Construction Put in Place (release of about 1 November 2027): data center, "
              "September 2027, seasonally adjusted annual rate, as first published; true if $125,000m or more",
         due="2027-11", ours=True),
    Call(38, "Google", "2020-01",
         "'we plan to phase out support for third-party cookies in Chrome. Our intention is to do this within two years'",
         "Justin Schuh (Google), 'Building a more private web: A path towards making third party cookies obsolete', Chromium Blog, "
         "14 January 2020",
         outcome="On 22 April 2025 Google said it would 'maintain our current approach to offering users third-party cookie choice "
                 "in Chrome' and not roll out a new prompt, citing 'divergent perspectives' among publishers, developers, "
                 "regulators and the ads industry; on 17 October 2025 it retired most Privacy Sandbox technologies 'in light of "
                 "their low levels of adoption'. Nearly seven years after the plan, Chrome still supports third-party cookies"),
    Call(38, "Industry, Built", "2026-11-29",
         "Alphabet will report Google Search & other revenues of at least $280bn for 2027. Probability: 55%.",
         "This series, Part 38, chapter 10; reasoning: $224.5bn in 2025, up 13%; $187.0bn in the first nine months of 2026, up "
         "16%, and $63.4bn in the third quarter, up 12%, which puts 2026 near $258bn and leaves about 8.7% to grow in 2027; "
         "against: growth is slowing, and answers written by AI may take some of the searches and clicks the business sells",
         rule="Alphabet's Form 10-K for 2027: Google Search & other revenues as reported; true if $280bn or more",
         due="2028-02", ours=True),
    Call(39, "Netflix", "2022-01",
         "'For Q1'22, we forecast paid net adds of 2.5m vs. 4.0m in the year ago quarter' (the quarterly guidance is, it says, 'our "
         "actual internal forecast at the time we report')",
         "Netflix, letter to shareholders, 20 January 2022 (Form 8-K, exhibit 99.1)",
         outcome="'Paid net additions were -0.2m compared against our guidance forecast of 2.5m' (letter of 19 April 2022), which "
                 "also estimated that Netflix was 'being shared with over 100m additional households'; it then forecast -2.0m for "
                 "the second quarter and reported -1.0m. After it enforced its terms 'to limit multi-household usage', paid members "
                 "rose from 230.7 million at the end of 2022 to 301.6 million at the end of 2024 (Forms 10-K)"),
    Call(39, "Industry, Built", "2026-11-29",
         "Netflix will report revenues of at least $57bn for 2027. Probability: 50%.",
         "This series, Part 39, chapter 10; reasoning: $45.2bn in 2025, up 16%; $37.7bn in the first nine months of 2026, up 14%, "
         "and $12.9bn in the third quarter, up 12%, which puts 2026 near $51.2bn and leaves about 11.4% to grow in 2027; against: "
         "growth is slowing and the Warner Bros. library it agreed to buy went to a rival",
         rule="Netflix's Form 10-K for 2027: revenues as reported; true if $57bn or more",
         due="2028-01", ours=True),
    Call(40, "Take-Two Interactive", "2024-05",
         "'Rockstar Games continues to invest in the franchise and plans to release Grand Theft Auto VI in the Fall of calendar "
         "2025'",
         "Take-Two Interactive, Form 10-K for fiscal 2024 (filed 22 May 2024)",
         outcome="A year later the game 'is now planned for release on May 26, 2026' (10-K for fiscal 2025), and a year after "
                 "that 'on November 19, 2026' (10-K for fiscal 2026). It was released on 19 November 2026, with '$3.79 billion' "
                 "of 'day one retail sales', 'based on company estimates' (press release of 20 November 2026): two delays and "
                 "about fourteen months later than first said, and the third date held to the day"),
    Call(40, "Industry, Built", "2026-11-29",
         "Take-Two Interactive will report Net Bookings of at least $8.2bn for fiscal 2027 (the year to March 2027), the top of "
         "its own outlook. Probability: 60%.",
         "This series, Part 40, chapter 10; reasoning: the outlook of $8.0bn to $8.2bn was reiterated on 9 November 2026, ten "
         "days before a launch with $3.79bn of retail sales on day one and 32.5 million copies sold before release, by the "
         "company's estimates; against: the first half brought only $2.99bn (down from $3.38bn), so the second half needs "
         "$5.21bn, and retail sales are not all Take-Two's",
         rule="Take-Two Interactive's Form 10-K for fiscal 2027: Net Bookings as reported; true if $8.2bn or more",
         due="2027-05", ours=True),
    Call(41, "Spotify", "2026-02",
         "Spotify's quarterly outlooks for 2026, each 'subject to substantial uncertainty': for Q1, 759 million monthly active "
         "users, 293 million Premium Subscribers, EUR 4.5 billion of revenue, 32.8% gross margin and EUR 660 million of operating "
         "income; for Q2, 778 million, 299 million, EUR 4.8 billion, 33.1% and EUR 630 million; for Q3, 788 million, 305 million, "
         "EUR 5.0 billion, 32.9% and EUR 670 million",
         "Spotify, shareholder decks (Forms 6-K, exhibit 99.1), each quarter's 'Actuals vs. Guidance'",
         outcome="Q1: 761 million, 293 million, EUR 4.5 billion, 33.0% and EUR 715 million; Q2: 777 million, 300 million, EUR 4.8 "
                 "billion, 33.4% and EUR 655 million; Q3: 788 million, 306 million, EUR 5.0 billion, 33.0% and EUR 672 million. All "
                 "nine forecasts of users, subscribers and revenue were within 1%; all six of gross margin and operating income "
                 "were beaten"),
    Call(41, "Industry, Built", "2026-11-29",
         "Spotify will report a gross margin of at least 34.5% for the full year 2027. Probability: 55%.",
         "This series, Part 41, chapter 10; reasoning: 26% in 2023, 30% in 2024, 32% in 2025 and about 33.3% in 2026 (three "
         "quarters reported and the company's Q4 outlook of 33.8%); against: Q3 2026 slipped back to 33.0% from 33.4%, and new "
         "label agreements, audiobooks and payments to video podcasters are costs",
         rule="Spotify's Form 20-F for 2027: consolidated gross margin as reported (gross profit over revenue, to one decimal); "
              "true if 34.5% or more",
         due="2028-02", ours=True),
    Call(42, "NVIDIA", "2025-08",
         "NVIDIA's quarterly revenue outlooks, each '$X billion, plus or minus 2%': $54.0bn for the quarter to October 2025 "
         "(27 August 2025), $65.0bn for the quarter to January 2026, $78.0bn to April 2026, $91.0bn to July 2026 and $108.0bn to "
         "October 2026",
         "NVIDIA, press releases (Forms 8-K, exhibit 99.1), 27 August 2025 to 26 August 2026",
         outcome="Reported revenue of $57.0bn, $68.1bn, $81.6bn, $96.2bn and $115.8bn: every outlook beaten, by 4.6% to 7.2%, "
                 "and every result above the top of its range. The next outlook, for the quarter to January 2027, is $130.0bn "
                 "plus or minus 3%, in a quarter with an extra week"),
    Call(42, "Industry, Built", "2026-11-29",
         "NVIDIA will report revenue of at least $560bn for fiscal 2028 (the year to late January 2028). Probability: 60%.",
         "This series, Part 42, chapter 10; reasoning: fiscal 2027 comes to about $424bn with the company's $130bn outlook for "
         "its last quarter, an outlook of the kind it has beaten five times running, and the four largest clouds and Oracle "
         "hold about $2.5 trillion of contracted revenue; against: four quarters at the last quarter's pace, less its extra "
         "week, make only about $483bn, so the call needs growth to continue; no China; power, memory and customers' own chips",
         rule="NVIDIA's Form 10-K for fiscal 2028: total revenue as reported; true if $560bn or more",
         due="2028-03", ours=True),
    Call(43, "SVB Financial Group", "2022-02",
         "SVB Financial Group's estimate of the change in its net interest income over twelve months if market interest rates "
         "rose by 200 basis points at once and stayed there: +22.9% (as of 31 December 2021); and, a year later, +3.5% (as of "
         "31 December 2022)",
         "SVB Financial Group, Forms 10-K for 2021 and 2022 (filed 24 February 2023), quantitative disclosures about market risk",
         outcome="The federal funds rate rose by about four points in 2022. On 8 March 2023 the company announced it had sold "
                 "$21bn of securities at a $1.8bn after-tax loss and sought $2.25bn of capital; on 9 March depositors withdrew "
                 "over $40bn; on 10 March the bank was closed. Its unrealized loss on held-to-maturity securities had reached "
                 "$15.2bn against $16.0bn of equity (Federal Reserve review, 28 April 2023). The forecast measured a year's "
                 "interest income with deposits assumed to stay; it did not measure the value of the bonds or the run"),
    Call(43, "Industry, Built", "2026-11-29",
         "All FDIC-insured institutions together will report net income of at least $350bn for the full year 2027. "
         "Probability: 55%.",
         "This series, Part 43, chapter 10; reasoning: $297.7bn in 2025 and $255.7bn in the first three quarters of 2026, 16% "
         "more than a year before, on course for about $340.6bn if the fourth quarter matches the third; against: charge-offs "
         "near the bottom of their range and rising in any slowdown, and a lower policy rate narrowing the spread on deposits",
         rule="The FDIC's Quarterly Banking Profile for the fourth quarter of 2027: net income of all insured institutions for "
              "the full year as reported; true if $350bn or more",
         due="2028-03", ours=True),
    Call(44, "America Online and Time Warner", "2000-05",
         "'management estimated ... that total EBITDA synergies would be approximately $1 billion in the first full year of "
         "operations'; 'the combined company will have a revenue base in excess of $40 billion and EBITDA of approximately $11 "
         "billion, including synergies, in the first full year'",
         "America Online and Time Warner, joint proxy statement-prospectus (Form S-4/A, 19 May 2000)",
         outcome="The merger closed on 11 January 2001. AOL Time Warner reported revenues of $37.2bn and EBITDA of $9.1bn for "
                 "2001, and $41.0bn and $8.7bn for 2002, with a net loss of $98.7bn in 2002 including a $54.2bn charge for the "
                 "cumulative effect of an accounting change and a $45.5bn impairment of goodwill and other intangibles (Form 10-K "
                 "for 2002). Wrong: earnings about a fifth below the promise, and the value paid for largely written off"),
    Call(44, "Industry, Built", "2026-11-29",
         "The Goldman Sachs Group will report investment banking fees of at least $12.0bn for 2027. Probability: 55%.",
         "This series, Part 44, chapter 10; reasoning: $9.46bn in the first nine months of 2026, 40% more than a year before, on "
         "course for about $12.7bn if the fourth quarter matches the third; against: these fees fell from $14.1bn in 2021 to "
         "$6.2bn in 2023 when rates rose, and the firm reported that its backlog fell in the third quarter of 2026",
         rule="The Goldman Sachs Group's Form 10-K for 2027: 'Investment banking fees' in Global Banking & Markets as reported; "
              "true if $12.0bn or more",
         due="2028-02", ours=True),
    Call(45, "The Progressive Corporation", "1996",
         "Its standing goal, restated every year: 'growing as fast as we can, at or below a companywide 96 combined ratio on a "
         "calendar-year basis, as long as we can provide high-quality customer service'",
         "The Progressive Corporation, annual reports (Exhibit 13 to Forms 10-K), 2005, 2010, 2015, 2020 and 2025",
         outcome="Met in 28 of the 30 years from 1996 to 2025; missed in 1999 (98.3) and 2000 (104.4); 87.4 in 2025 and 87.9 for "
                 "the first ten months of 2026 (October 2026 results). Its first estimates of the direct car liability claims of "
                 "2021 to 2024 have since moved by -3.0% to +3.0% (2025 Annual Report, claims development)"),
    Call(45, "Industry, Built", "2026-11-29",
         "Progressive's companywide combined ratio for the full year 2027 will be 90.0 or higher. Probability: 55%.",
         "This series, Part 45, chapter 10; reasoning: the company reports rate decreases 'in response to increased competition' "
         "(10-Q to September 2026), October 2026 came in at 91.2 against 89.7 a year before, and premium growth slowed to 1%; "
         "against: 87.9 for the first ten months of 2026 and 87.4 in 2025, and the company has raised prices quickly whenever "
         "the ratio has climbed",
         rule="The Progressive Corporation's 2027 Annual Report: total underwriting operations, 100 less the underwriting margin, "
              "or the combined ratio reported for the year in its December 2027 results; true if 90.0 or higher",
         due="2028-02", ours=True),
    Call(46, "Vanguard (John C. Bogle)", "1976-08-31",
         "The first index fund, First Index Investment Trust: a fund that would not try to beat the S&P 500 but buy it at the "
         "lowest possible cost, on the view that over time such a fund would do better than most funds that try",
         "Vanguard, news release of 31 August 2026 (the fund's launch, its $11.3m raised against a $150m target and 'considerable "
         "skepticism'); the claim is this series' summary of the fund's idea",
         outcome="$10,000 put in at the end of 1976 had become $2,477,941 by 31 July 2026 (Vanguard); index funds held 51% of "
                 "America's long-term mutual fund and ETF assets at the end of 2024, up from 19% in 2010 (ICI, 2025 Fact Book); "
                 "of T. Rowe Price's U.S. equity funds, 46% beat their passive peer median over the ten years to 2025 (its Form "
                 "10-K for 2025). Scored: right"),
    Call(46, "Warren Buffett", "2007-12-19",
         "A low-cost S&P 500 index fund will beat, over the ten years 2008-2017, a set of funds of hedge funds chosen by a "
         "professional (Protégé Partners chose five, holding more than 200 hedge funds)",
         "Berkshire Hathaway, Chairman's letter for 2017",
         outcome="The index fund gained 125.8% (8.5% a year); the five funds of funds gained 21.7%, 42.3%, 87.7%, 2.8% (nine "
                 "years, liquidated in 2017) and 27.0%. Girls Inc. of Omaha received $2,222,279. Scored: right"),
    Call(46, "Industry, Built", "2026-11-29",
         "T. Rowe Price Group will report net cash outflows (negative net cash flows) for the full year 2027. Probability: 80%.",
         "This series, Part 46, chapter 10; reasoning: net outflows of $61.7bn in 2022, $81.8bn in 2023, $43.2bn in 2024, "
         "$56.9bn in 2025 and $48.5bn in the first nine months of 2026 (Forms 10-K and 10-Q), with money still moving from "
         "active stock funds to index funds and ETFs; against: its target-date funds took in money in 2025, it sells ETFs, and "
         "a run of good performance can turn flows",
         rule="T. Rowe Price Group's Form 10-K for 2027: net cash flows for the year (assets under management roll-forward); true "
              "if below zero",
         due="2028-02", ours=True),
    Call(47, "KKR & Co.", "2015-12-31",
         "Its valuations at the end of 2015 of five private equity funds then still holding unsold companies (Millennium Fund, "
         "European Fund II, 2006 Fund, Asian Fund, European Fund III): total values of $14,038m, $8,614m, $31,440m, $7,931m and "
         "$8,687m; in effect, forecasts of what the funds would finally return",
         "KKR & Co., Form 10-K for 2015 (private equity fund performance)",
         outcome="At the end of 2025, with the funds fully realized: $14,129m, $8,533m, $37,423m, $8,728m and $10,647m, from -1% to "
                 "+23% of the 2015 values (KKR's Form 10-K for 2025). Scored: honest to conservative for these five funds"),
    Call(47, "Industry, Built", "2026-11-29",
         "Blackstone's Total Assets Under Management will be $1.5 trillion or more at 31 December 2027. Probability: 60%.",
         "This series, Part 47, chapter 10; reasoning: $1,127.2bn at the end of 2024, $1,274.9bn at the end of 2025 (up 13%) and "
         "$1,368.3bn at 30 September 2026 (Forms 10-K and 10-Q), with insurers' and individuals' money still arriving; against: "
         "it needs about 10% more in fifteen months, a market fall would cut it, and realizations return money to investors",
         rule="Blackstone's Form 10-K for 2027: Total Assets Under Management at 31 December 2027; true if $1,500bn or more",
         due="2028-03", ours=True),
    Call(48, "Reserve Bank of India, Payments Vision 2025", "2022-06",
         "UPI is expected to grow at an average of 50% a year (as reported in the press; the RBI's document could not be "
         "retrieved for this series).",
         "Outlook Business, June 2022, reporting the RBI's Payments Vision 2025",
         outcome="UPI payments rose from 84bn (fiscal 2022-23) to 131bn (2023-24, +56%) and 185.8bn (2024-25, +42%): an average "
                 "of 48.7% a year over the two years, then 241.6bn in 2025-26 (+30%), as reported from NPCI, the RBI and the "
                 "Ministry of Finance: almost exactly right, then growth slowed"),
    Call(48, "Industry, Built", "2026-11-29",
         "UPI will process 30 billion or more payments in at least one calendar month of 2027. Probability: 60%.",
         "This series, Part 48, chapter 10; reasoning: 25.47bn in October 2026 (a festival month); 30bn needs about 18% more by "
         "December 2027, half the growth of fiscal 2025-26 (30%); against: quieter months run lower and a merchant fee was "
         "deferred, not dropped",
         rule="NPCI's monthly UPI statistics for January to December 2027; true if any month shows 30,000 million or more",
         due="2028-01", ours=True),
    Call(49, "Moody's Investors Service", "2006",
         "Nearly 45,000 mortgage-related securities rated Aaa from 2000 to 2007, about 30 every working day in 2006: each a forecast "
         "that the debt would be repaid in full and on time.",
         "Financial Crisis Inquiry Commission, The Financial Crisis Inquiry Report (2011), p. xxv",
         outcome="Moody's downgraded 83% of its 2006 Aaa mortgage-backed tranches; of the tranches it rated investment grade, 76% of "
                 "those issued in 2006 and 89% of those from 2007 were downgraded to junk; more than 80% of Aaa CDO bonds were "
                 "eventually downgraded to junk (FCIC, pp. xxv, 222-224): badly wrong"),
    Call(49, "Industry, Built", "2026-12-01",
         "CME Group's aggregate average daily volume for calendar 2027 will be 32 million contracts or more. Probability: 60%.",
         "This series, Part 49, chapter 10; reasoning: 26.5 million in 2024, 28.1 million in 2025 and 31.8 million in the first "
         "nine months of 2026, with every product line up; against: volume follows volatility, and the third quarter of 2026 ran "
         "at 29.4 million",
         rule="CME Group's Form 10-K for 2027: aggregate average daily volume; true if 32,000 thousand contracts or more",
         due="2028-02", ours=True),
    Call(50, "CMS Office of the Actuary, National Health Expenditure Projections 2015-2025", "2016-07",
         "National health spending will grow 5.8% a year from 2015 to 2025, and its share of GDP will rise from 17.5% in 2014 to "
         "20.1% by 2025.",
         "CMS, National Health Expenditure Projections 2015-2025, Forecast Summary (July 2016)",
         outcome="Spending grew 5.78% a year from 2014 to 2024 in CMS's own accounts (December 2025 release), almost exactly as "
                 "forecast; but the share was 18.0% in 2024, not on the way to 20.1%, because GDP in dollars grew 5.2% a year "
                 "against about 4.5% implied: right about health, wrong about the economy"),
    Call(50, "Industry, Built", "2026-12-01",
         "American spending on hospital care in 2026, as CMS first publishes it in the National Health Expenditure Accounts, "
         "will be $1.9 trillion or more. Probability: 60%.",
         "This series, Part 50, chapter 10; reasoning: $1,358bn in 2022, $1,501bn in 2023 and $1,635bn in 2024 (growth of 10.6% "
         "and 8.9%), so $1.9tn needs about 7.8% a year for two years; against: growth is slowing, cuts to Medicaid would slow it "
         "further, and first estimates are revised",
         rule="CMS National Health Expenditure Accounts for 2026 (expected December 2027): hospital care expenditures; true if "
              "$1,900 billion or more",
         due="2027-12", ours=True),
    Call(51, "CMS Office of the Actuary (Richard S. Foster), on the Patient Protection and Affordable Care Act", "2010-04-22",
         "By 2019, 16 million people would gain coverage through the new Exchanges and another 15 million would switch to them; "
         "Medicaid and CHIP would cover 83.9 million, employer plans 164.5 million, and the uninsured would number 23.1 million.",
         "CMS Office of the Actuary, 'Estimated Financial Effects of the Patient Protection and Affordable Care Act, as Amended' "
         "(22 April 2010)",
         outcome="CMS's National Health Expenditure Accounts (Table 22) show for 2019: Medicare 60.2 million (60.5 forecast), Medicaid "
                 "and CHIP 80.1 million, employer coverage 176.4 million, Marketplace 9.8 million against about 31 million, and "
                 "31.9 million uninsured: right about the public programmes, wrong about the market"),
    Call(51, "Industry, Built", "2026-12-01",
         "The number of uninsured Americans in 2026, as CMS's National Health Expenditure Accounts first report it, will be 30 "
         "million or more. Probability: 60%.",
         "This series, Part 51, chapter 10; reasoning: 25.2 million in 2023 and 28.0 million in 2024; the enhanced premium tax "
         "credits expired at the end of 2025 and 2026 Marketplace sign-ups fell from 24.3 to 23.1 million; against: Medicaid's "
         "post-pandemic recheck had already cut its rolls in 2024, the 2025 law's work requirements start from 2027, and many kept "
         "a plan at a higher price",
         rule="CMS National Health Expenditure Accounts for 2026 (expected December 2027), Table 22: uninsured; true if 30.0 "
              "million or more",
         due="2027-12", ours=True),
    Call(52, "National Center for Education Statistics (William J. Hussar and Tabitha M. Bailey)", "2014-02",
         "Total enrollment in degree-granting postsecondary institutions is projected to increase 14 percent, to 24 million, "
         "from 2011 to 2022; the middle alternative projection for fall 2022 is 23,888,000.",
         "NCES, Projections of Education Statistics to 2022 (NCES 2014-051, February 2014), text and Table 20",
         outcome="NCES's Digest of Education Statistics 2024 (Table 303.10) counts 18,583,497 students in fall 2022, 5.3 million "
                 "or 22% fewer than projected; enrolment had peaked at 21.0 million in 2010 and fell as jobs returned: wrong"),
    Call(52, "Industry, Built", "2026-12-01",
         "In the twelve months to December 2027, the consumer price index for tuition, other school fees and childcare will rise "
         "more than the index for all items. Probability: 65%.",
         "This series, Part 52, chapter 10; reasoning: it did in 17 of the 20 years to December from 2006 to 2025 and was just "
         "ahead in the year to September 2026 (3.8% against 3.7%); against: it lost in 2021, 2022 and 2023, its lead has been "
         "under a point since 2016, and falling enrolment and new federal loan limits may hold tuition back",
         rule="BLS consumer price indexes for December 2026 and December 2027 (published January 2028), seasonally adjusted, US "
              "city average: CUSR0000SEEB against CPIAUCSL; true if the first's twelve-month rise is the larger",
         due="2028-01", ours=True),
    Call(53, "Carl Benedikt Frey and Michael A. Osborne, Oxford Martin School", "2013-09-17",
         "The probability of computerisation is 0.94 for paralegals and legal assistants and for accountants and auditors, 0.98 "
         "for legal secretaries and for bookkeeping, accounting and auditing clerks, 0.99 for tax preparers, 0.13 for management "
         "analysts and 0.035 for lawyers; jobs in the high-risk category 'could be automated relatively soon, perhaps over the "
         "next decade or two'.",
         "Frey and Osborne, 'The Future of Employment: How Susceptible are Jobs to Computerisation?' (17 September 2013), "
         "appendix and text",
         outcome="BLS Occupational Employment and Wage Statistics, May 2013 to May 2025: paralegals +45% (271,320 to 392,880), "
                 "accountants and auditors +24%, tax preparers +13%, bookkeeping clerks -13%, legal secretaries -29% (a wider "
                 "category from 2021), lawyers +27%, all jobs +17%: right about the clerks and secretaries, wrong so far about "
                 "paralegals, accountants and tax preparers; an interim score, since their window runs to about 2033"),
    Call(53, "Industry, Built", "2026-12-01",
         "The BLS's May 2027 national estimate of employment of paralegals and legal assistants (SOC 23-2011) will be higher than "
         "its May 2025 estimate of 392,880. Probability: 60%.",
         "This series, Part 53, chapter 10; reasoning: the estimate rose in every survey from 2013 to 2025, by 7% from 2024 to "
         "2025, and legal services' employment and producer prices were still rising in 2026; against: language models now do "
         "drafting, summarising and document review, and firms may hire fewer juniors",
         rule="BLS Occupational Employment and Wage Statistics, national estimates for May 2027 (expected in 2028), SOC 23-2011, "
              "all industries; true if employment is above 392,880",
         due="2028-06", ours=True),
    Call(54, "Alan S. Blinder, Princeton University", "2007-03",
         "Somewhere between 22% and 29% of all U.S. jobs are or will be potentially offshorable within a decade or two; computer "
         "programmers and data entry keyers are the most offshorable occupations (index 100), followed by medical "
         "transcriptionists and telemarketers (95), computer systems analysts (93) and billing clerks (90), with software "
         "engineers at 74 and accountants at 72. (He made no estimate of how many jobs would actually be offshored.)",
         "Blinder, 'How Many U.S. Jobs Might Be Offshorable?', CEPS Working Paper 142 (March 2007), abstract, Table 2 and appendix",
         outcome="BLS Occupational Employment and Wage Statistics, May 2004 to May 2025: computer programmers -78%, "
                 "telemarketers -86%, data entry keyers -59%, medical transcriptionists -55%, billing clerks -19%, but software "
                 "developers and testers +152%, accountants +46%, systems analysts +6% and customer service representatives +28%, "
                 "against +21% for all jobs: right about which routine jobs were exposed, though software took many of them; "
                 "the skilled offshorable jobs grew"),
    Call(54, "Industry, Built", "2026-12-01",
         "Infosys's revenue per employee in fiscal 2027 (revenue in US dollars over total employees at 31 March 2027) will "
         "exceed fiscal 2026's $61,346 ($20,158m over 328,594). Probability: 70%.",
         "This series, Part 54, chapter 10; reasoning: it rose 4.2% a year from fiscal 2022 to 2026 as revenue grew 5.4% a year "
         "and headcount 1.1%, and the firms sell more AI-assisted work at fixed prices; against: a hiring spurt for large new "
         "contracts or a fall in dollar revenue would lower it",
         rule="Infosys Ltd, Form 20-F for the year to 31 March 2027 (expected June 2027): revenues in US dollars divided by total "
              "employees at 31 March 2027; true if above $61,346",
         due="2027-07", ours=True),
    Call(55, "Minnesota Department of Revenue", "2012-05",
         "The stadium law's new electronic pull-tabs and linked bingo will raise Minnesota's lawful gambling taxes by $35.2m in "
         "fiscal 2013 and $57.9m a year in fiscal 2014 and 2015, on a base of $36.9m under the old law: a fiscal 2016 total of "
         "$94.8m, which the law set as the target for lower tax rates.",
         "Minnesota Department of Revenue, Analysis of H.F. 2958 Conference Committee Report (the Vikings' stadium), 10 May 2012",
         outcome="Lawful gambling tax receipts were $37.0m in fiscal 2013 (of which $0.09m above the 2012 base, counted for the "
                 "stadium), $43.7m in 2014, $49.5m in 2015 and $56.9m in 2016, 60% of the target, and had not reached $94.8m by "
                 "2020 ($90.6m in 2019, $80.2m in 2020) (Minnesota House Fiscal Analysis, October 2021, from the Department of "
                 "Revenue): wrong, by a wide margin"),
    Call(55, "Industry, Built", "2026-12-01",
         "From December 2026 to December 2027, the BLS consumer price index for admission to sporting events will rise more "
         "than the index for all items. Probability: 55%.",
         "This series, Part 55, chapter 10; reasoning: it did so in 17 of the 27 years from 1999 to 2025, and by four points in "
         "2025, as media money and premium seating lift clubs' prices; against: in the twelve months to September 2026 it rose "
         "2.5% against 3.7% for all items, and a weak economy hits discretionary spending first",
         rule="BLS CPI-U, not seasonally adjusted, via FRED: CUUR0000SS62031 against CPIAUCNS, December 2027 over December 2026; "
              "true if the first rises by more",
         due="2028-01", ours=True),
    Call(56, "US Energy Information Administration", "2009-12",
         "Annual Energy Outlook 2010, Reference case: US solar generating capacity, all sectors, will be 11.5 GW in 2025 and "
         "solar generation 19.4 billion kWh, little more than the 18.5 billion projected for 2020.",
         "EIA, Annual Energy Outlook 2010, Table 16 (Renewable Energy Generating Capacity and Generation), reference case "
         "released December 2009",
         outcome="Estimated total US solar generation was 393.3 billion kWh in 2025 and capacity 212 GW (EIA, Electric Power "
                 "Annual 2025): about twenty times the projection. Every later outlook to 2020 also projected less for 2025 "
                 "(the 2015 edition 59 billion kWh, the 2020 edition 312): wrong, every time in the same direction"),
    Call(56, "Industry, Built", "2026-12-01",
         "US solar generation in 2026, utility-scale and small-scale together (the EIA's estimated total solar), will exceed "
         "470 billion kWh, 19.5% more than 2025's 393.3. Probability: 60%.",
         "This series, Part 56, chapter 10; reasoning: it grew 27% in 2024 and 29% in 2025, and developers are racing to finish "
         "projects before the production credit ends for wind and solar started after 4 July 2026; against: it grew only "
         "17% in 2023, and weather, curtailment, tariffs and the foreign-entity rules can slow it",
         rule="EIA, Electric Power Monthly (or Annual), estimated total solar net generation for calendar 2026; true if above "
              "470,000 thousand MWh",
         due="2027-03", ours=True),
    Call(57, "Intel", "2022-01-21",
         "Intel will invest more than $20 billion in two leading-edge chip factories in Licking County, Ohio: "
         "'Construction is expected to begin in late 2022, with production coming online at the end of 2025.'",
         "Intel, 'Intel Announces Next US Site with Landmark Investment in Ohio', press release, 21 January 2022",
         outcome="Intel's Form 10-K for 2025 says that in 2025 it 'slowed the pace of construction for our new Ohio fab' and "
                 "describes Ohio as an investment 'in the long term'; no production came online at the end of 2025: wrong "
                 "on the date"),
    Call(57, "Industry, Built", "2026-12-01",
         "In the second half of 2027, ships through the Suez Canal will average fewer than 60 transits a day (2023: 74; "
         "2025: 39; October 2026: 43). Probability: 70%.",
         "This series, Part 57, chapter 10; reasoning: two years after the Red Sea attacks began, traffic was still near "
         "half its 2023 level, and shipping lines and insurers return slowly; against: a lasting settlement in the region "
         "could bring the lines back within months, and the Cape route costs fuel and ships",
         rule="IMF PortWatch, Daily Chokepoint Transit Calls, Suez Canal, total transit calls: the mean of the monthly means "
              "for July-December 2027; true if below 60",
         due="2028-02", ours=True),
    Call(58, "General Electric", "2021-11-09",
         "GE will form three public companies: 'a tax-free spin-off of GE Healthcare ... in early 2023' and of the combined "
         "Renewable Energy, Power and Digital business 'in early 2024'.",
         "General Electric, press release of 9 November 2021 (exhibit 99.1 to Form 8-K)",
         outcome="GE HealthCare separated on 3 January 2023 and GE Vernova on 2 April 2024 (GE's Forms 10-K): right, "
                 "both on time"),
    Call(58, "Honeywell International", "2025-02-06",
         "Honeywell will separate its Automation and Aerospace Technologies businesses: 'The separation is targeted to be "
         "completed in the second half of 2026.'",
         "Honeywell International, Form 8-K of 6 February 2025 (Item 8.01)",
         outcome="Honeywell completed the spin-off of Honeywell Aerospace on 29 June 2026 (Form 10-Q for the third quarter "
                 "of 2026): right, two days early"),
    Call(58, "Industry, Built", "2026-12-02",
         "Meta's Reality Labs will report a smaller loss from operations in 2027 than in 2026 (Meta expected about "
         "$18-19bn for 2026; 2025: $19.2bn). Probability: 60%.",
         "This series, Part 58, chapter 10; reasoning: the loss fell slightly in January-September 2026 ($12.8bn against "
         "$13.2bn) on lower costs, and the apps' profit fell as data-centre costs rose; against: the loss rose every year "
         "from 2020 to 2025, and new devices may need more spending first",
         rule="Meta Platforms, Form 10-K for 2027, segment information: Reality Labs' income (loss) from operations for 2027 "
              "and for 2026 as reported in that filing; true if the 2027 loss is smaller",
         due="2028-02", ours=True),
    Call(59, "Rocket Lab", "2026-02-26",
         "Of its new medium rocket: 'Neutron's first launch is now targeted for Q4 2026.'",
         "Rocket Lab, Form 10-K for 2025, filed 26 February 2026",
         outcome="Rocket Lab's Form 10-Q for the third quarter of 2026 (9 November 2026): 'we now expect Neutron's inaugural "
                 "launch to occur in 2027': wrong on the date, within nine months (the rocket was announced in 2021)"),
    Call(59, "Joby Aviation", "2024-02-27",
         "'targeting commercial passenger operations in 2025'",
         "Joby Aviation, Form 10-K for 2023, filed 27 February 2024",
         outcome="The 10-K for 2024 moved it to '2025 or 2026', and the Form 10-Q for the third quarter of 2026 (5 November "
                 "2026) was still 'targeting carrying our first passengers in 2026': wrong on the date"),
    Call(59, "Industry, Built", "2026-12-02",
         "In 2027 SpaceX will carry more than 75% of the payload mass put into orbit worldwide (GCAT: 2024 86%, 2025 84%, "
         "2026 to 30 November 79%). Probability: 65%.",
         "This series, Part 59, chapter 10; reasoning: reusable rockets and its own Starlink satellites keep its costs low "
         "and its demand high, and rivals' new rockets keep slipping; against: its share has fallen two years running, "
         "and one long grounding would cut it sharply",
         rule="J. McDowell's GCAT launch list (launch.tsv), launches dated 2027 coded OS, OF, DS or DF: SpaceX's (agency "
              "SPX) share of the summed OrbPay mass; true if above 75%",
         due="2028-02", ours=True),
    Call(60, "US Energy Information Administration", "2006-02",
         "Annual Energy Outlook 2006, Reference case: US coal production of 1,530 million short tons in 2025 (2004: 1,125).",
         "EIA, Annual Energy Outlook 2006, Table 15 (Coal Supply, Disposition, and Prices)",
         outcome="The United States mined 528.4 million short tons in 2025 (EIA, Monthly Energy Review, Table 6.1): wrong, "
                 "about a third of the projection. The Outlook of 2020 projected 520.4 million for 2025, within 2%"),
    Call(60, "Blockbuster Inc.", "2010-03-16",
         "'These factors raise substantial doubt about our ability to continue as a going concern.'",
         "Blockbuster Inc., Form 10-K for 2009, filed 16 March 2010",
         outcome="Blockbuster filed for chapter 11 on 23 September 2010 (Form 8-K, Item 1.03): right, six months later"),
    Call(60, "Industry, Built", "2026-12-02",
         "US coal production in 2027 will be below 2025's 528.4 million short tons. Probability: 65%.",
         "This series, Part 60, chapter 10; reasoning: January-October 2026 ran 1.8% below the same months of 2025, and gas, "
         "wind and solar still undercut old coal plants; against: executive orders of April 2025 and February 2026 and a "
         "Defense Production Act determination aim to keep coal plants running, and electricity demand is rising",
         rule="EIA, Monthly Energy Review, Table 6.1 (MSN CLPRPUS), the annual total for 2027 as first published in "
              "2028; true if below 528.4 million short tons",
         due="2028-04", ours=True),
    Call(61, "Nippon Steel and U. S. Steel", "2023-12-18",
         "'The transaction is expected to close in the second or third quarter of calendar year 2024.'",
         "Nippon Steel and U. S. Steel, joint press release of 18 December 2023 (exhibit 99.2 to U. S. Steel's Form 8-K)",
         outcome="The merger completed on 18 June 2025 (U. S. Steel, Form 8-K of 18 June 2025): wrong on the date, by about "
                 "a year"),
    Call(61, "World Steel Association", "2024-10-14",
         "'We are maintaining our robust growth projections for India, anticipating an 8.0% increase in steel demand over "
         "2024 and 2025.'",
         "World Steel Association, Short Range Outlook, 14 October 2024",
         outcome="India's apparent steel use grew 11.4% in 2024 (132.8 to 147.9 million tonnes) and 8.0% in 2025 (to 159.8) "
                 "(World Steel in Figures 2026): too low for 2024, right for 2025"),
    Call(61, "Industry, Built", "2026-12-02",
         "India will produce more than 185 million tonnes of crude steel in 2027 (2025: 164.9). Probability: 65%.",
         "This series, Part 61, chapter 10; reasoning: it needs about 6% a year and grew 10% in 2025 and 6% in 2024, with "
         "demand at home growing 8% or more; against: a building slowdown, cheap imports, or new mills running late",
         rule="World Steel Association, World Steel in Figures 2028 (or its first published annual figure): India's crude "
              "steel production in 2027; true if above 185 million tonnes",
         due="2028-02", ours=True),
    Call(62, "Hindenburg Research", "2020-09-10",
         "Nikola's 2018 video of its truck 'in motion' was faked: 'Nikola had the truck towed to the top of a hill on a remote "
         "stretch of road and simply filmed it rolling down the hill.' (The report disclosed a short position.)",
         "Hindenburg Research, 'Nikola: How to Parlay An Ocean of Lies Into a Partnership With the Largest Auto OEM in "
         "America', 10 September 2020",
         outcome="The SEC's complaint against Trevor Milton (29 July 2021) found the truck 'was towed to the top of an inclined "
                 "stretch of road and then filmed rolling down the incline', three times; Nikola paid $125 million to settle "
                 "(SEC, 21 December 2021); a jury found Milton guilty of securities and wire fraud on 14 October 2022 (Nikola, "
                 "Form 10-K for 2022); Nikola filed for chapter 11 on 19 February 2025 (Form 8-K): right"),
    Call(62, "The Home Depot", "2023-02-21",
         "Fiscal 2023 guidance: 'Sales growth and comparable sales growth to be approximately flat compared to fiscal 2022.'",
         "The Home Depot, earnings release of 21 February 2023 (exhibit 99.1 to Form 8-K)",
         outcome="Fiscal 2023 sales were $152.7 billion, 'a decrease of 3.0%', and comparable sales fell 3.2% (earnings "
                 "release of 20 February 2024): wrong, by three points"),
    Call(62, "Industry, Built", "2026-12-02",
         "The Home Depot's net sales in the fourth quarter of fiscal 2026 (to 31 January 2027) will be above $39.1 billion, "
         "the figure its November guidance of about 4.5% growth for the year implies. Probability: 70%.",
         "This series, Part 62, chapter 10; the Works' analyst forecasts $40.1 billion from the Census Bureau's sales at "
         "building-material stores (up 4.8% on a year earlier in August and September); against: GMS is already in the "
         "year-earlier quarter, and a quarter ahead the model's typical miss is about 4.5%",
         rule="The Home Depot's earnings release for the fourth quarter of fiscal 2026 (Form 8-K, expected February 2027): "
              "fourth-quarter net sales; true if above $39.1 billion",
         due="2027-03", ours=True),
    Call(63, "Hewlett-Packard", "2011-08-18",
         "Autonomy has 'a consistent track record of double-digit revenue growth, with 87 per cent gross margins and 43 per "
         "cent operating margins in calendar year 2010'; 'HP expects the acquisition to be accretive to Non-GAAP earnings "
         "per share for HP shareholders in the first full year following completion.'",
         "HP, announcement of a recommended cash offer for Autonomy, 18 August 2011 (exhibit 99.1 to Form 8-K)",
         outcome="HP wrote down $8.8bn of the $11.0bn it paid, 'the majority' linked to 'serious accounting improprieties, "
                 "disclosure failures and outright misrepresentations' (Form 8-K, 20 November 2012); the High Court found "
                 "Autonomy had resold about $200m of hardware, usually at a loss, some 11% of its reported revenue, while "
                 "presenting itself as a pure software company ([2022] EWHC 1178 (Ch)), and set damages at £740m (July "
                 "2025; Hewlett Packard Enterprise, Form 10-K for fiscal 2025): wrong"),
    Call(63, "Industry, Built", "2026-12-02",
         "The Home Depot will record no impairment of goodwill in its Form 10-K for fiscal 2026, the year after it bought "
         "GMS for about $5.5bn. Probability: 90%.",
         "This series, Part 63, chapter 10; reasoning: sales growing about 4.5% in fiscal 2026 by the company's own "
         "guidance, and goodwill tested against the value of the whole business it sits in; against: building-products "
         "distribution is cyclical and housing has been slow",
         rule="The Home Depot's Form 10-K for fiscal 2026 (expected March 2027): true if it records no goodwill impairment "
              "charge for the year",
         due="2027-04", ours=True),
    Call(64, "US Census Bureau", "2017",
         "The 2017 National Population Projections, main series: 2,780,803 deaths in 2021, 2,811,336 in 2022, 2,843,763 "
         "in 2023 and 2,878,325 in 2024, rising steadily as the population ages.",
         "US Census Bureau, 2017 National Population Projections, projected deaths, main series (np2017_d3_mid.csv)",
         outcome="The Bureau's own estimates (Vintages 2020 and 2024) counted 3,438,423 deaths in the year to June 2021, "
                 "3,456,354 in 2022, 3,154,285 in 2023 and 3,086,925 in 2024: the projection was 19% too low in 2021 and "
                 "still 7% too low in 2024; even in 2019, before the pandemic, it ran about 4% low: wrong"),
    Call(64, "Industry, Built", "2026-12-02",
         "The Census Bureau's Vintage 2027 estimates will count more than 3.1 million deaths in the United States in the "
         "year to 30 June 2027. Probability: 60%.",
         "This series, Part 64, chapter 10; reasoning: the Bureau's 2023 projection gives about 3.06 million for 2027 and "
         "has run low (2.91 million projected for 2024 against 3.09 million estimated), and deaths grow with the "
         "population's age; against: deaths fell from 3.46 million (2022) to 3.09 million (2024) as the pandemic faded",
         rule="US Census Bureau, Vintage 2027 national population estimates, components of change (expected December "
              "2027): deaths in the year to 30 June 2027; true if above 3,100,000",
         due="2027-12", ours=True),
    Call(64, "Industry, Built", "2026-12-02",
         "Service Corporation International's comparable cremation rate for 2026 will be above 64.6%. Probability: 75%.",
         "This series, Part 64, chapter 10; reasoning: the rate rose 0.5 points to 64.4% in 2025 and Carriage Services' "
         "rose 0.9 points; against: the comparable set of homes changes each year, and a rise of 0.3 points or more is "
         "needed",
         rule="SCI's Form 10-K for 2026 (expected February 2027): the comparable cremation rate for 2026; true if above "
              "64.6%",
         due="2027-03", ours=True),
    Call(64, "Industry, Built", "2026-12-02",
         "The Federal Trade Commission will not publish an amended Funeral Rule (16 CFR Part 453) as a final rule in the "
         "Federal Register during 2027. Probability: 85%.",
         "This series, Part 64, chapter 10; reasoning: the advance notice came in November 2022 and the workshop in "
         "September 2023, and by December 2026 no proposed rule had followed; a final rule needs a proposal and comments "
         "first; against: a proposal could still come early in 2027",
         rule="The Federal Register's documents of 2027 from the Federal Trade Commission: true if none is a final rule "
              "amending 16 CFR Part 453",
         due="2028-01", ours=True),
]


def calls(part: int | None = None, ours: bool | None = None) -> list[Call]:
    return [c for c in CALLS if (part is None or c.part == part) and (ours is None or c.ours == ours)]
