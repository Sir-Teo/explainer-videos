from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403

OFFSET = {"Alphabet": UP, "Meta": UP, "Omnicom": DOWN, "Snap": DOWN, "AppLovin": UP, "Pinterest": DOWN, "The Trade Desk": DOWN,
          "New York Times": RIGHT, "Lamar": UP, "Reddit": DOWN, "Criteo": LEFT, "Taboola": DOWN, "Outfront": UP, "Ziff Davis": LEFT,
          "DoubleVerify": UP, "Magnite": DOWN, "PubMatic": DOWN}
FLOOR = -0.25


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who sells attention, who sits in the middle, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: the platforms, the ad-technology firms, the agencies, the "
             "publishers and the billboard owners.", lit=("moat", "change"))
        self.scatter()
        self.share()
        self.dollars()
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([-0.7, 2.75], [FLOOR - 0.02, 0.5], x_length=10.0, y_length=4.9,
                           xticks=[lx(0.3), lx(1), lx(3), lx(10), lx(30), lx(100), lx(300)], yticks=[-0.2, 0, 0.2, 0.4],
                           xfmt=lambda v: f"${10 ** v:g}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="operating income per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest fiscal year (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.02 * np.sqrt(c["rev"] / 3)
            y = max(c["margin"], FLOOR)
            d = Dot(pa.ax.c2p(lx(c["rev"]), y), radius=min(r, 0.3), color=col, fill_opacity=0.85)
            lab = tx(c["name"], 11, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.05)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["platform", "adtech", "agency", "publisher", "outdoor"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Advertising: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        zero = DashedLine(pa.ax.c2p(-0.7, 0), pa.ax.c2p(2.75, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K via SEC company facts; whole companies (Alphabet includes its cloud); WPP and Baidu, which report in "
                     "pounds and yuan, are left out", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        beat(self,
             "The whole business in one picture. <bookmark mark='a'/> The platforms: Meta kept a median "
             f"{pc('Meta'):.0f} cents of each dollar over five years and Alphabet {pc('Alphabet'):.0f}; the smaller social apps, "
             f"Pinterest, Snap and Reddit, about nothing or less. <bookmark mark='b'/> The ad-technology firms, from AppLovin at "
             f"{pc('AppLovin'):.0f} cents to Magnite and PubMatic near zero. <bookmark mark='c'/> Omnicom, at "
             f"{pc('Omnicom'):.0f}. <bookmark mark='d'/> Publishers such as The New York Times, at {pc('New York Times'):.0f}. "
             f"<bookmark mark='e'/> And the billboard owners, Lamar at {pc('Lamar'):.0f}: the road still pays.",
             base=[pa, xl, hd, key, zero, src],
             steps=[groups["platform"], groups["adtech"], groups["agency"], groups["publisher"], groups["outdoor"]])

    def share(self):
        H = R["hook"]
        tot = H["google"] + H["meta"] + H["amazon"]
        items = [("Google advertising", H["google"], GOOG, bn(H["google"], 0)), ("Meta advertising", H["meta"], META, bn(H["meta"], 0)),
                 ("Amazon advertising", H["amazon"], AMZN, bn(H["amazon"], 0))]
        bar = viz.bar_split([(n, v, c) for n, v, c, _ in items], total=tot, width=12, height=0.9).move_to([0, 0.5, 0])
        labs = VGroup(*[VGroup(tx(t, 20, c, bold=True), tx(n, 13, GREY_A)).arrange(DOWN, buff=0.05).next_to(bar[k], DOWN, buff=0.2)
                        for k, (n, v, c, t) in enumerate(items)])
        hd = tx(f"Three sellers' advertising revenue, 2025: {bn(tot, 0)}", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Alphabet, Meta Platforms and Amazon.com, Forms 10-K for 2025", size=12)
        beat(self,
             f"Add these three sellers' advertising together: {tot:.0f} billion dollars in 2025. "
             f"<bookmark mark='a'/> Google, {100 * H['google'] / tot:.0f} per cent of it. <bookmark mark='b'/> Meta, "
             f"{100 * H['meta'] / tot:.0f}. <bookmark mark='c'/> Amazon, {100 * H['amazon'] / tot:.0f}. Every one of them sells "
             "its own users' attention, on its own pages, through its own auction.",
             base=[hd, src], steps=[VGroup(bar[k], labs[k]) for k in range(3)])

    def dollars(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["Alphabet", "Meta", "AppLovin", "Omnicom", "Lamar", "New York Times", "The Trade Desk", "Pinterest", "Snap"]
        items = []
        for n in names:
            v = C[n]["rev"] * C[n]["margin"]
            items.append((n, v, GROUP_COL[C[n]["group"]], f"{'-' if v < 0 else ''}${abs(v):.1f}bn"))
        rows = hbars(items, max_value=130, x0=-0.4, top=2.4, row=0.56, length=6.0, size=15, bar_h=0.33)
        hd = tx("Revenue times its five-year median margin, $bn: a typical year's operating income", 19, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Forms 10-K via SEC company facts; this series' calculation (Alphabet includes its cloud)", size=12)
        beat(self,
             "Count it in dollars. <bookmark mark='a'/> On a typical year's margin, Alphabet earns about "
             f"{items[0][1]:.0f} billion dollars of operating income, and Meta about {items[1][1]:.0f}. <bookmark mark='b'/> "
             f"AppLovin, Omnicom, Lamar and The New York Times between them, about {sum(i[1] for i in items[2:6]):.0f} billion. "
             "<bookmark mark='c'/> The Trade Desk, Pinterest and Snap, close to nothing. In this series' reading, attention "
             "pays those who own it at scale and few others.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:2]), VGroup(*rows[2:6]), VGroup(*rows[6:])])

    def map(self):
        cols = [("Platforms", GROUP_COL["platform"], ["Google and YouTube", "Meta", "Amazon", "Microsoft", "ByteDance (TikTok)",
                                                      "Tencent, Baidu", "Pinterest, Snap, Reddit"]),
                ("Ad technology", GROUP_COL["adtech"], ["The Trade Desk", "AppLovin", "Magnite", "PubMatic", "Criteo", "Taboola",
                                                        "DoubleVerify"]),
                ("Agencies", GROUP_COL["agency"], ["Omnicom (with IPG)", "WPP", "Publicis", "Dentsu", "Havas"]),
                ("Publishers", GROUP_COL["publisher"], ["New York Times", "News Corp", "Ziff Davis", "broadcasters (Part 39)"]),
                ("Out of home", GROUP_COL["outdoor"], ["Lamar", "Outfront", "JCDecaux", "Clear Channel Outdoor"]),
                ("Measurement", OUTDOOR, ["Nielsen", "Circana", "the platforms' own"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.3, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: ByteDance, Tencent, Publicis, Dentsu, Havas, JCDecaux, Clear "
                  "Channel Outdoor, Nielsen and Circana", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "And the map. <bookmark mark='a'/> The platforms, including China's ByteDance, the owner of TikTok, and Tencent. "
             "<bookmark mark='b'/> The ad-technology firms. <bookmark mark='c'/> The agency groups, from New York, London, Paris "
             "and Tokyo. <bookmark mark='d'/> The publishers, with the broadcasters that Part 39 takes up. <bookmark mark='e'/> "
             "The billboard owners. <bookmark mark='f'/> And the measurers, whose numbers decide who gets paid.",
             base=[head("The map of the business"), note], steps=list(gr))
