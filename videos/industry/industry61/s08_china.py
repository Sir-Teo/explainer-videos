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
             f"<bookmark mark='a'/> China made {C[1992]:.0f} million tonnes of steel in 1992 and {C[2000]:.0f} million in 2000. "
             f"Then it built: {C[2005]:.0f} million in 2005, {C[2010]:.0f} million in 2010, <bookmark mark='b'/> and "
             f"{C[pk]:,.0f} million in {pk}. Since then output has eased, to {C[2025]:.0f} million in 2025.",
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
             f"<bookmark mark='a'/> As a share of the world: {Sh[2000]:.0f} per cent in 2000, {Sh[2010]:.0f} per cent in "
             f"2010, <bookmark mark='b'/> and more than half since 2020: {Sh[2025]:.0f} per cent in 2025.",
             base=[ch.frame, src], steps=[ch.lines["China's share"], VGroup()])

    def how(self):
        lines = [("state-owned banks lent for plants and for the buildings that used them", CN),
                 ("local governments competed for mills: jobs, taxes and growth targets", NEW),
                 ("land, power and loans came cheap to the favoured", CASH),
                 ("a few national champions, and many private mills", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> How, in this series' summary. State-owned banks lent for steel mills, and for the "
                   "railways, flats and factories that used their steel. <bookmark mark='b'/> Local governments competed for "
                   "mills, which brought jobs, taxes and growth that officials were judged on. <bookmark mark='c'/> Land, "
                   "power and loans came cheap to the favoured. <bookmark mark='d'/> The result was a few state-owned national "
                   "champions alongside many private mills, built faster than any plan could have coordinated.",
                   lines, "this series' summary; Juhász, Lane and Rodrik (2024) for the literature")

    def credit(self):
        F = R["finance"]["china"]
        c = stat_cards([(f"{F['credit00']:.0f}%", "China's private credit, % of GDP, 2000", OLD),
                        (f"{F['credit'][1]:.0f}%", f"in {F['credit'][0]}", CN),
                        (f"{F['manuf'][1]:.1f}%", "manufacturing's share of China's output", NEW)], y=0.6, size=38, span=12.0)
        src = source("World Bank, World Development Indicators", size=12)
        beat(self,
             f"<bookmark mark='a'/> Lending to China's firms and households rose from {F['credit00']:.0f} per cent of a "
             f"year's output in 2000 <bookmark mark='b'/> to {F['credit'][1]:.0f} per cent. <bookmark mark='c'/> And "
             f"manufacturing is still {F['manuf'][1]:.1f} per cent of China's output, more than twice America's share.",
             base=[src], steps=list(c))

    def demand(self):
        A = R["china"]["asu"]
        items = [(str(y), v, CN if y == 2021 else DEAD, f"{v:.0f}") for y, v in sorted(A.items())]
        rows = hbars(items, max_value=1100, x0=-0.2, top=1.8, row=0.72, length=5.6, size=18, bar_h=0.45)
        hd = tx("China's use of finished steel at home, million tonnes", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("World Steel Association, World Steel in Figures 2026 (apparent steel use)", size=12)
        C = R["china"]["steel"]
        beat(self,
             f"<bookmark mark='a'/> Now the building is slowing. China used {A[2021]:.0f} million tonnes of finished steel at "
             f"home in 2021, <bookmark mark='b'/> and {A[2025]:.0f} million in 2025. Its mills made {C[2025]:.0f} million "
             "tonnes of crude steel that year. The difference has to go somewhere: abroad, or into stock, and other "
             "countries' steelmakers and governments watch the exports closely.",
             base=[rows.axis, hd, src], steps=[VGroup(rows[0]), VGroup(*rows[1:])])

    def run_(self):
        r = R["run"]["res"]["China"]
        c = R["run"]["market"].c
        cc = stat_cards([(f"{r['overcapacity']:.2f}", "capacity against what buyers would take at cost, average after the boom", CN),
                         (f"{r['price_after']:.2f}", f"the price after the boom (cost: {c:.2f})", DEAD),
                         (f"{100 * r['own_share_end']:.0f}%", "our company's share at the end", OLD)], y=0.6, size=36, span=12.4)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Run it showed the same shape. Under China's rules, capacity after the boom "
             f"averaged {r['overcapacity']:.2f} times what buyers would take even at cost, <bookmark mark='b'/> the price "
             f"averaged {r['price_after']:.2f}, "
             f"almost the {c:.2f} it costs to make, <bookmark mark='c'/> and our company, swamped by subsidized entrants, "
             f"ended with {100 * r['own_share_end']:.0f} per cent of the industry. Cheap steel for the country; losses for "
             "the steelmakers.",
             base=[tag], steps=list(cc))

    def lesson_(self):
        H = R["hook"]
        lesson(self, "China",
               [(f"{H['china92']:.0f}m tonnes in 1992, {H['china_peak']:,.0f}m at the peak", CN),
                (f"{H['share25']:.0f}% of the world's steel in 2025", NEW),
                ("state banks, competing local governments, cheap inputs", CASH),
                ("more steel than it uses at home now: the surplus goes abroad or into stock", DEAD)],
               f"So: <bookmark mark='a'/> China went from {H['china92']:.0f} million tonnes of steel to {H['china_peak']:,.0f} "
               f"million. <bookmark mark='b'/> It makes {H['share25']:.0f} per cent of the world's steel. "
               "<bookmark mark='c'/> State banks, competing local governments and cheap inputs built it. "
               "<bookmark mark='d'/> And now it makes more than it uses at home, so the surplus goes abroad or into stock.")
