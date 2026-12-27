from videos.lastten.mco.common import *


class Months(StoryScene):
    def construct(self):
        self.chapter("5", "Something looks wrong", "有点不对", shot=shots.small)
        self.mark("music:apart")
        with self.voiceover("The ship itself had it right. After every firing it did the same sum, on board, in newtons, and sent the answer home. "
                            "<bookmark mark='a'/>The navigators did not know that it was there.") as vo:
            till(self, vo, when(vo, "in newtons", "用的是牛顿") - 0.1)
            g = stamp(self, "44.5 newtons (example)", "44.5牛顿（举例）", 48, DL, GREEN)
        self.wait(1.3)
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.8)
        with self.voiceover("For the first four months, the files from Denver could not be used at all. They were laid out wrongly. "
                            "<bookmark mark='a'/>So the numbers came by e-mail instead, and the navigators made do with sums of their own.") as vo:
            m = VGroup(*[VGroup(D.rrect(2.35, 2.0, 0.16, "#161F2E", "#3A4860", 3), T(e, z, 40, INK, bold=True).move_to([0, 0.55, 0])) for e, z in (("Dec", "十二月"), ("Jan", "一月"), ("Feb", "二月"), ("Mar", "三月"), ("Apr", "四月"))]).arrange(RIGHT, buff=0.22).move_to([0, 1.3, 0])
            self.play(LaggedStart(*[FadeIn(x) for x in m[:4]], lag_ratio=0.2), run_time=0.9)
            till(self, vo, when(vo, "could not be used", "根本没法用") - 0.1)
            x = VGroup(*[A.tick(False, 0.75).move_to(q.get_center() + DOWN * 0.35) for q in m[:4]])
            self.play(LaggedStart(*[FadeIn(q) for q in x], lag_ratio=0.25), run_time=1.0)
            vo.wait_until("a")
            mail = VGroup(*[A.letter(1.7).move_to([-3.3 + 2.2 * k, -1.7, 0]) for k in range(4)])
            self.mark("hit:arrived")
            self.play(LaggedStart(*[FadeIn(q, shift=RIGHT * 0.3) for q in mail], lag_ratio=0.3), run_time=1.3)
        self.wait(0.7)
        with self.voiceover("In April, the files were mended. <bookmark mark='a'/>And within days, the navigators thought that something looked wrong. <bookmark mark='b'/>The pushes were too small.") as vo:
            self.play(FadeIn(m[4]), run_time=0.3)
            self.play(FadeIn(A.tick(True, 0.75).move_to(m[4].get_center() + DOWN * 0.35)), FadeOut(mail), run_time=0.4)
            vo.wait_until("a")
            p = D.person("technician", 1, 2.6, 1).move_to([-3.6, -2.2, 0])
            b = D.bubble("That looks wrong.", "这看着不对。", 5.0, -1, size=44).move_to([0.6, -1.5, 0])
            self.play(FadeIn(p), FadeIn(b), run_time=0.4)
            vo.wait_until("b")
            c = D.bubble("They are too small.", "推力太小了。", 5.4, -1, size=44).move_to([0.8, -1.5, 0])
            self.play(FadeOut(b), FadeIn(c), run_time=0.3)
        self.wait(1.2)
        self.sweep()
        with self.voiceover("There were e-mails. There was a meeting in Denver. "
                            "<bookmark mark='a'/>And there was a proper form, for anything that was not as it should be. Once it was filled in, somebody had to find an answer. <bookmark mark='b'/>Nobody filled it in.") as vo:
            mail = A.letter(3.0).move_to([-3.6, 0.2, 0])
            self.play(FadeIn(mail), run_time=0.35)
            till(self, vo, when(vo, "a meeting", "开了一次会") - 0.1)
            tb = VGroup(*[D.person("technician", s, 1.7, f).move_to([1.6 + 1.7 * k, 0.55, 0]) for k, (s, f) in enumerate(((0, 1), (2, 1), (3, -1), (1, -1)))], D.rrect(7.2, 0.9, 0.2, "#5B4630", "#7A6144", 2).move_to([4.1 - 0.0, -0.5, 0]))
            tb.scale(0.92).move_to([3.3, 0.1, 0])
            self.play(FadeIn(tb), run_time=0.4)
            vo.wait_until("a")
            self.play(FadeOut(mail), FadeOut(tb), run_time=0.3)
            pg = D.paper(6.6, 6.6).move_to([0, 0, 0])
            h = T("INCIDENT / SURPRISE / ANOMALY", "事故、意外与异常报告", 27 if not ZH else 38, A.INKY, bold=True).move_to([0, 2.55, 0])
            rows = VGroup(*[VGroup(T(e, z, 28 if not ZH else 32, "#4A5468").move_to([-2.7, 1.55 - 1.05 * k, 0], aligned_edge=LEFT), Line([-0.5, 1.33 - 1.05 * k, 0], [2.7, 1.33 - 1.05 * k, 0], color="#8C93A3", stroke_width=3))
                            for k, (e, z) in enumerate((("What was seen", "发现了什么"), ("When", "什么时候"), ("Cause", "原因"), ("Answered by", "谁来答复"), ("Closed", "是否解决")))])
            self.play(FadeIn(pg), FadeIn(h), FadeIn(rows), run_time=0.5)
            vo.wait_until("b")
            self.mark("hit:wrong")
            self.play(FadeIn(T("empty", "空白", 96, RED, bold=True).rotate(0.18).move_to([0.6, -0.4, 0]), scale=1.3), run_time=0.35)
        self.wait(1.7)
        self.mark("music:none")
        self.sweep()
        self.wait(0.3)
