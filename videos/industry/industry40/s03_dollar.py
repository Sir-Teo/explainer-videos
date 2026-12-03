from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403

SCOL = {"store or platform": STORE, "engine": NET, "marketing": DEV, "publisher and developer": PUB}


class Dollar(VoiceoverScene):
    def construct(self):
        card(self, 2, "A game's dollar", "When a player pays $70 for a game, who gets what?",
             "Chapter two. A game's dollar. A digital copy costs almost nothing to deliver, so the question is who stands "
             "between the player and the maker, and what each one takes.", lit=("dollar",))
        self.split()
        self.epic()
        self.breakeven()
        self.store()
        self.lesson()

    def _bar(self, parts, y, label):
        bar = viz.bar_split([(n, v, SCOL[n]) for n, v in parts if v > 0], total=70, width=11, height=0.7).move_to([0.6, y, 0])
        labs = VGroup()
        k = 0
        for n, v in parts:
            if v <= 0:
                continue
            labs.add(tx(f"${v:.2f}", 15, SCOL[n], bold=True).move_to(bar[k]))
            k += 1
        name = tx(label, 15, GREY_A).next_to(bar, UP, buff=0.12).align_to(bar, LEFT)
        return VGroup(bar, labs, name)

    def split(self):
        S = R["store"]
        a = self._bar(S["console"], 0.6, "sold through a console or phone store taking 30%")
        key = VGroup(*[VGroup(Square(0.22, fill_color=c, fill_opacity=1, stroke_width=0), tx(n, 14, c)).arrange(RIGHT, buff=0.1)
                       for n, c in SCOL.items() if n != "engine"]).arrange(RIGHT, buff=0.5).to_edge(DOWN, buff=1.1)
        tag = estimate_tag("this series' illustration: a $70 game; marketing an assumed 15%", size=12)
        st = S["console"]
        beat(self,
             f"Take a seventy-dollar game sold as a download. <bookmark mark='a'/> The store it is sold through, the console "
             f"maker's or a phone's, keeps {st[0][1]:.0f} dollars: thirty per cent. Marketing it, on a rough assumption "
             f"of fifteen per cent of the price, takes about {st[2][1]:.0f} more. <bookmark mark='b'/> The publisher and the studio that made it keep "
             f"about {st[3][1]:.0f} dollars, out of which they must pay for years of work by hundreds of people.",
             base=[tag], steps=[a, key])

    def epic(self):
        S = R["store"]
        a = self._bar(S["console"], 1.2, "a store taking 30%")
        b = self._bar(S["epic"], -0.8, f"the Epic Games Store, taking {S['egs']}%")
        src = source("Epic Games v. Apple (N.D. Cal.), Rule 52 Order, 10 September 2021", size=12)
        beat(self,
             f"<bookmark mark='a'/> Thirty per cent is the standard of the console makers and of Apple's and Google's phone "
             f"stores. <bookmark mark='b'/> On personal computers, the Epic Games Store charges {S['egs']} per cent, and the "
             f"publisher keeps about {S['epic'][3][1]:.0f} dollars instead of {S['console'][3][1]:.0f}. Which store a game must go "
             "through is the most valuable question in the industry.",
             base=[src], steps=[a, b])

    def breakeven(self):
        S = R["store"]
        keep = S["console"][3][1]
        items = [(f"a ${b / 1e6:,.0f}m game", b / keep / 1e6, PUB if i < 2 else LOSS, (f"{b / keep / 1e6:.1f}m copies" if b / keep >= 1e6 else f"{b / keep / 1e3:,.0f},000 copies"))
                 for i, b in enumerate(S["budgets"])]
        rows = hbars(items, max_value=8.5, x0=0.0, top=1.2, row=1.1, length=5.4, size=17, bar_h=0.6)
        hd = tx(f"Copies at $70 needed to pay back the budget, keeping ${keep:.0f} each", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("this series' calculation; the budgets span the Register's range for this assumption", size=12)
        beat(self,
             "How many copies must a game sell? Divide its budget by what the publisher keeps of each copy. "
             f"<bookmark mark='a'/> A small game that cost {S['budgets'][0] / 1e6:.0f} million dollars pays back after about "
             f"{S['budgets'][0] / keep / 1e3:,.0f} thousand copies. <bookmark mark='b'/> A {S['budgets'][1] / 1e6:.0f} million dollar "
             "game needs more than half a million. <bookmark mark='c'/> A blockbuster at "
             f"{S['budgets'][2] / 1e6:.0f} million needs {S['budgets'][2] / keep / 1e6:.1f} million copies before it earns a cent, "
             "which very few games ever sell. That is why the biggest budgets go to sequels of games that already have an "
             "audience, and why publishers want players to keep paying after the first sale.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def store(self):
        S = R["store"]
        c = stat_cards([(f"{S['cut']}%", "Apple's commission on purchases through its App Store", STORE),
                        (f"about {S['games']}%", "of App Store revenue from games", PUB),
                        ("under 10%", "of App Store customers make that 70%", PLAYER)], y=0.6, size=40, span=12)
        note = tx(f"an expert for Epic estimated the App Store's operating margin at over {S['margin']}% in 2018 and 2019", 17, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("Epic Games v. Apple (N.D. Cal.), Rule 52 Order, 10 September 2021", size=12)
        beat(self,
             "The phone stores have been the biggest prize. <bookmark mark='a'/> A federal court found that Apple keeps thirty "
             "per cent of what players spend through its App Store, a rate that had barely changed since it opened. "
             f"<bookmark mark='b'/> About {S['games']} per cent of the App Store's revenue came from games, <bookmark mark='c'/> "
             "and that seventy per cent came from fewer than one in ten of its customers. <bookmark mark='d'/> An expert for "
             f"Epic estimated the store's operating margin at over {S['margin']} per cent. Games are the App Store's business, and "
             "a few heavy spenders are the games' business.",
             base=[src], steps=[c[0], c[1], c[2], note])

    def lesson(self):
        lines = [("a digital copy costs nothing to deliver; the store still takes 30%", STORE),
                 ("on PC, a rival store charges 12%: the rate is set by who controls the door", NET),
                 ("most of a phone store's revenue comes from a few players' purchases in games", PUB)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Three things to keep from the dollar. <bookmark mark='a'/> A digital copy costs nothing to deliver, but the store "
             "still takes thirty per cent. <bookmark mark='b'/> Where a rival store exists, the rate is lower, which suggests the "
             "rate is set by who controls the door rather than by what the service costs. <bookmark mark='c'/> And on phones, most "
             "of the store's money comes from a few players' purchases inside games.",
             base=[head("A game's dollar"), tag], steps=list(g))
