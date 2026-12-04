from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry39.common import *  # noqa: F403

OFFSET = {"Comcast": UP, "Disney": DOWN, "Charter": UP, "Netflix": UP, "Warner Bros. Discovery": DOWN, "Paramount": LEFT,
          "SiriusXM": UP, "Fubo": DOWN, "Nexstar": UP, "AMC Entertainment": DOWN, "Roku": UP, "Sinclair": LEFT, "Cinemark": DOWN,
          "Gray": RIGHT, "Lionsgate": DOWN, "AMC Networks": LEFT, "IMAX": UP, "iQiyi (China)": RIGHT}
FLOOR = -0.2


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who is left, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: the streamer, the media groups, the distributors, the "
             "broadcasters, the cinemas and the studios.", lit=("moat", "change"))
        self.scatter()
        self.dollars()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([-0.5, 2.2], [FLOOR - 0.02, 0.32], x_length=10.0, y_length=4.9,
                           xticks=[lx(0.5), lx(1), lx(3), lx(10), lx(30), lx(100)], yticks=[-0.2, -0.1, 0, 0.1, 0.2, 0.3],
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
        order = ["streamer", "group", "pipe", "broadcast", "cinema", "studio", "audio"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Media: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        zero = DashedLine(pa.ax.c2p(-0.5, 0), pa.ax.c2p(2.2, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K and 20-F via SEC company facts (Paramount to 2024; Comcast and Charter include broadband; "
                     "iQiyi in yuan at the Federal Reserve's H.10 annual average)", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        steps = [groups[k] for k in ("streamer", "group", "pipe", "broadcast", "cinema") if k in groups]
        steps.append(VGroup(*[groups[k] for k in ("studio", "audio") if k in groups]))
        beat(self,
             "The whole business in one picture: each company's size along the bottom, and up the side the share of each "
             "dollar it kept as operating income in a typical year. <bookmark mark='a'/> Netflix kept "
             f"{pc('Netflix'):.0f} cents, and more each year; China's iQiyi, which files its accounts in America, "
             f"about {pc('iQiyi (China)'):.0f}. <bookmark mark='b'/> The media groups: Disney and Comcast a "
             "little less, both with parks and, for Comcast, broadband; Warner Bros. Discovery below zero. "
             "<bookmark mark='c'/> The distributors: Charter higher still, on the strength of broadband; Roku and Fubo below "
             "zero. <bookmark mark='d'/> The local broadcasters, with their fees from every cable bill: Nexstar near the top. "
             "<bookmark mark='e'/> The cinemas, near or below zero. <bookmark mark='f'/> And a studio, and an audio company "
             "from the next part but one.",
             base=[pa, xl, hd, key, zero, src], steps=steps)

    def dollars(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["Comcast", "Disney", "Charter", "Netflix", "Paramount", "SiriusXM", "Nexstar", "Warner Bros. Discovery"]
        items = []
        for n in names:
            v = C[n]["rev"] * C[n]["margin"]
            items.append((n, v, GROUP_COL[C[n]["group"]], f"{'-' if v < 0 else ''}${abs(v):.1f}bn"))
        rows = hbars(items, max_value=24, x0=-0.4, top=2.2, row=0.6, length=6.0, size=15, bar_h=0.36)
        hd = tx("Revenue times its five-year median margin, $bn: a typical year's operating income", 19, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Forms 10-K via SEC company facts; this series' calculation (Comcast and Charter include broadband)", size=12)
        beat(self,
             "Count it in dollars. <bookmark mark='a'/> On a typical year's margin, Comcast earns about "
             f"{items[0][1]:.0f} billion dollars of operating income and Disney a little less, both with businesses beyond the "
             "screen: broadband and parks. <bookmark mark='b'/> Then Charter, a cable company, and then Netflix, about "
             f"{items[3][1]:.0f} billion and rising. <bookmark mark='c'/> The rest, far behind. The money in media now sits with "
             "whoever owns the pipe into the home, the parks, or the largest library.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:2]), VGroup(*rows[2:4]), VGroup(*rows[4:])])

    def map(self):
        cols = [("Streamers", NFLX, ["Netflix", "YouTube (Part 38)", "Amazon Prime Video", "Apple TV", "Tencent Video, iQiyi"]),
                ("Media groups", DIS, ["Disney", "Comcast (NBCUniversal)", "Skydance (Paramount, Warner Bros.)", "Fox (with Roku)",
                                       "Sony Pictures"]),
                ("Distributors", CABLE, ["Charter", "Comcast", "YouTube TV", "Fubo"]),
                ("Broadcasters", SPORT, ["Nexstar", "Sinclair", "Gray", "the BBC and public broadcasters"]),
                ("Cinemas", CINEMA, ["AMC", "Cinemark", "Regal", "IMAX"]),
                ("Abroad", VIEW, ["JioStar (India)", "CJ ENM (Korea)", "Toho (Japan)", "Zee (India)"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.3, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: Amazon and Apple's video, Tencent Video, YouTube TV, Sony, "
                  "Regal, the BBC, JioStar, CJ ENM, Toho and Zee", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Last, who is who. <bookmark mark='a'/> The streamers, including the giants for whom video is a sideline: Amazon, "
             "Apple, and YouTube, and in China Tencent Video and iQiyi. <bookmark mark='b'/> The media groups, fewer after "
             "2026. <bookmark mark='c'/> The companies that carry the bundle into the home. <bookmark mark='d'/> The "
             "broadcasters, among them Europe's public ones, like the BBC, paid for by a licence fee or a grant rather than by "
             "advertising. <bookmark mark='e'/> The cinemas. <bookmark mark='f'/> And the industries of their own abroad: "
             "India's JioStar and Zee, Korea's CJ ENM, Japan's Toho.",
             base=[head("The map of the business"), note], steps=list(gr))
