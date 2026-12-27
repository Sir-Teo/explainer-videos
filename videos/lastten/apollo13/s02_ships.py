from videos.lastten.apollo13.common import *


class Ships(StoryScene):
    def construct(self):
        self.chapter("1", "Odyssey and Aquarius", "奥德赛与宝瓶座", shot=shots.side)
        self.mark("music:orbit")
        with self.voiceover("There were really two ships, flying nose to nose. <bookmark mark='a'/>This is Odyssey: a cabin for three, and the only part of it all that could come down through the air alive. "
                            "<bookmark mark='b'/>And this is Aquarius, made to set two men down on the Moon, and to keep them there for two days.") as vo:
            vo.wait_until("a")
            a = shade(T("Odyssey", "奥德赛号", 60, BLUE, bold=True).move_to([-0.9, 2.55, 0]), 0.4, 0.45)
            la = Line([-0.75, 2.1, 0], [-0.75, 1.15, 0], color=BLUE, stroke_width=5)
            self.play(FadeIn(a), Create(la), run_time=0.5)
            vo.wait_until("b")
            b = shade(T("Aquarius", "宝瓶座号", 60, AMBER, bold=True).move_to([3.3, -2.9, 0]), 0.4, 0.45)
            lb = Line([3.0, -2.45, 0], [3.0, -1.45, 0], color=AMBER, stroke_width=5)
            self.play(FadeIn(b), Create(lb), run_time=0.5)
        self.wait(0.7)
        with self.voiceover("Behind Odyssey's cabin was a silver drum. In it were the engine, <bookmark mark='a'/>and nearly everything that the crew lived on.") as vo:
            till(self, vo, when(vo, "silver", "银色") - 0.2)
            d = Polygon([-4.78, -1.12, 0], [-1.60, -1.12, 0], [-1.60, 1.42, 0], [-4.78, 1.42, 0], color=INK, stroke_width=6).round_corners(0.12)
            self.play(FadeOut(VGroup(a, la, b, lb)), Create(d), run_time=0.7)
        self.wait(0.9)
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.7)
        with self.voiceover("Two round tanks in there held oxygen. <bookmark mark='a'/>It was what the men breathed. And joined with hydrogen in the fuel cells, <bookmark mark='b'/>it made their electricity, and their water. "
                            "<bookmark mark='c'/>There were two of them, so that one could fail.") as vo:
            t = VGroup(*[VGroup(Circle(1.15).set_fill("#C4CBD4", 1).set_stroke("#68727F", 5), T(n, None, 70, "#1E2838", bold=True)).move_to([-4.4, y, 0]) for n, y in (("1", 1.5), ("2", -1.5))])
            self.play(LaggedStart(*[FadeIn(q, scale=0.8) for q in t], lag_ratio=0.3), run_time=0.7)
            rows = VGroup()
            for k, (en, zh, c) in enumerate((("air", "空气", INK), ("power", "电", AMBER), ("water", "水", BLUE))):
                rows.add(T(en, zh, 76, c, bold=True).move_to([2.6, 2.0 - 2.0 * k, 0], aligned_edge=LEFT))
            ar = VGroup(*[Arrow([-2.8, 0.55 * (1 - k), 0], [2.2, 2.0 - 2.0 * k, 0], color=SOFT, stroke_width=6, buff=0.1, max_tip_length_to_length_ratio=0.07) for k in range(3)])
            vo.wait_until("a")
            self.play(Create(ar[0]), FadeIn(rows[0]), run_time=0.5)
            vo.wait_until("b")
            self.play(Create(ar[1]), FadeIn(rows[1]), run_time=0.45)
            till(self, vo, when(vo, "their water", "和水") - 0.1)
            self.play(Create(ar[2]), FadeIn(rows[2]), run_time=0.45)
            vo.wait_until("c")
            self.play(Indicate(t[0], scale_factor=1.12, color=None), run_time=0.5)
            self.play(Indicate(t[1], scale_factor=1.12, color=None), run_time=0.5)
        self.wait(0.9)
        self.sweep()
        with self.voiceover("Oxygen that cold, and pressed that hard, is neither quite a liquid nor quite a gas. <bookmark mark='a'/>With no weight to settle it, it lies about in layers, and the gauge is fooled. "
                            "<bookmark mark='b'/>So inside each tank there were fans to stir it, and a heater, <bookmark mark='c'/>and wires that ran down to them, through the oxygen.") as vo:
            spin, lay = ValueTracker(0), ValueTracker(0)
            body = always_redraw(lambda: A.tank(1.0, spin=spin.get_value()).move_to([-2.4, -0.25, 0]))
            self.play(FadeIn(body), run_time=0.5)
            cold = T("−297 °F", "零下183℃", 60, BLUE, bold=True).move_to([3.6, 1.9, 0])
            self.play(FadeIn(cold), run_time=0.4)
            vo.wait_until("a")
            c0 = body.get_center() + DOWN * 0.39
            bands = VGroup(*[VMobject(stroke_color="#EAF6FF", stroke_width=9, stroke_opacity=0.55).set_points_smoothly([[-2.4 + x, -0.64 + y + 0.10 * np.sin(2.4 * x + 3 * y), 0] for x in np.linspace(-np.sqrt(3.6 - y * y), np.sqrt(3.6 - y * y), 12)]) for y in (-1.4, -0.95, -0.5, -0.05, 0.4, 0.85, 1.3)])
            self.play(FadeIn(bands), run_time=0.6)
            vo.wait_until("b")
            f = T("fans", "风扇", 54, INK, bold=True).move_to([1.9, 0.25, 0], aligned_edge=LEFT)
            h = T("heater", "加热器", 54, "#FF9A62", bold=True).move_to([1.9, -0.75, 0], aligned_edge=LEFT)
            w = T("wires", "电线", 54, "#E6D9A8", bold=True).move_to([1.9, -1.75, 0], aligned_edge=LEFT)
            lk = lambda m, to: Line(m.get_left() + LEFT * 0.12, to, color=m.get_color(), stroke_width=4)
            fl, hl, wl = lk(f, [-1.62, 0.95, 0]), lk(h, [-1.72, -0.55, 0]), lk(w, [-1.62, -1.35, 0])
            self.play(FadeOut(bands), FadeIn(f), Create(fl), spin.animate(rate_func=linear).set_value(16), run_time=1.6)
            self.play(FadeIn(h), Create(hl), spin.animate(rate_func=linear).set_value(24), run_time=0.8)
            vo.wait_until("c")
            self.play(FadeIn(w), Create(wl), run_time=0.5)
        self.wait(1.1)
        with self.voiceover("By itself, it is safe enough. <bookmark mark='a'/>But in pure oxygen, almost anything will burn if something lights it: the Teflon round the wires, <bookmark mark='b'/>even the metal.") as vo:
            till(self, vo, when(vo, "almost anything", "几乎什么") - 0.1)
            q = T("All it needs is a spark.", "只差一个火花。", 46, RED, bold=True).move_to([3.3, -3.0, 0])
            vo.wait_until("b")
            self.play(FadeIn(q), run_time=0.5)
        self.wait(1.4)
        self.mark("music:none")
        self.sweep()
