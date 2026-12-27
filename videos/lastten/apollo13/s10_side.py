from videos.lastten.apollo13.common import *


class OneSide(StoryScene):
    def construct(self):
        self.chapter("9", "One whole side", "整整一面", shot=shots.nearing)
        with self.voiceover("Friday the seventeenth of April. The Earth was growing in the window. <bookmark mark='a'/>First of all, they let the silver drum go. <bookmark mark='b'/>And as it drifted away, they saw it, for the first time.") as vo:
            vo.wait_until("b")
            self.film(shots.drifting, dissolve=1.0)
        self.wait(2.4)
        self.mark("music:side")
        with self.voiceover("“There's one whole side of that spacecraft missing,” said Lovell. <bookmark mark='a'/>“It's really a mess,” said Haise.") as vo:
            said(self, "“There's one whole side of that spacecraft missing.”", "“飞船有整整一面，都没了。”", RED, 38 if not ZH else 44)
        self.wait(2.2)
        self.sweep(run_time=0.4)
        self.film(shots.seam, dissolve=1.0)
        with self.voiceover("And the shield that had to carry them down through the fire of the air had been sitting right against it. <bookmark mark='a'/>If it was cracked, there was nothing that anybody could do.") as vo:
            pass
        self.wait(1.2)
        self.film(None, dissolve=0.8)
        with self.voiceover("Then Odyssey had to be woken, cold and dark, on the small batteries meant for its last few minutes. <bookmark mark='a'/>To write the list of switches usually took three months. This one had been written in three days. "
                            "<bookmark mark='b'/>And there was water on every panel, and behind them too.") as vo:
            on = ValueTracker(0)
            lp = always_redraw(lambda: A.lamps(int(round(on.get_value())), 48, GREEN, 0.86, 12).move_to([0, 0.9, 0]))
            self.play(FadeIn(lp), run_time=0.5)
            vo.wait_until("a")
            a = T("3 months", "3个月", 58, SOFT, bold=True).move_to([-2.6, -2.5, 0])
            self.play(FadeIn(a), run_time=0.4)
            till(self, vo, when(vo, "This one", "这一份") - 0.1)
            b = T("3 days", "3天", 74, AMBER, bold=True).move_to([2.6, -2.5, 0])
            self.play(Create(Line(a.get_left() + LEFT * 0.15, a.get_right() + RIGHT * 0.15, color=RED, stroke_width=8)), FadeIn(b), run_time=0.4)
            vo.wait_until("b")
            rng = np.random.default_rng(4)
            wet = VGroup(*[Circle(rng.uniform(0.05, 0.13)).set_fill("#A9DBFF", 0.55).set_stroke("#E8F6FF", 2, 0.8).move_to([rng.uniform(-5.6, 5.6), rng.uniform(-0.9, 2.7), 0]) for _ in range(60)])
            self.play(LaggedStart(*[FadeIn(q) for q in wet], lag_ratio=0.02), run_time=1.2)
        self.wait(0.9)
        self.mark("music:wake")
        with self.voiceover("They switched it on. <bookmark mark='a'/>Nothing sparked. One after another, the lamps came up.") as vo:
            vo.wait_until("a")
            self.play(on.animate(rate_func=linear).set_value(48), run_time=max(2.0, vo.duration - vo.elapsed() + 0.6))
        self.wait(1.4)
        self.sweep()
        self.film(shots.farewell, dissolve=1.1)
        self.wait(0.8)
        with self.voiceover("Last of all, the lifeboat had to go. It had no shield against the heat. <bookmark mark='a'/>It had kept them alive for three days and a half. <bookmark mark='b'/>“Farewell, Aquarius,” said Houston, “and we thank you.”") as vo:
            vo.wait_until("b")
            said(self, "“Farewell, Aquarius, and we thank you.”", "“再见，宝瓶座，谢谢你。”")
        self.wait(3.4)
        self.mark("music:none")
        self.sweep(run_time=0.5)
