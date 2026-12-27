from videos.lastten.mco.common import *


class Radio(StoryScene):
    def construct(self):
        self.chapter("6", "What a radio can tell", "无线电能听出什么", shot=shots.listening_near)
        self.mark("music:sidelong")
        with self.voiceover("Could they not simply see where it was? <bookmark mark='a'/>No. It was far too small, and too far away. They listened to it. "
                            "<bookmark mark='b'/>A ship that flies away from you sounds a little lower than it is, <bookmark mark='c'/>like a siren going off down the street.") as vo:
            vo.wait_until("a")
            self.mark("carrier:on")
        self.wait(1.0)
        self.mark("carrier:off")
        self.film(None, dissolve=0.8)
        with self.voiceover("From that, you can tell to a hair how fast it is coming, or going. <bookmark mark='a'/>But when something pushes it sideways, the note hardly changes. "
                            "<bookmark mark='b'/>And seen from the Earth, most of these small pushes were very nearly sideways.") as vo:
            e = A.earth(0.85).move_to([-5.5, 0.2, 0])
            s = A.craft(1.5).move_to([3.4, 0.2, 0])
            ln = DashedLine([-4.4, 0.2, 0], [2.5, 0.2, 0], color="#4A5A72", stroke_width=4)
            self.play(FadeIn(e), FadeIn(s), FadeIn(ln), run_time=0.5)
            w = lambda n: VMobject(stroke_color=BLUE, stroke_width=6).set_points_smoothly([[-4.3 + 6.6 * u, 0.2 + 0.42 * np.sin(2 * PI * n * u), 0] for u in np.linspace(0, 1, 260)])
            wv = w(9)
            self.play(Create(wv), run_time=0.8)
            till(self, vo, when(vo, "or going", "多快离开") - 0.4)
            a1 = Arrow([5.0, 0.2, 0], [6.7, 0.2, 0], color=GREEN, stroke_width=12, buff=0)
            self.play(Transform(wv, w(6)), FadeIn(a1), run_time=0.8)
            ok = T("the note changes", "音调变了", 44, GREEN, bold=True).move_to([-0.9, 1.6, 0])
            self.play(FadeIn(ok), run_time=0.3)
            vo.wait_until("a")
            a2 = Arrow([3.4, -0.9, 0], [3.4, -2.6, 0], color=RED, stroke_width=12, buff=0)
            self.play(Transform(wv, w(9)), FadeOut(a1), FadeOut(ok), run_time=0.4)
            self.play(FadeIn(a2), s.animate.shift(DOWN * 0.25), run_time=0.8)
            no = T("the note stays the same", "音调几乎不变", 44, RED, bold=True).move_to([-0.9, 1.6, 0])
            self.play(FadeIn(no), run_time=0.3)
            vo.wait_until("b")
            for k in range(3):
                g = A.puff(0.8).rotate(PI / 2, about_point=ORIGIN).move_to(s.get_center() + UP * 1.25)
                self.mark("hit:puff")
                self.play(FadeIn(g), run_time=0.12)
                self.play(FadeOut(g), s.animate.shift(DOWN * 0.12), run_time=0.5)
        self.wait(1.2)
        self.sweep()
        with self.voiceover("So for that, they had to trust the numbers in the file. <bookmark mark='a'/>And yet there was a sign. When they left the file aside, and used the radio alone, "
                            "<bookmark mark='b'/>the road came out nearer to Mars. Every time. <bookmark mark='c'/>Nobody could say why.") as vo:
            f = A.sheet(3.0, 3.6, 6, 5).move_to([-4.6, 0.1, 0])
            self.play(FadeIn(f), run_time=0.4)
            vo.wait_until("a")
            c = np.array([2.0, -2.9, 0])
            m = A.planet(1.9).move_to(c)
            blue = A.ways(c, 1.9, 1.35, 6.3)
            wb = T("with the file", "用上文件", 40, BLUE, bold=True).move_to([2.0, 1.05, 0])
            self.play(f.animate.scale(0.75).move_to([-5.4, 2.0, 0]), FadeIn(m), Create(blue), FadeIn(wb), run_time=0.9)
            vo.wait_until("b")
            red = [A.ways(c, 1.9, z, 6.3, RED, 4) for z in (0.62, 0.45, 0.74, 0.52)]
            wr = T("radio alone", "只用无线电", 40, RED, bold=True).move_to([-4.6, -2.6, 0])
            self.play(FadeOut(f), FadeIn(wr), run_time=0.25)
            for r in red:
                self.play(Create(r), run_time=0.5)
        self.wait(1.7)
        self.mark("music:none")
        self.sweep()
        self.wait(0.3)
