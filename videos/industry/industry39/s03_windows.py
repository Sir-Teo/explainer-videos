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
             "The usual order runs like this. <bookmark mark='a'/> First the cinemas, which have the film to themselves for "
             "some weeks. <bookmark mark='b'/> Then rental and sale for the home. <bookmark mark='c'/> Then pay television and "
             "streaming services, which license it for a set period. <bookmark mark='d'/> Then free television, "
             "<bookmark mark='e'/> and then the library, sold again and again for decades. Each window charges more for being "
             "earlier. It is pricing by patience: the fan who must see it on the first night pays the most, and the viewer "
             "who will wait a few years pays almost nothing, and the studio collects from both.",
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
             f"{W[0][2]:.0f} million from cinemas, the largest single share. <bookmark mark='b'/> Less from homes buying or "
             "renting it. <bookmark mark='c'/> Nearly as much as the cinemas from pay television and streaming. "
             "<bookmark mark='d'/> A little from free television. <bookmark mark='e'/> And from the library, small cheques "
             f"for years that add up to {W[4][2]:.0f} million. The cinema run is rarely where the money is made. It is the "
             "advertisement for everything after it.",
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
             "How do the accounts cope with a cost paid years before most of the money comes in? The film cost "
             f"{Wd['cost']:.0f} million dollars, all spent before release. The studio does not charge it against profit at "
             "once. It spreads it, which accountants call amortization, in proportion to the revenue it expects. "
             f"<bookmark mark='a'/> In the first year the film earns most of its forecast, so {A[0][1][1]:.0f} million of its "
             "cost is charged that year. <bookmark mark='b'/> <bookmark mark='c'/> The rest follows the later windows. "
             "<bookmark mark='d'/> The catch is the forecast. If it is too rosy, the cost sits on the balance sheet too long, "
             "profits look better than they are, and a write-off follows when the truth arrives. Reading a studio's accounts "
             "means asking whose forecast they rest on.",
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
             "its own service is the first window and the last, everywhere at once. It gives up the cinema's first-night "
             "price and the years of resale, and asks for a modest fee every month instead.",
             base=[src], steps=[c[0], c[1], note])
