"""Register rows for Part 59, *Birth*.  Checked 2026-12-02.

The abstracts of Klepper and Simons (2000), Klepper (1996), Jovanovic and MacDonald (1994), Agarwal and Gort (2001) and
Agarwal and Bayus (2002); Pony.ai's and WeRide's Forms 20-F for 2025; Eli Lilly's, Rocket Lab's and Joby's Forms 10-K
and their latest 10-Qs; and the assumptions of the Works' life cycle and robotaxi mile.  Launch records are the Filing
Room's GCAT extract (``gcat_launch``), launch costs Our World in Data's (``owid_launch_cost``), young firms the Census
Bureau's Business Dynamics Statistics (``bds_age``) and the newborns' accounts the SEC extract (``sec_birth``).
"""

from explainer.industry.register import Row, add

C = "2026-12-02"
P = (59,)
EDGAR = "https://www.sec.gov/Archives/edgar/data/"
KS = "https://ideas.repec.org/a/ucp/jpolec/v108y2000i4p728-760.html"
KS_S = "Klepper and Simons, 'The Making of an Oligopoly', Journal of Political Economy (2000), abstract"
K96 = "https://ideas.repec.org/a/aea/aecrev/v86y1996i3p562-83.html"
K96_S = "Klepper, 'Entry, Exit, Growth, and Innovation over the Product Life Cycle', American Economic Review (1996), abstract"
JM = "https://ideas.repec.org/a/ucp/jpolec/v102y1994i2p322-47.html"
JM_S = "Jovanovic and MacDonald, 'The Life Cycle of a Competitive Industry', Journal of Political Economy (1994), abstract"
AG = "https://ideas.repec.org/a/ucp/jlawec/v44y2001i1p161-77.html"
AG_S = "Agarwal and Gort, 'First-Mover Advantage and the Speed of Competitive Entry, 1887-1986', Journal of Law and Economics (2001), abstract"
AB = "https://ideas.repec.org/a/inm/ormnsc/v48y2002i8p1024-1041.html"
AB_S = "Agarwal and Bayus, 'The Market Evolution and Sales Takeoff of Product Innovations', Management Science (2002), abstract"
KD = "https://ideas.repec.org/a/inm/ormnsc/v53y2007i4p616-631.html"
KD_S = "Klepper, 'Disagreements, Spinoffs, and the Evolution of Detroit as the Capital of the U.S. Automobile Industry', Management Science (2007), abstract"
KSV = "https://ideas.repec.org/a/eee/juecon/v67y2010i1p15-32.html"
KSV_S = "Klepper, 'The Origin and Growth of Industry Clusters: The Making of Silicon Valley and Detroit', Journal of Urban Economics (2010), abstract"
BK = "https://ideas.repec.org/a/ecj/econjl/v119y2009i537p705-733.html"
BK_S = "Buenstorf and Klepper, 'Heritage and Agglomeration: The Akron Tyre Cluster Revisited', Economic Journal (2009), abstract"
PONY = EDGAR + "1969302/000110465926046406/pony-20251231x20f.htm"
PONY_S = "Pony AI Inc., Form 20-F for 2025"
WRD = EDGAR + "1867729/000110465926047323/wrd-20251231x20f.htm"
WRD_S = "WeRide Inc., Form 20-F for 2025"
LLY = EDGAR + "59478/000005947826000013/lly-20251231.htm"
LLY_S = "Eli Lilly and Company, Form 10-K for 2025"
RKLB = EDGAR + "1819994/000181999426000013/rklb-20251231.htm"
RKLB_S = "Rocket Lab, Form 10-K for 2025 (filed 26 February 2026)"
RKLBQ = EDGAR + "1819994/000181999426000074/rklb-20260930.htm"
RKLBQ_S = "Rocket Lab, Form 10-Q for the quarter to 30 September 2026 (filed 9 November 2026)"
RKLB21 = EDGAR + "1819994/000095017022004458/rklb-20211231.htm"
RKLB21_S = "Rocket Lab, Form 10-K for 2021"
JOBY23 = EDGAR + "1819848/000181984824000125/joby-20231231.htm"
JOBY23_S = "Joby Aviation, Form 10-K for 2023 (filed 27 February 2024)"
JOBY24 = EDGAR + "1819848/000181984825000196/joby-20241231.htm"
JOBY24_S = "Joby Aviation, Form 10-K for 2024 (filed 27 February 2025)"
JOBYQ = EDGAR + "1819848/000181984826000533/joby-20260930.htm"
JOBYQ_S = "Joby Aviation, Form 10-Q for the quarter to 30 September 2026 (filed 5 November 2026)"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


