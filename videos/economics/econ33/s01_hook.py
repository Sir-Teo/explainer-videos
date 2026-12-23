from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ33.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.visit()
        self.letter()
        self.question()
        self.title()

    def visit(self):
        G = load("gfc")
        head = VGroup(label(r"5 November 2008: \ the London School of Economics", font_size=30, color=E.ACCENT),
                      label(r"the Queen opens a new building, \ and is briefed on the crisis", font_size=22,
                            color=GREY_A)).arrange(DOWN, buff=0.18).to_edge(UP, buff=0.4)
        ax = plane([2000, 2009], [80, 200], center=LEFT * 2.6 + DOWN * 0.7, x_length=6.4, y_length=3.6,
                   xticks=[2000, 2002, 2004, 2006, 2008], yticks=[100, 150, 200],
                   ylabel=r"US house prices, \ January 2000 = 100", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:.0f}", font_size=15)
        cs = path(ax, G["cs_t"], G["cs"], HOUSE, 3.2, xr=(2000, 2008.84), smooth=False)
        ted_ax = plane([2006, 2009], [0, 5], center=RIGHT * 3.6 + DOWN * 0.7, x_length=4.6, y_length=3.6,
                       xticks=[2006, 2007, 2008, 2009], yticks=[0, 1, 2, 3, 4, 5],
                       ylabel=r"the TED spread, \ points \ (monthly average)", xfmt=lambda v: f"{v:.0f}",
                       yfmt=lambda v: f"{v:.0f}",
                       font_size=15)
        ted = path(ted_ax, G["ted_t"], G["ted"], CRISIS, 3.2, xr=(2006, 2008.84), smooth=False)
        q = label(r"``Why did nobody notice it?''", font_size=40, color=WHITE).move_to(DOWN * 0.5)
        note = label(r"as reported: \ accounts of her exact words differ", font_size=18, color=GREY_B).next_to(
            q, DOWN, buff=0.25)
        ans = label(r"Luis Garicano, \ as reported: \ ``at every stage, \ someone was relying on somebody else, \\ "
                    r"and everyone thought they were doing the right thing''", font_size=21, color=GREY_A).next_to(
            note, DOWN, buff=0.5)
        tag = data_tag(r"S\&P CoreLogic Case-Shiller and the TED spread, \ via FRED", corner=DR, font_size=12)
        with self.voiceover(
            "On the fifth of November 2008, Queen Elizabeth opened a new building at the London School of "
            "Economics. <bookmark mark='a'/> By then American house prices had been falling for two years, "
            f"{G['cs_fall']:.0f} percent from their peak by the time they bottomed, <bookmark mark='b'/> and the "
            "rate at which banks lent to each other had just spiked above the Treasury rate: on the tenth of "
            f"October the gap reached {G['ted_peak']:.1f} points, against about half a point in 2006, the sign of "
            "banks that no longer trusted one another. <bookmark mark='c'/> During a briefing on "
            "the crisis she asked a simple question. As it was reported, she asked: why did nobody notice it? "
            "<bookmark mark='d'/> One of the economists, Luis Garicano, answered that at every stage someone was "
            "relying on somebody else, and everyone thought they were doing the right thing."
        ) as vo:
            self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(ax), FadeIn(tag))
            vo.wait_until("a")
            self.play(Create(cs), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(ted_ax), Create(ted), run_time=2.0)
            vo.wait_until("c")
            self.play(FadeOut(VGroup(ax, ted_ax, cs, ted, tag)), FadeIn(q, scale=1.05), FadeIn(note))
            vo.wait_until("d")
            self.play(FadeIn(ans, shift=UP * 0.1))
        self.clear_scene()

    def letter(self):
        head = label(r"22 July 2009: \ the British Academy's answer", font_size=30, color=E.ACCENT).to_edge(
            UP, buff=0.6)
        qc = quote_card(r"the failure to foresee the timing, \ extent and severity of the crisis and to head it off, "
                        r"\ while it had many causes, \ was principally a failure of the collective imagination of "
                        r"many bright people, \ both in this country and internationally, \ to understand the risks "
                        r"to the system as a whole", r"Tim Besley and Peter Hennessy, \ for the British Academy",
                        width=11.0, font_size=26)
        qc.next_to(head, DOWN, buff=0.6)
        aim = label(r"this part: \ what there was to see, \ and how much of it could have been seen",
                    font_size=24, color=HOUSE).to_edge(DOWN, buff=0.7)
        tag = published_tag(r"Besley and Hennessy, \ letter to the Queen, \ 22 July 2009 (British Academy)",
                            corner=DR, font_size=12)
        with self.voiceover(
            "The question stung. The British Academy gathered economists, officials and bankers to answer it, and "
            "in July 2009 two professors, Tim Besley and Peter Hennessy, wrote to the Queen. <bookmark mark='a'/> "
            "Their letter concluded that the failure to foresee the timing, extent and severity of the crisis, and "
            "to head it off, while it had many causes, was principally a failure of the collective imagination of "
            "many bright people, both in Britain and abroad, to understand the risks to the system as a whole. "
            "<bookmark mark='b'/> This part reconstructs what there was to see: the theories that predicted this "
            "kind of event, the data that warned of it, and how much a careful observer could have known in advance."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(qc, shift=UP * 0.2), run_time=1.2)
            vo.wait_until("b")
            self.play(FadeIn(aim, shift=UP * 0.1))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "This part's question: why do financial systems blow up, and why is it so hard to see it coming? "
            "<bookmark mark='a'/> Why does a little bad news, a fall in house prices or one bank's losses, become a "
            "collapse of the whole system? <bookmark mark='b'/> What did 2008 look like, in order, from the inside? "
            "<bookmark mark='c'/> And can crises be predicted, and what can be done before and after?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.bank_building(3.0), B.pic("eye_crossed", 2.2), buff=1.0), r"why do they blow up, and why does no one see it?", E.ACCENT),
                B.Panel(B.row(D.house(1.2), B.arrow(), *[D.bank_building(1.4 + 0.5 * k).rotate(-0.12 * k) for k in range(3)], buff=0.5), r"how does a little bad news bring down everything?", CRISIS),
                B.Panel(B.row(label(r"2008", font_size=170, color=CRISIS), D.newspaper(2.0), buff=1.0), r"what did it look like, from the inside?", CRISIS),
                B.Panel(B.row(D.magnifier(1.2), B.pic("clock", 2.2), D.wrench(1.9), buff=0.9), r"can it be predicted, and what can be done?", CB),
            ])
        self.clear_scene()

    def title(self):
        F = load("film")
        mini = plane([1870, 2020], [0, 120], x_length=4.2, y_length=1.4)
        logo = path(mini, F["years"], F["median"], CREDIT, 2.6, smooth=False)
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 33 \ $\cdot$ \ Crises", font_size=34, color=E.ACCENT)
        VGroup(logo, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part thirty-three: crises."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
