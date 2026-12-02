from __future__ import annotations

from videos.industry.industry64.common import *  # noqa: F403


class Dollar(VoiceoverScene):
    def construct(self):
        card(self, 4, "The Dollar and the costs", "Where does the money go?",
             "Chapter four. The Dollar and the costs. Where does the money go?", lit=("unit", "make", "money"))
        self.revenue()
        self.per_death()
        self.calls()
        self.dollar()
        self.jobs()
        self.lesson_()

    def revenue(self):
        rv = R["revenue"]
        ser = {"funeral homes": ({float(y): v for y, v in rv["funeral"].items()}, BURIAL),
               "cemeteries and crematories": ({float(y): v for y, v in rv["cemetery"].items()}, CREM)}
        ch = line_chart(ser, x=(1998, 2022), y=(0, 20), xticks=[1998, 2002, 2006, 2010, 2014, 2018, 2022], yticks=[0, 5, 10, 15, 20],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="$bn a year", width=8.2, height=4.2,
                        center=(-1.4, -0.4))
        src = source("US Census Bureau, Services Annual Survey, via FRED (REVEF81221ALLEST, REVEF81222ALLEST)", size=12)
        beat(self,
             "<bookmark mark='a'/> First the money. The Census Bureau's Services Annual Survey measures the revenue of "
             f"funeral homes: <bookmark mark='b'/> {rv['funeral'][1998]:.1f} billion dollars in 1998, "
             f"{rv['funeral'][2022]:.1f} billion in 2022, about {rv['nominal_growth']:.1f} per cent a year over the last "
             f"decade. <bookmark mark='c'/> Cemeteries and crematories add {rv['cemetery'][2022]:.1f} billion. Together, "
             f"{rv['total22']:.1f} billion dollars a year: one of the smallest industries this series has taken apart.",
             base=[ch.frame, src], steps=[VGroup(), VGroup(ch.lines["funeral homes"], ch.labels["funeral homes"]),
                                          VGroup(ch.lines["cemeteries and crematories"], ch.labels["cemeteries and crematories"])])

    def per_death(self):
        rv = R["revenue"]
        pd = {float(y): v / 1000 for y, v in rv["per_death"].items()}
        ser = {"per death": (pd, BURIAL)}
        ch = line_chart(ser, x=(2011, 2022), y=(4, 7), xticks=[2011, 2013, 2015, 2017, 2019, 2022], yticks=[4, 5, 6, 7],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="$k of 2022 funeral prices", width=8.2,
                        height=4.0, center=(-1.0, -0.4))
        mk = marker(ch.ax, 2012, pd[2012.0], f"${pd[2012.0]:.2f}k", BURIAL, side=UP)
        mk2 = marker(ch.ax, 2019, pd[2019.0], f"${pd[2019.0]:.2f}k", BURIAL, side=DOWN)
        tag = estimate_tag("this series' calculation: Census revenue and deaths, deflated by the CPI for funeral expenses", size=12)
        beat(self,
             "<bookmark mark='a'/> But divide by the deaths, and take out the rise in funeral prices, and a different "
             "picture appears. <bookmark mark='b'/> In 2012, funeral homes took in about "
             f"{1000 * pd[2012.0]:,.0f} dollars per death, at 2022's funeral prices. <bookmark mark='c'/> By 2019, "
             f"{1000 * pd[2019.0]:,.0f}: {-rv['per_death_change']:.0f} per cent less, about {-rv['per_death_rate']:.1f} per "
             "cent a year. Each death is bringing in less funeral. More deaths, at higher prices, have been buying less of "
             "what the industry sells.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["per death"], ch.labels["per death"]), mk, mk2])

    def calls(self):
        st = R["structure"]
        c = stat_cards([(f"{st['calls_per_home']:.0f}", "deaths a year per funeral home in America", OLD),
                        (f"{st['sci_calls']:.0f}", "funerals a year per SCI home", NEW),
                        (f"{st['sci_calls'] / 365:.2f}", "a day", CHECK)], y=1.75, size=34, span=11.6)
        days = pictogram(round(st["sci_calls"]), total=365, cols=37, cell=0.27, color=NEW).move_to([0.9, -1.0, 0])
        cap = VGroup(tx("one year at an SCI home", 15, WHITE, bold=True),
                     tx("each square a day;", 13, GREY_A),
                     tx(f"{st['sci_calls']:.0f} lit, one per funeral", 13, NEW)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        cap.next_to(days, LEFT, buff=0.35)
        h = draw.hearse(1.6).next_to(cap, DOWN, buff=0.3).align_to(cap, LEFT)
        src = source("Census Bureau estimates (2024) and SUSB 2022; SCI, Form 10-K for 2025 (comparable services, locations)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Next, the volume each home sees. With {R['deaths']['est'][2024] / 1e6:.1f} million deaths "
             f"and {st['funeral']['estab']:,} funeral homes, the average home has about {st['calls_per_home']:.0f} deaths a "
             f"year to share with its rivals. <bookmark mark='b'/> SCI's homes performed about {st['sci_calls']:.0f} "
             f"funerals each in 2025: <bookmark mark='c'/> {st['sci_calls'] / 365:.2f} a day. A funeral home is a building, "
             "vehicles and people on call day and night, used for less than one funeral a day.",
             base=[src, days.off, cap, h], steps=[c[0], [c[1], days.on], c[2]])

    def dollar(self):
        y = R["home"]["year"]
        parts = [("caskets, urns, vaults bought", y["merchandise"], CASH), ("staff", y["labour"], CHECK),
                 ("building, vehicles, upkeep", y["fixed"], OLD), ("left over (before head office, tax, capital)", y["profit"], LIVE)]
        items = [(n, 100 * v / y["revenue"], c, f"{100 * v / y['revenue']:.0f}c") for n, v, c in parts]
        rows = hbars(items, max_value=40, x0=0.8, top=1.5, row=0.85, length=5.0, size=17, bar_h=0.5)
        hd = tx("A funeral home's dollar", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        chk = tx(f"check: payroll is {R['structure']['payroll_share']:.0f}c of death care's dollar (SUSB 2022); "
                 f"SCI's funeral gross margin {R['sci']['funeral_gm']:.0f}c (2025)", 15, GREY_A).move_to([0, -2.4, 0])
        fit(chk)
        tag = estimate_tag("the Works' model funeral home, from this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> Where a dollar goes, in the model home of the next chapter. <bookmark mark='b'/> About "
             f"{100 * y['merchandise'] / y['revenue']:.0f} cents buys merchandise: the caskets, urns and vaults it resells. "
             f"<bookmark mark='c'/> {100 * y['labour'] / y['revenue']:.0f} cents pays the staff. <bookmark mark='d'/> "
             f"{100 * y['fixed'] / y['revenue']:.0f} cents keeps the building and the vehicles. <bookmark mark='e'/> And "
             f"{100 * y['profit'] / y['revenue']:.0f} cents is left before head office, tax and the cost of the capital. "
             f"<bookmark mark='f'/> Two checks from real data: payroll is {R['structure']['payroll_share']:.0f} cents of "
             f"death care's dollar in the Census tables, and SCI's funeral homes kept {R['sci']['funeral_gm']:.0f} cents as "
             "gross profit in 2025.",
             base=[hd, tag, rows.axis], steps=[VGroup()] + list(rows) + [chk])

    def jobs(self):
        L = R["labour"]
        order = ["Funeral attendants", "Morticians, undertakers, and funeral arrangers", "Funeral home managers", "Embalmers",
                 "Crematory operators"]
        short = {"Morticians, undertakers, and funeral arrangers": "morticians and arrangers"}
        items = [(short.get(k, k[0].lower() + k[1:]), L[k]["employment"] / 1000, CHECK,
                  f"{L[k]['employment'] / 1000:.1f}k, median ${L[k]['median'] / 1000:.0f}k") for k in order]
        rows = hbars(items, max_value=35, x0=-0.6, top=1.6, row=0.8, length=4.4, size=16, bar_h=0.46)
        hd = tx("Who does the work (May 2025)", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("US Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> And who does the work. The largest group is funeral attendants, "
             f"{L['Funeral attendants']['employment'] / 1000:.0f} thousand of them, many part time, at a median "
             f"{L['Funeral attendants']['median'] / 1000:.0f} thousand dollars a year. <bookmark mark='b'/> Then the "
             f"licensed morticians and arrangers, {L['Morticians, undertakers, and funeral arrangers']['employment'] / 1000:.0f} "
             f"thousand, at {L['Morticians, undertakers, and funeral arrangers']['median'] / 1000:.0f} thousand; and the "
             f"managers. <bookmark mark='c'/> Embalmers and crematory operators are small trades: fewer than "
             f"{(L['Embalmers']['employment'] + L['Crematory operators']['employment']) / 1000:.0f} thousand people between them.",
             base=[hd, src, rows.axis], steps=[rows[0], VGroup(rows[1], rows[2]), VGroup(rows[3], rows[4])])

    def lesson_(self):
        rv, st = R["revenue"], R["structure"]
        lesson(self, "The Dollar and the costs",
               [(f"${rv['total22']:.1f}bn of revenue, 2022", BURIAL),
                (f"per death, at constant funeral prices: {rv['per_death_change']:.0f}% from 2012 to 2019", DEAD),
                (f"about {st['sci_calls']:.0f} funerals a year per home: under one a day", OLD),
                ("most costs are staff and buildings, fixed whatever the volume", CHECK)],
               f"So: <bookmark mark='a'/> {rv['total22']:.1f} billion dollars of revenue. <bookmark mark='b'/> Per death, at "
               f"constant funeral prices, {-rv['per_death_change']:.0f} per cent less in 2019 than in 2012. "
               f"<bookmark mark='c'/> About {st['sci_calls']:.0f} funerals a year per home. <bookmark mark='d'/> And costs "
               "that are mostly staff and buildings, which do not shrink when a quiet month comes.")
