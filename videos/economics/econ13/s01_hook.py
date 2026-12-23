from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ13.common import *  # noqa: F403


def journal_card(name: str, verdict: str, color, width=3.9, font_size=21) -> VGroup:
    box = RoundedRectangle(width=width, height=1.55, corner_radius=0.12, stroke_color=color, stroke_width=2.5,
                           fill_color=BACKGROUND, fill_opacity=1)
    t = label(name, font_size=font_size, color=color)
    v = label(verdict, font_size=font_size - 2, color=GREY_A)
    VGroup(t, v).arrange(DOWN, buff=0.18).move_to(box)
    stamp = label(r"rejected", font_size=font_size + 2, color=E.MISS).rotate(0.18)
    plate = RoundedRectangle(width=stamp.width + 0.2, height=stamp.height + 0.12, corner_radius=0.06, stroke_width=0,
                             fill_color=BACKGROUND, fill_opacity=1).move_to(stamp)
    stamp = VGroup(plate, stamp).move_to(box.get_corner(UR) + LEFT * 0.75 + UP * 0.05)
    g = VGroup(box, t, v, stamp)
    g.stamp = stamp
    return g


class Hook(VoiceoverScene):
    def construct(self):
        self.rejections()
        self.paper()
        self.today()
        self.question()
        self.title()

    def rejections(self):
        ak = load("lemons")["ak"]
        hc = history_card(1967, r"George Akerlof, \ a young assistant professor at Berkeley", r"a paper about used cars: \ why a market "
                          r"can shrink, \ or vanish, \\ when sellers know more than buyers", color=LEMON, width=11.4,
                          font_size=24, pic="car").to_edge(UP, buff=0.45)
        cards = VGroup(
            journal_card(r"American Economic Review", r"too trivial to publish", SIGNAL),
            journal_card(r"Review of Economic Studies", r"too trivial to publish", POOL),
            journal_card(r"Journal of Political Economy", r"wrong: \ if it were right, \\ no goods could be traded",
                         LOSS),
        ).arrange(RIGHT, buff=0.35).next_to(hc, DOWN, buff=0.55)
        foot = label(r"``If this is correct, \ economics would be different''", font_size=26, color=E.ACCENT
                     ).next_to(cards, DOWN, buff=0.5)
        tag = published_tag(r"Akerlof, ``Writing `The Market for Lemons''' (2003), \ as excerpted", corner=DR,
                            font_size=13)
        del ak
        with self.voiceover(
            "In the late 1960s a young economist at Berkeley, George Akerlof, wrote a short paper about used cars. "
            "It asked why a market can shrink, or vanish altogether, when sellers know more than buyers. "
            "<bookmark mark='a'/> The American Economic Review turned it down: the journal, its editor explained, did "
            "not publish papers on subjects of such triviality. <bookmark mark='b'/> The Review of Economic Studies "
            "turned it down for the same reason. <bookmark mark='c'/> The Journal of Political Economy's referees "
            "argued that it was simply wrong: if the paper were correct, no goods could be traded. "
            "<bookmark mark='d'/> As Akerlof later recalled it, the editor's verdict came to this: if this is "
            "correct, economics would be different."
        ) as vo:
            self.play(FadeIn(hc, shift=UP * 0.2), FadeIn(tag))
            for mk, c in zip("abc", cards):
                vo.wait_until(mk)
                self.play(FadeIn(c[:3], shift=UP * 0.1))
                self.play(FadeIn(c.stamp, scale=1.4), run_time=0.5)
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.clear_scene()

    def paper(self):
        ak = load("lemons")["ak"]
        hc = history_card(1970, r"``The Market for `Lemons': \ Quality Uncertainty and the Market Mechanism''",
                          rf"thirteen pages in the \emph{{Quarterly Journal of Economics}}, \ pp.\ {ak['pages'][0]}"
                          rf"--{ak['pages'][1]}", color=LEMON, width=11.4, font_size=24, pic="car").to_edge(UP, buff=0.5)
        rows = VGroup(
            label(r"it was correct, \ and economics was different", font_size=27, color=EQ),
            label(r"the start of the economics of information: \ used cars, \ insurance, \ credit, \ jobs",
                  font_size=24),
            label(rf"in {ak['nobel']}, \ Akerlof shared the Nobel prize with Michael Spence and Joseph Stiglitz",
                  font_size=24, color=GREY_A),
            label(r"``lemon'': \ American slang for a car that turns out to be bad", font_size=23, color=LEMON),
        ).arrange(DOWN, buff=0.38).next_to(hc, DOWN, buff=0.6)
        tag = published_tag(r"Akerlof, QJE 84(3) (1970); \ the Nobel Foundation (2001)", corner=DR, font_size=13)
        with self.voiceover(
            "The Quarterly Journal of Economics published it in 1970, thirteen pages under the title The Market for "
            "Lemons. <bookmark mark='a'/> It was correct, and economics was different. <bookmark mark='b'/> It "
            "started the economics of information, which now explains much of how insurance, credit and hiring "
            "work. <bookmark mark='c'/> In 2001 Akerlof shared the Nobel prize with Michael Spence and Joseph "
            "Stiglitz, whose ideas fill the second half of this part. <bookmark mark='d'/> A lemon, in American "
            "slang, is a car that turns out to be bad once you have bought it."
        ) as vo:
            self.play(FadeIn(hc, shift=UP * 0.2), FadeIn(tag))
            for mk, r in zip("abcd", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
        self.clear_scene()

    def today(self):
        rows = point_cards([
            (r"used cars", r"the seller has \\ driven it", USED, "car"),
            (r"health insurance", r"you know your \\ own health", GOOD, "heart"),
            (r"loans", r"the borrower knows \\ the project", SIGNAL, "bank_building"),
            (r"hiring", r"the applicant knows \\ how good they are", POOL, "briefcase"),
            (r"online sellers", r"a stranger, \\ a photo, \ a promise", LEMON, "laptop"),
            (r"art and antiques", r"is it real?", LOSS, "photo"),
        ], width=12.6, cols=3, font_size=22, fill=5.5).move_to(DOWN * 0.3)
        head = label(r"one side knows something the other can't see", font_size=32, color=E.ACCENT
                     ).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Private information is everywhere once you look for it. <bookmark mark='a'/> The seller of a used car "
            "has driven it for years. You know your own health better than any insurer. A borrower knows the "
            "project far better than the bank. A job applicant knows how good they are. An online seller is a "
            "stranger with a photograph and a promise. And is that painting real? <bookmark mark='b'/> In every case "
            "one side knows something the other cannot see, and that changes what trades, at what price, and "
            "whether the market survives."
        ) as vo:
            self.play(FadeIn(head, shift=DOWN * 0.2))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in rows.cards], lag_ratio=0.5), run_time=6)
            vo.wait_until("b")
            self.play(Indicate(head, color=WHITE))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "Act Four of this series is about markets that fail and markets that are designed. It opens with a "
            "question: what happens to a market when one side knows more than the other? <bookmark mark='a'/> Why "
            "can good goods be driven out of a market by bad ones? <bookmark mark='b'/> How do the informed prove what "
            "they know, and how do the uninformed find out? <bookmark mark='c'/> And how much does all this cost, "
            "and what, if anything, should policy do about it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.6, color=GOOD), B.pic("eye", 2.2), B.pic("eye_crossed", 2.2), D.person(2.6, color=GREY_B), buff=0.6), r"what if one side knows more?", E.ACCENT),
                B.Panel(B.row(B.crossed(D.car(3.2, color=GOOD)), D.car(3.2, color=LEMON), buff=1.2), r"why do bad goods drive out good?", LEMON),
                B.Panel(B.row(B.named(D.certificate(2.6, title="PROOF"), r"prove it", SIGNAL, 46), B.named(D.magnifier(1.1), r"find out", SIGNAL, 46), buff=2.0), r"how does each side cope?", SIGNAL),
                B.Panel(B.row(D.price_tag("$ ?", 2.6), D.capitol(2.6), buff=1.2), r"what does it cost, and what should policy do?", LOSS),
            ])
        self.clear_scene()

    def title(self):
        logo = pair(height=1.0)
        t = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 13 \ $\cdot$ \ Lemons and Signals", font_size=34, color=E.ACCENT)
        VGroup(logo, t, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part thirteen: lemons and signals."):
            self.play(FadeIn(logo, shift=UP * 0.2), run_time=1.2)
            self.play(Write(t), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
