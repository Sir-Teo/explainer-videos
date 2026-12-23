from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ53.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 15, r"In practice: \ designing what people learn", r"Where is information designed for a living?",
             "Chapter fifteen. In practice: designing what people learn.",
             lit={1994: r"the first FOMC statement", 2009: r"the first published stress test"},
             scale=("firm", "nation"), horizon=("a decade",))
        self.places()
        self.called()

    def places(self):
        with self.voiceover(
            "Who designs information for a living? <bookmark mark='a'/> Rating agencies, whose letter grades are a "
            "deliberately coarse signal, often paid for by the issuers being rated. <bookmark mark='b'/> "
            "Securities regulators, who decide what firms must disclose and when. <bookmark mark='c'/> Bank "
            "supervisors: since 2009 the results of American banks' stress tests have been published bank by bank, "
            "a choice global-game reasoning makes delicate. <bookmark mark='d'/> Central banks: the Federal "
            "Reserve has announced its decisions in a statement since 1994, and published its officials' "
            "projections of its own policy rate since 2012. <bookmark mark='e'/> And platforms, which "
            "choose which reviews to show, which sellers to badge, and what to recommend: Bayesian persuasion at "
            "the scale of millions."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.briefcase(2.4), D.folder(2.4), buff=1.0), r"who designs information for a living?", E.ACCENT),
                B.Panel(B.row(*[B.note_(t, SIGNAL, 70, 2.2) for t in ("AAA", "BBB", "C")], B.arrow().flip(), D.coin(0.6), buff=0.5), r"rating agencies: coarse on purpose, paid by the rated", SIGNAL),
                B.Panel(B.row(D.certificate(2.6, title="SHARE"), B.arrow(), D.newspaper(2.0), buff=0.9), r"regulators: what firms must disclose, and when", CONTROL),
                B.Panel(B.row(D.bank_building(2.6), B.pic("clipboard", 2.2), label(r"2009", font_size=100, color=DATA), buff=0.8), r"supervisors: stress tests, bank by bank", DATA),
                B.Panel(B.row(B.pic("speech", 1.9), B.row(B.named(label(r"1994", font_size=90, color=THEORY), r"a statement", THEORY, 42), B.named(label(r"2012", font_size=90, color=BELIEF), r"its own forecasts", BELIEF, 42), buff=1.0), buff=0.9), r"the Federal Reserve, saying more", THEORY),
                B.Panel(B.row(D.phone(2.8), *[B.named(m, t, SENDER, 42) for m, t in ((B.say_(r"$\star\star\star$", E.ACCENT, 80), r"reviews"), (B.pic("shield_check", 1.4), r"badges"), (D.cart(1.5), r"suggestions"))], buff=0.9), r"platforms: persuasion by the million", SENDER),
            ])
        self.clear_scene()

    def called(self):
        c = calls.CALLS["aaa_2006"]
        cc = call_card(tex_safe(c.who), c.when, tex_safe(c.said), tex_safe(c.outcome), c.verdict, width=12.6,
                       font_size=17, tall=3.5)
        cc.move_to(UP * 1.0)
        lesson = VGroup(
            label(r"a rating is an investigation designed by someone with a stake in the verdict", font_size=21,
                  color=SENDER),
            label(r"the receivers were not perfect Bayesians: \ many treated triple-A as triple-A", font_size=21,
                  color=BELIEF),
        ).arrange(DOWN, buff=0.3).next_to(cc, DOWN, buff=0.6)
        tag = published_tag(r"Financial Crisis Inquiry Commission (2011); \ US Senate PSI (2011)", corner=DR,
                            font_size=12)
        with self.voiceover(
            "Called it? A forecast made in letters. <bookmark mark='a'/> In 2006 the big rating agencies gave "
            "their highest grade, triple-A, to the senior slices of securities built from subprime and other risky "
            "mortgages: as unlikely to default, they said, as the safest bonds. The ratings rested on models "
            "fitted to years of rising house prices, and were paid for by issuers who could choose which agency to "
            "hire. <bookmark mark='b'/> House prices began to fall that year. Within a few years most of the "
            "mortgage securities rated triple-A in 2006 had been downgraded, many to junk, and the downgrades "
            "helped turn falling house prices into a financial crisis. <bookmark mark='c'/> The verdict: wrong. "
            "<bookmark mark='d'/> A rating is an investigation designed by someone with a stake in the verdict, "
            "like the prosecutor's. <bookmark mark='e'/> The difference is that many of its receivers were not "
            "the careful Bayesians of the theory: they treated triple-A as triple-A."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1][0]), FadeIn(cc.left), FadeIn(tag))
            vo.wait_until("a")
            self.play(Indicate(cc.left, color=WHITE, scale_factor=1.02))
            vo.wait_until("b")
            self.play(FadeIn(cc.right))
            vo.wait_until("c")
            self.play(FadeIn(cc.stamp, scale=1.3))
            vo.wait_until("d")
            self.play(FadeIn(lesson[0]))
            vo.wait_until("e")
            self.play(FadeIn(lesson[1]))
        self.clear_scene()
