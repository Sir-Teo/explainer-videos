from videos.lastten.gimli.common import *


class Landing(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("6", "One try", "只有一次机会", shots.slip_chase, start=-23.0, wheels=False)
        self.mark("music:approach")
        with self.voiceover("Now the problem is the other way round. They are too high, and too fast, and without engines there are no flaps to slow them down. "
                            "<bookmark mark='a'/>And nobody goes round again in a glider. There is one try.") as vo:
            vo.wait_until("a")

        def lamp(en, zh, x, y, on):
            c = D.rrect(1.75, 0.66, 0.1, "#0F3322" if on else "#3A1212", GREEN if on else RED, 3)
            return VGroup(c, T(en, zh, 24, GREEN if on else RED, bold=True)).move_to([x, y, 0])
        plate = D.rrect(4.6, 2.55, 0.18, "#10141C", D.EDGE, 2, 0.93)
        gear = VGroup(plate, T("landing gear", "起落架", 26, SOFT).move_to([0, 0.95, 0]), lamp("nose", "前轮", 0, 0.25, False), lamp("left", "左轮", -1.05, -0.65, True),
                      lamp("right", "右轮", 1.05, -0.65, True)).move_to([4.3, -2.2, 0])
        gear[2:].set_opacity(0.18)
        with self.voiceover("They let the wheels fall under their own weight. <bookmark mark='a'/>The two main legs lock. <bookmark mark='b'/>The nose leg doesn't.") as vo:
            self.film(shots.slip_chase, start=self.film_time(), dissolve=0.6)
            self.play(FadeIn(gear), run_time=0.5)
            vo.wait_until("a")
            self.mark("hit:clunk")
            self.play(gear[3].animate.set_opacity(1), gear[4].animate.set_opacity(1), run_time=0.3)
            vo.wait_until("b")
            self.play(gear[2].animate.set_opacity(1), run_time=0.3)
            self.mark("hit:dark")
        self.wait(0.3)
        self.sweep(run_time=0.4)

        # the slip, seen from above and from ahead
        self.film(None, dissolve=0.6)
        div = Line([0, 2.6, 0], [0, -3.0, 0], color=D.EDGE, stroke_width=3)
        t1, t2 = T("from above", "从上面看", 30, SOFT).move_to([-3.6, 3.3, 0]), T("from ahead", "从前面看", 30, SOFT).move_to([3.6, 3.3, 0])
        top = D.topview(3.3).move_to([-3.6, -0.5, 0])
        way = Arrow([-3.6, -2.9, 0], [-3.6, 2.7, 0], color=AMBER, stroke_width=6, buff=0, max_tip_length_to_length_ratio=0.06)
        way_t = T("the way it is going", "实际前进方向", 26, AMBER).next_to(way.get_end(), RIGHT, buff=0.2).shift(DOWN * 0.15)
        body = VGroup(Line([-2.4, 0.12, 0], [-0.3, -0.12, 0], color="#C9CFD9", stroke_width=13), Line([2.4, 0.12, 0], [0.3, -0.12, 0], color="#C9CFD9", stroke_width=13),
                      Line([0, 0.3, 0], [0, 1.45, 0], color="#C5282B", stroke_width=11), Line([-0.75, 0.42, 0], [0.75, 0.42, 0], color="#C9CFD9", stroke_width=7),
                      Circle(0.44, fill_color="#EDEFF3", fill_opacity=1, stroke_width=0), *[Circle(0.21, fill_color="#5B6576", fill_opacity=1, stroke_color="#AEB6C3", stroke_width=5).move_to([x, -0.36, 0]) for x in (-0.95, 0.95)],
                      D.solid(Polygon([-0.22, 0.2, 0], [0.22, 0.2, 0], [0.26, 0.06, 0], [-0.26, 0.06, 0]), "#1B2230")).move_to([3.6, -0.2, 0])
        air = VGroup(*[Arrow([-3.6 + x, 2.3, 0], [-3.6 + x, 1.35, 0], color=BLUE, stroke_width=4, buff=0, max_tip_length_to_length_ratio=0.22) for x in (-1.6, -0.8, 0.8, 1.6)])
        note = T("(schematic)", "（示意图）", 20, FAINT).to_corner(DR, buff=0.5)
        with self.voiceover("So Pearson does something that glider pilots do, and airline pilots do not. He crosses the controls. "
                            "<bookmark mark='a'/>The nose goes one way, <bookmark mark='b'/>the wings lean the other, <bookmark mark='c'/>and the aircraft meets the air with its side. "
                            "It drops steeply, without picking up speed.") as vo:
            self.play(FadeIn(top), FadeIn(body), FadeIn(t1), FadeIn(t2), Create(div), FadeIn(note), run_time=0.8)
            self.play(Create(way), FadeIn(way_t), run_time=0.7)
            vo.wait_until("a")
            self.play(Rotate(top, -26 * DEGREES), run_time=0.9)
            vo.wait_until("b")
            self.play(Rotate(body, -24 * DEGREES), run_time=0.9)
            vo.wait_until("c")
            self.play(LaggedStart(*[Create(a) for a in air], lag_ratio=0.15), run_time=0.8)
            self.play(body.animate.shift(DOWN * 1.1), run_time=max(1.0, vo.remaining() - 0.3), rate_func=linear)
        self.film(shots.slip_from_front, start=9.0, dissolve=0.5)
        self.sweep(run_time=0.5)
        with self.voiceover("One wing points at the ground. The slower they go, the less the controls answer. He holds it there, down and down, "
                            "and only at the very end does he straighten it out."):
            pass
        self.wait(0.8)

        self.film(shots.touchdown, start=0.0, dissolve=0.3)
        self.wait(3.4)
        self.mark("music:none")
        self.mark("hit:tyres")
        self.wait(1.7)
        self.film(shots.nose_down, start=0.5, dissolve=0.0)
        self.wait(1.5)
        self.mark("hit:nose")
        self.wait(1.3)
        with self.voiceover("The nose drops onto the concrete, and that is a piece of luck too. It is the best brake they have."):
            pass
        self.film(shots.last_metres, start=1.0, dissolve=0.0)
        self.wait(0.5)
        with self.voiceover("Because at the far end of the runway, there are the tents."):
            pass
        self.wait(5.5)
        self.mark("wind:off")
        self.mark("crickets:on")
        self.wait(2.2)
        with self.voiceover("It stops before it reaches them."):
            pass
        self.wait(1.6)
