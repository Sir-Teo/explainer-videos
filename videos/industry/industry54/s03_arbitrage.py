from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Arbitrage(VoiceoverScene):
    def construct(self):
        card(self, 2, "The arbitrage", "How much cheaper is an hour in Bangalore than in Boston, and for how long?",
             "Chapter two. The arbitrage: the gap in pay that the whole industry is built on, and the forces that close it.",
             lit=("dollar", "unit"))
        self.wages()
        self.ladder()
        self.blend()
        self.rupee()
        self.incomes()
        self.lesson_()

    def wages(self):
        A = R["arbitrage"]
        items = [("American software developer: median pay", A["us_dev"], ONSITE, usd(A["us_dev"])),
                 ("Infosys: staff cost per delivery professional", A["cost_per"], OFFSHORE, usd(A["cost_per"])),
                 ("all American jobs: median pay", A["us_all"], MARKET, usd(A["us_all"]))]
        rows = hbars(items, max_value=150000, x0=0.8, top=1.4, row=1.0, length=5.0, size=17, bar_h=0.55)
        hd = tx("A year of a professional, US dollars", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("BLS OEWS, May 2025 (software developers and testers); Infosys 20-F, fiscal 2026 (employee benefit costs in "
                     "cost of sales over delivery staff, onsite staff included); this series' division", size=12)
        beat(self,
             f"<bookmark mark='a'/> In America, the median software developer earned {usd(A['us_dev'])} in 2025. "
             f"<bookmark mark='b'/> Infosys spent about {usd(A['cost_per'])} on each person who delivers its services, counting "
             "those it sends to work at clients' sites, who cost far more. <bookmark mark='c'/> That is less than the median pay "
             "of all American jobs. The gap is the industry.",
             base=[rows.axis, hd, src], steps=list(rows))

    def ladder(self):
        P = R["extra"]["pay"]
        items = [(k, v, ONSITE, usd(v)) for k, v in P.items()]
        rows = hbars(items, max_value=150000, x0=0.4, top=1.8, row=0.8, length=5.4, size=17, bar_h=0.48)
        hd = tx("American median pay, May 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("BLS, Occupational Employment and Wage Statistics, May 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> And the American side of the gap is a ladder. Software developers earn about "
             f"{usd(P['software developers and testers'])}; systems analysts and programmers about a hundred thousand dollars. "
             "<bookmark mark='b'/> Support specialists earn about three-quarters of that, and customer service "
             f"representatives {usd(P['customer service representatives'])}. Every rung of the ladder can be bought abroad for "
             "less.",
             base=[rows.axis, hd, src], steps=[rows[:3], rows[3:]])

    def blend(self):
        A = R["arbitrage"]
        B = A["blend"]
        c = stat_cards([(f"{get('in54.onsite'):.0f}%", "of the work done onsite, at about $110,000 a person", ONSITE),
                        (f"{100 - get('in54.onsite'):.0f}%", "offshore, at about $30,000", OFFSHORE),
                        (usd(B["blend"]), f"a blended person: {100 * B['saving']:.0f}% less than an American developer", MARGIN)],
                       y=0.6, size=36, span=12.4)
        src = source("Infosys 20-F (onsite share of effort, fiscal 2026); BLS OEWS; the Works' costs are this series' assumptions",
                     size=12)
        beat(self,
             f"<bookmark mark='a'/> A project mixes the two. At Infosys, {get('in54.onsite'):.0f} per cent of the effort is "
             "done onsite, by people who meet the client and cost about as much as Americans. <bookmark mark='b'/> The rest "
             "is done offshore. <bookmark mark='c'/> Now take the Works, our model firms written in code, whose costs we set "
             f"ourselves, guided by the firms' accounts. There the blend costs about {usd(B['blend'])} a person: {100 * B['saving']:.0f} per "
             "cent less than an American team. Even after the firm's margin, the client saves.",
             base=[src], steps=list(c))

    def rupee(self):
        A = R["arbitrage"]
        ser = {"rupees per dollar": (A["rupee"], ONSITE)}
        ch = line_chart(ser, x=(2000, 2027), y=(0, 100), xticks=[2000, 2006, 2012, 2018, 2026], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="Indian rupees to one US dollar",
                        width=7.8, height=4.0, center=(-1.6, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("Federal Reserve H.10 via FRED (EXINUS); this series' average annual rate, 2006 to 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Indian pay rises fast in rupees. But the firms sell in dollars and pay in rupees, and the "
             f"rupee has fallen: from about {A['r06']:.0f} to the dollar in 2006 to more than twice that now, a fall of nearly "
             "four per cent a year on average. Each fall makes every Indian salary cheaper in dollars, and it has quietly "
             "kept the arbitrage open for twenty years.",
             base=[ch.frame, src], steps=[VGroup(L["rupees per dollar"], Lb["rupees per dollar"])])

    def incomes(self):
        A = R["arbitrage"]
        c = stat_cards([(usd(A["gdppc_ind"]), "India: GDP per person, 2024", OFFSHORE),
                        (usd(A["gdppc_usa"]), "United States", ONSITE),
                        (f"{A['gdppc_usa'] / A['gdppc_ind']:.0f}x", "the gap", STOCK)], y=0.6, size=40, span=12.4)
        src = source("World Bank, World Development Indicators (current US$)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Behind the pay gap is a gap in income: about {usd(A['gdppc_ind'])} per person in India in "
             "2024, <bookmark mark='b'/> against more than thirty times as much in America. <bookmark mark='c'/> Twenty years "
             "earlier the ratio was about sixty to one. The gap is closing, but over decades, not years, and while it lasts "
             "an hour of Indian work will sell for far less than an hour of American work of the same quality.",
             base=[src], steps=list(c))

    def lesson_(self):
        lesson(self, "The arbitrage",
               [("an American developer costs four times an offshore one", ONSITE),
                ("a blended team saves the client more than half", MARGIN),
                ("pay rises fast in rupees, but the rupee has fallen", OFFSHORE),
                ("the income gap closes over decades, so the trade lasts", STOCK)],
               "So: <bookmark mark='a'/> an American developer costs about four times what an offshore professional does. "
               "<bookmark mark='b'/> A blended team saves the client more than half. <bookmark mark='c'/> Indian pay rises fast in "
               "rupees, but a falling rupee has offset much of it. <bookmark mark='d'/> And the gap in incomes closes over decades, "
               "so the trade lasts.")
