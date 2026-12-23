from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ17.common import *  # noqa: F403


class Residents(VoiceoverScene):
    def construct(self):
        card(self, 7, r"The residents' match", r"Why did the doctors' clearinghouse survive, \ when so many others "
             r"failed?", "Chapter seven. The residents' match.",
             lit={1952: r"the clearinghouse", 1984: r"Roth", 1991: r"the British test", 1998: r"the redesign"},
             scale=("market", "nation"), horizon=("a decade",))
        self.britain()
        self.called()
        self.couples()

    def britain(self):
        r = load("roth")
        tag = published_tag(r"Roth, AER 81(3) (1991); \ Roth, Nobel lecture (2012)", corner=DR, font_size=16)
        with self.voiceover(
            "In 1984 Roth showed that the doctors' clearinghouse produced stable matches, and argued that this was "
            "why it had survived: a match that a doctor and a hospital could both profitably walk away from would "
            "not last. <bookmark mark='a'/> Britain offered a test. In the 1960s its market for new doctors "
            "unravelled as the American one had, and a Royal Commission said, in effect, do what the Americans do. "
            "But nobody had published how the American clearinghouse worked, so each region of the health service "
            "built its own. <bookmark mark='b'/> Edinburgh's of 1969 and Cardiff's produced stable matches, and both "
            "were still in use. <bookmark mark='c'/> Birmingham's, Edinburgh's of 1967, Newcastle's and Sheffield's "
            "did not, and all four were abandoned. <bookmark mark='d'/> Two unstable ones survived, at Cambridge and "
            "at the London Hospital, but each matched the students of one medical school to the jobs of one "
            "hospital, where it was hard to act on an instability."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.hospital(3.0), B.pic("lock", 2.2), buff=1.2), r"stable, so it survived?", E.ACCENT),
                B.Panel(B.many(lambda k: B.named(D.hospital(1.6), (r"Edinburgh", r"Cardiff", r"Birmingham", r"Newcastle", r"Sheffield", r"London")[k], GREY_A, 30), 6, 3, 0.45), r"Britain: each region built its own", E.ACCENT),
                B.Panel(B.row(*[B.named(D.hospital(2.4), t, STABLE, 40) for t in (r"Edinburgh 1969", r"Cardiff")], buff=2.0), r"stable, and still in use", STABLE),
                B.Panel(B.row(*[B.named(B.crossed(D.hospital(1.8)), t, REJECT, 32) for t in (r"Birmingham", r"Edinburgh 1967", r"Newcastle", r"Sheffield")], buff=0.7), r"unstable, and abandoned", REJECT),
                B.Panel(B.row(*[B.named(VGroup(D.schoolhouse(1.6), B.arrow(0.8), D.hospital(1.6)).arrange(RIGHT, buff=0.2), t, HELD, 38) for t in (r"Cambridge", r"London Hospital")], buff=1.4), r"two unstable ones lived: one school, one hospital", HELD),
            ], tag=tag)
        self.clear_scene()

    def called(self):
        c = calls.CALLS["roth_stability"]
        cc = call_card(r"Alvin Roth, \ on the doctors' match", c.when,
                       r"a clearinghouse survives if its matches are stable; \ one whose matches can be blocked will be "
                       r"abandoned",
                       r"Britain: \ both stable clearinghouses still in use; \ four of six unstable ones abandoned; \ the "
                       r"two survivors each served a single school and hospital", c.verdict, width=12.4,
                       font_size=23, tall=4.4).move_to(UP * 0.5)
        q = label(r"in the laboratory too, \ stable clearinghouses kept a market from unravelling, \ and unstable "
                  r"ones did not \ (Kagel and Roth, \ 2000)", font_size=21, color=E.ACCENT).to_edge(DOWN, buff=0.6)
        tag = published_tag(r"Roth, JPE 92(6) (1984); \ AER 81(3) (1991); \ Kagel and Roth, QJE 115(1) (2000)",
                            corner=DR, font_size=12)
        with self.voiceover(
            "Called it? <bookmark mark='a'/> In 1984 Roth said that a clearinghouse survives if its matches are "
            "stable, and that one whose matches can be blocked will be abandoned. <bookmark mark='b'/> In Britain, "
            "both stable clearinghouses were still in use, four of the six unstable ones had been abandoned, and "
            "the two survivors were the special cases of one school and one hospital. <bookmark mark='c'/> Right. "
            "And when John Kagel and Roth ran the same comparison in the laboratory in 2000, the stable "
            "clearinghouse stopped the market unravelling, and the unstable one did not."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1]), FadeIn(tag))
            vo.wait_until("b")
            self.play(Indicate(cc.right, color=WHITE, scale_factor=1.01))
            vo.wait_until("c")
            self.play(FadeIn(cc.stamp, scale=1.3), FadeIn(q))
        self.clear_scene()

    def couples(self):
        r = load("roth")
        w = r["women_students"]
        tag = published_tag(r"Roth and Peranson, AER 89(4) (1999); \ Roth, Nobel lecture (2012)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "The American match met its own crisis. <bookmark mark='a'/> In the 1950s there were almost no women "
            "in American medical schools; by the 1970s about a tenth of students were women, and today about half. "
            "<bookmark mark='b'/> Married couples, treated by the clearinghouse as two strangers, were given jobs "
            "far apart, and began to arrange jobs outside the match. <bookmark mark='c'/> A couple wants a pair of "
            "jobs, and with couples in the market a stable matching may not even exist. "
            "<bookmark mark='d'/> In 1995 Roth was asked, with Elliott Peranson, to redesign the match. "
            "<bookmark mark='e'/> From 1998 applicants did the asking, couples ranked pairs of jobs, and the "
            "algorithm searched for a stable outcome. "
            "<bookmark mark='f'/> By 2012 the match placed about twenty-five thousand doctors a year, and the same "
            "design runs dozens of other medical markets."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.stethoscope(2.6), D.person(2.6, color=E.ACCENT), buff=1.0), r"the American match meets its own crisis", E.ACCENT),
                B.Panel(B.bars([(1.5, r"almost none", r"1950s", GREY_B), (100 * w["1970s"], rf"{100 * w['1970s']:.0f}\%", r"1970s", PROPOSE), (50, r"about half", r"today", PROPOSE)], width=1.7, buff=1.6), r"women among medical students", PROPOSE),
                B.Panel(B.row(D.person(2.2, color=REJECT), DashedLine(LEFT * 2.6, RIGHT * 2.6, stroke_width=7, color=GREY_B), D.person(2.2, color=REJECT), buff=0.5), r"couples were sent to jobs far apart", REJECT),
                B.Panel(B.row(B.people(2, HELD, 2.2, buff=0.05), B.arrow(), D.hospital(2.0), D.hospital(2.0), buff=0.6), r"a couple wants a pair of jobs", HELD),
                B.Panel(B.row(B.people(2, PROPOSE, 2.2, buff=0.5), D.blueprint(2.6), buff=1.2), r"1995: Roth and Peranson redesign it", PROPOSE),
                B.Panel(B.then(B.people(2, STABLE, 1.9, buff=0.05), B.note_(r"pairs of jobs", STABLE, 46), D.magnifier(0.9)), r"1998: couples rank pairs", STABLE),
                B.Panel(B.say_(rf"{r['nrmp_positions']:,}".replace(",", "{,}"), E.ACCENT, 170), r"doctors placed a year, by 2012 (about)", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
