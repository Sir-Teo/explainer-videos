from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ28.common import *  # noqa: F403


class Game(VoiceoverScene):
    def construct(self):
        card(self, 9, r"Time inconsistency: \ inflation as a game", r"Why would a central bank that dislikes "
             r"inflation end up with too much?", "Chapter nine. Time inconsistency: inflation as a game.",
             lit={1977: r"Kydland and Prescott", 1983: r"Barro and Gordon"}, scale=("nation",), horizon=("a year",))
        self.setup_()
        self.bias()
        self.rules()

    def setup_(self):
        tag = published_tag(r"Kydland and Prescott, \ JPE 85(3) (1977): \ 473--491; \ Barro and Gordon, \ JPE 91(4) "
                            r"(1983): \ 589--610", corner=DR, font_size=16)
        B_ = load("bg")
        with self.voiceover(
            "Why did central banks let it happen? Finn Kydland and Edward Prescott in 1977, and Robert Barro and "
            "David Gordon in 1983, turned the question into a game. <bookmark mark='a'/> The central bank dislikes "
            "inflation, but it would also like output a little above its natural level, perhaps because taxes and "
            "monopolies keep the natural level too low. <bookmark mark='b'/> Its loss is half the square of "
            "inflation plus lambda times half the square of the gap between output and that target. Output rises "
            "above its natural level only when inflation surprises. <bookmark mark='c'/> On the Island, the bank "
            "wants output two above natural, and cares about output as much as inflation. "
            "<bookmark mark='d'/> The timing matters. The public forms its expectations, in wage contracts, first. "
            "Then the bank chooses inflation."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.bank_building(2.6), label(r"vs", font_size=70), B.people(5, EXPECT, 1.5), buff=0.8), r"why did banks let it happen? a game", E.ACCENT),
                B.Panel(B.row(D.bank_building(2.4), B.named(B.crossed(D.price_tag("$ UP", 2.2)), r"less inflation", INFL, 42), B.named(D.factory(2.2), r"a bit more output", OUTPUT, 42), buff=1.0), r"what the bank wants", CB),
                B.Panel(MathTex(r"\text{loss} = \tfrac12 \pi^2 + \tfrac{\lambda}{2}(y - k)^2", font_size=130, color=CB), r"and only surprises raise $y$", SURPRISE),
                B.Panel(B.row(B.say_(rf"$k = {B_['k']:.0f}$", OUTPUT, 120), B.say_(rf"$\lambda = {B_['lam']:.0f}$", CB, 120), buff=1.6), r"the Island's bank: two above natural, equal weight", CB),
                B.Panel(B.row(B.named(D.certificate(2.6, title="WAGES"), r"1. the public expects", EXPECT, 42), B.arrow(), B.named(D.bank_building(2.4), r"2. the bank chooses", CB, 42), buff=0.9), r"the timing matters", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def bias(self):
        B = load("bg")
        g = B["game"]
        cards = point_cards([
            (r"promise zero", rf"if believed, \ $\pi^e = 0$: \\ loss {g['loss_rule']:.1f}", OUTPUT, "megaphone"),
            (r"then cheat", rf"inflate {g['pi_cheat']:.0f}\%, \ output up: \\ loss {g['loss_cheat']:.1f}", INFL, "mask"),
            (r"but the public knows", r"it will not believe \\ the promise", EXPECT, "p5"),
            (r"the equilibrium", rf"$\pi = \lambda b k = {g['pi_discretion']:.0f}\%$, \ output at $y^*$: \\ loss "
                                  rf"{g['loss_discretion']:.1f}", HOLD, "lock"),
        ], width=12.6, cols=2, font_size=22, fill=5.5).move_to(DOWN * 0.1)
        head = label(r"discretion: \ the inflation bias", font_size=32, color=E.ACCENT).to_edge(UP, buff=0.5)
        tag = island_tag(corner=DR, font_size=14)
        with self.voiceover(
            "Play it forward. <bookmark mark='a'/> Suppose the bank promises zero inflation, and is believed. Then "
            f"output sits at its natural level, and the loss is {g['loss_rule']:.0f}. <bookmark mark='b'/> But once "
            f"wages are set, the bank is tempted: inflate by {g['pi_cheat']:.0f} percent, surprise everyone, push "
            f"output up, and the loss falls to {g['loss_cheat']:.0f}. <bookmark mark='c'/> The public can work this "
            "out too, so it never believes the promise. <bookmark mark='d'/> In equilibrium, expected inflation is "
            "exactly high enough that the bank has no reason to surprise anyone: lambda times b times k, "
            f"{g['pi_discretion']:.0f} percent. Output is at its natural level anyway, and the loss is "
            f"{g['loss_discretion']:.0f}, double the rule's. All of the inflation, none of the gain. Nobody did "
            "anything irrational; the problem is that the bank cannot commit."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def rules(self):
        with self.voiceover(
            "The lesson is about rules versus discretion. <bookmark mark='a'/> A rule the bank cannot break beats "
            "freedom to choose afresh each year, even for a bank with good intentions. <bookmark mark='b'/> Kydland "
            "and Prescott called the problem time inconsistency: the best plan made today is not the best choice "
            "when tomorrow comes. <bookmark mark='c'/> It is everywhere: a government that promises never to bail "
            "out banks, never to grant another tax amnesty, never to pay a ransom. <bookmark mark='d'/> The cure "
            "has to make the promise believable, and chapter eleven shows how central banks tried. "
            "<bookmark mark='e'/> Kydland and Prescott shared the Nobel prize in 2004."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.named(B.pic("lock", 2.0), r"a rule", CB, 46), label(r"vs", font_size=60), B.named(B.pic("two_paths", 2.0), r"free to choose", SURPRISE, 46), buff=1.2), r"rules against discretion", E.ACCENT),
                B.Panel(B.row(B.pic("lock", 2.6), D.trophy(2.4), buff=1.0), r"the unbreakable rule wins, even for the well-meaning", CB),
                B.Panel(B.row(B.named(D.certificate(2.4, title="THE PLAN"), r"today", GREY_A, 44), B.arrow(), B.named(B.crossed(D.certificate(2.4, title="THE PLAN")), r"tomorrow", HOLD, 44), buff=1.0), r"time inconsistency", HOLD),
                B.Panel(B.row(*[B.named(m, t, GREY_A, 40) for m, t in ((D.bank_building(2.0), r"no bailouts"), (D.invoice(1.6), r"no tax amnesty"), (B.coins(4, 1.6), r"no ransoms"))], buff=1.5), r"it is everywhere", GREY_A),
                B.Panel(B.row(D.certificate(2.8, title="PROMISE"), B.pic("shield_check", 2.2), buff=0.9), r"the cure: make the promise believable", CB),
                B.Panel(B.row(D.trophy(2.4), label(r"2004", font_size=130, color=E.ACCENT), buff=1.0), r"a Nobel prize, shared", E.ACCENT),
            ])
        self.clear_scene()
