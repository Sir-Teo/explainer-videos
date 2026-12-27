from videos.lastten.tacoma.common import *


class Gertie(StoryScene):
    def construct(self):
        self.chapter("2", "Galloping Gertie", "“奔马葛蒂”", shot=shots.evening)
        self.mark("music:gallop")
        with self.voiceover("It was moving before it was finished. In May of nineteen forty the men laying the roadway felt it rise and fall under their feet, <bookmark mark='a'/>and some of them sucked lemons, so as not to be seasick.") as vo:
            pass
        self.wait(0.8)
        self.film(shots.driver, dissolve=0.9)
        with self.voiceover("On the first of July it opened. On some days, in a breeze you would hardly notice, the whole road rolled in long waves. "
                            "<bookmark mark='a'/>Drivers saw the car in front sink out of sight, and come up again.") as vo:
            vo.wait_until("a")
        self.wait(2.6)
        self.film(shots.evening, start=9.0, dissolve=0.8)
        with self.voiceover("People came from miles around to ride on her. <bookmark mark='a'/>They called her Galloping Gertie, <bookmark mark='b'/>and three times as many cars paid the toll as anybody had expected.") as vo:
            vo.wait_until("a")
            a = stamp(self, "Galloping Gertie", "“奔马葛蒂”", 72, UL)
            vo.wait_until("b")
        self.wait(1.0)
        self.sweep(run_time=0.4)
        with self.voiceover("Nobody in charge thought that she could fall. A bank in Tacoma put up a big advertisement by the road: <bookmark mark='a'/>as secure as the Narrows Bridge.") as vo:
            b = A.billboard("“As secure as the Narrows Bridge.”", "“像海峡大桥一样牢靠。”").move_to([0, 0.1, 0])
            till(self, vo, when(vo, "A bank", "一家银行") - 0.6)
            self.hush(0.22, 0.3)
            self.play(FadeIn(b[0]), FadeIn(b[1]), FadeIn(b[3]), run_time=0.6)
            vo.wait_until("a")
            self.play(FadeIn(b[2]), run_time=0.5)
        self.wait(1.3)
        self.sweep(run_time=0.5)
        self.film(None, dissolve=0.8)
        self.wait(0.4)

        with self.voiceover("Still, the engineers tried to calm her. They tied the big cables to the road at the middle of the span. <bookmark mark='a'/>They put shock absorbers at the towers. "
                            "<bookmark mark='b'/>They roped the ends down to blocks of concrete on the shore. <bookmark mark='c'/>She went on galloping.") as vo:
            t = [0.0]
            up = ValueTracker(1.0)

            def ride():
                return A.model(up.get_value() * np.sin(2 * PI * 0.42 * t[0]), 0, 12.4, 5).shift(DOWN * 0.2)
            m = always_redraw(ride)
            self.add(m)
            m.add_updater(lambda _, dt: t.__setitem__(0, t[0] + dt), index=0)
            self.play(FadeIn(m), run_time=0.6)
            ring = lambda x, y, r=0.42: Circle(r, color=AMBER, stroke_width=7).move_to([x, y, 0])
            lab = lambda en, zh, x, y: T(en, zh, 34, AMBER, bold=True).move_to([x, y, 0])
            till(self, vo, when(vo, "at the middle", "正中间") - 0.2)
            self.play(Create(ring(0, 0.0)), FadeIn(lab("ties", "拉索", 0, 0.95)), run_time=0.5)
            vo.wait_until("a")
            self.play(Create(ring(-4.46, -0.25)), Create(ring(4.46, -0.25)), FadeIn(lab("shock absorbers", "减震器", -2.2, -1.35).scale(0.85 if not ZH else 1)), FadeIn(lab("shock absorbers", "减震器", 2.2, -1.35).scale(0.85 if not ZH else 1)), run_time=0.5)
            vo.wait_until("b")
            ropes = VGroup(*[Line([s * 5.5, -0.35, 0], [s * 5.8, -2.0, 0], color=AMBER, stroke_width=6) for s in (-1, 1)], *[Rectangle(width=0.7, height=0.4, fill_color="#8B8F96", fill_opacity=1, stroke_width=0).move_to([s * 5.8, -2.1, 0]) for s in (-1, 1)])
            self.play(FadeIn(ropes), FadeIn(lab("ropes", "缆绳", -5.8, -2.65)), FadeIn(lab("ropes", "缆绳", 5.8, -2.65)), run_time=0.5)
            vo.wait_until("c")
        self.wait(2.2)
        self.mark("music:none")
        self.sweep()
