from videos.lastten.gimli.common import *


def crossing(a, b, ra, rb):
    """The point ra from a and rb from b (nautical miles, a flat map), on the east side."""
    k = np.cos(np.radians(50.3)) * 60
    p, q = np.array([a[1] * k, a[0] * 60]), np.array([b[1] * k, b[0] * 60])
    d = np.linalg.norm(q - p)
    x = (ra * ra - rb * rb + d * d) / (2 * d)
    e = (q - p) / d
    return p + x * e + np.sqrt(ra * ra - x * x) * np.array([e[1], -e[0]]), k


class Glide(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("5", "Sixty-five miles", "六十五海里", shots.descending)
        self.mark("music:glide")
        self.mark("wind:on")
        self.slate("35,000 feet", "高度10,700米", "No engines. 65 miles to Winnipeg.", "没有动力，离温尼伯65海里", hold=5)
        self.wait(1.0)
        with self.voiceover("Back in the air, with no engines. How far can it go? There is no page in the handbook about both engines stopping."):
            pass

        self.film(None, dissolve=0.7)
        ch = D.Chart(centre=(-96.05, 50.42), u=0.0455)
        spot, k = crossing(C.WINNIPEG, C.GIMLI, C.TO_WINNIPEG, C.TO_GIMLI)
        lon, lat = spot[0] / k, spot[1] / 60
        start = ch(lon, lat)
        wpg, gim = D.place(ch, C.WINNIPEG, "Winnipeg", "温尼伯", side=LEFT, size=32), D.place(ch, C.GIMLI, "Gimli", "吉姆利", side=LEFT, size=32)
        lk = VGroup(D.solid(Rectangle(width=20, height=12), "#1D2A33"), D.lake(ch), T("Lake Winnipeg", "温尼伯湖", 24, "#8FC0E8").move_to(ch(-97.1, 51.35)).rotate(-1.05))
        reach = C.reach_nm(C.START_FT)
        ring = Circle(reach * ch.u, color=AMBER, stroke_width=5, fill_color=AMBER, fill_opacity=0.10).move_to(start)
        craft = D.topview(0.62).rotate(np.arctan2(*(wpg.dot.get_center() - start)[1::-1]) - PI / 2).move_to(start)
        note = T("map reconstructed from the report's distances", "地图按调查报告中的距离复原", 20, FAINT).to_corner(DR, buff=0.5)
        line = DashedLine(start, wpg.dot.get_center(), color=SOFT, stroke_width=3, dash_length=0.12)
        dist = T("65 miles", "65海里", 32, INK, bold=True).move_to((start + wpg.dot.get_center()) / 2 + DOWN * 0.42 + RIGHT * 0.45)
        r_lab = T("reach: about 70 miles", "能滑翔约70海里", 32, AMBER, bold=True).move_to(start + DOWN * (reach * ch.u - 1.05) + RIGHT * 0.35)
        with self.voiceover("We can work it out now. For every kilometre it comes down, it goes about twelve kilometres forward. <bookmark mark='a'/>From here, that is seventy miles, "
                            "in any direction. <bookmark mark='b'/>Winnipeg is sixty-five. On paper it is just enough, with nothing left for the wind, a turn, or a mistake.") as vo:
            self.play(FadeIn(lk), FadeIn(wpg), FadeIn(craft), FadeIn(note), run_time=0.8)
            vo.wait_until("a")
            self.play(GrowFromCenter(ring), run_time=1.1)
            self.play(FadeIn(r_lab), run_time=0.4)
            vo.wait_until("b")
            self.play(Create(line), FadeIn(dist), run_time=0.8)
        mapped = VGroup(lk, wpg, craft, ring, line, note)
        self.play(FadeOut(r_lab), FadeOut(dist), run_time=0.3)
        self.sweep()

        pit = D.cockpit()
        pit.outside = lambda: horizon(self)
        for s in pit.screens:
            s.live.set_opacity(0)
        pit.lit.set_opacity(0.06)
        self.film(shots.through_cloud, start=6.0, dissolve=0.7)
        self.play(FadeIn(pit), run_time=0.6)
        D.unwind(pit)
        self.creep(0.0035)
        speed = T("220 knots", "220节", 40, AMBER, bold=True)
        speed = VGroup(D.rrect(speed.width + 0.6, 0.85, 0.12, D.GROUND_, AMBER, 2.5, 0.9), speed.copy().move_to(ORIGIN)).move_to([3.3, 1.7, 0])
        with self.voiceover("Pearson has to choose a speed. <bookmark mark='a'/>There is no figure for that either, so he takes his best guess: two hundred and twenty knots. "
                            "<bookmark mark='b'/>The little compass is hard to read, so he steers by the tops of the clouds. "
                            "<bookmark mark='c'/>There is one piece of luck. In his spare time, Pearson flies gliders.") as vo:
            vo.wait_until("a")
            dl = pit.standby[1]
            self.play(FadeIn(speed, shift=UP * 0.2), Rotate(dl.needle, -0.7, about_point=dl.hub.get_center()), run_time=1.0)
            vo.wait_until("b")
            ring = D.rrect(1.3, 0.8, 0.16, D.GROUND_, AMBER, 5, 0).move_to(pit.standby[3][1])
            self.play(Create(ring), run_time=0.5)
        self.film(None, dissolve=0.7)
        self.sweep()

        ox, oy, L, H = -4.9, -2.35, 9.6, 4.6
        axes = VGroup(Line([ox, oy, 0], [ox + L, oy, 0], color=SOFT, stroke_width=4), Line([ox, oy, 0], [ox, oy + H, 0], color=SOFT, stroke_width=4))
        names = VGroup(T("height", "高度", 28, SOFT).next_to(axes[1], UP, buff=0.15), T("miles flown", "已飞的距离", 28, SOFT).move_to([ox + 1.2, oy - 0.42, 0]),
                       T("(schematic)", "（示意图）", 20, FAINT).to_corner(DR, buff=0.5))
        strip = VGroup(Rectangle(width=1.0, height=0.13, fill_color="#8A93A3", fill_opacity=1, stroke_width=0).move_to([ox + L - 0.5, oy, 0]),
                       T("Winnipeg", "温尼伯", 32, INK, bold=True).move_to([ox + L - 0.5, oy - 0.42, 0]))
        pts = [np.array([ox + 0.15 + 1.28 * i, oy + H - 0.35 - 0.72 * i - 0.018 * i * i, 0]) for i in range(5)]
        slope = (pts[4] - pts[3])
        foot = pts[4] + slope * ((oy - pts[4][1]) / slope[1])
        trend = DashedLine(pts[4], foot, color=RED, stroke_width=5, dash_length=0.14)
        cross = VGroup(Line(UL * 0.16, DR * 0.16, color=RED, stroke_width=7), Line(UR * 0.16, DL * 0.16, color=RED, stroke_width=7)).move_to(foot)
        man = D.person("pilot", 2, 2.5, -1).move_to([5.2, 1.7, 0])
        man_n = T("Maurice Quintal", "莫里斯·昆塔尔", 24, SOFT).next_to(man, DOWN, buff=0.12)
        with self.voiceover("Nothing on the panel says how fast they are coming down. So Quintal makes his own instrument. <bookmark mark='a'/>He asks the controllers in Winnipeg how far away they are, "
                            "and sets it against the height. <bookmark mark='b'/>Then he asks again, and again. <bookmark mark='c'/>The line comes down too soon. "
                            "They are not going to reach Winnipeg.") as vo:
            self.play(Create(axes), FadeIn(names), FadeIn(strip), FadeIn(man), FadeIn(man_n), run_time=0.9)
            vo.wait_until("a")
            dots = VGroup(*[Dot(p, 0.10, color=AMBER) for p in pts])
            self.play(FadeIn(dots[0], scale=2), run_time=0.4)
            vo.wait_until("b")
            for i in range(1, 5):
                self.play(FadeIn(dots[i], scale=2), Create(Line(pts[i - 1], pts[i], color=AMBER, stroke_width=4)), run_time=0.45)
            vo.wait_until("c")
            self.play(Create(trend), run_time=0.9)
            self.play(FadeIn(cross, scale=1.6), run_time=0.3)
        self.sweep()

        # the turn
        near = gim.dot.get_center() + 12 * ch.u * np.array([np.cos(-0.9), np.sin(-0.9), 0])
        bend = (start + near) / 2 + np.array([0.15, -0.42, 0])
        path = VMobject(color=INK, stroke_width=5).set_points_smoothly([start, bend, near])
        prog = ValueTracker(0.0)
        ring2 = always_redraw(lambda: Circle(max(0.05, (reach * (1 - prog.get_value()) + 19 * prog.get_value()) * ch.u), color=AMBER, stroke_width=5, fill_color=AMBER, fill_opacity=0.10)
                              .move_to(path.point_from_proportion(prog.get_value())))

        def heading():
            a = prog.get_value()
            p, q = path.point_from_proportion(max(0, a - 0.01)), path.point_from_proportion(min(1, a + 0.01))
            return np.arctan2(q[1] - p[1], q[0] - p[0])
        plane = always_redraw(lambda: D.topview(0.62).rotate(heading() - PI / 2, about_point=ORIGIN).shift(path.point_from_proportion(prog.get_value())))
        trace = always_redraw(lambda: VMobject(color=INK, stroke_width=4).pointwise_become_partial(path, 0, max(0.001, prog.get_value())))
        self.play(FadeIn(mapped[0]), FadeIn(wpg), FadeIn(note), run_time=0.6)
        self.add(ring2, trace, plane)
        clock = T("8:32 pm", "晚8点32分", 44, AMBER, bold=True).to_corner(UR, buff=0.55)
        twelve = T("12 miles", "12海里", 32, AMBER, bold=True).move_to(near + RIGHT * 2.0 + DOWN * 0.45)
        with self.voiceover("Every minute, the circle they can reach gets smaller. <bookmark mark='a'/>But Quintal knows of another runway. He was once stationed there, in the air force: "
                            "Gimli. <bookmark mark='b'/>At eight thirty-two, twelve miles from it, Pearson turns.") as vo:
            self.play(prog.animate.set_value(0.72), run_time=max(1.5, vo.until("a") - 0.1), rate_func=linear)
            self.play(FadeIn(gim, scale=1.3), Flash(gim.dot, color=AMBER), prog.animate.set_value(0.80), run_time=0.9, rate_func=linear)
            self.play(prog.animate.set_value(1.0), run_time=max(1.0, vo.until("b") - 0.1), rate_func=linear)
            self.play(FadeIn(clock), FadeIn(twelve), Create(Line(near, gim.dot.get_center(), color=AMBER, stroke_width=5)), run_time=0.8)
        self.film(shots.turning, dissolve=0.7)
        self.sweep()
        with self.voiceover("What neither of them knows is that the air force has gone. The far end of that runway is a racing strip now, and it is a race weekend."):
            pass
        self.wait(0.6)
        self.film(None, dissolve=0.8)
        self.wait(0.8)