add(
    # the life cycle, as the studies found it
    r("ks59.tires", 25, "years", "'The number of producers in the U.S. tire industry grew for 25 years and then declined sharply, "
      "and the industry evolved to be an oligopoly'; 'earlier-entering and larger firms survived longer'", KS_S, KS, "the industry's history, as studied",
      kind="study"),
    r("k96.cycle", 1, "flag", "over time firms devote more effort to process innovation 'but the number of firms and the rate and "
      "diversity of product innovation eventually wither'", K96_S, K96, "1996", kind="study"),
    r("jm59.cycle", 1, "flag", "'Firm numbers first rise, then later fall, as an industry evolves'; the tyre industry 'a "
      "particularly dramatic example'", JM_S, JM, "1994", kind="study"),
    r("ag59.n", 46, "innovations", "major product innovations studied, 1887-1986", AG_S, AG, "1887-1986", kind="study"),
    r("ag59.early", 33, "years", "average interval between a new product's commercial introduction and later competitors' entry "
      "'at the turn of the century' ('almost 33 years')", AG_S, AG, "c. 1900", kind="study"),
    r("ag59.late", 3.4, "years", "the same interval for innovations of 1967-86", AG_S, AG, "1967-1986", kind="study"),
    r("kd59.four", 4, "firms", "the Detroit car cluster 'is attributed to four early successful entrants and the many successful "
      "spinoffs they spawned in the Detroit area and not to conventional agglomeration economies'; every entrant 1895-1966",
      KD_S, KD, "1895-1966", kind="study"),
    r("ksv59.clusters", 1, "flag", "the clustering of cars in Detroit and integrated circuits in Silicon Valley: 'organizational "
      "reproduction and heredity were the primary forces'", KSV_S, KSV, "the two industries' histories", kind="study"),
    r("bk59.akron", 1, "flag", "the US tyre industry concentrated around 'Akron, Ohio, a small city with no compelling advantages "
      "for tyre production', growing 'through a process of organisational reproduction and heredity rather than through "
      "agglomeration economies'", BK_S, BK, "the industry's history", kind="study"),
    r("ab59.takeoff", 1, "flag", "'new firm entry dominates other factors in explaining observed sales takeoff times'", AB_S, AB,
      "2002", kind="study"),

    # robotaxis
    r("pony59.fleet", 1400, "robotaxis", "'As of March 31, 2026, we operated a fleet of over 1,400 robotaxis', with over 65 million "
      "km of autonomous driving", PONY_S, PONY, "2026-03-31"),
    r("pony59.target", 3000, "robotaxis", "'on track to deploy over 3,000 Robotaxis in more than 20 cities globally by the end of "
      "2026'", PONY_S, PONY, "2026-12-31"),
    r("pony59.rt25", 16.6, "US$ million", "revenue from robotaxi services, 2025 (US$7.3m in 2024); total revenue US$90.0m", PONY_S,
      PONY, "2025"),
    r("pony59.rt24", 7.3, "US$ million", "revenue from robotaxi services, 2024", PONY_S, PONY, "2024"),
    r("wrd59.fleet", 1125, "robotaxis", "WeRide's 'global robotaxi fleet has reached 1,125 vehicles' (its whole autonomous fleet "
      "2,113 as of 23 March 2026)", WRD_S, WRD, "2026-03"),
    r("wrd59.target", 2600, "robotaxis", "the robotaxi fleet WeRide projects 'by the end of 2026'", WRD_S, WRD, "2026-12-31"),

    # a new category of medicine
    r("lly59.mounjaro25", 22.965, "US$ billion", "Mounjaro revenue, 2025 ($11.540bn in 2024)", LLY_S, LLY, "2025"),
    r("lly59.zepbound25", 13.542, "US$ billion", "Zepbound revenue, 2025 ($4.926bn in 2024)", LLY_S, LLY, "2025"),
    r("lly59.mounjaro24", 11.540, "US$ billion", "Mounjaro revenue, 2024", LLY_S, LLY, "2024"),
    r("lly59.zepbound24", 4.926, "US$ billion", "Zepbound revenue, 2024", LLY_S, LLY, "2024"),
    r("lly59.share", 56, "percent", "'Mounjaro and Zepbound accounted for 56 percent of our total revenues in 2025'", LLY_S, LLY,
      "2025"),
    r("lly59.total25", 65.179, "US$ billion", "Lilly's total revenue, 2025", LLY_S, LLY, "2025"),

    # schedules: launch and air taxis
    r("rklb59.electron", 75, "launches", "'As of December 31, 2025, Electron had successfully launched 75 times and deployed over 200 "
      "spacecraft to orbit'", RKLB_S, RKLB, "2025-12-31"),
    r("rklb59.neutron26", 2026, "year", "'Neutron's first launch is now targeted for Q4 2026', after a stage 1 tank failed "
      "qualification testing on 21 January 2026", RKLB_S, RKLB, "2026-02-26"),
    r("rklb59.neutron27", 2027, "year", "'we now expect Neutron's inaugural launch to occur in 2027'", RKLBQ_S, RKLBQ, "2026-11-09"),
    r("rklb59.neutron21", 2021, "year", "'In March 2021, we announced plans to develop our reusable-ready medium-capacity Neutron "
      "launch vehicle', about 13,000 kg to low Earth orbit reusable", RKLBQ_S, RKLBQ, "2021-03"),
    r("rklb59.ssc", 2021, "year", "Rocket Lab 'entered into an agreement with the U.S. Space Force's Space Systems Command for "
      "development of the Neutron launch vehicle's upper stage during the year ended 2021'", RKLB21_S, RKLB21, "2021"),
    r("rklb59.chips", 2024, "year", "'On November 22, 2024, the Company entered into a direct funding agreement with the U.S. "
      "Department of Commerce' for new manufacturing equipment under the CHIPS and Science Act", RKLB_S, RKLB, "2024-11-22"),
    r("joby59.plan25", 2025, "year", "'are targeting commercial passenger operations in 2025'", JOBY23_S, JOBY23, "2024-02-27"),
    r("joby59.plan2526", 2026, "year", "'targeting initial passenger operations in 2025 or 2026'", JOBY24_S, JOBY24, "2025-02-27"),
    r("joby59.plan26", 2026, "year", "'We are targeting carrying our first passengers in 2026'", JOBYQ_S, JOBYQ, "2026-11-05"),
    r("joby59.stage4", 2020, "year", "'in 2020 we became the first eVTOL company to receive a signed, stage 4 G-1 certification "
      "basis from the FAA' (it began working with the FAA in 2017)", JOBYQ_S, JOBYQ, "2020"),

    # the Works' life cycle
    wk("wk59.pool", 8, "would-be entrants a year", "how many consider entering each year", 4, 15),
    wk("wk59.learn", 3, "percent", "process improvement a year per unit of log output", 1, 5),
    wk("wk59.min_share", 4, "percent", "the share below which a producer cannot keep dealers and leaves", 1, 6),
    wk("wk59.floor", 30, "percent", "the lowest cost the technology allows, as a share of the first entrants' cost", 15, 50),

    # a robotaxi mile against a driven one (US dollars)
    wk("wk59.vehicle", 150000, "US$", "a robotaxi with its sensors and computers", 60000, 250000),
    wk("wk59.life", 300000, "paid miles", "paid miles over the vehicle's life", 200000, 500000),
    wk("wk59.remote", 40, "US$ an hour", "a remote assistant's cost an hour", 25, 60),
    wk("wk59.ratio", 20, "vehicles", "vehicles per remote assistant", 5, 50),
    wk("wk59.mph", 12, "paid miles an hour", "paid miles per vehicle-hour on the road", 8, 18),
    wk("wk59.insure", 0.15, "US$ a mile", "insurance per paid mile", 0.05, 0.30),
    wk("wk59.energy", 0.05, "US$ a mile", "electricity per paid mile", 0.03, 0.10),
    wk("wk59.upkeep", 0.20, "US$ a mile", "maintenance and cleaning per paid mile", 0.10, 0.35),
    wk("wk59.depot", 0.10, "US$ a mile", "depots and charging sites per paid mile", 0.05, 0.20),
    wk("wk59.driver", 1.20, "US$ a mile", "a ride-hail driver's pay per paid mile", 0.80, 1.80),
    wk("wk59.car", 0.45, "US$ a mile", "the driver's own car (depreciation, fuel, insurance, upkeep) per paid mile", 0.30, 0.70),
    wk("wk59.call", 65, "percent", "this series' probability that SpaceX carries more than 75% of the world's orbital payload mass "
       "in 2027", 50, 80),
)

