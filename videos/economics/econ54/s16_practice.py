from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ54.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ estimation as a job", r"Where are models estimated for a living?",
             "Chapter fourteen. In practice: estimation as a job.",
             lit={2007: r"Smets and Wouters", 2016: r"Cohen et al."}, scale=("firm", "nation"),
             horizon=("a year",))
        self.places()
        self.called()

    def places(self):
        tag = published_tag(r"Smets and Wouters, \ AER 97(3) (2007); \ Cohen, \ Hahn, \ Hall, \ Levitt and "
                            r"Metcalfe, \ NBER WP 22627 (2016)", corner=DR, font_size=16)
        with self.voiceover(
            "Where is this done for a living? <bookmark mark='a'/> In transport ministries, where the value of "
            "time from logit models like McFadden's decides which roads and railways get built. "
            "<bookmark mark='b'/> At competition authorities, which estimate demand and then simulate what a merger would do "
            "to prices, as in Part forty-three. <bookmark mark='c'/> At central banks, whose models of the whole "
            "economy are estimated, since Frank Smets and Rafael Wouters, with Bayesian methods: the outside "
            "evidence enters as priors, the compromise from Chapter nine. <bookmark mark='d'/> At firms, whose "
            "pricing teams estimate demand from prices that vary, or that they vary on purpose. "
            "<bookmark mark='e'/> And sometimes all of these at once: Peter Cohen and coauthors used the jumps in Uber's "
            "surge prices to trace out demand for rides, and estimated that in 2015 UberX gave its riders about "
            "two point nine billion dollars of consumer surplus in four American cities."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.briefcase(2.4), label("?", font_size=170, color=E.ACCENT), buff=0.8), r"who does this for a living?", E.ACCENT),
                B.Panel(B.row(B.pic("clock", 1.7), B.arrow(), D.locomotive(2.8), D.bridge(2.8), buff=0.7), r"transport: which roads and railways get built", RAIL),
                B.Panel(B.row(D.shop(2.0), label("+", font_size=100), D.shop(2.0), B.arrow(), D.price_tag("$ ?", 2.0), buff=0.6), r"competition: what a merger does to prices", LOSS),
                B.Panel(B.row(D.bank_building(2.8), B.named(B.plot((lambda x: 0.05 + 0.8 * 2.72 ** (-22 * (x - 0.5) ** 2), PATIENCE), w=3.0, h=1.7), r"a prior", PATIENCE, 44), buff=1.1), r"central banks: outside evidence goes in as a prior", PATIENCE),
                B.Panel(B.row(D.price_tag("$9", 1.9), D.price_tag("$12", 1.9), B.arrow(), D.laptop(2.6), buff=0.7), r"firms: prices varied on purpose (an example)", MODEL),
                B.Panel(B.row(D.car(2.6), B.named(B.say_(r"\$2.9 billion", GAIN, 110), r"in four cities, 2015", GREY_A, 44), buff=0.9), r"what UberX was worth to riders beyond the fare", GAIN),
            ], tag=tag)
        self.clear_scene()

    def called(self):
        c = calls.CALLS["google_flu"]
        cc = call_card(tex_safe(c.who), c.when, tex_safe(c.said), tex_safe(c.outcome), c.verdict, width=12.6,
                       font_size=17, tall=3.5)
        cc.move_to(UP * 1.0)
        lesson = VGroup(
            label(r"a pattern with no model of why people search: \ it broke when the searching changed",
                  font_size=21, color=ERR),
            label(r"Chapter 1's line, \ with a billion data points", font_size=21, color=E.ACCENT),
        ).arrange(DOWN, buff=0.3).next_to(cc, DOWN, buff=0.6)
        tag = published_tag(r"Ginsberg et al., \ Nature 457 (2009); \ Lazer, \ Kennedy, \ King and Vespignani, \ "
                            r"Science 343 (2014)", corner=DR, font_size=12)
        with self.voiceover(
            "Called it? A forecast with more data than any in this part, and no model. <bookmark mark='a'/> In "
            "2008 Google's engineers, writing in Nature, showed that the share of searches for terms like flu "
            "symptoms tracked the share of doctor visits for flu-like illness, and could estimate it a week or two "
            "before the government's surveillance reports. The basis was a correlation fitted to past years, with "
            "no account of why people search. <bookmark mark='b'/> It worked, for a while. Its first version "
            "missed the 2009 pandemic, which arrived out of season. And in the 2012 to 2013 season it estimated "
            "about twice the doctor visits the Centers for Disease Control recorded; three-week-old official "
            "data forecast the present better. <bookmark mark='c'/> The verdict: partly right. "
            "<bookmark mark='d'/> David Lazer and colleagues traced much of the failure to changes in the search engine "
            "itself: the pattern was a product of conditions that changed. <bookmark mark='e'/> It is Chapter "
            "one's straight line, with a billion data points: the "
            "Lucas critique does not care how big the data are."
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
