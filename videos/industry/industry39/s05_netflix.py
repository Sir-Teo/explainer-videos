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
             f"<bookmark mark='a'/> Netflix's revenue grew from about {H[2010][0]:.0f} billion dollars in 2010 to "
             f"{H[2025][0]:.0f} billion in 2025, more than twentyfold. <bookmark mark='b'/> For most of that time its operating "
             "income, what is left after paying for the films, the staff and the marketing, but before interest and tax, was "
             "thin, because it was spending on films and series as fast as it grew. Then it pulled away: "
             f"{H[2025][1]:.0f} billion dollars in 2025.",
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
             "<bookmark mark='b'/> Then the share climbed, <bookmark mark='c'/> pausing only in the hard year of 2022, "
             f"<bookmark mark='d'/> then rising faster, <bookmark mark='e'/> <bookmark mark='f'/> to {N['q3m']:.0f} cents in the "
             "third quarter of 2026. Why "
             "does it rise so fast? A library costs the same whether ten million people watch it or three hundred million. "
             "Once the films are paid for, each new subscriber brings revenue and almost no cost. It is software's lesson, "
             "from Part 36, applied to film.",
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
             "Where does a Netflix dollar go? <bookmark mark='a'/> In 2025, for every dollar it took in, it added "
             f"{100 * N['adds'] / N['rev']:.0f} cents of new films and series to its library. <bookmark mark='b'/> It charged a "
             "little less than that against the dollar as cost, the amortization of chapter two. <bookmark mark='c'/> And it "
             f"kept {N['margin']:.0f} cents as operating income. Each year it adds a little more to the library than it writes "
             "off, so the library keeps growing, while the share of each dollar left over rises: what a maturing studio looks "
             "like.",
             base=[rows.axis, hd, src], steps=list(rows))

    def quarter(self):
        N = R["netflix"]
        c = stat_cards([(bn(N["q3"], 2), "revenue, third quarter of 2026", NFLX), (f"+{100 * (N['q3'] / N['q3p'] - 1):.0f}%", "against a year before", NFLX),
                        (f"{N['q3m']}%", "operating margin", PROFIT)], y=0.4, size=40, span=11)
        src = source("Netflix, Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> In the third quarter of 2026 Netflix took in {N['q3']:.1f} billion dollars, <bookmark mark='b'/> "
             f"{100 * (N['q3'] / N['q3p'] - 1):.0f} per cent more than a year before, <bookmark mark='c'/> and kept about a third "
             "of it as operating income: the margins of a software company, earned by a film studio. Hold that picture against "
             "the old media groups in the next chapter.",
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
             f"quarter, when it had forecast a gain. <bookmark mark='a'/> It also estimated that on top of its paying households, "
             f"over {N['sharing']} million more were watching on someone else's password. <bookmark mark='b'/> One account, "
             "many homes. The customers it was looking for were already on the sofa.",
             base=[src], steps=[q, VGroup(h1, hs, ln)])

    def adds(self):
        M = R["netflix"]["mem"]
        items = [(str(y), M[y] - M[y - 1], NFLX if y >= 2023 else CABLE, f"+{M[y] - M[y - 1]:.1f}m") for y in range(2019, 2025)]
        bars = vbars(items, base_y=-2.4, height=4.0, width=1.1, gap=0.55, size=15, max_value=45)
        hd = tx("Netflix's paid members added each year", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Netflix, Forms 10-K for 2018, 2021 and 2024", size=12)
        beat(self,
             "<bookmark mark='a'/> Before the pandemic Netflix was adding tens of millions of paying members a year. "
             f"<bookmark mark='b'/> In 2020, with people at home, {M[2020] - M[2019]:.0f} million. <bookmark mark='c'/> Then "
             f"growth faded, <bookmark mark='d'/> to only {M[2022] - M[2021]:.0f} million in 2022. <bookmark mark='e'/> So "
             "Netflix began enforcing its rule that an account is for one household, and added a cheaper plan with "
             "advertising. Many of the borrowers became customers, <bookmark mark='f'/> and in 2024 it added "
             f"{M[2024] - M[2023]:.0f} million, its best year.",
             base=[hd, src], steps=list(bars))

    def people(self):
        N = R["netflix"]
        c = stat_cards([(f"{N['staff'] / 1e3:.0f}k", "full-time employees", NFLX), (bn(N["rev"], 1), "revenue, 2025", NFLX),
                        (f"${N['rev'] * 1e9 / N['staff'] / 1e6:.1f}m", "revenue per employee", STOCK)], y=0.4, size=40, span=11)
        src = source("Netflix, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Netflix has about {N['staff'] / 1e3:.0f} thousand employees. <bookmark mark='b'/> Set its "
             f"revenue against them <bookmark mark='c'/> and it comes to about {N['rev'] * 1e9 / N['staff'] / 1e6:.1f} million "
             "dollars for each. That is possible because it does not employ most of the people who make its films. Producers "
             "and crews are hired project by project. The company itself is a buyer of stories, a software firm, and a shop "
             "window open across most of the world.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [("a streamer is a studio paid by the month", NFLX),
                 ("its library is a fixed cost: margins rise with members", PROFIT),
                 ("growth came last from the borrowers of passwords", STOCK),
                 ("only scale has made it pay", DIS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "What the streamer teaches: <bookmark mark='a'/> it is a studio paid by the month. <bookmark mark='b'/> Its "
             "library is a fixed cost, so its margin rises with every member. <bookmark mark='c'/> Its latest growth came from "
             "people who were already watching on borrowed passwords. <bookmark mark='d'/> And only scale has made streaming "
             "pay, which is a problem for everyone who is not Netflix. The next chapter is about them.",
             base=[head("The streamer: what it taught"), tag], steps=list(g))
