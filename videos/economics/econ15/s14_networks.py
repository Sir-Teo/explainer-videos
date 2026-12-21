from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ15.common import *  # noqa: F403

ACOL = "#7EC8F5"
BCOL = "#F29E8E"


class Networks(VoiceoverScene):
    def construct(self):
        card(self, 12, r"Networks and ideas", r"When joining makes a network more valuable to everyone in it, \ and an "
             r"idea can be used by all, \ what does the market get wrong?", "Chapter twelve. Networks and ideas.",
             lit={1974: r"Rohlfs", 1985: r"Katz and Shapiro; David", 1989: r"Arthur",
                  1993: r"Jaffe, Trajtenberg and Henderson"}, scale=("market", "world"), horizon=("a decade",))
        self.networks()
        self.lockin()
        self.ideas()

    def networks(self):
        tag = published_tag(r"Rohlfs, Bell Journal 5(1) (1974); \ Katz and Shapiro, AER 75(3) (1985)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "Some spillovers come from joining. <bookmark mark='a'/> A telephone is worth more the more people you "
            "can call with it. <bookmark mark='b'/> So each new subscriber makes everyone else's telephone more "
            "valuable, and is not paid for it: a positive spillover, which economists call a network externality. "
            "<bookmark mark='c'/> In 1974 Jeffrey Rohlfs showed that demand for a network can have more than one "
            "equilibrium. <bookmark mark='d'/> A small network that nobody wants to join, because it is small, or a "
            "large one that everyone joins, because it is large: which one you get depends on how it starts. "
            "<bookmark mark='e'/> The same goes for languages, payment systems, software, social media, and even "
            "electric plugs and the gauge of a railway."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pic("hubs", 3.2), r"some spillovers come from joining", E.ACCENT),
                B.Panel(B.row(B.named(D.desk_phone(1.7), r"one: useless", GREY_B, 42), B.named(B.many(lambda j: D.desk_phone(0.9), 9, 3, 0.2), r"many: a network", E.ACCENT, 42), buff=2.2), r"a telephone needs someone to call", E.ACCENT),
                B.Panel(B.row(D.person(2.0, color=GOOD), B.arrow(), B.people(6, SOCIAL, 1.2, 3), buff=0.8), r"each newcomer helps all the rest, unpaid", GOOD),
                B.Panel(B.row(B.named(Dot(radius=0.5, color=GREY_B), r"tiny", GREY_B, 42), label(r"or", font_size=66), B.named(Dot(radius=1.3, color=GOOD), r"huge", GOOD, 42), buff=1.4), r"1974: more than one equilibrium", DEMAND),
                B.Panel(B.row(B.named(B.people(1, GREY_B, 1.5), r"no one joins: it's small", GREY_B, 38), B.named(B.people(12, GOOD, 0.8, 6, buff=0.1), r"all join: it's large", GOOD, 38), buff=1.8), r"which you get depends on the start", HOLD),
                B.Panel(B.row(*[B.named(m, t, GREY_A, 38) for m, t in ((B.pic("speech", 1.7), r"language"), (D.pay_card(2.0), r"payments"), (D.feed_phone(2.0), r"social media"), (D.locomotive(2.4), r"rail gauge"))], buff=0.9), r"and so with all of these", GREY_A),
            ], tag=tag)
        self.clear_scene()

    def lockin(self):
        L = load("lockin")
        n = L["adopters"]
        xs = np.arange(1, n + 1)
        ax = plane([0, n], [-0.05, 1.05], center=LEFT * 2.8 + DOWN * 0.3, x_length=6.4, y_length=4.6,
                   xticks=[0, 200, 400, 600, 800], yticks=[0, 0.5, 1], xlabel=r"adopters, \ in order of arrival",
                   ylabel=r"share of the last 50 choosing A", font_size=16, xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:.1f}")
        lines = VGroup(*[path(ax, xs, rc, color=ACOL if w == "A" else BCOL, width=2, smooth=False)
                         for rc, w in zip(L["recent"], L["winners"])])
        for ln in lines:
            ln.set_stroke(opacity=0.8)
        nA = sum(1 for w in L["winners"] if w == "A")
        side = VGroup(
            label(r"two technologies, \ A and B; \\ half of adopters prefer each", font_size=21),
            label(r"each also gains from every earlier adopter \\ who chose the same", font_size=21, color=GOOD),
            label(r"once one leads by ten, \\ everyone after picks it: \ locked in", font_size=21, color=DEMAND),
            label(rf"in {len(L['winners'])} runs of the same world, \\ A wins {nA}, \ B wins {len(L['winners']) - nA}: "
                  r"\\ the winner is history's accident", font_size=21, color=E.ACCENT),
            label(r"QWERTY? \ Paul David said yes, 1985; \\ Liebowitz and Margolis disputed it, 1990", font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.3)
        tag = published_tag(r"Arthur, EJ 99 (1989); \ David, AER 75(2) (1985); \ Liebowitz and Margolis, JLE 33(1) "
                            r"(1990); \ the runs: \ Agora", corner=DR, font_size=12)
        with self.voiceover(
            "In 1989 Brian Arthur showed what this does when two standards compete. <bookmark mark='a'/> Adopters "
            "arrive one at a time, and half of them, by taste, prefer technology A, half B. "
            "<bookmark mark='b'/> But each adopter also gains from every earlier adopter who chose the same, because "
            "of the network. <bookmark mark='c'/> Early on, adopters follow their tastes. Once one technology leads "
            "by enough, ten adopters here, everyone after picks it, whatever their taste. The market has locked in. "
            "<bookmark mark='d'/> Agora ran the same world twelve times. Which technology won was decided by the luck "
            "of who came first. <bookmark mark='e'/> Whether real markets lock into worse standards is disputed. Paul "
            "David argued in 1985 that the QWERTY keyboard was one; Stan Liebowitz and Stephen Margolis replied that "
            "the evidence for a better layout was weak. Part forty-four comes back to platforms."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[Create(ln) for ln in lines], lag_ratio=0.15), FadeIn(side[2]), run_time=4)
            for mk, r in zip("de", side[3:]):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
        self.clear_scene()

    def ideas(self):
        tag = published_tag(r"Jaffe, Trajtenberg and Henderson, QJE 108(3) (1993)", corner=DR, font_size=16)
        with self.voiceover(
            "The largest spillover of all may be ideas. <bookmark mark='a'/> An idea is non-rival: my using the "
            "Pythagorean theorem leaves it whole for you. <bookmark mark='b'/> And it is hard to exclude others from: "
            "they learn from it, copy it and build on it. <bookmark mark='c'/> So research pays society more than it "
            "pays the firm that does it, and the market does too little. <bookmark mark='d'/> The spillovers can be "
            "traced. In 1993 Adam Jaffe, Manuel Trajtenberg and Rebecca Henderson showed that patents cite earlier "
            "patents from the same city far more often than chance would predict: ideas travel, but best over short "
            "distances. <bookmark mark='e'/> The remedies are Pigou's and Coase's again: a patent creates a property "
            "right that excludes others for a while; research grants and public laboratories subsidize. "
            "<bookmark mark='f'/> Part twenty-one makes ideas the engine of growth."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pic("light_bulb", 3.2), r"the largest spillover may be ideas", GOOD),
                B.Panel(B.row(*[VGroup(MathTex(r"a^2 + b^2 = c^2", font_size=52, color=GOOD), D.person(1.6, color=c)).arrange(DOWN, buff=0.35) for c in (ANA, BO, DARA)], buff=0.9), r"my using it leaves it whole for you", GOOD),
                B.Panel(B.row(B.pic("light_bulb", 2.4), B.crossed(B.pic("lock", 2.2)), buff=1.4), r"and it is hard to keep in", GREY_A),
                B.Panel(B.bars([(1.4, "", r"to the inventor", PRIVATE), (3, "", r"to society", GOOD)], width=1.8, buff=2.6), r"so the market does too little (schematic)", SOCIAL),
                B.Panel(B.row(D.certificate(2.6, title="PATENT"), B.arrow(), D.certificate(2.6, title="PATENT"), D.skyline(3.2), buff=0.5), r"1993: patents cite their neighbours", DEMAND),
                B.Panel(B.row(B.named(D.certificate(2.4, title="PATENT"), r"a right, for a while", DEMAND, 40), B.named(D.flask(2.0), r"a subsidy", GOOD, 40), buff=2.0), r"Coase's remedy, and Pigou's", E.ACCENT),
                B.Panel(B.row(B.pic("light_bulb", 2.4), D.engine(2.6), buff=1.0), r"Part 21: the engine of growth", GREY_B),
            ], tag=tag)
        self.clear_scene()
