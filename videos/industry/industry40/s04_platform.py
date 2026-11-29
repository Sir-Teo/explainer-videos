from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Platform(VoiceoverScene):
    def construct(self):
        card(self, 3, "The console: boxes and royalties", "How do the real console makers earn their money?",
             "Chapter three. The console makers. Sony and Microsoft report enough to see the razor-and-blades business of "
             "chapter one in their own accounts.", lit=("dollar", "moat"))
        self.sony()
        self.profit()
        self.subs()
        self.xbox()
        self.lesson()

    def sony(self):
        P = R["platforms"]["sony"]
        rows = [["Sony's game sales, yen billion", "year to March 2024", "year to March 2026", "change"],
                ["digital software and add-on content", f"{P['sw'][0]:,.0f}", f"{P['sw'][1]:,.0f}", f"{100 * (P['sw'][1] / P['sw'][0] - 1):+.0f}%"],
                ["network services (subscriptions)", f"{P['net'][0]:,.0f}", f"{P['net'][1]:,.0f}", f"{100 * (P['net'][1] / P['net'][0] - 1):+.0f}%"],
                ["hardware and others", f"{P['hw'][0]:,.0f}", f"{P['hw'][1]:,.0f}", f"{100 * (P['hw'][1] / P['hw'][0] - 1):+.0f}%"]]
        cols = [None, [SW, GREY_A, GREY_A, PROFIT], [NET, GREY_A, GREY_A, PROFIT], [HW, GREY_A, GREY_A, LOSS]]
        t = table(rows, col_x=[-6.2, -1.4, 1.6, 4.4], top=1.4, row_h=0.85, size=17, colors=cols)
        src = source("Sony Group, Form 20-F for the year to March 2026", size=12)
        beat(self,
             "Sony, the maker of the PlayStation, splits its game sales three ways. <bookmark mark='a'/> Digital games and the "
             f"extras sold inside them: {P['sw'][1]:,.0f} billion yen in the latest year, up a quarter in two years. "
             f"<bookmark mark='b'/> Subscriptions to its online service: up {100 * (P['net'][1] / P['net'][0] - 1):.0f} per cent. "
             f"<bookmark mark='c'/> The consoles themselves: down {100 * (1 - P['hw'][1] / P['hw'][0]):.0f} per cent, late in the "
             "generation. The blades grow while the razors fade.",
             base=[head("PlayStation's sales"), src, t[0]], steps=[t[1], t[2], t[3]])

    def profit(self):
        P = R["platforms"]["sony"]
        items = [(f"year to March {y + 1}", v, SW, f"¥{v:,.0f}bn") for y, v in P["op"].items()]
        bars = vbars(items, base_y=-2.4, height=4.0, width=1.6, gap=1.0, size=16, max_value=500)
        hd = tx("Sony's Game & Network Services operating income", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Sony Group, Form 20-F for the year to March 2026", size=12)
        o = P["op"]
        beat(self,
             f"<bookmark mark='a'/> Its game business earned {o[2023]:,.0f} billion yen of operating income in the year to March "
             f"2024, <bookmark mark='b'/> {o[2024]:,.0f} billion the next year <bookmark mark='c'/> and {o[2025]:,.0f} billion in "
             "the year to March 2026, with sales flat. Fewer boxes at a loss and more downloads at full margin: the profit rises "
             "as the generation ages.",
             base=[hd, src], steps=list(bars))

    def subs(self):
        P = R["platforms"]["sony"]
        c = stat_cards([(f"¥{P['net'][0]:,.0f}bn", "Sony's network services, year to March 2024", NET),
                        (f"¥{P['net'][1]:,.0f}bn", "year to March 2026", NET),
                        (f"{100 * (P['net'][1] / P['net'][0] - 1):+.0f}%", "in two years", PROFIT)], y=0.4, size=40, span=11)
        src = source("Sony Group, Form 20-F for the year to March 2026", size=12)
        beat(self,
             "The fastest-growing line is the subscription. <bookmark mark='a'/> Sony's network services, mostly its PlayStation "
             f"Plus subscription, brought in {P['net'][0]:,.0f} billion yen two years ago <bookmark mark='b'/> and {P['net'][1]:,.0f} "
             f"billion in its latest year, <bookmark mark='c'/> {100 * (P['net'][1] / P['net'][0] - 1):.0f} per cent more. A "
             "subscription is the console maker's own bundle: a monthly fee for a library of games, like the streamers of Part 39.",
             base=[src], steps=list(c))

    def xbox(self):
        X = R["platforms"]["xbox"]
        items = [(f"fiscal {y}", v, HW if y != 2026 else LOSS, bn(v, 1)) for y, v in X.items()]
        bars = vbars(items, base_y=-2.4, height=4.0, width=1.6, gap=1.0, size=16, max_value=26)
        hd = tx("Microsoft's XBOX revenue", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Microsoft, Form 10-K for fiscal 2026 (years to June)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Microsoft's XBOX business took in {X[2024]:.1f} billion dollars in the year to June 2024, "
             f"<bookmark mark='b'/> {X[2025]:.1f} billion the next, with Activision's games included for a full year, "
             f"<bookmark mark='c'/> and {X[2026]:.1f} billion in fiscal 2026, down seven per cent, as both its consoles and its "
             "games sold less. Buying Activision did not, by itself, win the console contest.",
             base=[hd, src], steps=list(bars))

    def lesson(self):
        lines = [("the console makers earn on games and subscriptions, not boxes", SW),
                 ("profit rises late in a generation, as costs fall and the library grows", PROFIT),
                 ("owning the hit games matters as much as owning the box", HW)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "In this series' reading: <bookmark mark='a'/> the console makers earn on games and subscriptions, not boxes. "
             "<bookmark mark='b'/> Profit rises late in a generation, as the boxes get cheaper and the library grows. "
             "<bookmark mark='c'/> And owning the hit games matters as much as owning the box, which is why the console makers "
             "buy publishers.",
             base=[head("The console makers"), tag], steps=list(g))
