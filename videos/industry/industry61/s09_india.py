from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class India(VoiceoverScene):
    def construct(self):
        card(self, 7, "India", "What happens when licences give way to markets?",
             "Chapter seven. India. Licences until 1991, family groups, services before factories, and now the fastest "
             "growth in steel.", lit=("make", "change"))
        self.output()
        self.licences()
        self.policy()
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
             f"<bookmark mark='a'/> India made about {I[1992]:.0f} million tonnes of steel in 1992, a fifth of what Japan "
             "made, and it grew slowly for a decade. <bookmark mark='b'/> Then it took off. In 2025 it made "
             f"{I[2025]:.0f} million tonnes, more than Japan or America, second only to China, and "
             f"{100 * (I[2025] / I[2024] - 1):.0f} per cent more than the year before. What held it back, and what let it go?",
             base=[ch.frame, src], steps=[ch.lines["India"], VGroup()])

    def licences(self):
        lines = [("until 1991: a licence to build, expand or make a new product", OLD),
                 ("steel largely reserved for state companies for decades", DEAD),
                 ("1991: most licences scrapped; private mills allowed to grow", IN),
                 ("Run it: licences meant scarce steel and rich incumbents", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> What held it back was the state. For decades after independence an Indian company "
                   "needed a government licence to build a plant, to expand it, or to make a new product. "
                   "<bookmark mark='b'/> Steel was largely kept for state companies. <bookmark mark='c'/> In 1991, in a "
                   "balance-of-payments crisis, most licences were scrapped, and private mills were allowed to grow. "
                   "<bookmark mark='d'/> Run it showed what the licences had cost: scarce steel at twice its cost, paid for "
                   "by every builder in the country, and incumbents earning fortunes.",
                   lines, "a summary of India's 1991 reforms; the Works")

    def policy(self):
        P = R["policy_in"]
        items = [("1991-92, before deregulation", P["cap92"], OLD, f"{P['cap92']:.0f}m"),
                 ("2015-16", P["cap16"], IN, f"{P['cap16']:.0f}m"),
                 ("the target for 2030-31", P["target"], NEW, f"{P['target']:.0f}m")]
        rows = hbars(items, max_value=320, x0=0.4, top=1.5, row=0.95, length=5.4, size=19, bar_h=0.55)
        hd = tx("India's steelmaking capacity, tonnes a year, in its own steel policy", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Ministry of Steel, National Steel Policy 2017 (Gazette of India, 8 May 2017)", size=12)
        beat(self,
             "<bookmark mark='a'/> How do we know the licences mattered? India's own steel policy of 2017 tells the story "
             "in two numbers. Before deregulation, in 1991, the country could make about "
             f"{P['cap92']:.0f} million tonnes a year. <bookmark mark='b'/> By 2016, {P['cap16']:.0f} "
             "million. A significant part of the new mills, the policy notes, was 'funded by banks and other forms of "
             "borrowings'. <bookmark mark='c'/> And the state set its next goal: "
             f"{P['target']:.0f} million tonnes of capacity by the financial year 2030-31, because an Indian used about {P['percap']:.0f} "
             "kilograms of steel a year, against a world average more than three times as large. The state no longer "
             "licenses the mills; it sets targets for them.",
             base=[rows.axis, hd, src], steps=[VGroup(rows[0]), rows[1], rows[2]])

    def demand(self):
        A = R["india"]["asu"]
        items = [(str(y), v, IN, f"{v:.0f}") for y, v in sorted(A.items())]
        rows = hbars(items, max_value=180, x0=-0.2, top=1.5, row=0.9, length=5.6, size=19, bar_h=0.5)
        hd = tx("India's use of finished steel, million tonnes", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("World Steel Association, World Steel in Figures 2026 (apparent steel use)", size=12)
        I = R["india"]
        beat(self,
             "<bookmark mark='a'/> And India uses its steel at home, unlike China, which must now sell its surplus abroad. "
             f"Its use of finished steel was about {A[2023]:.0f} million tonnes in 2023, <bookmark mark='b'/> and it has "
             "grown by a tenth or so every year since, for roads, railways, homes and factories. The steelmakers' own "
             "association calls India the strongest driver of growth in the world's demand for steel since 2021.",
             base=[rows.axis, hd, src], steps=[VGroup(rows[0]), VGroup(*rows[1:])])

    def money(self):
        F = R["finance"]["india"]
        c = stat_cards([(f"{F['credit'][1]:.0f}%", "India's private credit, % of GDP", IN),
                        (f"{R['finance']['china']['credit'][1]:.0f}%", "China's", CN),
                        (f"{F['manuf'][1]:.1f}%", "manufacturing's share of India's output", OLD)], y=0.6, size=38, span=12.0)
        src = source("World Bank, World Development Indicators", size=12)
        beat(self,
             "<bookmark mark='a'/> But the money is thinner. Lending to India's private sector is "
             f"{F['credit'][1]:.0f} per cent of a year's output, <bookmark mark='b'/> against more than four times that "
             "share in China. <bookmark mark='c'/> And manufacturing is still only about an eighth of India's output, "
             "about what it was in 1970. So India's steel is built by a few large family groups and state companies, on "
             "less borrowed money than China's, for a home market that is still being built.",
             base=[src], steps=list(c))

    def jobs(self):
        F = R["finance"]["india"]
        c = stat_cards([(f"{F['jobs91']:.0f}%", "of Indian jobs in industry, 1991", OLD),
                        (f"{F['jobs'][1]:.0f}%", f"in {F['jobs'][0]}", IN),
                        (f"{R['converge']['india']['r25']:.0f}%", "India's GDP per person against America's, 2025", NEW)],
                       y=0.6, size=38, span=12.0)
        src = source("World Bank, World Development Indicators (modelled ILO estimates; PPP, constant 2021 dollars)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Industry's share of Indian jobs rose from about {F['jobs91']:.0f} per cent in 1991 "
             "<bookmark mark='b'/> to about a quarter. <bookmark mark='c'/> And output per person is still about "
             f"{R['converge']['india']['r25']:.0f} per cent of America's, adjusted for what money buys in each. If India "
             "builds what richer countries built, its steel boom has a long way to run.",
             base=[src], steps=list(c))

    def run_(self):
        r = R["run"]["res"]["India (licences)"]
        a = R["run"]["res"]["America"]
        c = stat_cards([(f"{r['cap_end']:.0f}", "million tonnes of capacity at the end, under licences", IN),
                        (f"{a['cap_end']:.0f}", "under America's rules", US),
                        (f"${USD * r['price_after']:,.0f}", "a tonne under licences, after the boom", DEAD)], y=0.6, size=38, span=12.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Back to Run it. Licences left the industry with about three-quarters of the capacity "
             "America's rules built, <bookmark mark='b'/> on the same demand, <bookmark mark='c'/> and steel at about "
             f"{USD * r['price_after']:,.0f} dollars a tonne where America's rules gave {USD * a['price_after']:,.0f}. "
             "Lifting the licences moves a country from the first rule book towards the second: more steel, cheaper, and "
             "incumbents who must compete for their customers.",
             base=[tag], steps=list(c))

    def lesson_(self):
        I = R["india"]["steel"]
        lesson(self, "India",
               [("until 1991, licences; then most were scrapped", OLD),
                (f"steel: {I[1992]:.0f}m tonnes in 1992, {I[2025]:.0f}m in 2025, second in the world", IN),
                ("demand at home growing about a tenth a year", LIVE),
                ("thinner credit, a smaller factory sector, a long way to go", NEW)],
               "<bookmark mark='a'/> India licensed its industry until 1991, and its steel stayed small. "
               "<bookmark mark='b'/> Freed, it grew to second in the world. <bookmark mark='c'/> Its demand at home grows "
               "about a tenth a year, and the state now sets targets instead of licences. <bookmark mark='d'/> With thinner "
               "credit and a smaller factory sector than China had, "
               "it has a long way to go.")
