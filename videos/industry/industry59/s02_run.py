from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: twenty entrants", "Which five will still be making it in fifty years?",
             "Chapter one. Run it. Twenty companies enter a new industry in its first fifteen years. Each has three numbers. "
             "Pick the five that will still be producing fifty years on.", lit=("make", "change"))
        self.table_()
        self.rules()
        self.halfway()
        self.answer()
        self.losers()
        self.whatif()
        self.shares()
        self.lesson_()

    def _rows(self, mark=False):
        U = R["run"]
        alive = set(U["survivors"])
        fate = {f["name"]: f for f in U["fate"]}
        rows = [["", "enters in year", "starting cost", "starting output", "fifty years on" if mark else ""]]
        for e in U["entrants"]:
            f = fate[e["name"]]
            tail = ("still producing" if f["alive"] else f"left in year {f['exit']}") if mark else ""
            rows.append([e["name"], str(e["year"]), f"{e['cost']:.2f}", f"{e['out']:.2f}", tail])
        return rows, alive

    def table_(self):
        rows, _ = self._rows()
        half = 11
        t1 = ctable(rows[:half], col_x=[-6.4, -5.6, -3.9, -2.2, 0], top=2.6, row_h=0.42, size=14, colors=[NEW, WHITE, CASH, CORE, WHITE])
        t2 = ctable([rows[0]] + rows[half:], col_x=[0.6, 1.4, 3.1, 4.8, 7], top=2.6, row_h=0.42, size=14, colors=[NEW, WHITE, CASH, CORE, WHITE])
        tag = estimate_tag("the Works (works/lifecycle.py): every figure this series' assumption; cost 1.00 is a typical first entrant's", size=12)
        beat(self,
             "<bookmark mark='a'/> The twenty, lettered A to T. <bookmark mark='b'/> For each, the year it enters, from year "
             "zero to year fourteen; its starting cost per unit, where one is a typical first entrant's, so lower is better; "
             "and its starting output. <bookmark mark='c'/> Would you back the early ones, the cheap ones or the big ones? "
             "Pause the film, and pick the five you think will still be making it in fifty years.",
             base=[tag], steps=[VGroup(t1[0], t2[0]), VGroup(*t1[1:], *t2[1:]), VGroup()])

    def rules(self):
        lines = [("demand grows along an S-curve; the price falls as output grows", CORE),
                 ("each producer grows when the price beats its cost", LIVE),
                 ("its cost falls each year, faster the more it makes", NEW),
                 ("it leaves after three years below cost, or too small to keep its dealers", DEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> The rules. Demand grows along an S-curve, and the price falls as the industry makes "
                   "more. <bookmark mark='b'/> A producer grows when the price is above its cost. <bookmark mark='c'/> Its cost "
                   "falls every year, faster the more it makes, because it can spread each improvement over more units. "
                   "<bookmark mark='d'/> And it leaves after three years of losing money, or of having too small a share to "
                   "keep its dealers.",
                   lines, "the Works' rules, after Klepper (1996)")

    def halfway(self):
        U = R["run"]
        c = stat_cards([(f"{len(U['at30'])}", "of the twenty still producing at year 30", NEW),
                        (", ".join(U["at30"]), "the ones left", CORE)], y=0.6, size=36, span=11.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Halfway, at year thirty, {len(U['at30'])} of the twenty are still producing. "
             f"<bookmark mark='b'/> {', '.join(U['at30'][:-1])} and {U['at30'][-1]}. The ones already gone were those that "
             "entered dear, or late; but the shakeout has not finished. Check your five against this list before the answer.",
             base=[tag], steps=list(c))

    def answer(self):
        rows, alive = self._rows(mark=True)
        half = 11
        t1 = ctable(rows[:half], col_x=[-6.4, -5.6, -3.9, -2.2, -0.9], top=2.6, row_h=0.42, size=13, colors=[NEW, WHITE, CASH, CORE, WHITE])
        t2 = ctable([rows[0]] + rows[half:], col_x=[0.6, 1.4, 3.1, 4.8, 6.1], top=2.6, row_h=0.42, size=13, colors=[NEW, WHITE, CASH, CORE, WHITE])
        for t, rr in ((t1, rows[1:half]), (t2, rows[half:])):
            for i, r_ in enumerate(rr, start=1):
                col = LIVE if r_[0] in alive else DEAD
                t[i][4].set_color(col)
                if r_[0] not in alive:
                    t[i][0].set_color(GREYED)
        U = R["run"]
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Fifty years on, five are left: <bookmark mark='b'/> "
             f"{', '.join(U['survivors'][:-1])} and {U['survivors'][-1]}. All five entered in the first five years. None "
             "started with the lowest cost.",
             base=[t1[0], t2[0], tag], steps=[VGroup(*t1[1:], *t2[1:]), VGroup()])

    def losers(self):
        U = R["run"]
        e = {x["name"]: x for x in U["entrants"]}
        f = {x["name"]: x for x in U["fate"]}
        c = stat_cards([(f"S: {e['S']['cost']:.2f}", f"the lowest starting cost, but it entered in year {e['S']['year']}; left in year {f['S']['exit']}", DEAD),
                        (f"H: {e['H']['out']:.2f}", f"the biggest start, at a cost of {e['H']['cost']:.2f}; left in year {f['H']['exit']}", DEAD),
                        (f"B: year {e['B']['year']}", f"a first entrant, at a cost of {e['B']['cost']:.2f}; left in year {f['B']['exit']}", DEAD)],
                       y=0.6, size=34, span=12.4)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Look at the losers. S started cheapest of all, but in year {e['S']['year']}: by then the "
             "early entrants had grown and got cheaper still, and S never caught up. <bookmark mark='b'/> H started biggest, "
             f"but with a high cost, and was gone in year {f['H']['exit']}. <bookmark mark='c'/> B entered first, at a cost a "
             f"little above average, and lasted until year {f['B']['exit']}. Being early is the biggest advantage; being early "
             "and not too dear is the winning ticket.",
             base=[tag], steps=list(c))

    def whatif(self):
        W = R["run"]["what_if"]
        e = {x["name"]: x for x in R["run"]["entrants"]}
        c = stat_cards([(f"{100 * W['S_early']['share']:.0f}%", "S's share at year 50 had it entered in year 2, same cost", LIVE),
                        (f"year {W['F_late']['exit']}", "when F leaves, had it entered in year 12 instead of year 2", DEAD)],
                       y=0.6, size=40, span=11.0)
        tag = estimate_tag("the Works: the same twenty, with one entry date changed", size=12)
        beat(self,
             "<bookmark mark='a'/> To see that timing is the point, change one date. Had S, with its low cost, entered in "
             f"year two instead of year {e['S']['year']}, it would not just survive: it would end with about "
             f"{100 * W['S_early']['share']:.0f} per cent of the market. <bookmark mark='b'/> And had F, the eventual leader, "
             f"entered in year twelve, it would have been gone by year {W['F_late']['exit']}. The same firm, a different "
             "date, the opposite fate.",
             base=[tag], steps=list(c))

    def shares(self):
        U = R["run"]
        items = [(f["name"], 100 * f["share"], LIVE, f"{100 * f['share']:.0f}%") for f in sorted(U["fate"], key=lambda x: -x["share"]) if f["alive"]]
        rows = hbars(items, max_value=55, x0=-0.6, top=1.4, row=0.85, length=5.6, size=20, bar_h=0.5)
        hd = tx("The survivors' shares of the market, year 50", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the survivors are not equals. <bookmark mark='b'/> F has about "
             f"{100 * max(f['share'] for f in U['fate']):.0f} per cent of the market, D and C most of the rest; A and I hang "
             "on with a few per cent each. A shakeout does not leave a crowd of equals; it leaves an oligopoly.",
             base=[rows.axis, hd, tag], steps=[VGroup(), rows])

    def lesson_(self):
        lesson(self, "Run it: twenty entrants",
               [("of twenty entrants, five survive fifty years", NEW),
                ("all five entered early; none started cheapest", LIVE),
                ("the cheapest latecomer never caught the early leaders", DEAD),
                ("and the survivors end as an oligopoly", CORE)],
               "How did your five do? <bookmark mark='a'/> Of twenty entrants, five survive fifty years. <bookmark mark='b'/> All five entered "
               "early, and none started cheapest. <bookmark mark='c'/> The cheapest latecomer never caught the leaders, who had "
               "grown and learned in the meantime. <bookmark mark='d'/> And the survivors end as an oligopoly.")
