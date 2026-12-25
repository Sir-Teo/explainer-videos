from videos.lastten.peigneur.common import *


def contour_map() -> VGroup:
    """Texaco's map of the dome as the report describes it: a line for every thousand feet of depth, and nothing above the first."""
    g = VGroup(D.rrect(8.6, 6.0, 0.08, "#E8E3D3", "#B9B19A", 2))
    g.rings = VGroup()
    for k, (a, name) in enumerate(((1.0, "1,000"), (1.45, "2,000"), (1.88, "3,000"), (2.3, "4,000"))):
        pts = [(1.15 * a * (1.45 + 0.12 * np.sin(3 * t + 1)) * np.cos(t), 0.98 * a * (1.18 + 0.10 * np.cos(2 * t)) * np.sin(t)) for t in np.linspace(0, 2 * PI, 25)[:-1]]
        ring = D.smooth_path(pts, closed=True).set_fill(opacity=0).set_stroke("#7A5B34", 5 if k == 0 else 3.5)
        lab = T(name, None, 20, "#7A5B34", bold=True)
        lab.move_to(ring.point_from_proportion(0.13)).add_background_rectangle(color="#E8E3D3", opacity=1, buff=0.05)
        g.rings.add(VGroup(ring, lab))
    g.rings.scale(0.92)
    g.add(g.rings)
    g.inner = g.rings[0][0]
    return g


