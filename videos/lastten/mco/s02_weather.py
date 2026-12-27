from videos.lastten.mco.common import *


class Weather(StoryScene):
    def construct(self):
        self.chapter("1", "A weather station", "一座气象站", shot=shots.cruise)
        self.mark("music:weather")
        with self.voiceover("It was called the Mars Climate Orbiter, and it was going to be the first weather satellite of another planet. "
                            "<bookmark mark='a'/>For nearly two years it would watch the dust, and the clouds, and the ice at the poles come and go.") as vo:
            vo.wait_until("a")
            self.film(shots.planet, dissolve=1.0)
        self.wait(1.2)
        self.film(None, dissolve=0.7)
        with self.voiceover("Those were lean years. The motto at NASA was “faster, better, cheaper”. "
                            "<bookmark mark='a'/>This ship, and a lander that was to follow it, had been developed for a hundred and ninety-three million dollars, the two of them together.") as vo:
            till(self, vo, when(vo, "faster", "更快") - 0.1)
            w = VGroup(*[T(e, z, 76 if not ZH else 88, INK, bold=True) for e, z in (("faster", "更快"), ("better", "更好"), ("cheaper", "更省"))]).arrange(RIGHT, buff=0.9)
            for m in w:
                m.align_to(w[0], DOWN) if ZH else None
                self.play(FadeIn(m, shift=UP * 0.15), run_time=0.32)
            vo.wait_until("a")
            self.play(w.animate.scale(0.55).move_to([0, 3.0, 0]).set_color(SOFT), run_time=0.5)
            s = A.craft(1.9).move_to([-3.4, 0.55, 0])
            l = A.lander(1.9).move_to([3.4, 0.45, 0])
            n1, n2 = T("the orbiter", "轨道器", 38, SOFT, bold=True).move_to([-3.4, -1.0, 0]), T("the lander", "着陆器", 38, SOFT, bold=True).move_to([3.4, -1.0, 0])
            self.play(FadeIn(s), FadeIn(n1), run_time=0.4)
            till(self, vo, when(vo, "a lander", "着陆器") - 0.1)
            self.play(FadeIn(l), FadeIn(n2), run_time=0.4)
            till(self, vo, when(vo, "a hundred and ninety-three", "一亿九千三百万") - 0.1)
            p = T("$193 million for both", "两艘一共1.93亿美元", 58, AMBER, bold=True).move_to([0, -2.5, 0])
            self.play(FadeIn(p, scale=1.1), run_time=0.4)
        self.wait(1.3)
        self.sweep()
        self.film(shots.liftoff, dissolve=0.8)
        self.mark("rocket:on")
        with self.voiceover("On the eleventh of December, nineteen ninety-eight, it left Florida. <bookmark mark='a'/>It would be on its way for more than nine months.") as vo:
            till(self, vo, 0.5)
            self.slate("Cape Canaveral, Florida", "佛罗里达州，卡纳维拉尔角", "11 December 1998", "1998年12月11日", hold=5.0)
        self.wait(2.0)
        self.mark("rocket:off")
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.9)
        with self.voiceover("It had been built near Denver, in Colorado, and the people there looked after it every day. "
                            "<bookmark mark='a'/>The people who worked out where it was, the navigators, sat in Pasadena, in California. "
                            "<bookmark mark='b'/>Between them lay thirteen hundred kilometres. What one room knew, it sent to the other, <bookmark mark='c'/>in files.") as vo:
            ch = D.Chart((-107.6, 37.0), 0.0094, (0, 0.2))
            ld = D.land(ch, (-170, 5, -50, 75))
            self.play(FadeIn(ld), run_time=0.6)
            den, pas = (39.6, -105.1), (34.15, -118.15)
            till(self, vo, when(vo, "Denver", "丹佛") - 0.1)
            d = D.place(ch, den, "Denver", "丹佛", INK, UP, 44, 0.14)
            r1 = A.pair((0, 2)).next_to(d.dot, RIGHT, buff=0.35).shift(DOWN * 0.35)
            c1 = T("built it, looks after it", "建造和照管它", 32, SOFT).next_to(r1, DOWN, buff=0.15)
            self.play(FadeIn(d), FadeIn(r1), FadeIn(c1), run_time=0.5)
            vo.wait_until("a")
            p = D.place(ch, pas, "Pasadena", "帕萨迪纳", INK, UP, 44, 0.14)
            r2 = A.pair((1, 3)).next_to(p.dot, DOWN, buff=0.2).shift(RIGHT * 0.2)
            c2 = T("works out where it is", "计算它在哪里", 32, SOFT).next_to(r2, DOWN, buff=0.12)
            self.play(FadeIn(p), FadeIn(r2), FadeIn(c2), run_time=0.5)
            vo.wait_until("b")
            ln = DashedLine(d.dot.get_center(), p.dot.get_center(), color=AMBER, stroke_width=5)
            km = T("1,300 km", "1300公里", 36, AMBER, bold=True).move_to(ln.get_center() + np.array([0.55, -0.55, 0]))
            self.play(Create(ln), FadeIn(km), run_time=0.7)
            self.bring_to_front(d.dot, p.dot)
            vo.wait_until("c")
            for k in range(3):
                f = A.sheet(3.2, 3.9, 6, k).scale(0.17).move_to(d.dot)
                self.mark("hit:arrived") if k == 0 else None
                self.play(f.animate(rate_func=smooth).move_to(p.dot), run_time=0.75)
                self.play(FadeOut(f), run_time=0.12)
        self.wait(1.0)
        self.mark("music:none")
        self.sweep()
        self.wait(0.3)
