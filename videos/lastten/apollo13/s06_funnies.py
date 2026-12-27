from videos.lastten.apollo13.common import *


class Funnies(StoryScene):
    def construct(self):
        self.chapter("5", "“Instrumentation funnies”", "“仪表有点怪”", shot=shots.room_uneasy)
        self.mark("music:gauges")
        with self.voiceover("In Houston, half the numbers on the screens had stopped making sense. <bookmark mark='a'/>“We've got some instrumentation funnies,” said one of the controllers. “Let me add them up.”") as vo:
            vo.wait_until("a")
            said(self, "“We've got some instrumentation funnies.”", "“仪表有点怪。”", BLUE)
        self.wait(0.8)
        self.sweep(run_time=0.4)
        self.hush(0.24, 0.35)
        with self.voiceover("It was a sensible thing to think. Two oxygen tanks and two fuel cells could hardly all fail in the same second. <bookmark mark='a'/>But the gauges could.") as vo:
            g = VGroup(*[A.dial(q, "", 1.18, RED if q < 0.1 else INK) for q in (0.97, 0.55, 0.02, 0.02)]).arrange(RIGHT, buff=0.45).move_to([0, 0.7, 0])
            for q, (e, z) in zip(g, (("oxygen 2", "氧气二号"), ("oxygen 1", "氧气一号"), ("fuel cell 1", "燃料电池1"), ("fuel cell 3", "燃料电池3"))):
                q.add(T(e, z, 30, SOFT, bold=True).next_to(q, DOWN, buff=0.2))
            self.play(LaggedStart(*[FadeIn(q) for q in g], lag_ratio=0.2), run_time=1.0)
            vo.wait_until("a")
            w = T("It must be the gauges.", "一定是仪表坏了。", 56, BLUE, bold=True).move_to([0, -2.2, 0])
            self.play(FadeIn(w), run_time=0.4)
        self.wait(1.1)
        with self.voiceover("Only, there were things that no gauge could explain. <bookmark mark='a'/>The men had heard a bang, and felt it. <bookmark mark='b'/>And the ship would not hold still. Something was pushing it.") as vo:
            self.play(FadeOut(g, shift=UP * 0.3), w.animate.move_to([0, 2.4, 0]).set_opacity(0.55), run_time=0.6)
            vo.wait_until("a")
            a = T("a bang", "一声巨响", 72, RED, bold=True).move_to([0, 0.4, 0])
            self.play(FadeIn(a, scale=1.15), run_time=0.25)
            vo.wait_until("b")
            till(self, vo, when(vo, "Something was", "有什么") - 0.1)
            b = T("something pushing", "有东西在推它", 72, RED, bold=True).move_to([0, -1.3, 0])
            self.play(FadeIn(b), run_time=0.4)
        self.wait(1.0)
        self.mark("music:none")
        self.sweep(run_time=0.4)
        self.film(shots.window, dissolve=0.9, start=0.0)
        self.wait(1.2)
        with self.voiceover("Then Lovell went to the window. “We are venting something,” he said. <bookmark mark='a'/>“Out into space.”") as vo:
            till(self, vo, when(vo, "We are venting", "我们在往外") - 0.1)
            said(self, "“We are venting something out into space.”", "“我们在往外漏东西，漏进太空里。”", RED)
        self.wait(1.8)
        self.sweep(run_time=0.4)
        self.film(shots.bleeding, dissolve=1.0)
        self.mark("music:leak")
        with self.voiceover("Number two was already empty. Number one had been cracked by the blast, and was leaking away. <bookmark mark='a'/>In two hours it would be empty too. "
                            "<bookmark mark='b'/>And then Odyssey would have no light, no water, and no air.") as vo:
            vo.wait_until("a")
            stamp(self, "2 hours left", "只剩两小时", 64, DL, RED)
        self.wait(1.0)
        self.sweep(run_time=0.4)
        self.film(shots.room_low, dissolve=0.8)
        with self.voiceover("Nobody talked about gauges after that. The flight director, Gene Kranz, spoke to the whole room. <bookmark mark='a'/>“Let's solve the problem,” he said, “but let's not make it any worse by guessing.”") as vo:
            vo.wait_until("a")
            m = shade(lines(("“Let's solve the problem, but let's not", "“我们来解决问题，"), ("make it any worse by guessing.”", "但别靠瞎猜，把它弄得更糟。”"), size=44, bold=True, align=ORIGIN).move_to([0, -2.7, 0]), 0.45, 0.55)
            self.play(FadeIn(m), run_time=0.4)
        self.wait(1.8)
        self.mark("music:none")
        self.sweep(run_time=0.5)
        self.film(None, dissolve=0.8)
        self.wait(0.4)
