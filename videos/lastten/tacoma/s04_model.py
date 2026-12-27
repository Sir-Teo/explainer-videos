from videos.lastten.tacoma.common import *


class Model(StoryScene):
    def construct(self):
        self.chapter("3", "The model", "模型", shot=shots.evening)
        self.mark("music:model")
        t, up, turn = [0.0], ValueTracker(0.0), ValueTracker(0.0)

        def draw():
            return A.model(up.get_value() * np.sin(2 * PI * 0.5 * t[0]), turn.get_value() * np.sin(2 * PI * 0.28 * t[0]), 12.6, 5).move_to([0, 0.35, 0])
        with self.voiceover("So the state asked a professor at the University of Washington to find a cure. His name was Bert Farquharson. "
                            "<bookmark mark='a'/>He and his students built the whole bridge again, two hundred times smaller, <bookmark mark='b'/>and made it move.") as vo:
            nm = VGroup(T("Bert Farquharson", "伯特·法夸尔森", 74, bold=True), T("professor of engineering, Seattle", "工程学教授，西雅图", 38, SOFT)).arrange(DOWN, buff=0.28)
            till(self, vo, when(vo, "His name", "他叫") - 0.1)
            self.hush(0.22)
            self.play(FadeIn(nm, shift=UP * 0.12), run_time=0.5)
            vo.wait_until("a")
            self.film(None, dissolve=0.7)
            m = always_redraw(draw)
            self.play(FadeOut(nm, shift=UP * 0.2), FadeIn(m), run_time=0.7)
            m.add_updater(lambda _, dt: t.__setitem__(0, t[0] + dt), index=0)
            size = Line([-6.2, -2.35, 0], [6.2, -2.35, 0], color=SOFT, stroke_width=3)
            ends = VGroup(*[Line([x, -2.5, 0], [x, -2.2, 0], color=SOFT, stroke_width=3) for x in (-6.2, 6.2)])
            n = T("54 feet", "16米多长", 40, INK, bold=True).move_to([0, -2.85, 0])
            self.play(Create(size), FadeIn(ends), FadeIn(n), run_time=0.6)
            vo.wait_until("b")
            self.play(up.animate.set_value(1.0), run_time=1.2)
        self.wait(1.4)
        with self.voiceover("It did what the real bridge did. It rose and fell. <bookmark mark='a'/>But now and then, it did something else. <bookmark mark='b'/>It twisted.") as vo:
            vo.wait_until("a")
            self.play(up.animate.set_value(0.0), run_time=max(0.8, vo.mark_time("b") - vo.elapsed() - 0.1))
            vo.wait_until("b")
            self.play(turn.animate.set_value(0.95), run_time=1.6)
        self.mark("hit:low")   # after the words: on the loudest of them the mix goes over its ceiling
        self.wait(2.0)
        with self.voiceover("The real bridge had never done that. “We watched it,” he said afterwards, <bookmark mark='a'/>“and we said that if that sort of motion ever occurred on the real bridge, <bookmark mark='b'/>it would be the end of the bridge.”") as vo:
            vo.wait_until("a")
            self.play(FadeOut(VGroup(size, ends, n)), run_time=0.4)
            vo.wait_until("b")
            q = T("“…it would be the end of the bridge.”", "“……那座桥就完了。”", 46, RED, bold=True).move_to([0, -2.7, 0])
            self.play(FadeIn(q), run_time=0.5)
        self.wait(2.0)
        self.sweep()

        with self.voiceover("At the beginning of November, he had his answer. The flat steel sides were the trouble: the wind ran into them, and tumbled. "
                            "<bookmark mark='a'/>Give the bridge a curved nose, and the wind would slip past.") as vo:
            s = A.section("plate", 5.6).move_to([0.6, 0.3, 0])
            self.play(FadeIn(s), run_time=0.5)

            def stream(y, curl):
                x = np.linspace(-6.9, 6.9, 90)
                if curl:
                    e = np.where(x < -2.3, 0, np.minimum(1, (x + 2.3) / 1.2))
                    yy = np.sign(y) * (abs(y) + 0.75 * np.exp(-abs(y)) * e) + 0.30 * np.exp(-0.5 * abs(y)) * e * np.sin(3.1 * x + 2 * y)
                else:
                    yy = np.sign(y) * (abs(y) + 0.62 * np.exp(-0.9 * abs(y)) * np.exp(-((x + 0.2) / 4.2) ** 4))
                return VMobject(stroke_color=BLUE, stroke_width=4, stroke_opacity=0.8).set_points_smoothly([[a, 0.3 + b, 0] for a, b in zip(x, yy)])
            ys = [k * 0.42 for k in (-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6)]
            rough, fair = VGroup(*[stream(y, True) for y in ys]), VGroup(*[stream(y, False) for y in ys])
            till(self, vo, when(vo, "The flat", "问题出在") - 0.1)
            self.play(LaggedStart(*[Create(q) for q in rough], lag_ratio=0.05), run_time=1.6)
            vo.wait_until("a")
            nose = VGroup(Polygon([0, .85, 0], [-0.75, 0.12, 0], [0, -0.75, 0], fill_color=AMBER, fill_opacity=1, stroke_width=0).round_corners(0.12)).next_to(s, LEFT, buff=-0.04).shift(DOWN * 0.02)
            self.play(FadeIn(nose, shift=RIGHT * 0.4), run_time=0.6)
            self.play(Transform(rough, fair), run_time=1.2)
        self.wait(1.3)
        self.sweep()
        with self.voiceover("On Wednesday the sixth of November, everybody agreed. The work would begin at once. <bookmark mark='a'/>In ten days, there would be enough of it up to make a difference.") as vo:
            cells = VGroup()
            for k in range(11):
                c = RoundedRectangle(corner_radius=0.08, width=1.04, height=1.3, fill_color="#1B2230", fill_opacity=1, stroke_color="#39445A", stroke_width=2).move_to([-5.7 + 1.14 * k, 0, 0])
                cells.add(VGroup(c, T(str(6 + k), None, 44, INK, bold=True).move_to(c)))
            head = T("November 1940", "1940年11月", 44, SOFT).move_to([0, 1.7, 0])
            self.play(FadeIn(head), LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.06), run_time=1.0)
            till(self, vo, when(vo, "sixth", "六号") - 0.1)
            self.play(cells[0][0].animate.set_fill("#2C5A78"), run_time=0.4)
            vo.wait_until("a")
            ok = T("ready", "见效", 36, BLUE, bold=True).next_to(cells[10], DOWN, buff=0.3)
            self.play(cells[10][0].animate.set_fill("#2C5A78"), FadeIn(ok), run_time=0.5)
        self.wait(0.7)
        with self.voiceover("Before the next day's sun was up, the wind had risen.") as vo:
            self.play(cells[1][0].animate.set_fill("#7C211E"), run_time=0.6)
        self.wait(1.4)
        self.mark("music:none")
        self.sweep()