# Europe's young firms (Eurostat business demography), checked 2026-12-03
C3 = "2026-12-03"
EU_BD = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/bd_size?format=JSON&lang=EN&geo=EU27_2020"
         "&indic_sbs=ENT_SRVLR_BRTH_PC&nace_r2=B-S_X_O_S94&sinceTimePeriod=2015")
EU_BD_S = ("Eurostat, business demography by size class (bd_size): survival rate, enterprises of each age in 2024 as a share "
           "of births in their birth year; EU27, industry, construction and market services (dataset updated 23 October 2026)")


def eu(key, value, age, size_label):
    return Row(key, value, "percent", f"EU27 enterprises ({size_label}) still active at age {age} in 2024, as a share of "
               "those born in their birth year", EU_BD_S, EU_BD, "2024", C3, "official", parts=P)


add(
    eu("eu59.srv.1", 80.52, 1, "all sizes, including those with no employees"),
    eu("eu59.srv.2", 66.95, 2, "all sizes, including those with no employees"),
    eu("eu59.srv.3", 57.18, 3, "all sizes, including those with no employees"),
    eu("eu59.srv14.1", 87.59, 1, "one to four employees"),
    eu("eu59.srv14.2", 75.83, 2, "one to four employees"),
    eu("eu59.srv14.3", 65.27, 3, "one to four employees"),
)

# the state at birth, in Europe: ESA's European Launcher Challenge, checked 2026-12-03
ESA = "https://www.esa.int/Newsroom/Press_Releases/European_Launcher_Challenge_preselected_challengers_unveiled"
ESA_S = "European Space Agency, press release 'European Launcher Challenge preselected challengers unveiled', 7 July 2025"
add(
    Row("esa59.elc.n", 5, "companies", "young launch companies preselected for ESA's European Launcher Challenge (Isar "
        "Aerospace, Maiaspace, Orbital Express Launch, PLD Space, Rocket Factory Augsburg)", ESA_S, ESA, "2025-07-07", C3,
        "official", parts=P),
    Row("esa59.elc.eur", 169, "million euros", "ESA's earmarked target per challenger, covering launch services ESA buys for "
        "2026-2030 (Component A) and a launch-capacity upgrade demonstration (Component B)", ESA_S, ESA, "2025-07-07", C3,
        "official", parts=P),
)
