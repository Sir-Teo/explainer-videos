from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class China(VoiceoverScene):
    def construct(self):
        card(self, 6, "China", "How did one country come to make half the world's steel?",
             "Chapter six. China. State banks, local governments competing for plants, and a building boom.",
             lit=("make", "change"))
        self.output()
        self.share()
        self.how()
        self.council()
        self.credit()
        self.demand()
        self.run_()
        self.lesson_()

    def output(self):
        C = R["china"]["steel"]
        ser = {"China": ({float(y): v for y, v in C.items()}, CN)}
        ch = line_chart(ser, x=(1992, 2025), y=(0, 1200), xticks=[1992, 2000, 2010, 2020, 2025], yticks=[0, 300, 600, 900, 1200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:,.0f}", ylabel="Chinese crude steel, million tonnes",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        pk = max(C, key=C.get)
        m = marker(ch.ax, pk, C[pk], f"{pk}: {C[pk]:,.0f}", CN, side=UP)
        src = source("World Steel Association, Steel Statistical Yearbooks and World Steel in Figures", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 1992 China made about {C[1992]:.0f} million tonnes of steel, as much as America. Then "
             "it built. By 2010 it made eight times as much, as the country laid railways and roads and put up flats by the "
             f"million. <bookmark mark='b'/> Output peaked in {pk}, at more than a billion tonnes, and "
             "has eased since.",
             base=[ch.frame, src], steps=[ch.lines["China"], m])

    def share(self):
        Sh = R["china"]["share"]
        ys = sorted(y for y in Sh if y >= 2000)
        ser = {"China's share": ({float(y): Sh[y] for y in ys}, CN)}
        ch = line_chart(ser, x=(2000, 2025), y=(0, 60), xticks=[2000, 2005, 2010, 2015, 2020, 2025], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="China's share of the world's crude steel",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        src = source("World Steel Association; this series' shares", size=12)
        beat(self,
             "<bookmark mark='a'/> As a share of the world, China went from about one tonne in seven in 2000 "
             f"<bookmark mark='b'/> to more than half since 2020. One country now makes more steel than all the others together.",
             base=[ch.frame, src], steps=[ch.lines["China's share"], VGroup()])

    def how(self):
        lines = [("state-owned banks lent for plants and for the buildings that used them", CN),
                 ("local governments competed for mills: jobs, taxes and growth targets", NEW),
                 ("land, power and loans came cheap to the favoured", CASH),
                 ("a few national champions, and many private mills", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> How did it happen? The standard account runs like this. "
                   "State-owned banks lent for steel mills, and for the railways, flats and factories that used their steel. "
                   "<bookmark mark='b'/> Local governments competed for mills, which brought jobs, taxes and the growth that "
                   "officials were judged on. <bookmark mark='c'/> Land, power and loans came cheap to the favoured. "
                   "<bookmark mark='d'/> The result was a few state-owned national champions alongside many private mills, "
                   "built faster than any single plan could have coordinated, and more of them than anyone needed.",
                   lines, "a summary; Juhász, Lane and Rodrik (2024) for the literature")

    def council(self):
        P = R["policy_cn"]
        lo, hi = P["cut"]
        q = quote(["'From 2016, in five years, cut crude steel capacity", f"by a further {lo:.0f} to {hi:.0f} million tonnes ...",
                   "No region or department may approve new steel", "capacity under any name or in any way.'"],
                  "State Council, Guofa [2016] No. 6, 1 February 2016 (our translation)", size=20, width=8.4
                  ).move_to([1.4, 0.5, 0])
        bf = draw.blast_furnace(2.4).move_to([-5.0, -0.3, 0])
        src = source("State Council of the People's Republic of China, Opinions on Resolving Overcapacity in the Steel Industry (2016)", size=12)
        beat(self,
             "<bookmark mark='a'/> How do we know it was more than anyone needed? Because the state said so. On the first "
             "of February 2016 China's State Council ordered the industry to close "
             f"{lo:.0f} to {hi:.0f} million tonnes of capacity in five years, and forbade any region to approve a new mill "
             "'under any name or in any way'. It told officials to end 'improper government intervention in the market and "
             "local protection of enterprises', and set up a fund to resettle the workers. The government whose banks and "
             f"towns had built the furnaces was now paying to shut them. Yet output kept rising for four more years, to its "
             "peak in 2020: the order closed the smallest furnaces first, and output from the rest kept growing.",
             base=[src], steps=[VGroup(q, bf)])

    def credit(self):
        F = R["finance"]["china"]
        c = stat_cards([(f"{F['credit00']:.0f}%", "China's private credit, % of GDP, 2000", OLD),
                        (f"{F['credit'][1]:.0f}%", f"in {F['credit'][0]}", CN),
                        (f"{F['manuf'][1]:.1f}%", "manufacturing's share of China's output", NEW)], y=0.6, size=38, span=12.0)
        src = source("World Bank, World Development Indicators", size=12)
        beat(self,
             "<bookmark mark='a'/> The money shows in the national numbers. Lending to China's firms and households went "
             f"from about one year's output in 2000 <bookmark mark='b'/> to almost two. <bookmark mark='c'/> And "
             "manufacturing is still about a quarter of China's output, more than twice its share in America.",
             base=[src], steps=list(c))

    def demand(self):
        A = R["china"]["asu"]
        items = [(str(y), v, CN if y == 2021 else DEAD, f"{v:.0f}") for y, v in sorted(A.items())]
        rows = hbars(items, max_value=1100, x0=-0.2, top=1.8, row=0.72, length=5.6, size=18, bar_h=0.45)
        hd = tx("China's use of finished steel at home, million tonnes", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("World Steel Association, World Steel in Figures 2026 (apparent steel use)", size=12)
        C = R["china"]["steel"]
        beat(self,
             "<bookmark mark='a'/> Now the building is slowing, and the furnaces have not caught up. China used about "
             f"{A[2021]:.0f} million tonnes of finished steel at home in 2021, <bookmark mark='b'/> and about "
             f"{A[2025]:.0f} million in 2025, a fall of a sixth in four years. Its mills still made {C[2025]:.0f} million "
             "tonnes of crude steel. The difference has to go somewhere: into stock, or abroad, which is why every other "
             "steelmaking country in this film now watches China's exports, and why America's tariff speaks of the world's "
             "'excess capacity'.",
             base=[rows.axis, hd, src], steps=[VGroup(rows[0]), VGroup(*rows[1:])])

    def run_(self):
        r = R["run"]["res"]["China"]
        c = R["run"]["market"].c
        cc = stat_cards([(f"{r['overcapacity']:.2f}", "capacity against what buyers would take at cost, average after the boom", CN),
                         (f"${USD * r['price_after']:,.0f}", f"a tonne after the boom (cost: ${USD * c:,.0f})", DEAD),
                         (f"{100 * r['own_share_end']:.0f}%", f"Harbour Steel's share at the end", OLD)], y=0.6, size=36, span=12.4)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Run it showed the same shape. Under China's rules, capacity after the boom ran ahead of "
             "what buyers would take even at cost, <bookmark mark='b'/> steel sold for barely more than it cost to make, "
             f"<bookmark mark='c'/> and Harbour Steel, swamped by subsidized newcomers, ended with a sliver of the industry. Cheap "
             "steel for the country's builders; losses for its steelmakers; and a bill that lands, in the end, on the banks "
             "that lent for the furnaces.",
             base=[tag], steps=list(cc))

    def lesson_(self):
        H = R["hook"]
        lesson(self, "China",
               [(f"{H['china92']:.0f}m tonnes in 1992, {H['china_peak']:,.0f}m at the peak", CN),
                (f"{H['share25']:.0f}% of the world's steel in 2025", NEW),
                ("state banks, competing local governments, cheap inputs", CASH),
                ("more steel than it uses at home now: the surplus goes abroad or into stock", DEAD)],
               "<bookmark mark='a'/> China multiplied its steel output more than tenfold in under thirty years, "
               "<bookmark mark='b'/> and now makes more than half the world's steel. <bookmark mark='c'/> State banks, "
               "competing local governments and cheap inputs built it, and in 2016 the state itself ordered part of it shut. "
               "<bookmark mark='d'/> It now makes more than it uses at home, and the surplus goes abroad or into stock.")
