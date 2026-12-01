from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.exports()
        self.share()
        self.small()

    def exports(self):
        T = R["traffic"]["ict"]
        cols = {"IRL": PLATFORM, "IND": OFFSHORE, "USA": ONSITE, "CHN": COST, "ISR": TEMP}
        names = {"IRL": "Ireland", "IND": "India", "USA": "United States", "CHN": "China", "ISR": "Israel"}
        ser = {names[c]: ({float(y): v for y, v in T[c].items()}, cols[c]) for c in cols}
        ch = line_chart(ser, x=(2000, 2025), y=(0, 380), xticks=[2000, 2005, 2010, 2015, 2020, 2025], yticks=[0, 100, 200, 300],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="exports of computer and telecom services",
                        width=8.0, height=4.2, center=(-1.6, -0.45), nudge={"China": -0.12, "Israel": -0.2, "United States": 0.12})
        L, Lb = ch.lines, ch.labels
        hd = tx("Intermission: who exports computer services", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("IMF balance-of-payments statistics via the World Bank (ICT service exports, current US$)", size=12)
        beat(self,
             "An intermission, with a quarter-century of computer-services exports. <bookmark mark='a'/> The largest exporter on "
             f"paper is Ireland, {T['IRL'][2025]:.0f} billion dollars in 2025; in this series' reading that mostly reflects where "
             "American technology companies book their foreign sales, not where the work is done. <bookmark mark='b'/> India, "
             f"{T['IND'][2025]:.0f} billion, is in this series' reading the largest whose exports are mostly its own people's work. "
             f"<bookmark mark='c'/> The United States, {T['USA'][2025]:.0f} billion. <bookmark mark='d'/> China, "
             f"{T['CHN'][2025]:.0f} billion, <bookmark mark='e'/> and Israel, {T['ISR'][2025]:.0f} billion.",
             base=[ch.frame, hd, src], steps=[VGroup(L[n], Lb[n]) for n in ("Ireland", "India", "United States", "China", "Israel")])

    def share(self):
        E = R["extra"]
        c = stat_cards([(f"{E['ind_share05']:.1f}%", "India's share of world computer-services exports, 2005", OFFSHORE),
                        (f"{E['ind_share24']:.1f}%", "in 2024", OFFSHORE)], y=0.6, size=46, span=9)
        src = source("IMF balance-of-payments statistics via the World Bank; this series' shares", size=12)
        beat(self,
             f"<bookmark mark='a'/> India's share of the world's computer-services exports was {E['ind_share05']:.1f} per cent "
             f"in 2005 <bookmark mark='b'/> and {E['ind_share24']:.1f} per cent in 2024: the market grew about sevenfold, and India "
             "grew with it rather than taking it over.",
             base=[src], steps=list(c))

    def small(self):
        T = R["traffic"]["ict"]
        items = [(n, T[c][2025], OFFSHORE, f"${T[c][2025]:.1f}bn (${T[c][2005]:.1f}bn in 2005)")
                 for c, n in (("POL", "Poland"), ("ROU", "Romania"), ("PHL", "Philippines"), ("UKR", "Ukraine"), ("CRI", "Costa Rica"))]
        rows = hbars(items, max_value=26, x0=-0.6, top=1.6, row=0.8, length=5.0, size=17, bar_h=0.48)
        hd = tx("Smaller exporters, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("the same", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the newer ones: Poland, {T['POL'][2025]:.0f} billion, up from under one billion in 2005; "
             "Romania, the Philippines, Ukraine and Costa Rica, each selling its people's hours to richer countries.",
             base=[rows.axis, hd, src], steps=[rows])
