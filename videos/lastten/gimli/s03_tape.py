from videos.lastten.gimli.common import *


class Tape(StoryScene):
    def construct(self):
        self.mark("music:night")
        self.chapter("1", "A piece of yellow tape", "一条黄色胶带", shots.edmonton)
        self.slate("Edmonton, Alberta", "阿尔伯塔省 埃德蒙顿", "The night before", "前一天夜里", hold=5)
        self.wait(0.8)
        with self.voiceover("Edmonton, the night before. During a routine check, a technician called Conrad Yaremko finds all three fuel gauges blank."):
            pass

        self.hush(0.42)
        g = D.fuel_gauges(scale=0.78).move_to([-3.0, 1.75, 0])
        g.digits.set_opacity(0)
        g.scale(1.45).move_to([0, 0.2, 0])
        box = D.processor(0.98).move_to([-3.0, -1.75, 0])
        wire = Line(box.get_top(), [-3.0, 1.75 - 2.9 * 0.39, 0], color=D.EDGE, stroke_width=8)
        panel = D.breaker_panel(2, 3, 0.32, (0, 1)).move_to([3.9, 0.1, 0])
        head = T("breakers, on the cockpit ceiling", "断路器，在驾驶舱顶上", 26, SOFT).next_to(panel, UP, buff=0.25)
        c1, c2 = box.channels
        self.play(FadeIn(g, shift=UP * 0.2), run_time=0.7)
        with self.voiceover("Behind the gauges is a small computer <bookmark mark='a'/>with two channels, so that if one fails, the other can do the work. "
                            "<bookmark mark='b'/>But here the second channel is faulty, and while it is switched on, the gauges stay dark.") as vo:
            vo.wait_until("a")
            self.play(g.animate.scale(1 / 1.45).move_to([-3.0, 1.75, 0]), run_time=0.6)
            self.play(Create(wire), FadeIn(box, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("b")
            self.play(c2.lamp.animate.set_color(RED), c2.body.animate.set_stroke(RED, 3), c1.lamp.animate.set_color(FAINT), run_time=0.6)
            self.play(Indicate(g.glass, color=RED, scale_factor=1.02), run_time=1.0)
        one = panel.one
        with self.voiceover("Yaremko has seen this before, and he knows a way round it. <bookmark mark='a'/>He pulls out the breaker that feeds channel two. "
                            "<bookmark mark='b'/>Channel one takes over, and the gauges light up.") as vo:
            self.play(FadeIn(panel, shift=LEFT * 0.3), FadeIn(head), run_time=0.8)
            vo.wait_until("a")
            self.play(one.cap.animate.shift(D.out_shift(one)), run_time=0.35)
            self.mark("hit:click")
            self.play(c2.lamp.animate.set_color(FAINT), c2.body.animate.set_stroke(D.EDGE, 1.5), run_time=0.4)
            vo.wait_until("b")
            self.play(c1.lamp.animate.set_color(GREEN), run_time=0.3)
            self.play(g.digits.animate.set_opacity(1), wire.animate.set_color(GREEN), run_time=0.4)
        t1 = D.tape("INOPERATIVE", "不工作", 1.9, 0.38, 0.05, 20).next_to(one.base, DOWN, buff=0.02)
        t2 = D.tape("SEE LOG BOOK", "见飞行日志", 2.5, 0.40, -0.03, 20).move_to(g.get_top() + UP * 0.24)
        with self.voiceover("Then he marks it, as he should. <bookmark mark='a'/>Yellow tape on the breaker. <bookmark mark='b'/>Yellow tape above the gauges. "
                            "And a note in the log book.") as vo:
            vo.wait_until("a")
            self.mark("hit:tape")
            self.play(FadeIn(t1, scale=1.35), run_time=0.45)
            vo.wait_until("b")
            self.mark("hit:tape")
            self.play(FadeIn(t2, scale=1.35), run_time=0.45)
        self.film(None, dissolve=0.8)
        self.sweep()

        ch = D.Chart(centre=(-91.0, 50.2), u=0.0069)
        towns = {n: D.place(ch, at, en, zh, side=side, size=28) for n, at, en, zh, side in (
            ("e", (53.31, -113.58), "Edmonton", "埃德蒙顿", UR), ("o", (45.32, -75.67), "Ottawa", "渥太华", DL), ("m", (45.47, -73.74), "Montreal", "蒙特利尔", UP))}
        towns["m"].name.shift(UP * 0.30)
        lk = VGroup(D.land(ch), D.lake(ch), T("map: Natural Earth", "底图：Natural Earth", 17, FAINT).to_corner(DL, buff=0.45))
        legs = [ArcBetweenPoints(towns[a].dot.get_center(), towns[b].dot.get_center(), angle=-0.35 if a == "e" else -0.7, color=GREEN, stroke_width=5) for a, b in (("e", "o"), ("o", "m"))]
        craft = VGroup()
        ok = D.fuel_gauges(scale=0.45).move_to([-3.6, -2.35, 0])
        with self.voiceover("Air Canada keeps one spare of that computer for all its new Boeings, and it is not available. "
                            "<bookmark mark='a'/>So the next morning the aircraft flies as it is, to Ottawa and on to Montreal. "
                            "<bookmark mark='b'/>The tape stays on, the breaker stays out, and the gauges work all the way.") as vo:
            self.play(FadeIn(lk), LaggedStart(*[FadeIn(t) for t in towns.values()], lag_ratio=0.2), run_time=1.0)
            vo.wait_until("a")
            path = VMobject().append_points(legs[0].points).append_points(legs[1].points)

            def follow(m, k):
                p, q = path.point_from_proportion(min(1, k)), path.point_from_proportion(min(1, k + 0.004) if k < 0.99 else 1)
                r = path.point_from_proportion(max(0, k - 0.004))
                d = q - r
                m.become(D.topview(0.95).rotate(np.arctan2(d[1], d[0]) - PI / 2, about_point=ORIGIN).shift(p))
            path.set_stroke(GREEN, 5)
            follow(craft, 0)
            self.add(path, craft)
            self.play(Create(path), UpdateFromAlphaFunc(craft, follow), run_time=max(2.0, vo.until("b") - 0.2), rate_func=smooth)
            self.play(FadeIn(ok, shift=UP * 0.2), run_time=0.6)
        self.wait(0.5)
        self.sweep()
