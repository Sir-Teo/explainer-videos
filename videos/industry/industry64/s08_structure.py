from __future__ import annotations

from videos.industry.industry64.common import *  # noqa: F403

SIZES = {"02": "fewer than 5", "03": "5 to 9", "04": "10 to 19", "06": "20 to 99", "07": "100 to 499", "09": "500 or more"}


class Structure(VoiceoverScene):
    def construct(self):
        card(self, 6, "Structure, returns and the Map", "Who owns the funeral homes, and what do they earn?",
             "Chapter six. Structure, returns and the Map. Who owns the funeral homes, and what do they earn?",
             lit=("unit", "make", "money", "who"))
        self.sizes()
        self.map_()
        self.cemeteries()
        self.returns()
        self.history()
        self.lesson_()

    def sizes(self):
        st = R["structure"]
        tot = st["funeral"]
        rows = [["firm's staff", "firms", "funeral homes", "share of receipts"]]
        for k, v in st["sizes"]:
            rows.append([SIZES[k], f"{v['firms']:,}", f"{v['estab']:,}", f"{100 * v['receipts'] / tot['receipts']:.0f}%"])
        t = ctable(rows, col_x=[-5.6, -1.8, 0.6, 3.4], top=2.0, row_h=0.62, size=17, colors=[WHITE, OLD, CHECK, NEW])
        src = source("US Census Bureau, Statistics of US Businesses 2022 (NAICS 812210, by enterprise employment size)", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 2022, America's {tot['estab']:,} funeral homes belonged to {tot['firms']:,} firms. "
             f"<bookmark mark='b'/> {st['small']['firms']:,} of those firms, {st['small_firms']:.0f} per cent, had fewer "
             "than five people on the payroll: the family firm with one home. <bookmark mark='c'/> At the other end, "
             f"{st['big']['firms']} firms with five hundred or more employees owned {st['big']['estab']:,} homes, "
             f"{st['big_estab']:.0f} per cent of them, and took {st['big_share']:.0f} per cent of the receipts.",
             base=[src, t[0]], steps=[VGroup(), VGroup(t[1], t[2], t[3]), VGroup(*t[4:])])

    def map_(self):
        st = R["structure"]
        items = [("SCI (Dec 2025)", get("sci64.homes"), NEW, f"{get('sci64.homes'):,}"),
                 ("Carriage (Dec 2025)", get("csv64.homes"), NEW, f"{get('csv64.homes'):,}"),
                 ("all 9 firms of 500+ staff (2022)", st["big"]["estab"], CHECK, f"{st['big']['estab']:,}"),
                 ("every funeral home (2022)", st["funeral"]["estab"], OLD, f"{st['funeral']['estab']:,}")]
        rows = hbars(items, max_value=st["funeral"]["estab"] * 1.05, x0=-0.4, top=1.4, row=0.9, length=5.6, size=17, bar_h=0.52)
        hd = tx("The Map: funeral homes, dated", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"SCI's funerals: about {st['sci_share']:.0f}% of America's deaths (2025 services over 2024 deaths)", 16,
                  NEW).move_to([0, -2.3, 0])
        fit(note)
        src = source("SCI and Carriage Services, Forms 10-K for 2025; Census SUSB 2022; Census estimates (Vintage 2024)", size=12)
        beat(self,
             f"<bookmark mark='a'/> The Map, with its dates. SCI ran {get('sci64.homes'):,} funeral homes at the end of "
             f"2025, <bookmark mark='b'/> Carriage {get('csv64.homes')}. <bookmark mark='c'/> All nine of the largest firms "
             f"together had {st['big']['estab']:,} in 2022, <bookmark mark='d'/> out of {st['funeral']['estab']:,}. "
             f"<bookmark mark='e'/> SCI's funerals were about {st['sci_share']:.0f} per cent of America's deaths. So the "
             "largest firm in the industry handles about one death in nine; the rest of the market is thousands of local "
             "firms. Each town's market is what matters, and there the largest firm can have a much bigger share.",
             base=[hd, src, rows.axis], steps=list(rows) + [note])

    def cemeteries(self):
        st = R["structure"]
        c = stat_cards([(f"{st['cemetery']['estab']:,}", "cemeteries and crematories, 2022", CREM),
                        (f"{st['cem_big']['firms']}", f"firms of 500+ staff, with {st['cem_big']['estab']:,} of them", CHECK),
                        (f"{st['cem_big_share']:.0f}%", "of cemeteries' receipts, those firms", NEW)], y=0.8, size=36, span=12.0)
        stones = VGroup(*[draw.headstone(0.8 + 0.15 * (i % 3)) for i in range(7)]).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)
        stones.move_to([0, -1.9, 0])
        src = source("US Census Bureau, Statistics of US Businesses 2022 (NAICS 812220)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Cemeteries are more concentrated. Of {st['cemetery']['estab']:,} cemeteries and "
             f"crematories, <bookmark mark='b'/> {st['cem_big']['firms']} large firms owned {st['cem_big']['estab']:,}, and "
             f"<bookmark mark='c'/> took {st['cem_big_share']:.0f} per cent of the receipts. Cemeteries owned by towns and "
             "other governments are not in these business tables at all, so the large firms' share of all cemeteries is "
             "smaller than it looks.",
             base=[src, stones], steps=list(c))

    def returns(self):
        sc = R["sci"]
        roic = {float(y): 100 * v for y, v in sc["roic"].items()}
        ser = {"SCI's return on capital": (roic, NEW)}
        ch = line_chart(ser, x=(2010, 2025), y=(0, 20), xticks=[2010, 2013, 2016, 2019, 2022, 2025], yticks=[0, 5, 10, 15, 20],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="operating income after 25% tax / (debt + equity)",
                        width=8.2, height=4.0, center=(-1.0, -0.4))
        mk = marker(ch.ax, 2021, roic[2021.0], f"2021: {roic[2021.0]:.0f}%", DEAD, side=UP)
        tag = estimate_tag("this series' calculation from SCI's company facts (SEC)", size=12)
        beat(self,
             "<bookmark mark='a'/> What does the largest operator earn on its capital? Taking operating income after a "
             f"quarter for tax, over its debt and equity: <bookmark mark='b'/> a median of {sc['roic_median']:.0f} per cent "
             f"over the last ten years, <bookmark mark='c'/> with a peak of {roic[2021.0]:.0f} per cent in the pandemic. It "
             f"needs about {sc['intensity']:.2f} dollars of capital per dollar of revenue, and kept "
             f"{sc['gm']:.0f} per cent of revenue as gross profit in {sc['last']}. A good business, not a spectacular one.",
             base=[ch.frame, tag], steps=[VGroup(), VGroup(ch.lines["SCI's return on capital"], ch.labels["SCI's return on capital"]), mk])

    def history(self):
        q = quote(["'During the mid to late 1990s, acquisitions of deathcare facilities became extremely",
                   "competitive, resulting in increased prices for acquisitions and substantially reduced",
                   "returns on invested capital. In 1999, we significantly reduced our level of acquisition activity'"],
                  "SCI, Form 10-K for 2025, on its history", size=17).move_to([0, 1.0, 0])
        q2 = quote(["'In late 2006, we began a series of strategic acquisitions through 2013 by acquiring",
                    "Alderwoods Group, Keystone North America, The Neptune Society ... and Stewart Enterprises'"],
                   "the same filing", size=17).move_to([0, -1.5, 0])
        beat(self,
             "<bookmark mark='a'/> The filing explains why the industry is no more concentrated than this. In the 1990s, "
             "consolidators bid against each other for family funeral homes, the prices rose, and the returns fell; in "
             "1999, SCI largely stopped buying. <bookmark mark='b'/> It bought again from 2006 to 2013, this time large "
             "rivals, ending with Stewart Enterprises. The lesson of Part 63 again: a buyer who pays the price the seller "
             "wants keeps little of the gain for itself.",
             base=[], steps=[q, q2])

    def lesson_(self):
        st, sc = R["structure"], R["sci"]
        lesson(self, "Structure, returns and the Map",
               [(f"{st['small_firms']:.0f}% of funeral firms have fewer than five staff", OLD),
                (f"{st['big']['firms']} large firms: {st['big_estab']:.0f}% of homes, {st['big_share']:.0f}% of receipts", CHECK),
                (f"the largest, SCI: about {st['sci_share']:.0f}% of deaths", NEW),
                (f"its return on capital: about {sc['roic_median']:.0f}%, a median over ten years", LIVE)],
               f"So: <bookmark mark='a'/> most funeral firms are tiny. <bookmark mark='b'/> {st['big']['firms']} large firms "
               f"own {st['big_estab']:.0f} per cent of the homes and take {st['big_share']:.0f} per cent of the receipts. "
               f"<bookmark mark='c'/> The largest handles about {st['sci_share']:.0f} per cent of deaths. "
               f"<bookmark mark='d'/> And it earns about {sc['roic_median']:.0f} per cent on its capital: steady, local "
               "economics, with no winner taking all.")
