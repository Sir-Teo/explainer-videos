from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ13.common import *  # noqa: F403

REP = "#7BD88F"


class Online(VoiceoverScene):
    def construct(self):
        card(self, 12, r"Online markets: \ feedback as a fix", r"Can strangers trade things they can't inspect, \ "
             r"if every buyer leaves a review?", "Chapter twelve. Online markets: feedback as a fix.",
             lit={2010: r"Cabral and Hortaçsu"}, scale=("person", "market", "world"), horizon=("a day", "a year"))
        self.bayes()
        self.ebay()

    def bayes(self):
        r = load("reputation")
        price = np.array(r["price"])
        fb = r["feedback"]
        n = len(price)
        ax = plane([-0.5, n - 0.5], [50, 105], center=LEFT * 3.0 + DOWN * 0.3, x_length=6.0, y_length=4.6,
                   xticks=[0, 4, 8, 12, 16], yticks=[60, 70, 80, 90, 100], xlabel=r"reviews so far",
                   ylabel=r"what a buyer will pay, \ \$", font_size=16, xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:.0f}")
        a = ax.ax
        line = path(ax, np.arange(n), price, color=REP, width=3.2, smooth=False)
        dots = VGroup(*[Dot(a.c2p(k + 1, price[k + 1]), radius=0.06, color=REP if f else LOSS)
                        for k, f in enumerate(fb)])
        k = r["bad_at"]
        bad = Dot(a.c2p(k, price[k]), radius=0.11, color=LOSS)
        side = VGroup(
            flush(r"a new seller: \ honest with chance 0.6; \\ an honest seller's sale goes well 95\% of the time, \\ a "
                  r"cheat's 60\%", font_size=20),
            flush(r"a boat from an honest seller is worth \$100, \\ from a cheat \$40: \ buyers pay the expected value",
                  font_size=20, color=GREY_A),
            label(rf"three good reviews: \ \${r['start']:.0f} rises to \${r['before_bad']:.2f}", font_size=21, color=REP),
            label(rf"one bad review: \ \${r['after_bad']:.2f}", font_size=22, color=LOSS),
            flush(rf"twelve more good ones to climb back, \\ to \${r['end']:.2f}: \ a reputation is slow to build, \\ "
                  r"quick to lose", font_size=21, color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.3)
        tag = agora_tag(corner=DR, font_size=15)
        with self.voiceover(
            "Online markets run on strangers. Reviews are their answer to Akerlof. <bookmark mark='a'/> Picture a new "
            "seller on the Island's market, who is honest with a chance of six in ten. An honest seller's sale goes "
            "well ninety-five times in a hundred, a cheat's only sixty. <bookmark mark='b'/> A boat from an honest "
            "seller is worth a hundred dollars, from a cheat forty, and buyers pay the expected value, given "
            "everything the reviews have told them. <bookmark mark='c'/> Three good reviews raise what buyers will "
            "pay from seventy-six dollars to about ninety-one, by Bayes's rule. <bookmark mark='d'/> Then one bad "
            "review, and the price drops to about sixty-six: a bad sale is far likelier from a cheat. "
            "<bookmark mark='e'/> It takes twelve more good reviews to climb back near a hundred. Reputations are slow "
            "to build and quick to lose, which is exactly what gives an honest seller a reason to stay honest."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(Create(line), FadeIn(dots), FadeIn(side[2]), run_time=2)
            vo.wait_until("d")
            self.play(FadeIn(bad, scale=1.5), FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def ebay(self):
        tag = published_tag(r"Cabral and Horta\c{c}su, J.\ Industrial Economics 58(1) (2010)", corner=DR, font_size=16)
        with self.voiceover(
            "Real platforms behave much like this. <bookmark mark='a'/> Luis Cabral and Ali Hortacsu followed sellers "
            "on eBay. <bookmark mark='b'/> After a seller's first negative feedback, the growth of their weekly sales "
            "turned sharply negative. <bookmark mark='c'/> And further negative feedback then arrived faster than the "
            "first, as if a damaged reputation were worth less effort to protect. <bookmark mark='d'/> The catch is "
            "that nearly all feedback is positive, so buyers learn less from it than they might, and reviews can be "
            "bought or faked. <bookmark mark='e'/> So platforms now screen as well: they verify purchases, offer their "
            "own guarantees, and hold the buyer's money until the buyer is satisfied. <bookmark mark='f'/> How "
            "platforms design trust is part of Part sixty-one."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.laptop(2.8), D.price_tag("$", 2.2), buff=1.0), r"real platforms behave much like this", E.ACCENT),
                B.Panel(B.row(D.magnifier(1.2), D.shop(2.6), buff=1.0), r"following sellers on eBay", USED),
                B.Panel(B.plot((lambda x: 0.35 + 0.8 * x if x < 0.5 else 0.75 - 0.9 * (x - 0.5), USED), names=((r"first complaint", 0.5, 0.93, LOSS),)), r"then weekly sales turned down (schematic)", LOSS),
                B.Panel(B.row(B.crossed(D.trophy(1.7)), B.many(lambda j: B.note_("!", LOSS, 60, 1.0), 6, 3, 0.2), buff=1.1), r"a damaged name is less worth protecting", LOSS),
                B.Panel(B.many(lambda j: B.note_("+" if j != 13 else "-", GOOD if j != 13 else LOSS, 60, 1.0), 21, 7, 0.16), r"nearly all praise, some of it bought (schematic)", GREY_A),
                B.Panel(B.row(*[B.named(m, t, SIGNAL, 40) for m, t in ((B.pic("clipboard", 1.8), r"verify"), (B.pic("shield_check", 1.8), r"guarantee"), (B.pic("lock", 1.7), r"hold the money"))], buff=1.5), r"so platforms screen too", SIGNAL),
                B.Panel(B.row(D.phone(2.8), B.say_(r"Part 61", GREY_B, 90), buff=1.0), r"how platforms design trust", GREY_B),
            ], tag=tag)
        self.clear_scene()
