from videos.lastten.apollo13.common import *


class Stir(StoryScene):
    def construct(self):
        self.chapter("4", "Stir the tanks", "搅一搅贮箱", shot=shots.passing_by)
        self.mark("hum:on")
        with self.voiceover("For two days it was as smooth a flight as there had ever been. <bookmark mark='a'/>“The spacecraft's in real good shape,” Houston told them. “We're bored to tears down here.”") as vo:
            till(self, vo, when(vo, "bored", "无聊") - 0.15)
            said(self, "“We're bored to tears down here.”", "“我们这儿都快无聊哭了。”")
        self.wait(1.0)
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.7)
        with self.voiceover("The fans had been switched on six times by then, and all had been well. <bookmark mark='a'/>Now Jack Swigert reached out, and switched them on for the seventh.") as vo:
            d = VGroup(*[VGroup(D.rrect(1.35, 2.3, 0.14, "#1B2230", "#46536A", 3), T(str(k + 1), None, 30, SOFT, bold=True).move_to([0, -0.85, 0])) for k in range(7)]).arrange(RIGHT, buff=0.3).move_to([0, 0.2, 0])
            on = lambda m, c: VGroup(RoundedRectangle(corner_radius=0.1, width=0.36, height=0.85, fill_color=c, fill_opacity=1, stroke_width=0).move_to(m.get_center() + UP * 0.45), Circle(0.16).set_fill("#0B0F16", 1).set_stroke("#7C8896", 3).move_to(m.get_center() + UP * 0.05))
            off = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.1, width=0.36, height=0.85, fill_color="#6B7787", fill_opacity=1, stroke_width=0).move_to(m.get_center() + DOWN * 0.28), Circle(0.16).set_fill("#0B0F16", 1).set_stroke("#7C8896", 3).move_to(m.get_center() + UP * 0.05)) for m in d])
            self.play(FadeIn(d), FadeIn(off), run_time=0.5)
            for k in range(6):
                g = on(d[k], GREEN)
                self.play(FadeIn(g), FadeOut(off[k]), run_time=0.28)
            vo.wait_until("a")
            till(self, vo, when(vo, "switched them on", "打开了第七次") - 0.1)
            self.mark("hit:switch")
            self.play(FadeIn(on(d[6], RED)), FadeOut(off[6]), run_time=0.2)
        self.mark("hum:off")
        self.mark("music:fuse")
        self.wait(0.8)
        self.sweep(run_time=0.4)
        spin, char, fire = ValueTracker(0.0), ValueTracker(0.85), ValueTracker(0.0)
        base = A.tank(1.0, 0.0, 0.85, crooked=1.0)
        path = D.smooth_path([(0.29, 1.95), (0.31, 1.75), (0.84, 1.2), (0.86, 0.2), (0.84, -0.9)])
        k = [0]
        at = np.array([-2.6, -0.3, 0]) - base.get_center()

        def flame():
            f = fire.get_value()
            k[0] += 1
            rng = np.random.default_rng(k[0] // 3)
            p = path.point_from_proportion(max(0.0, 0.72 - 0.70 * f)) + at
            g = VGroup()
            if f <= 0:
                return g
            r = 0.12 + 0.30 * f
            for q in range(6):
                g.add(Circle(r * (0.7 + 0.5 * q)).set_fill("#FF8A3C", 0.10).set_stroke(width=0).move_to(p))
            for q in range(9):
                g.add(Circle(r * rng.uniform(0.25, 0.7)).set_fill(["#FFD27A", "#FF9A4A", "#FFF3D0"][q % 3], 0.7).set_stroke(width=0).move_to(p + r * np.array([*rng.normal(0, 0.55, 2), 0])))
            return g
        clk, run = [0.0], [False]
        with self.voiceover("Somewhere in the tank, two bare wires touched. <bookmark mark='a'/>A spark. "
                            "<bookmark mark='b'/>And a small fire began to creep along what was left of the covering, without a sound, <bookmark mark='c'/>in the best place for a fire that there could be.") as vo:
            tk = always_redraw(lambda: A.tank(1.0, 0.25 * fire.get_value(), 0.85, spin.get_value(), 1.0).move_to([-2.6, -0.3, 0]))
            spin.add_updater(lambda m, dt: m.increment_value(9 * dt))
            self.add(spin)
            self.play(FadeIn(tk), run_time=0.5)
            tk.add_updater(lambda m: None)
            fl = always_redraw(flame)
            self.add(fl)
            vo.wait_until("a")
            self.mark("hit:spark")
            fire.set_value(0.01)
            vo.wait_until("b")
            n = always_redraw(lambda: T(f"{int(min(93, clk[0]))}", None, 130, AMBER, bold=True).move_to([3.4, 0.6, 0]))
            u = T("seconds", "秒", 46, SOFT).move_to([3.4, -0.65, 0])
            left = [1.0]
            n.add_updater(lambda m, dt: clk.__setitem__(0, clk[0] + dt * 4.4), index=0)
            self.play(FadeIn(n), FadeIn(u), run_time=0.4)
            self.play(fire.animate(rate_func=linear).set_value(0.42), run_time=max(1.0, vo.duration - vo.elapsed()))
        self.wait(0.5)
        with self.voiceover("The pressure climbed. There was an alarm for that. <bookmark mark='a'/>But an older warning, of something harmless, was already lit, and it kept the new one from ringing.") as vo:
            pr = T("pressure ↑", "压力上升", 54, RED, bold=True).move_to([3.4, -1.95, 0])
            self.play(FadeIn(pr), fire.animate(rate_func=linear).set_value(0.55), run_time=1.6)
            vo.wait_until("a")
            al = T("alarm: silent", "警报：没有响", 44, BLUE, bold=True).move_to([3.4, -2.85, 0])
            self.play(FadeIn(al), fire.animate(rate_func=linear).set_value(0.62), run_time=0.8)
            self.play(fire.animate(rate_func=linear).set_value(0.98), run_time=max(1.0, vo.duration - vo.elapsed()))
        till_ = (93 - clk[0]) / 4.4
        if till_ > 0:
            self.wait(till_)
        self.mark("music:none")
        self.film(shots.bang, dissolve=0.15, start=1.75, at=2.0)
        self.sweep(run_time=0.12)
        self.mark("hit:bang")
        self.wait(4.6)
        with self.voiceover("Ninety-three seconds after the switch, the tank let go. <bookmark mark='a'/>And it took the whole side of the ship with it.") as vo:
            pass
        self.wait(2.6)
        self.film(None, dissolve=1.0)
        self.wait(0.8)
