from videos.lastten.citicorp.common import *


class Sixteen(StoryScene):
    def construct(self):
        self.chapter("5", "Sixteen years", "十六年", shot=shots.tunnel_flat)
        self.mark("tunnel:on")
        with self.voiceover("Two days later he was in Canada, with the people who had tested a model of the tower in their wind tunnel. <bookmark mark='a'/>“You have to tell me the truth,” he said. "
                            "<bookmark mark='b'/>They told him. A real storm would also set the tower swinging. It could be worse than his forty per cent.") as vo:
            vo.wait_until("a")
            q = shade(T("“You have to tell me the truth.”", "“你们必须跟我说实话。”", 50, bold=True).to_edge(DOWN, buff=0.75), 0.6, 0.6)
            self.play(FadeIn(q), run_time=0.5)
            vo.wait_until("b")
            self.play(FadeOut(q), run_time=0.4)
        self.wait(1.0)
        self.mark("tunnel:off")

        self.film(shots.island, dissolve=1.0)
        self.mark("outboard:on")
        self.mark("music:lake")
        self.slate("Sebago Lake, Maine", "缅因州，锡贝戈湖", "28 July 1978", "1978年7月28日", hold=4.5)
        self.wait(2.2)
        with self.voiceover("Then he went to be alone with the figures. He had a house in Maine, on a small island in a lake. <bookmark mark='a'/>There he went through the tower, joint by joint and floor by floor.") as vo:
            pass
        self.wait(max(1.0, 14.5 - self.film_time()))
        self.mark("outboard:off")
        self.film(None, dissolve=1.0)

        tw = A.Tower(6.9, (-4.2, -3.45))
        self.wait(0.3)
        with self.voiceover("The weakest joint was at the thirtieth floor. <bookmark mark='a'/>If that one went, the rest of the tower would go with it.") as vo:
            self.remove(tw.skin)
            self.play(FadeIn(VGroup(tw.ground, tw.core, tw.legs, tw.frame)), run_time=0.6)
            at = tw.braces[2][0].get_start() if False else tw.P(-39, 114 + tw.tier * 2.5)
            c = Circle(0.24, color=RED, stroke_width=8).move_to(at)
            f = T("30th floor", "30层", 48, RED, bold=True).next_to(tw.P(78, 0), RIGHT, buff=0.6).set_y(at[1])
            ln = Line(at + RIGHT * 0.28, f.get_left() + LEFT * 0.15, color=RED, stroke_width=4)
            till(self, vo, when(vo, "thirtieth", "三十层") - 0.2)
            self.play(Create(c), Create(ln), FadeIn(f), run_time=0.6)
        self.wait(1.2)
        self.play(FadeOut(VGroup(f, ln)), run_time=0.3)
        with self.voiceover("How strong a storm would that take? And how often does New York get one? He looked it up in the weather records. "
                            "<bookmark mark='a'/>On average, once in sixteen years. <bookmark mark='b'/>One chance in sixteen, every year, including this one.") as vo:
            vo.wait_until("a")
            g = A.sixteen(0.86).move_to([2.6, 0.75, 0])
            self.play(LaggedStart(*[FadeIn(q, scale=0.7) for q in g], lag_ratio=0.05), run_time=0.9)
            self.play(g.one.animate.set_fill(RED, 1), run_time=0.3)
            n = T("once in 16 years", "16年一次", 60, bold=True).move_to([2.6, -1.6, 0])
            self.play(FadeIn(n), run_time=0.4)
            vo.wait_until("b")
            self.play(Indicate(g.one, color=RED, scale_factor=1.25), run_time=0.9)
        self.wait(1.3)
        with self.voiceover("With the block at the top doing its work, once in fifty-five years. <bookmark mark='a'/>But the block needs electricity. And in a great storm, the power goes out.") as vo:
            till(self, vo, when(vo, "once in fifty-five", "五十五年") - 0.1)
            m = T("with the block: 55", "滑块运转时：55年一次", 40, BLUE, bold=True).move_to([2.6, -2.6, 0])
            self.play(FadeIn(m), run_time=0.4)
            vo.wait_until("a")
            till(self, vo, when(vo, "the power", "停电") - 0.1)
            self.play(m.animate.set_opacity(0.22), run_time=0.5)
        self.wait(1.2)
        self.sweep()
        with self.voiceover("It was the end of July. <bookmark mark='a'/>The hurricane season was already open.") as vo:
            a = T("hurricane season", "飓风季节", 64, bold=True).move_to([0, 1.4, 0])
            months = VGroup(*[VGroup(Rectangle(width=1.7, height=0.9, fill_color=RED if 0 else "#26313E", fill_opacity=1, stroke_color="#5D6B7C", stroke_width=2), T(e, z, 32, INK, bold=True)) for e, z in (("June", "6月"), ("July", "7月"), ("Aug", "8月"), ("Sept", "9月"), ("Oct", "10月"), ("Nov", "11月"))]).arrange(RIGHT, buff=0.12).move_to([0, -0.5, 0])
            for q in months:
                q[1].move_to(q[0])
            self.play(FadeIn(months), run_time=0.5)
            now = Polygon([-0.16, 0, 0], [0.16, 0, 0], [0, 0.28, 0], fill_color=AMBER, fill_opacity=1, stroke_width=0).next_to(months[1], DOWN, buff=0.12).align_to(months[1], RIGHT)
            self.play(FadeIn(now), run_time=0.3)
            vo.wait_until("a")
            self.play(FadeIn(a), *[q[0].animate.set_fill(c, 1) for q, c in zip(months, ("#5B2A2A", "#5B2A2A", "#8E2F2B", "#C0392B", "#8E2F2B", "#5B2A2A"))], run_time=0.7)
        self.wait(1.4)
        self.mark("music:none")
        self.sweep()
        self.wait(0.5)
