from videos.lastten.tacoma.common import *


class Middle(StoryScene):
    def construct(self):
        self.chapter("6", "The line down the middle", "路中间的那条线")
        with self.voiceover("Farquharson knew this motion. He knew it as well as anybody alive. <bookmark mark='a'/>And he knew one more thing about it.") as vo:
            t = [0.0]

            def draw():
                a = 0.62 * np.sin(2 * PI * 0.2 * t[0])
                s = A.section("plate", 8.4)
                return s.rotate(a, about_point=[0, 0, 0]).shift(UP * 0.2)
            s = always_redraw(draw)
            s.add_updater(lambda _, dt: t.__setitem__(0, t[0] + dt), index=0)
            self.play(FadeIn(s), run_time=0.6)
        self.wait(0.4)
        with self.voiceover("When a road twists, one edge goes up and the other goes down. <bookmark mark='a'/>But the line painted down the middle, where the two meet, <bookmark mark='b'/>hardly moves at all.") as vo:
            til = when(vo, "one edge", "一边") - 0.1
            till(self, vo, til)
            arcs = VGroup(*[Arc(radius=4.3, start_angle=b - 0.6, angle=1.2, arc_center=[0, 0.2, 0], color=SOFT, stroke_width=4) for b in (0, PI)])
            self.play(Create(arcs), run_time=0.6)
            vo.wait_until("a")
            dot = Circle(0.34, color=AMBER, stroke_width=8).move_to([0, 0.24, 0])
            self.play(Create(dot), run_time=0.5)
            vo.wait_until("b")
            n = T("still", "几乎不动", 50, AMBER, bold=True).move_to([0, -2.6, 0])
            self.play(FadeIn(n), run_time=0.4)
        self.wait(1.6)
        self.sweep()
        self.mark("music:line")

        self.film(shots.far_side, start=6.0, dissolve=0.9)
        with self.voiceover("At the shore, Eldridge had rung the Weather Bureau. They thought that the wind would drop later in the day. <bookmark mark='a'/>If she could only last until then. <bookmark mark='b'/>He began to telephone for steel ropes.") as vo:
            c = clock("10:30")
            self.play(FadeIn(c), run_time=0.4)
        self.wait(1.1)
        self.sweep(run_time=0.4)
        self.film(shots.the_line, dissolve=0.9)
        with self.voiceover("The dog was still in the car. A newspaper photographer went out for him, and had to turn back. <bookmark mark='a'/>Then, a few minutes before eleven, the motion eased a little, <bookmark mark='b'/>and Farquharson went. "
                            "He walked along the painted line.") as vo:
            c = clock("10:55")
            vo.wait_until("a")
            self.play(FadeIn(c), run_time=0.4)
        self.wait(2.2)
        self.sweep(run_time=0.4)
        self.film(shots.at_the_car, dissolve=0.8)
        with self.voiceover("He reached the car, and put in his hand. <bookmark mark='a'/>The dog was terrified, and bit him.") as vo:
            pass
        self.wait(1.2)
        self.mark("music:none")
        with self.voiceover("He had to leave him there. <bookmark mark='a'/>He went back up the line, to the tower.") as vo:
            pass
        self.wait(2.0)
