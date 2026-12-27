from videos.lastten.apollo13.common import *


class Lifeboat(StoryScene):
    def construct(self):
        self.chapter("6", "The lifeboat", "救生艇", shot=shots.lifeboat)
        self.mark("music:crossing")
        with self.voiceover("There was one ship left with its tanks full. <bookmark mark='a'/>Aquarius had been built to keep two men alive for two days. <bookmark mark='b'/>Now it would have to keep three alive for four.") as vo:
            vo.wait_until("a")
            a = shade(T("built for: 2 men, 2 days", "设计：2人，2天", 50, BLUE, bold=True), 0.45, 0.45)
            b = shade(T("needed: 3 men, 4 days", "需要：3人，4天", 50, RED, bold=True), 0.45, 0.45)
            VGroup(a, b).arrange(DOWN, buff=-0.35, aligned_edge=LEFT).to_corner(DL, buff=0.1)
            self.play(FadeIn(a), run_time=0.4)
            vo.wait_until("b")
            self.play(FadeIn(b), run_time=0.4)
        self.wait(1.0)
        self.sweep(run_time=0.4)
        self.hush(0.25, 0.4)
        with self.voiceover("“We're starting to think about the lifeboat,” said Houston. <bookmark mark='a'/>“That's what we have been thinking about, too,” said Swigert.") as vo:
            p = D.bubble("“We're starting to think about the lifeboat.”", "“我们开始考虑救生艇了。”", 8.6, -1, size=36).move_to([-1.6, 1.5, 0])
            self.play(FadeIn(p, shift=UP * 0.15), run_time=0.4)
            vo.wait_until("a")
            q = D.bubble("“That's what we have been thinking about, too.”", "“我们也正这么想呢。”", 8.9, 1, color="#CFE4F6", size=36).move_to([1.6, -1.0, 0])
            self.play(FadeIn(q, shift=UP * 0.15), run_time=0.4)
        self.wait(1.0)
        self.sweep()
        self.film(None, dissolve=0.6)
        with self.voiceover("But only Odyssey knew which way it was pointing. Those figures had to be carried over to Aquarius by hand, before the power died. <bookmark mark='a'/>And there were fifteen minutes of it left. "
                            "<bookmark mark='b'/>Lovell did the sum on paper, and for once he did not trust himself. <bookmark mark='c'/>“I want you to double-check my arithmetic,” he said.") as vo:
            pg = D.paper(6.0, 6.4).move_to([-3.2, 0, 0])
            nums = VGroup(*[D.figures(s, 58) for s in ("355.57", "167.78", "351.87")]).arrange(DOWN, buff=0.55).move_to([-3.2, 0.5, 0])
            till(self, vo, when(vo, "Those figures", "这些数字") - 0.1)
            self.play(FadeIn(pg), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(q) for q in nums], lag_ratio=0.5), run_time=1.6)
            vo.wait_until("a")
            n = T("15 minutes", "15分钟", 70, RED, bold=True).move_to([3.4, 1.2, 0])
            l = T("of power left", "电就要用完", 42, SOFT).next_to(n, DOWN, buff=0.25)
            self.play(FadeIn(n), FadeIn(l), run_time=0.4)
            vo.wait_until("c")
            q = lines(("“Double-check my", "“请帮我把算术"), ("arithmetic.”", "再核对一遍。”"), size=48, bold=True).move_to([3.4, -1.6, 0])
            self.play(FadeIn(q), run_time=0.4)
        self.wait(0.7)
        with self.voiceover("The answer came back. <bookmark mark='a'/>“Your arithmetic looks good.”") as vo:
            vo.wait_until("a")
            tick = VMobject(stroke_color=GREEN, stroke_width=16).set_points_as_corners([[-1.75, -1.9, 0], [-1.35, -2.35, 0], [-0.55, -1.2, 0]])
            self.play(Create(tick), run_time=0.4)
        self.wait(1.1)
        self.sweep()
        self.film(shots.dark_ship, dissolve=0.9)
        with self.voiceover("Then they switched Odyssey off, one thing after another, until it was dark. <bookmark mark='a'/>That had never been done in flight. <bookmark mark='b'/>There was no list anywhere that told how to wake it again.") as vo:
            on = ValueTracker(12)
            lp = always_redraw(lambda: A.lamps(int(round(on.get_value())), 12, GREEN).move_to([0, -3.1, 0]))
            self.play(FadeIn(lp), run_time=0.4)
            self.play(on.animate(rate_func=linear).set_value(0), run_time=max(1.5, vo.mark_time("a") - vo.elapsed() - 0.1))
        self.wait(1.3)
        self.sweep(run_time=0.4)
        self.mark("music:none")
        self.film(shots.bleeding, start=14, dissolve=0.9)
        with self.voiceover("The quick way home was to stop, and turn round. That meant firing Odyssey's big engine, <bookmark mark='a'/>right behind that hole. <bookmark mark='b'/>Nobody dared. "
                            "So they would go the long way: on, round the Moon, and let it swing them back.") as vo:
            pass
        self.wait(0.8)
        self.film(None, dissolve=0.7)
        self.mark("music:round")
        with self.voiceover("But they were not even on the right road for that. If they did nothing, they would come back, <bookmark mark='a'/>and miss the Earth. "
                            "<bookmark mark='b'/>Aquarius had an engine, for landing on the Moon. They burned it for half a minute, <bookmark mark='c'/>and the line bent, until it ended at home.") as vo:
            ch = A.chart(11.6)
            out = ch.way(ch.ends[0] + 0.05, -21.3)
            self.play(FadeIn(ch), run_time=0.4)
            self.play(Create(out), run_time=1.2)
            dot = Dot(ch.at(-21.3), 0.13, color=AMBER)
            self.play(FadeIn(dot, scale=2), run_time=0.3)
            pts = [ch.at(h) for h in np.linspace(-21.3, 66, 160)]
            miss = VMobject(stroke_color=RED, stroke_width=6).set_points_smoothly([p + (max(0.0, (k - 40) / 119) ** 1.8) * np.array([1.0, -2.3, 0]) for k, p in enumerate(pts)])
            self.play(Create(miss), run_time=max(1.2, vo.mark_time("a") - vo.elapsed()))
            x = T("lost", "回不来", 52, RED, bold=True).next_to(miss.get_end(), DOWN, buff=0.25)
            self.play(FadeIn(x), run_time=0.3)
            vo.wait_until("b")
            till(self, vo, when(vo, "They burned", "他们点火") - 0.1)
            b = T("31 seconds", "31秒", 48, AMBER, bold=True).next_to(dot, DOWN, buff=0.3)
            self.play(FadeIn(b), run_time=0.3)
            vo.wait_until("c")
            home = ch.way(-21.3, ch.ends[1], stroke_color=GREEN, stroke_width=7)
            self.play(Transform(miss, home), FadeOut(x), run_time=1.6)
        self.wait(1.8)
        self.sweep()
