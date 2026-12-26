from videos.lastten.citicorp.common import *


class Call(StoryScene):
    def construct(self):
        self.chapter("2", "A phone call", "一个电话")
        self.mark("hit:phone")
        ph = A.telephone(5.0).move_to([-3.4, -0.4, 0])
        self.play(FadeIn(ph), run_time=0.5)
        ring = there_and_back
        for _ in range(2):
            self.play(ph.hand.animate(rate_func=ring).shift(UP * 0.07), run_time=0.18)
            self.play(ph.hand.animate(rate_func=ring).shift(UP * 0.05), run_time=0.18)
        self.wait(1.6)
        with self.voiceover("June, nineteen seventy-eight. The tower is finished, and full of people. <bookmark mark='a'/>In Cambridge, Massachusetts, LeMessurier is called out of a meeting to talk to a student. "
                            "<bookmark mark='b'/>The student has been told by a professor that the legs are in the wrong place.") as vo:
            jn = T("June 1978", "1978年6月", 60, AMBER, bold=True).move_to([3.0, 0.2, 0])
            self.play(FadeIn(jn), run_time=0.4)
            vo.wait_until("b")
            self.play(FadeOut(jn), run_time=0.4)
            self.mark("music:doubt")
            till(self, vo, when(vo, "in the wrong", "放错了") - 0.3)
            b = D.bubble("", "", w=6.0, tail=-1, size=40, rows=[("The legs are in", "“教授说，那几条腿，"), ("the wrong place.", "放错了地方。”")]).move_to([2.8, 1.0, 0])
            self.play(FadeIn(b, shift=UP * 0.15), run_time=0.5)
        self.wait(1.0)
        with self.voiceover("LeMessurier is kind about it. The professor, he says, <bookmark mark='a'/>doesn't know what the hell he's talking about.") as vo:
            vo.wait_until("a")
            c = D.bubble("", "", w=6.4, tail=1, color="#F2C14E", size=40, rows=[("“…doesn't know what the hell", "“他根本不知道"), ("he's talking about.”", "自己在说什么。”")]).move_to([2.8, -1.7, 0])
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.5)
        self.wait(1.5)
        self.sweep()

        with self.voiceover("He calls back, and explains the whole design. And it strikes him that this would make a good lecture for his own students, at Harvard. "
                            "<bookmark mark='a'/>So, for the pleasure of it, he sits down to work out one thing that nobody had asked him for. <bookmark mark='b'/>What does this tower do when the wind comes at a corner?") as vo:
            pp = D.paper(6.0, 6.4).move_to([-2.9, 0, 0])
            self.play(FadeIn(pp), run_time=0.6)
            pl = A.Plan(2.5, (-2.6, -0.2))
            for m in (pl.outline,):
                m.set_stroke(D.PENCIL, 5).set_fill(opacity=0)
            pl.core.set_fill("#8993A3")
            pl.middles.set_fill(D.PENCIL)
            hv = T("a lecture for Harvard", "给哈佛的一堂课", 40, SOFT, bold=True).move_to([3.7, 0.2, 0])
            till(self, vo, when(vo, "a good lecture", "上一课") - 0.3)
            self.play(FadeIn(hv), run_time=0.4)
            vo.wait_until("a")
            self.mark("hit:pencil")
            self.play(Create(pl.outline), run_time=0.9)
            self.play(FadeIn(pl.core), LaggedStart(*[FadeIn(q) for q in pl.middles], lag_ratio=0.2), run_time=0.7)
            vo.wait_until("b")
            till(self, vo, when(vo, "at a corner", "墙角") - 0.5)
            g = A.gusts(3, 0.9, 1.5, "#2F6FB0", 8).rotate(-PI / 4).move_to([-4.62, 1.80, 0])
            self.play(LaggedStart(*[GrowFromCenter(a) for a in g], lag_ratio=0.15), FadeOut(hv), run_time=0.7)
            q = T("From the corner?", "风从墙角来呢？", 50, bold=True).move_to([3.7, 0.2, 0])
            self.play(FadeIn(q), run_time=0.4)
        self.wait(1.6)
        self.mark("music:none")
        self.sweep()
        self.wait(0.3)
