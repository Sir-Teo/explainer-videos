from videos.lastten.gimli.common import *


class Warning(StoryScene):
    def construct(self):
        self.film(shots.cruise, start=0, dissolve=0.9)
        self.mark("music:cruise")
        self.mark("engine:on")
        self.slate("Over Red Lake, Ontario", "安大略省 红湖上空", "Shortly after 8 pm · 41,000 feet", "晚8点刚过 · 高度12,500米", hold=6)
        self.wait(1.0)
        with self.voiceover("Half an hour earlier, the same aircraft is more than twelve kilometres up. It is Air Canada Flight one forty-three, from Montreal and "
                            "Ottawa to Edmonton. At the controls are Captain Robert Pearson and First Officer Maurice Quintal. By every figure they have, "
                            "there is plenty of fuel on board."):
            pass

        pit = D.cockpit()
        pit.outside = lambda: horizon(self)
        self.film(shots.through_cloud, dissolve=0.6)
        self.play(FadeIn(pit), run_time=0.7)
        self.wait(0.4)
        page = pit.eicas

        def note(en, zh, row):
            t = T(en, zh, 14 if not ZH else 16, AMBER, bold=True)
            t.scale(min(1.0, 1.12 / t.width))
            return t.move_to(page.get_center() + page.rows[row])
        left, right = note("FUEL PRESS L", "左 燃油压力低", 0), note("FUEL PRESS R", "右 燃油压力低", 1)
        cam = self.camera.frame

        def close(run_time=1.3):
            return cam.animate(run_time=run_time).set(width=5.4).move_to([0, -1.62, 0])
        self.mark("music:alarm")
        self.mark("hit:chime")
        D.flash(pit.caution)
        self.play(FadeIn(left, scale=1.2, run_time=0.4), close())
        self.creep(0.006)
        with self.voiceover("Then a warning. Fuel pressure is low, on the left side. It might only be a pump, but Pearson does not wait to find out. "
                            "<bookmark mark='w'/>He turns for Winnipeg, a hundred and twenty miles away, and starts down. "
                            "<bookmark mark='r'/>Seconds later there is a second warning, on the right.") as vo:
            self.play(Indicate(left, color=AMBER, scale_factor=1.05), run_time=1.0)
            vo.wait_until("w")
            pit.caution.clear_updaters()
            pit.caution.set_fill("#33260C")
            self.film(shots.through_cloud, start=self.film_time(), dissolve=1.5, bank=-16.0)
            self.play(cam.animate.set(width=config.frame_width).move_to(ORIGIN), run_time=1.6)
            vo.wait_until("r")
            self.mark("hit:chime")
            D.flash(pit.caution)
            self.play(FadeIn(right, scale=1.2, run_time=0.4), close(1.2))
            self.creep(0.006)

        def run_down(k):
            page.needles[k].set_color(RED)
            for n in page.needles[k]:
                n.clear_updaters()
            return [*[Rotate(n, PI * 0.72, about_point=n.hub.get_center(), run_time=2.4, rate_func=rate_functions.ease_out_cubic) for n in page.needles[k]],
                    page.figures[k].animate(run_time=1.2).set_opacity(0.2),
                    *[b.animate(run_time=2.4).stretch_to_fit_width(0.03).align_to(b, LEFT) for b in pit.lower.bars[k]], pit.lower.figures[k].animate(run_time=1.2).set_opacity(0.2)]
        with self.voiceover("Within minutes, <bookmark mark='a'/>the left engine stops. They start to plan a landing on the other one. "
                            "<bookmark mark='b'/>Then the cockpit makes a sound that neither of them can remember hearing before.") as vo:
            vo.wait_until("a")
            self.mark("engine:one")
            self.play(*run_down(0))
            vo.wait_until("b")
        self.mark("music:none")
        self.mark("hit:bong")
        self.wait(0.9)
        with self.voiceover("It means: all engines out."):
            self.mark("engine:off")
            self.play(*run_down(1))
        self.wait(1.2)

        self.mark("wind:on")
        self._creep = 0.0
        self.play(cam.animate.set(width=config.frame_width).move_to(ORIGIN), run_time=1.2)
        self.creep(0.0035)
        with self.voiceover("Nearly everything a pilot looks at here is drawn on electronic screens, and the electricity for them comes from the engines. "
                            "<bookmark mark='a'/>So the screens go too. <bookmark mark='b'/>What is left is a compass, <bookmark mark='c'/>an artificial horizon, "
                            "<bookmark mark='d'/>an airspeed dial, <bookmark mark='e'/>and an altimeter.") as vo:
            vo.wait_until("a")
            pit.caution.clear_updaters()
            self.play(FadeOut(left), FadeOut(right), pit.caution.animate.set_fill("#33260C"), pit.lit.animate.set_opacity(0.06), run_time=0.12)
            for s in pit.screens:
                self.mark("hit:dark")
                self.play(s.live.animate.set_opacity(0), run_time=0.12)
            rings = VGroup()
            D.unwind(pit)
            for m, k in (("b", 3), ("c", 0), ("d", 1), ("e", 2)):
                vo.wait_until(m)
                i = pit.standby[k]
                ring = (D.rrect(i.width + 0.25, 0.75, 0.16, D.GROUND_, AMBER, 5, 0) if k == 3 else Circle(i.width * 0.60, color=AMBER, stroke_width=5)).move_to(i.get_center() if k < 3 else i[1])
                rings.add(ring)
                self.play(Create(ring), run_time=0.45)
        self.play(FadeOut(rings), run_time=0.4)
        self.film(shots.gliding, dissolve=0.9)
        self.mark("music:glide")
        self.play(FadeOut(pit), run_time=0.7)
        with self.voiceover("It is a glider now. It is at thirty-five thousand feet, Winnipeg is sixty-five miles away, and nothing in their training has covered this. "
                            "<bookmark mark='a'/>To see how they got here, you have to go back one day, to a piece of yellow tape.") as vo:
            vo.wait_until("a")
            self.dim(0.55, 3.0)
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.9)
        self.mark("wind:off")
        self.wait(0.2)