class Well(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("2", "Well number twenty", "二十号井", shots.dawn, start=1.0)
        self.mark("music:salt")
        self.film(None, dissolve=0.7)
        sec = A.section()
        with self.voiceover("Texaco had a lease to look for oil under the lake. Oil often gathers against the side of a salt dome. <bookmark mark='a'/>So well number twenty would go down beside the salt, "
                            "<bookmark mark='b'/>never closer to it than fifty feet.") as vo:
            self.play(FadeIn(sec), run_time=0.7)
            oil = VGroup(*[D.smooth_path([(-7.2, y - 0.1), (-5.6, y + 0.12), (-4.25, y + 0.55), (-3.88, y + 0.62), (-3.98, y + 0.30), (-5.4, y - 0.10), (-7.2, y - 0.3)], closed=True).set_fill("#0E0B08", 1).set_stroke("#D9A441", 2) for y in (-2.9, -3.7)])
            till(self, vo, when(vo, "Oil often", "石油常常") - 0.1)
            self.play(LaggedStart(*[FadeIn(o, shift=RIGHT * 0.3) for o in oil], lag_ratio=0.4), run_time=1.0)
            vo.wait_until("a")
            x = A.WELL_X - 0.42
            line = DashedLine([x, A.TOP, 0], [x, -4.2, 0], color=BLUE, stroke_width=6, dash_length=0.16)
            self.play(sec.rig.animate.shift(LEFT * 0.42), run_time=0.4)
            self.play(Create(line), run_time=1.4)
            tag = shade(T("the plan", "计划", 30, BLUE, bold=True).move_to([-5.7 if not ZH else -5.75, 1.0, 0]), 0.25, 0.5)
            self.play(FadeIn(tag), run_time=0.3)
            vo.wait_until("b")
            lab = shade(T("50 to 165 feet", "15到50米", 34, INK, bold=True).move_to([-1.5, -2.55, 0]), 0.25, 0.65)
            ar = VGroup(Arrow([-4.75, -2.0, 0], [x + 0.03, -2.0, 0], buff=0, color=INK, stroke_width=5, max_tip_length_to_length_ratio=0.4), Arrow([-2.7, -2.0, 0], [-3.60, -2.0, 0], buff=0, color="#2B313B", stroke_width=5, max_tip_length_to_length_ratio=0.3))
            self.play(FadeIn(ar), FadeIn(lab), run_time=0.5)
        self.wait(1.1)
        self.sweep()

        m = contour_map().move_to([-2.05, 0, 0])
        with self.voiceover("To do that, you have to know where the salt is. Texaco's map of the dome had one line for every thousand feet of depth. <bookmark mark='a'/>Above the first line, "
                            "it said nothing at all.") as vo:
            self.play(FadeIn(m[0]), run_time=0.5)
            self.play(LaggedStart(*[Create(r[0]) for r in reversed(m.rings)], lag_ratio=0.45), run_time=2.6)
            self.play(*[FadeIn(r[1]) for r in m.rings], run_time=0.4)
            vo.wait_until("a")
            blank = m.inner.copy().set_fill(BLUE, 0.22).set_stroke(BLUE, 6)
            q = T("?", None, 110, "#2F7FB0", bold=True).move_to(m.inner)
            self.play(FadeIn(blank), FadeIn(q, scale=1.2), run_time=0.7)
            side = lines(("no information", "1000英尺以上，"), ("above 1,000 feet", "没有资料"), size=33, color=BLUE, bold=True).move_to([4.65, 0.3, 0])
            self.play(FadeIn(side), run_time=0.5)
            self.add(T("redrawn from the report's description", "按调查报告的描述重绘", 20, FAINT).to_corner(DR, buff=0.35))
        self.wait(1.0)
        self.sweep()

        with self.voiceover("The well needed a permit, and the salt company did object. <bookmark mark='a'/>It was worried about silt, in the channel that its barges used.") as vo:
            page = D.paper(5.6, 6.0).move_to([-3.3, 0, 0])
            hd = VGroup(T("PERMIT", "许可申请", 34, "#3A404B", bold=True), T("Lake Peigneur No. 20", "佩尼尔湖20号井", 26, "#3A404B")).arrange(DOWN, buff=0.2).move_to([-3.3, 1.9, 0])
            rows = VGroup(*[Line([-5.4, 0.9 - 0.42 * k, 0], [-1.4 - 0.7 * (k % 3), 0.9 - 0.42 * k, 0], color="#B8B3A4", stroke_width=7) for k in range(6)])
            self.play(FadeIn(page), FadeIn(hd), FadeIn(rows), run_time=0.6)
            till(self, vo, when(vo, "did object", "确实提出") - 0.1)
            st = VGroup(D.rrect(4.2, 0.9, 0.08, "#E8E3D3", "#B4231C", 6, 0), T("1 OBJECTION", "异议：一条", 34, "#B4231C", bold=True)).rotate(0.12).move_to([-3.3, -2.0, 0])
            self.play(FadeIn(st, scale=1.25), run_time=0.35)
            self.mark("hit:stamp")
            vo.wait_until("a")
            water = VGroup(Rectangle(width=6.2, height=2.6, fill_color="#25566F", fill_opacity=1, stroke_width=0).move_to([3.7, -0.55, 0]))
            bed = D.smooth_path([(0.6, -1.1), (1.8, -1.25), (3.2, -1.02), (4.6, -1.2), (6.8, -1.05)]).set_stroke(width=0)
            bed.add_line_to(np.array([6.8, -2.5, 0], float)).add_line_to(np.array([0.6, -2.5, 0], float)).set_fill(A.MUD, 1)
            hull = Polygon([1.9, 1.05, 0], [5.6, 1.05, 0], [5.6, 0.45, 0], [5.25, 0.10, 0], [2.25, 0.10, 0], [1.9, 0.45, 0], fill_color="#7C3B2A", fill_opacity=1, stroke_width=0)
            load = VGroup(*[Polygon([x - 0.55, 1.05, 0], [x, 1.62, 0], [x + 0.55, 1.05, 0], fill_color="#E9EBEE", fill_opacity=1, stroke_width=0) for x in (2.7, 3.75, 4.8)])
            boat = VGroup(load, hull)
            wd = T("silt", "淤泥", 40, INK, bold=True).move_to([3.7, -1.85, 0])
            self.play(FadeIn(water), FadeIn(bed), FadeIn(boat, shift=LEFT * 0.6), run_time=0.7)
            self.play(FadeIn(wd), boat.animate.shift(LEFT * 0.35), run_time=1.6)
        self.wait(1.1)
        self.sweep()

        self.film(shots.rig_night, dissolve=0.9)
        self.mark("rigs:on")
        self.wait(0.5)
        with self.voiceover("Texaco said afterwards that it had not been told about the mine shaft. <bookmark mark='a'/>The crews on the rig had drilled near other salt mines without trouble. "
                            "<bookmark mark='b'/>And nobody, the report says, had given them any sign that they might touch the salt here.") as vo:
            vo.wait_until("b")
            q = lines(("“they were given no indication", "“没有任何迹象告诉他们，"), ("that the salt dome might be", "钻井过程中"), ("contacted during the drilling”", "可能碰到盐丘”"), size=34, buff=0.12)
            self.play(FadeIn(shade(q.to_corner(DR, buff=0.7), 0.5, 0.62)), run_time=0.7)
        self.wait(1.2)
        self.sweep(run_time=0.5)
        with self.voiceover("On Tuesday the eighteenth of November, at six in the evening, they started down. <bookmark mark='a'/>The hole was less than fifteen inches wide.") as vo:
            self.play(FadeIn(clock(tr("TUESDAY 18:00", "星期二 18:00"))), run_time=0.5)
            vo.wait_until("a")
            ring = Circle(1.75, color=AMBER, stroke_width=8, fill_color="#0B0D12", fill_opacity=0.85).move_to([4.5, -0.6, 0])
            t = lines(("14¾ inches", "直径37厘米"), size=40, bold=True).move_to(ring)
            self.play(Create(ring), FadeIn(t), run_time=0.7)
        self.wait(1.4)
        self.mark("rigs:off")
        self.film(None, dissolve=0.8)
        self.sweep(run_time=0.7)
