from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class India(VoiceoverScene):
    def construct(self):
        card(self, 7, "India", "What happens when licences give way to markets?",
             "Chapter seven. India. Licences until 1991, family groups, services before factories, and now the fastest "
             "growth in steel.", lit=("make", "change"))
        self.output()
        self.licences()
        self.demand()
        self.money()
        self.jobs()
        self.run_()
        self.lesson_()

    def output(self):
        I = R["india"]["steel"]
        ser = {"India": ({float(y): v for y, v in I.items()}, IN)}
        ch = line_chart(ser, x=(1992, 2025), y=(0, 180), xticks=[1992, 2000, 2010, 2020, 2025], yticks=[0, 60, 120, 180],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="Indian crude steel, million tonnes",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        src = source("World Steel Association, Steel Statistical Yearbooks and World Steel in Figures", size=12)
        beat(self,
             f"<bookmark mark='a'/> India made {I[1992]:.0f} million tonnes of steel in 1992 and {I[2010]:.0f} million in "
             f"2010. <bookmark mark='b'/> In 2025 it made {I[2025]:.0f} million, more than Japan and America, second only "
             f"to China, and {100 * (I[2025] / I[2024] - 1):.0f} per cent more than the year before.",
             base=[ch.frame, src], steps=[ch.lines["India"], VGroup()])

    def licences(self):
        lines = [("until 1991: a licence to build, expand or make a new product", OLD),
                 ("steel largely reserved for state companies for decades", DEAD),
                 ("1991: most licences scrapped; private mills allowed to grow", IN),
                 ("Run it: licences meant scarce steel and rich incumbents", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> For decades after independence an Indian company needed a government licence to "
                   "build a plant, expand it or make a new product. <bookmark mark='b'/> Steel was largely kept for state "
                   "companies. <bookmark mark='c'/> In 1991, in a balance-of-payments crisis, most licences were scrapped, and "
                   "private mills were allowed to grow. <bookmark mark='d'/> Run it showed the before: under licences, scarce "
                   "steel at twice its cost, and incumbents earning fortunes.",
                   lines, "this series' summary of India's 1991 reforms; the Works")

    def demand(self):
        A = R["india"]["asu"]
        items = [(str(y), v, IN, f"{v:.0f}") for y, v in sorted(A.items())]
        rows = hbars(items, max_value=180, x0=-0.2, top=1.5, row=0.9, length=5.6, size=19, bar_h=0.5)
        hd = tx("India's use of finished steel, million tonnes", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("World Steel Association, World Steel in Figures 2026 (apparent steel use)", size=12)
        I = R["india"]
        beat(self,
             f"<bookmark mark='a'/> And India uses it at home. Its use of finished steel was {A[2023]:.0f} million tonnes in "
             f"2023, <bookmark mark='b'/> {A[2024]:.0f} million in 2024 and {A[2025]:.0f} million in 2025: up "
             f"{I['growth24']:.0f} and {I['growth25']:.0f} per cent: roads, railways, homes and factories. worldsteel calls India the strongest driver of steel demand growth since 2021.",
             base=[rows.axis, hd, src], steps=[VGroup(rows[0]), VGroup(*rows[1:])])

    def money(self):
        F = R["finance"]["india"]
        c = stat_cards([(f"{F['credit'][1]:.0f}%", "India's private credit, % of GDP", IN),
                        (f"{R['finance']['china']['credit'][1]:.0f}%", "China's", CN),
                        (f"{F['manuf'][1]:.1f}%", "manufacturing's share of India's output", OLD)], y=0.6, size=38, span=12.0)
        src = source("World Bank, World Development Indicators", size=12)
        beat(self,
             f"<bookmark mark='a'/> The money is thinner. Lending to India's private sector is {F['credit'][1]:.0f} per cent "
             f"of a year's output, <bookmark mark='b'/> against {R['finance']['china']['credit'][1]:.0f} in China. "
             f"<bookmark mark='c'/> And manufacturing is only {F['manuf'][1]:.1f} per cent of India's output, about what it "
             "was in 1970. In this series' reading, India's steel is built by a few large family groups and state companies "
             "on less borrowed money than China's, and serves a home market still being built.",
             base=[src], steps=list(c))

    def jobs(self):
        F = R["finance"]["india"]
        c = stat_cards([(f"{F['jobs91']:.0f}%", "of Indian jobs in industry, 1991", OLD),
                        (f"{F['jobs'][1]:.0f}%", f"in {F['jobs'][0]}", IN),
                        (f"{R['converge']['india']['r25']:.0f}%", "India's GDP per person against America's, 2025", NEW)],
                       y=0.6, size=38, span=12.0)
        src = source("World Bank, World Development Indicators (modelled ILO estimates; PPP, constant 2021 dollars)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Industry's share of Indian jobs rose from {F['jobs91']:.0f} per cent in 1991 "
             f"<bookmark mark='b'/> to {F['jobs'][1]:.0f} per cent. <bookmark mark='c'/> And India's output per person is "
             f"{R['converge']['india']['r25']:.0f} per cent of America's, adjusted for what money buys in each. In this "
             "series' reading, the steel boom has a long way to run if India builds what richer countries built.",
             base=[src], steps=list(c))

    def run_(self):
        r = R["run"]["res"]["India (licences)"]
        a = R["run"]["res"]["America"]
        c = stat_cards([(f"{r['cap_end']:.0f}", "capacity at the end under licences", IN),
                        (f"{a['cap_end']:.0f}", "under America's rules", US),
                        (f"{r['price_after']:.2f}", "the price under licences, after the boom", DEAD)], y=0.6, size=38, span=12.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> In Run it, licences left the industry with {r['cap_end']:.0f} units of capacity "
             f"<bookmark mark='b'/> against {a['cap_end']:.0f} under America's rules, <bookmark mark='c'/> and a price of "
             f"{r['price_after']:.2f} where America's was {a['price_after']:.2f}. Lifting the licences is the change from "
             "the first rule book to the second: more steel, cheaper, and incumbents who must compete.",
             base=[tag], steps=list(c))

    def lesson_(self):
        I = R["india"]["steel"]
        lesson(self, "India",
               [("until 1991, licences; then most were scrapped", OLD),
                (f"steel: {I[1992]:.0f}m tonnes in 1992, {I[2025]:.0f}m in 2025, second in the world", IN),
                ("demand at home growing about a tenth a year", LIVE),
                ("thinner credit, a smaller factory sector, a long way to go", NEW)],
               f"So: <bookmark mark='a'/> India licensed its industry until 1991. <bookmark mark='b'/> Its steel grew from "
               f"{I[1992]:.0f} million tonnes to {I[2025]:.0f} million, second in the world. <bookmark mark='c'/> Demand at home "
               "is growing about a tenth a year. <bookmark mark='d'/> And with thinner credit and a smaller factory sector, "
               "it has a long way to go.")
