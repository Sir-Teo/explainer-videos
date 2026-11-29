from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403

WCOL = [CINEMA, DIS, NFLX, SPORT, VIEW]


class Windows(VoiceoverScene):
    def construct(self):
        card(self, 2, "One film, sold five times", "How does one film earn money for years, and how do the accounts keep up?",
             "Chapter two. Windows. A film is not sold once. It is sold again and again, to different buyers, in a fixed order "
             "called the windows.", lit=("dollar", "unit"))
        self.timeline()
        self.shares()
        self.amortize()
        self.streaming()

    def timeline(self):
        W = R["windows"]["windows"]
        line = Arrow([-6.0, -0.6, 0], [6.2, -0.6, 0], color=GREY_B, buff=0, stroke_width=3)
        ticks = VGroup()
        for n, t, v in W:
            x = -5.6 + 2.4 * t
            d = Dot([x, -0.6, 0], radius=0.09, color=WCOL[len(ticks)])
            lab = VGroup(tx(n, 15, WCOL[len(ticks)], bold=True), tx(f"from year {t:g}", 13, GREY_A)).arrange(DOWN, buff=0.05)
            lab.next_to(d, UP if len(ticks) % 2 == 0 else DOWN, buff=0.3)
            ticks.add(VGroup(d, lab))
        tag = estimate_tag("this series' illustration of the usual order of windows", size=12)
        beat(self,
             "In this series' reading of the industry's usual order: <bookmark mark='a'/> first the cinemas, which have the film "
             "alone for some weeks. <bookmark mark='b'/> Then rental and sale for the home. <bookmark mark='c'/> Then pay "
             "television and streaming services, which license it for a period. <bookmark mark='d'/> Then free television, "
             "<bookmark mark='e'/> and then the library, sold again and again for decades. Each window charges more for being "
             "earlier, and each customer pays according to how impatient they are.",
             base=[line, tag], steps=list(ticks))

    def shares(self):
        W = R["windows"]["windows"]
        tot = sum(v for _, _, v in W)
        bar = viz.bar_split([(n, v, WCOL[k]) for k, (n, _, v) in enumerate(W)], total=tot, width=12, height=0.9).move_to([0, 0.4, 0])
        labs = VGroup(*[VGroup(tx(f"${v:.0f}m", 18, WCOL[k], bold=True), tx(n, 12, GREY_A)).arrange(DOWN, buff=0.05).next_to(
            bar[k], DOWN if k % 2 == 0 else UP, buff=0.2) for k, (n, _, v) in enumerate(W)])
        hd = tx(f"The Works' film: ${tot:.0f}m of revenue, window by window", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works: this series' assumed shares of a film's revenue by window", size=12)
        beat(self,
             f"Take a film the Works expects to earn {tot:.0f} million dollars over its life. <bookmark mark='a'/> "
             f"{W[0][2]:.0f} million from cinemas. <bookmark mark='b'/> {W[1][2]:.0f} from homes buying or renting it. "
             f"<bookmark mark='c'/> {W[2][2]:.0f} from pay television and streaming. <bookmark mark='d'/> {W[3][2]:.0f} from free "
             f"television. <bookmark mark='e'/> And {W[4][2]:.0f} from the library over the years that follow. The cinema run is "
             "the advertisement for everything after it.",
             base=[hd, tag], steps=[VGroup(bar[k], labs[k]) for k in range(len(W))])

    def amortize(self):
        Wd = R["windows"]
        A = [(y, a) for y, a in zip(Wd["years"], Wd["amort"]) if a[0] > 0]
        rows = [["year", "revenue", "cost charged", "profit"]] + [[str(y), f"${a[0]:.0f}m", f"${a[1]:.0f}m", f"${a[2]:.0f}m"] for y, a in A]
        cols = [None] + [[GREY_A, STOCK, LOSS, PROFIT]] * len(A)
        t = table(rows, col_x=[-4.0, -1.8, 0.6, 3.2], top=1.3, row_h=0.75, size=19, colors=cols)
        hd = tx(f"Charging a ${Wd['cost']:.0f}m film against the revenue it is forecast to earn", 21, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("each year's charge = cost x that year's share of the forecast revenue", 18, GREY_B).to_edge(DOWN, buff=0.9)
        tag = estimate_tag("the Works: the individual-film-forecast method", size=12)
        beat(self,
             f"How do the accounts cope? The film cost {Wd['cost']:.0f} million dollars, paid before release. The studio charges "
             "that cost against profit in proportion to the revenue it expects. <bookmark mark='a'/> In the first year the "
             f"film earns {A[0][1][0]:.0f} of its forecast {sum(a[0] for _, a in A):.0f} million, so "
             f"{A[0][1][1]:.0f} million of its cost is charged that year. <bookmark mark='b'/> <bookmark mark='c'/> The rest "
             "follows the later windows. <bookmark mark='d'/> If the forecast is too rosy, the cost sits on the balance sheet "
             "too long, and a write-off follows when the truth arrives.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3], note])

    def streaming(self):
        N = R["netflix"]
        c = stat_cards([(bn(N["adds"], 1), "Netflix's additions to content assets, 2025", NFLX),
                        (bn(N["amort"], 1), "content amortized as cost in 2025", LOSS)], y=0.4, size=44, span=10)
        note = tx("a streamer collapses the windows: its own service is the only one", 18, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("Netflix, Form 10-K for 2025", size=12)
        beat(self,
             "A streamer works the same arithmetic on a larger scale. <bookmark mark='a'/> Netflix added "
             f"{N['adds']:.1f} billion dollars of films and series to its balance sheet in 2025, <bookmark mark='b'/> and charged "
             f"{N['amort']:.1f} billion of content against its revenue. <bookmark mark='c'/> But it has collapsed the windows: "
             "its own service is the first window and the last, everywhere at once.",
             base=[src], steps=[c[0], c[1], note])
