from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Netflix(VoiceoverScene):
    def construct(self):
        card(self, 4, "The streamer", "Has streaming ever paid?",
             "Chapter four. The streamer. For years the question about streaming was whether it could ever make money. One "
             "company has answered it.", lit=("dollar", "moat"))
        self.history()
        self.margins()
        self.content()
        self.quarter()
        self.sharing()
        self.adds()
        self.people()
        self.lesson()

    def history(self):
        N = R["netflix"]
        H = N["hist"]
        ch = line_chart({"revenue": ({y: v[0] for y, v in H.items()}, NFLX), "operating income": ({y: v[1] for y, v in H.items()}, PROFIT)},
                        x=(2010, 2025), y=(0, 50), xticks=[2010, 2013, 2016, 2019, 2022, 2025], yticks=[0, 10, 20, 30, 40, 50],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="Netflix, $bn", width=8.4, height=4.2, center=(-1.0, -0.45))
        src = source("Netflix, Forms 10-K via SEC company facts", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> Netflix's revenue grew from {H[2010][0]:.1f} billion dollars in 2010 to {H[2025][0]:.1f} billion "
             f"in 2025. <bookmark mark='b'/> For most of that time its operating income was thin, because it was spending on "
             f"films and series as fast as it grew. Then it pulled away: {H[2025][1]:.1f} billion dollars in 2025.",
             base=[ch.frame, src], steps=[VGroup(L["revenue"], Lb["revenue"]), VGroup(L["operating income"], Lb["operating income"])])

    def margins(self):
        N = R["netflix"]
        H = N["hist"]
        items = [(str(y), 100 * H[y][1] / H[y][0], NFLX, f"{100 * H[y][1] / H[y][0]:.1f}%") for y in (2019, 2021, 2023, 2024, 2025)]
        items.append(("Q3 2026", N["q3m"], PROFIT, f"{N['q3m']}%"))
        bars = vbars(items, base_y=-2.4, height=4.0, width=1.1, gap=0.5, size=15, max_value=40)
        hd = tx("Netflix's operating margin", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Netflix, Forms 10-K via SEC company facts; Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 2019 it kept {100 * H[2019][1] / H[2019][0]:.0f} cents of each dollar as operating income. "
             f"<bookmark mark='b'/> {100 * H[2021][1] / H[2021][0]:.0f} in 2021. <bookmark mark='c'/> {100 * H[2023][1] / H[2023][0]:.0f} "
             f"in 2023, <bookmark mark='d'/> {100 * H[2024][1] / H[2024][0]:.0f} in 2024, <bookmark mark='e'/> {N['margin']:.1f} in "
             f"2025 <bookmark mark='f'/> and {N['q3m']} in the third quarter of 2026. The costs of a library are fixed; once a "
             "streamer has enough subscribers, each new one is nearly all profit. Software's lesson, in Part 36, applied to film.",
             base=[hd, src], steps=list(bars))

    def content(self):
        N = R["netflix"]
        items = [("content added to the balance sheet", 100 * N["adds"] / N["rev"], NFLX, f"{100 * N['adds'] / N['rev']:.0f}¢ per dollar of revenue"),
                 ("content charged as cost", 100 * N["amort"] / N["rev"], LOSS, f"{100 * N['amort'] / N['rev']:.0f}¢"),
                 ("operating income", N["margin"], PROFIT, f"{N['margin']:.0f}¢")]
        rows = hbars(items, max_value=45, x0=0.8, top=1.2, row=1.1, length=4.6, size=16, bar_h=0.6)
        hd = tx("Netflix's dollar of revenue, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Netflix, Form 10-K for 2025; this series' ratios", size=12)
        beat(self,
             "Where does a Netflix dollar go? <bookmark mark='a'/> In 2025 it added "
             f"{100 * N['adds'] / N['rev']:.0f} cents of new films and series to its library for every dollar it took in. "
             f"<bookmark mark='b'/> It charged {100 * N['amort'] / N['rev']:.0f} cents of content against that dollar as cost. "
             f"<bookmark mark='c'/> And it kept {N['margin']:.0f} cents as operating income. The library is now growing more "
             "slowly than the revenue it earns, which is what a maturing studio looks like.",
             base=[rows.axis, hd, src], steps=list(rows))

    def quarter(self):
        N = R["netflix"]
        c = stat_cards([(bn(N["q3"], 2), "revenue, third quarter of 2026", NFLX), (f"+{100 * (N['q3'] / N['q3p'] - 1):.0f}%", "against a year before", NFLX),
                        (f"{N['q3m']}%", "operating margin", PROFIT)], y=0.4, size=40, span=11)
        src = source("Netflix, Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> In the third quarter of 2026 Netflix took in {N['q3']:.1f} billion dollars, <bookmark mark='b'/> "
             f"{100 * (N['q3'] / N['q3p'] - 1):.0f} per cent more than a year before, <bookmark mark='c'/> and kept "
             f"{N['q3m']} cents of each dollar as operating income: the margins of a software company, earned by a film studio.",
             base=[src], steps=list(c))

    def sharing(self):
        N = R["netflix"]
        q = quote(["'in addition to our 222m paying households, we estimate that Netflix is being shared",
                   "with over 100m additional households, including over 30m in the UCAN region'"],
                  "Netflix, letter to shareholders, 19 April 2022", size=20).move_to([0, 1.2, 0])
        h1 = draw.house(1.2).move_to([-2.0, -1.6, 0])
        hs = VGroup(*[draw.house(0.7, GREY_B) for _ in range(3)]).arrange(RIGHT, buff=0.3).move_to([2.4, -1.7, 0])
        ln = VGroup(*[DashedLine(h1.get_right(), h.get_left(), color=NFLX, stroke_width=2) for h in hs])
        src = source("Netflix, letter to shareholders (Form 8-K, exhibit 99.1), 19 April 2022", size=12)
        beat(self,
             "The turn came from a problem. In April 2022 Netflix told its shareholders that it had lost members in the first "
             f"quarter, against a forecast gain. <bookmark mark='a'/> It also estimated that on top of its paying households, over "
             f"{N['sharing']} million more were watching on someone else's password. <bookmark mark='b'/> One account, many "
             "homes.",
             base=[src], steps=[q, VGroup(h1, hs, ln)])

    def adds(self):
        M = R["netflix"]["mem"]
        items = [(str(y), M[y] - M[y - 1], NFLX if y >= 2023 else CABLE, f"+{M[y] - M[y - 1]:.1f}m") for y in range(2019, 2025)]
        bars = vbars(items, base_y=-2.4, height=4.0, width=1.1, gap=0.55, size=15, max_value=45)
        hd = tx("Netflix's paid members added each year", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Netflix, Forms 10-K for 2018, 2021 and 2024", size=12)
        beat(self,
             f"<bookmark mark='a'/> Members added: {M[2019] - M[2018]:.0f} million in 2019, <bookmark mark='b'/> "
             f"{M[2020] - M[2019]:.0f} million in the first year of the pandemic, <bookmark mark='c'/> {M[2021] - M[2021 - 1]:.0f} "
             f"in 2021 <bookmark mark='d'/> and only {M[2022] - M[2021]:.0f} in 2022. <bookmark mark='e'/> Then Netflix began "
             "enforcing its rule that an account is for one household, and added a cheaper plan with advertising; in this "
             "series' reading, many borrowers became customers: "
             f"{M[2023] - M[2022]:.0f} million in 2023 <bookmark mark='f'/> and {M[2024] - M[2023]:.0f} million in 2024, its "
             "best year.",
             base=[hd, src], steps=list(bars))

    def people(self):
        N = R["netflix"]
        c = stat_cards([(f"{N['staff'] / 1e3:.0f}k", "full-time employees", NFLX), (bn(N["rev"], 1), "revenue, 2025", NFLX),
                        (f"${N['rev'] * 1e9 / N['staff'] / 1e6:.1f}m", "revenue per employee", STOCK)], y=0.4, size=40, span=11)
        src = source("Netflix, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Netflix has about {N['staff'] / 1e3:.0f} thousand employees. <bookmark mark='b'/> It took in "
             f"{N['rev']:.0f} billion dollars in 2025: <bookmark mark='c'/> about {N['rev'] * 1e9 / N['staff'] / 1e6:.1f} million "
             "dollars for each of them. The films are made by producers and crews it hires project by project; the company is "
             "a buyer, a software firm and a global shop window.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [("a streamer is a studio paid by the month", NFLX),
                 ("its library is a fixed cost: margins rise with members", PROFIT),
                 ("growth came last from the borrowers of passwords", STOCK),
                 ("only scale has made it pay", DIS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> a streamer is a studio paid by the month. <bookmark mark='b'/> Its library is a fixed "
             "cost, so margins rise with members. <bookmark mark='c'/> Its latest growth came from the people who were already "
             "watching on borrowed passwords. <bookmark mark='d'/> And in this series' reading, only scale has made streaming "
             "pay. The next chapter shows what that means for everyone else.",
             base=[head("The streamer: what it taught"), tag], steps=list(g))
