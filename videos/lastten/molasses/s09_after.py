from videos.lastten.molasses.common import *


class After(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("8", "Under the grass", "草地下面")
        self.mark("music:seams")
        s = A.sheet(8.8, 5.8).move_to([-1.9, 0.1, 0])
        s.add(A.stamp(1.9).move_to(s.get_center() + np.array([2.95, -1.6, 0])))
        with self.voiceover("After the flood, Boston's building department changed its rule. A stamp was no longer enough. "
                            "<bookmark mark='a'/>Somebody had to work out the strength of the thing, sign the figures, and hand them in.") as vo:
            self.play(FadeIn(s), run_time=0.6)
            vo.wait_until("a")
            p = VGroup(Rectangle(width=3.3, height=4.3, fill_color="#F3EDDD", fill_opacity=1, stroke_color="#7A7563", stroke_width=2),
                       *[D.figures(x, 24).move_to([0, 1.55 - 0.52 * i, 0]) for i, x in enumerate(("90 × 48.8", "× 90 ÷ 2", "= 198,000", "÷ (12 × ½)", "= 33,000"))]).move_to([4.55, 0.1, 0])
            sig = D.smooth_path([(-1.0, 0), (-0.8, 0.32), (-0.62, -0.10), (-0.42, 0.25), (-0.22, -0.06), (0.02, 0.18), (0.2, -0.08), (0.45, 0.12), (1.0, 0.02)]).set_fill(opacity=0).set_stroke("#27324A", 5).move_to([4.55, -1.45, 0])
            self.play(FadeIn(p[0], shift=LEFT * 0.2), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(x) for x in p[1:]], lag_ratio=0.35), run_time=1.6)
            till(self, vo, when(vo, "sign the", "签") - 0.1)
            self.mark("hit:pencil")
            self.play(Create(sig), run_time=0.8)
        self.wait(1.1)
        self.sweep(run_time=0.5)
        with self.voiceover("An engineers' journal wrote that the disaster had nothing to teach them. <bookmark mark='a'/>“Engineers know thoroughly well how to build tanks.” "
                            "<bookmark mark='b'/>So they did. But in three years, not one had been sent to look at this one.") as vo:
            q = VGroup(lines(("“Engineers know thoroughly well", "“工程师完全知道，"), ("how to build tanks.”", "罐子该怎么造。”"), size=52, buff=0.24, bold=True), T("Engineering News-Record, 1919", "《工程新闻记录》，1919年", 28, SOFT)).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
            src = q[1].copy().scale(1.5).move_to(ORIGIN)            # the journal first, then what it said
            self.play(FadeIn(src), run_time=0.5)
            till(self, vo, vo.mark_time("a") - 0.3)
            self.play(src.animate.become(q[1]), FadeIn(q[0]), run_time=0.7)
        self.wait(1.5)
        self.mark("music:none")

        self.film(shots.ballfield, dissolve=1.2)
        self.sweep(run_time=0.6)
        self.mark("field:on")
        self.wait(1.0)
        with self.voiceover("Today there is a ball field here.") as vo:
            pass
        self.wait(max(0.3, 6.6 - self.film_time()))
        with self.voiceover("In twenty nineteen, radar found the base of the tank, still there, less than two feet under the grass. <bookmark mark='a'/>In nineteen nineteen the engineers had looked it over, and found not a crack in it. "
                            "<bookmark mark='b'/>The foundation was the one part that an engineer had laid out.") as vo:
            pass
        self.wait(4.2)
        self.mark("field:off")
        self.film(None, dissolve=1.6)
        self.wait(0.9)
        self.mark("music:grass")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 44, AMBER, bold=True)
        ttl = T("THE MOLASSES FLOOD", "糖蜜洪水", 80, bold=True)
        src = lines(("From Engineering News-Record (February and May 1919), the Boston papers", "依据《工程新闻记录》（1919年2月、5月）、1919年1月的波士顿报纸、"),
                    ("of January 1919, Hugh Ogden's report (1925) and Stephen Puleo's Dark Tide,", "休·奥格登的报告（1925年）和斯蒂芬·普莱奥的《黑潮》，均经已发表的文字转引。"),
                    ("as published and quoted. The pictures and the calculated flow are reconstructions.", "动态画面和流动计算均为复原。"), size=21, color=SOFT, buff=0.12)
        nxt = T("Next: The Tower at Citicorp Center", "下一集：花旗中心大厦", 32, INK, bold=True)
        g = VGroup(name, ttl, src, nxt).arrange(DOWN, buff=0.45)
        self.play(FadeIn(g[:2]), run_time=1.0)
        self.play(FadeIn(src), FadeIn(nxt), run_time=0.8)
        self.wait(6.5)
        self.play(FadeOut(g), run_time=1.0)
        self.wait(0.3)
