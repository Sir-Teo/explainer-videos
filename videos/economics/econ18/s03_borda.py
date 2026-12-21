from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ18.common import *  # noqa: F403


class Borda(VoiceoverScene):
    def construct(self):
        card(self, 2, r"Borda against Condorcet, \ and the agenda", r"Points or head-to-head majorities? \ And how "
             r"much power does the person who sets the order of votes hold?", "Chapter two. Borda against Condorcet, "
             "and the agenda.", lit={1770: r"Borda", 1785: r"Condorcet", 1958: r"Black's history"},
             scale=("community", "nation"), horizon=("a day",))
        self.debate()
        self.irrelevant()
        self.agenda()

    def debate(self):
        tag = published_tag(r"Borda (1781); \ Condorcet (1785); \ Black, \emph{The Theory of Committees and "
                            r"Elections} (1958)", corner=DR, font_size=16)
        def ballot(order, h=2.6):
            slip = RoundedRectangle(width=1.5, height=0.62 * len(order) + 0.3, corner_radius=0.08, stroke_width=0, fill_color="#EEF1F6", fill_opacity=1)
            rows = VGroup(*[VGroup(RoundedRectangle(width=1.2, height=0.5, corner_radius=0.08, stroke_width=0, fill_color=VOTE[o], fill_opacity=1),
                                   label(o, font_size=34, color=BLACK)) for o in order]).arrange(DOWN, buff=0.12)
            g = VGroup(slip, rows.move_to(slip))
            return g.scale(h / g.height)
        
        def chip(o, h=1.3):
            return B.note_(o, VOTE[o], 80, 1.3).set(height=h)
        with self.voiceover(
            "Two members of the French Academy of Sciences argued over this in the 1770s and 1780s. "
            "<bookmark mark='a'/> Jean-Charles de Borda proposed scoring each ballot, four points for a first place "
            "down to nothing for a last, and adding. <bookmark mark='b'/> Condorcet answered that a plan which beats "
            "every other in a straight vote ought to win. <bookmark mark='c'/> They can disagree, as they do on the "
            "island: Borda picks the boat race, but the market fair beats it, twenty to eighteen. "
            "<bookmark mark='d'/> And Condorcet's own rule can find no winner at all, when the majority goes round in "
            "a circle. <bookmark mark='e'/> Borda knew that his count could be gamed; the story is that he answered "
            "that his scheme was meant only for honest men."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.named(D.person(2.2, color=VOTE["D"]), r"Borda", VOTE["D"], 42), B.pic("speech", 2.0), B.named(D.person(2.2, color=VOTE["E"]), r"Condorcet", VOTE["E"], 42), buff=0.9), r"two academicians, one argument", E.ACCENT),
                B.Panel(B.row(ballot("DEBCA", 3.2), VGroup(*[label(rf"${j}$", font_size=64, color=VOTE["D"]) for j in (4, 3, 2, 1, 0)]).arrange(DOWN, buff=0.2), buff=0.5), r"Borda: points for places, then add", VOTE["D"]),
                B.Panel(B.row(chip("E"), B.crossed(chip("A")), B.crossed(chip("B")), B.crossed(chip("C")), B.crossed(chip("D")), buff=0.5), r"Condorcet: whoever beats every other should win", VOTE["E"]),
                B.Panel(B.bars([(20, r"20", PLAN["E"], VOTE["E"]), (18, r"18", PLAN["D"], VOTE["D"])], width=1.8, buff=2.6), r"Borda picks the race; the fair beats it", GREY_A),
                B.Panel(B.row(chip("A", 1.1), B.arrow(0.9), chip("B", 1.1), B.arrow(0.9), chip("C", 1.1), B.arrow(0.9), chip("A", 1.1), buff=0.35), r"and sometimes nobody beats everybody", CYCLE),
                B.Panel(B.row(D.person(2.4, color=VOTE["D"]), B.bubble(r"only for honest men", VOTE["D"], 50), buff=0.4), r"his answer, the story goes", GREY_B),
            ], tag=tag)
        self.clear_scene()

    def irrelevant(self):
        v = load("iia")
        a, b = v["pair"]
        bef = ballot(v["before"], 12, w=1.3, font_size=24)
        aft = ballot(v["after"], 12, w=1.3, font_size=24)
        arrow = Arrow(LEFT * 0.6, RIGHT * 0.6, color=GREY_B)
        top = VGroup(bef, arrow, aft).arrange(RIGHT, buff=0.5).move_to(LEFT * 3.4 + UP * 0.5)
        note = label(r"the 12 fish-first islanders move \\ the fruit above the boat race", font_size=20,
                     color=GREY_A).next_to(top, DOWN, buff=0.35)
        def order(rank, pts):
            out = rf"{rank[0]} {pts[rank[0]]}"
            for x, y in zip(rank, rank[1:]):
                out += (r" $=$ " if pts[x] == pts[y] else r" $>$ ") + rf"{y} {pts[y]}"
            return out

        rk = VGroup(
            label(r"Borda before: \ " + order(v["ranking_before"], v["points_before"]), font_size=23),
            label(r"after: \ " + order(v["ranking_after"], v["points_after"]), font_size=23, color=CYCLE),
            label(rf"nobody changed how they rank {a} against {b}, \\ yet society's order of {a} and {b} flipped",
                  font_size=23, color=E.ACCENT),
            label(r"Borda fails independence of irrelevant alternatives", font_size=23, color=RULE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.5)
        tag = agora_tag(corner=DR, font_size=15)
        with self.voiceover(
            "Borda's count has a stranger flaw. <bookmark mark='a'/> Suppose the twelve islanders who put the fish "
            "first move the fruit up one place, above the boat race. <bookmark mark='b'/> Before, Borda ranked the "
            "market fair above the fruit. After, the fruit is above the market fair, and on top. "
            "<bookmark mark='c'/> Yet nobody changed how they rank the fruit against the market fair: the fish "
            "voters still put the fair above the fruit. Society's verdict on two plans moved because of "
            "how people ranked a third. <bookmark mark='d'/> The "
            "condition Borda breaks is called independence of irrelevant alternatives, and it is one of Arrow's."
        ) as vo:
            self.play(FadeIn(bef), FadeIn(tag))
            vo.wait_until("a")
            self.play(GrowArrow(arrow), FadeIn(aft), FadeIn(note))
            vo.wait_until("b")
            self.play(FadeIn(rk[0]), FadeIn(rk[1]))
            vo.wait_until("c")
            self.play(FadeIn(rk[2]))
            vo.wait_until("d")
            self.play(FadeIn(rk[3]))
        self.clear_scene()

    def agenda(self):
        m = load("cycle")
        orders = [("A", "B", "C"), ("B", "C", "A"), ("C", "A", "B")]
        rows = VGroup()
        tag = published_tag(r"McKelvey, JET 12(3) (1976)", corner=DR, font_size=16)
        def ballot(order, h=2.6):
            slip = RoundedRectangle(width=1.5, height=0.62 * len(order) + 0.3, corner_radius=0.08, stroke_width=0, fill_color="#EEF1F6", fill_opacity=1)
            rows = VGroup(*[VGroup(RoundedRectangle(width=1.2, height=0.5, corner_radius=0.08, stroke_width=0, fill_color=VOTE[o], fill_opacity=1),
                                   label(o, font_size=34, color=BLACK)) for o in order]).arrange(DOWN, buff=0.12)
            g = VGroup(slip, rows.move_to(slip))
            return g.scale(h / g.height)
        
        def chip(o, h=1.3):
            return B.note_(o, VOTE[o], 80, 1.3).set(height=h)
        
        def step(o, w1, w2, say):
            won = chip(w2, 1.7)
            return B.Panel(B.row(chip(o[0]), label(r"vs", font_size=60), chip(o[1]), B.arrow(), chip(w1),
                                 label(r"vs", font_size=60), chip(o[2]), B.arrow(),
                                 VGroup(won, SurroundingRectangle(won, color=WHITE, stroke_width=6, buff=0.15)),
                                 buff=0.4), rf"{say}: \ {w2} wins", VOTE[w2])

        steps = []
        for o in orders:
            w1 = o[0] if m["pairwise"][o[0]][o[1]] > m["pairwise"][o[1]][o[0]] else o[1]
            steps.append((o, w1, w1 if m["pairwise"][w1][o[2]] > m["pairwise"][o[2]][w1] else o[2]))
        with self.voiceover(
            "Committees often avoid ranking everything at once. They vote on two options, then put the winner "
            "against the next. <bookmark mark='a'/> Use Condorcet's three voters. Put A against B first: A wins, "
            "then meets C, and C wins. <bookmark mark='b'/> Start with B against C, and A wins in the end. "
            "<bookmark mark='c'/> Start with C against A, and B wins. <bookmark mark='d'/> Whichever plan is voted on "
            "last wins. <bookmark mark='e'/> So whoever sets the order of the votes chooses the outcome, and Richard "
            "McKelvey showed in 1976 that, with more issues, a skilled agenda setter can lead a majority almost "
            "anywhere. In committees and legislatures, agenda power is real power."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(chip("A"), label(r"vs", font_size=60), chip("B"), B.arrow(), label(r"winner vs", font_size=60), chip("C"), buff=0.5), r"committees vote two at a time", E.ACCENT),
                step(*steps[0], r"$A$ against $B$ first"),
                step(*steps[1], r"$B$ against $C$ first"),
                step(*steps[2], r"$C$ against $A$ first"),
                B.Panel(B.row(B.note_(r"voted last", CYCLE, 60), label("=", font_size=120), D.trophy(2.6), buff=0.8), r"whichever comes last wins", CYCLE),
                B.Panel(B.row(D.person(2.8, color=E.ACCENT), B.pic("clipboard", 2.8), buff=0.8), r"whoever sets the order sets the outcome", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
