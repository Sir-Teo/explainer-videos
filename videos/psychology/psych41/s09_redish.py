from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych41.common import *  # noqa: F403


class Redish(VoiceoverScene):
    def construct(self):
        self.card()
        self.idea()
        self.computed()
        self.test()

    def card(self):
        card = chapter_card(8, r"Addiction as learning gone wrong", r"What if a reward can never be predicted away?",
                            lit={2004: r"Redish", 2007: r"Panlilio et al."}, part=PART, scale=("circuit",),
                            marr=("what", "how"))
        with self.voiceover("Chapter eight. Addiction as learning gone wrong."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def idea(self):
        tag = published_tag(r"Redish (2004)")
        with self.voiceover(
            "Now put the drug into Part 17's learning rule. <bookmark mark='a'/> For a natural reward, learning stops "
            "when the reward is fully predicted, because the prediction error falls to zero. "
            "<bookmark mark='b'/> In 2004 David Redish proposed that a drug which releases dopamine directly adds a "
            "surge that no prediction can cancel. The error never falls below it. <bookmark mark='c'/> So the value "
            "of taking the drug keeps rising, with every use, without limit."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pair(D.pill_bottle(2.2), B.say_(r"$+$", "#5AC8FA"), B.say_(r"$\delta$", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"put a drug into Part 17's rule"),
                B.Panel(MathTex(r"\delta = r - V \to 0", font_size=140, color="#4CD98A"), r"a natural reward: learning stops"),
                B.Panel(MathTex(r"\delta \ge D > 0", font_size=140, color="#FF7A7A"), r"a drug adds a surge nothing can cancel"),
                B.Panel(B.pic("blow_up"), r"so its value keeps rising (schematic)"),
            ], tag=tag)
        self.clear_scene()

    def computed(self):
        d = load("redish")
        head = heading(r"The model, \ computed")
        n = len(d["natural"])
        A = axes([0, n], [-0.5, 7], x_length=5.8, y_length=3.4, xticks=[0, 100, 200, 300], yticks=[0, 2, 4, 6],
                 xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", xlabel=r"uses", ylabel=r"learned value $V$",
                 center=[-3.2, 0.3, 0], font_size=13)
        t = np.arange(n)
        nat = curve(A.ax, t, d["natural"], GOOD, stroke_width=3)
        natc = curve(A.ax, t, d["natural_cost"], GREY_B, stroke_width=2)
        drug = curve(A.ax, t, d["drug"], AUTH, stroke_width=3)
        drugc = DashedVMobject(curve(A.ax, t, d["drug_cost"], PERSON, stroke_width=3), num_dashes=40)
        key = VGroup(label(r"natural reward 1", font_size=18, color=GOOD),
                     label(r"natural reward 1, \ cost 1", font_size=18, color=GREY_B),
                     label(r"drug: \ reward 0.5, \ surge 0.2", font_size=18, color=AUTH),
                     label(r"drug with a cost of 1", font_size=18, color=PERSON)).arrange(DOWN, aligned_edge=LEFT,
                                                                                         buff=0.08)
        key.next_to(A, DOWN, buff=0.3)
        rows = rows_of([
            (r"Psyche, \ one TD learner: \ a natural reward's value settles at the reward", GOOD),
            (r"add a cost as large as the reward, \ and its value settles at zero: \ the behaviour stops", GREY_A),
            (rf"the drug's value passes the natural reward's and keeps climbing: \ {d['drug'][-1]:.1f} after "
             rf"{n} uses", AUTH),
            (rf"add the same cost to the drug: \ it still climbs, \ to {d['drug_cost'][-1]:.1f}; \ punishment cannot "
             rf"teach it to stop", PERSON),
        ], 5.8, 19, 0.36).move_to([3.5, -0.2, 0])
        tag = psyche_tag(r"\texttt{clinic.redish}; \ after Redish (2004)")
        with self.voiceover(
            "Psyche runs it on one learner. <bookmark mark='a'/> A natural reward's value settles at the reward. "
            "<bookmark mark='b'/> Add a cost as large as the reward, and its value settles at zero. The behaviour "
            "stops. <bookmark mark='c'/> The drug's value passes the natural reward's and keeps climbing, use after "
            "use. <bookmark mark='d'/> Add the same cost to the drug, and it still climbs. In this model, punishment "
            "can't teach the learner to stop. That matches one hallmark of addiction: use that continues despite "
            "harm."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]), Create(nat), FadeIn(key[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]), Create(natc), FadeIn(key[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]), Create(drug), FadeIn(key[2]), run_time=2.0)
            vo.wait_until("d")
            self.play(FadeIn(rows[3]), Create(drugc), FadeIn(key[3]), run_time=2.0)
        self.clear_scene()

    def test(self):
        tag = published_tag(r"Panlilio et al.\ (2007)")
        with self.voiceover(
            "A good model makes predictions that could fail, and this one did. <bookmark mark='a'/> Since the drug's "
            "prediction error never reaches zero, a drug reward should never be blocked, Part 16's effect, because it "
            "always teaches something new. <bookmark mark='b'/> In 2007 Leigh Panlilio and colleagues tested this in "
            "rats self-administering cocaine. Blocking happened anyway. <bookmark mark='c'/> So the simplest version "
            "fails, and later models add habits, multiple learning systems, and changes that build with use. "
            "<bookmark mark='d'/> What survives is addiction as a learning system that a drug exploits, described in "
            "models precise enough to be tested, and to fail."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("crystal"), D.flask(), h=2.6, w=3.6, buff=0.7), r"a prediction that could fail"),
                B.Panel(B.then(B.pair(B.pic("light_bulb"), B.say_(r"$+$", "#FF7A7A"), B.pic("bell_ring"), h=1.7, w=2.2), B.pair(D.pill_bottle(2.2), h=1.7, w=2.2)), r"a drug should never be blocked"),
                B.Panel(B.pair(B.pic("rat"), B.crossed(B.pic("crystal")), h=2.6, w=3.6, buff=0.7), r"2007: in rats, it was"),
                B.Panel(B.pair(D.gear(), B.pic("repeat"), h=2.6, w=3.6, buff=0.7), r"later models add habits, and more"),
                B.Panel(B.pair(D.flask(), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"a model precise enough to fail"),
            ], tag=tag)
        self.clear_scene()
