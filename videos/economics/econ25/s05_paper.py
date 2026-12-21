from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ25.common import *  # noqa: F403

EVENTS = (
    (-600, r"Lydia: \ the first coins, \\ of gold and silver alloy", MONEY),
    (1024, r"Song China: \ the state issues \\ paper notes, \ \emph{jiaozi}", COCO),
    (1660, r"London: \ goldsmiths' receipts \\ circulate as notes", BANK),
    (1694, r"the Bank of England", CB),
    (1821, r"Britain on gold, \\ by law", MONEY),
    (1944, r"Bretton Woods: \ dollars \\ convertible into gold", MONEY),
    (1971, r"15 August: \ the gold \\ window closes", PRICE),
)


class Paper(VoiceoverScene):
    def construct(self):
        card(self, 4, r"From coin to paper", r"How did money stop being made of something valuable?",
             "Chapter four. From coin to paper.", lit={1024: r"jiaozi", 1694: r"Bank of England", 1971: r"Nixon"},
             scale=("nation", "world"), horizon=("a century",))
        self.timeline()
        self.lessons()

    def timeline(self):
        def x_of(year):
            # a compressed axis: before 1000 squeezed, after it linear
            if year < 1000:
                return -5.4 + (year + 700) / 1700 * 1.0
            return -4.4 + (year - 1000) / 1030 * 10.2
        axis = Line([-6.4, -0.2, 0], [6.4, -0.2, 0], color=GREY_B, stroke_width=3)
        ticks = VGroup()
        for y in (-600, 1000, 1200, 1400, 1600, 1800, 2000):
            t = Line([x_of(y), -0.32, 0], [x_of(y), -0.08, 0], color=GREY_B, stroke_width=2)
            ticks.add(VGroup(t, label(f"{abs(y)}" + (" BC" if y < 0 else ""), font_size=15,
                                      color=GREY_B).next_to(t, DOWN, buff=0.08)))
        marks = VGroup()
        for k, (y, txt, c) in enumerate(EVENTS):
            up = k % 2 == 0
            d = Dot([x_of(y), -0.2, 0], radius=0.08, color=c)
            lab = label(txt, font_size=19, color=c)
            lab.move_to([x_of(y), -0.2 + (1.5 if up else -1.6) + (0.55 * (k % 4 == 0) if up else -0.4 * (k % 4 == 3)),
                         0])
            stem = Line(d.get_center(), lab.get_bottom() if up else lab.get_top(), color=c, stroke_width=1.5)
            marks.add(VGroup(d, stem, lab))
        tag = published_tag(r"histories of money: \ von Glahn, \emph{Fountain of Fortune} (1996); \ Eichengreen, "
                            r"\emph{Globalizing Capital} (2019)", corner=DR, font_size=12)
        with self.voiceover(
            "Money has been made of less and less. <bookmark mark='a'/> The first coins were struck in Lydia, in what "
            "is now Turkey, about two thousand six hundred years ago, from an alloy of gold and silver: valuable "
            "metal, stamped to show its weight. <bookmark mark='b'/> In Sichuan, in the eleventh century, iron coins "
            "were so heavy that merchants began issuing paper receipts for them, and in 1024 the Song government "
            "took over the issue: the first official paper money. Without enough coin behind it, it later lost "
            "much of its value. <bookmark mark='c'/> In seventeenth-century London, goldsmiths took deposits of gold "
            "and gave receipts, and the receipts began to circulate as money; the goldsmiths noticed that not "
            "everyone came back for their gold at once, and lent some of it out. <bookmark mark='d'/> The Bank of "
            "England was founded in 1694. <bookmark mark='e'/> Britain's pound was tied to gold by law after the "
            "Napoleonic wars, and by the 1870s most trading nations were on gold. <bookmark mark='f'/> After the "
            "Second World War, at Bretton Woods, other currencies were tied to the dollar, and dollars held by "
            "central banks could be turned into gold. <bookmark mark='g'/> On 15 August 1971, President Nixon "
            "closed that window. Since then the world's main currencies have been backed by nothing but the "
            "expectation that they will be accepted."
        ) as vo:
            self.play(Create(axis), FadeIn(ticks), FadeIn(tag), run_time=1.2)
            for mk, m in zip("abcdefg", marks):
                vo.wait_until(mk)
                self.play(GrowFromCenter(m[0]), Create(m[1]), FadeIn(m[2]))
        self.clear_scene()

    def lessons(self):
        with self.voiceover(
            "Three kinds of money, then. <bookmark mark='a'/> Commodity money is worth something in itself, so its "
            "supply depends on mines and luck. <bookmark mark='b'/> Convertible paper is a promise to pay the "
            "commodity, safe as long as people trust the promise. <bookmark mark='c'/> And fiat money is a promise "
            "of nothing at all: it is accepted because others accept it, the equilibrium of chapter three. "
            "<bookmark mark='d'/> Each step saves the resources tied up in metal, and each makes the quantity of "
            "money a decision. <bookmark mark='e'/> Which raises the question: what happens when someone decides "
            "there should be much more of it?"
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.gold_bar(2.2), D.certificate(2.6), D.note_bill(2.6), buff=1.0), r"three kinds of money", E.ACCENT),
                B.Panel(B.row(D.gold_bar(2.6), D.open_pit(4.2), buff=1.0), r"metal: supply depends on mines and luck", MONEY),
                B.Panel(B.row(D.certificate(3.0), B.arrow(), D.gold_bar(2.4), buff=0.8), r"paper: a promise of metal, while trusted", BANK),
                B.Panel(B.row(D.note_bill(3.4), B.arrow(), D.note_bill(3.4), buff=0.8), r"fiat: a promise of nothing but itself", CB),
                B.Panel(B.row(D.person(2.6, color=CB), D.press(2.6), buff=1.0), r"now the quantity is a decision", E.ACCENT),
                B.Panel(B.many(lambda k: D.note_bill(1.3), 24, 6, 0.12), r"what if someone decides on much more?", PRICE),
            ])
        self.clear_scene()
