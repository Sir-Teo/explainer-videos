from videos.lastten.molasses.common import *


class Full(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("4", "Full", "满了", shots.night_ship, start=0.0)
        self.mark("music:brim")
        self.wait(0.3)
        with self.voiceover("Monday the thirteenth of January, nineteen nineteen. The steamer Miliero is in, with six hundred thousand gallons. <bookmark mark='a'/>It takes about a day to pump them up. "
                            "<bookmark mark='b'/>They come from the Caribbean, and they are warmer than the winter air.") as vo:
            till(self, vo, when(vo, "Miliero", "米列罗") - 0.2)
            n = shade(T("600,000 gallons", "230万升", 56, bold=True).to_corner(DR, buff=0.7), 0.6, 0.5)
            self.mark("hit:horn")
            self.play(FadeIn(n), run_time=0.5)
        self.wait(0.6)
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.5)
        k = A.Tank(8.6, A.SYRUP, (-1.7, -2.65))
        k.deep.set_value(36.0)
        with self.voiceover("When the pumping stops, the molasses stands forty-eight feet and ten inches deep. <bookmark mark='a'/>In three years, one engineer reported, the tank had never been so full.") as vo:
            self.play(FadeIn(k), run_time=0.6)
            self.play(k.deep.animate.set_value(C.DEEP), run_time=max(1.5, when(vo, "forty-eight", "十四米九") - vo.elapsed() + 0.8), rate_func=linear)
            n = VGroup(T("48 ft 10 in", "14.9米", 46, AMBER, bold=True), T("12,700 tonnes", "12700吨", 38, SOFT)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([5.1, 0.8, 0])
            self.play(FadeIn(n), run_time=0.5)
        k.inside.clear_updaters()
        self.wait(1.2)
        self.mark("music:none")
        self.film(shots.lunch, dissolve=0.9)
        self.sweep(run_time=0.5)
        self.mark("street:on")
        self.wait(0.5)

        with self.voiceover("Then the cold breaks. On Wednesday it is over forty degrees, and at noon people go outside. <bookmark mark='a'/>In the city's paving yard, the men have sat down with their lunch. "
                            "<bookmark mark='b'/>In the firehouse next door, they are playing cards.") as vo:
            d = shade(T("Wednesday, noon", "星期三，中午", 44, AMBER, bold=True).to_corner(UL, buff=0.7), 0.5, 0.5)
            self.play(FadeIn(d), run_time=0.4)
        self.wait(0.8)
        self.sweep(run_time=0.4)
        self.film(shots.gatherers, dissolve=0.9)
        self.mark("hit:elevated")
        with self.voiceover("The schools are out for lunch as well. Beside the tank, children are gathering firewood. <bookmark mark='a'/>Maria Di Stasio is ten. So is Pasquale Iantosca. "
                            "<bookmark mark='b'/>His father is watching him from their window.") as vo:
            vo.wait_until("a")
            a = T("Maria Di Stasio, 10", "玛丽亚·迪斯塔西奥，10岁", 38, bold=True)
            b = T("Pasquale Iantosca, 10", "帕斯夸莱·扬托斯卡，10岁", 38, bold=True)
            g = VGroup(a, b).arrange(DOWN, buff=0.22, aligned_edge=LEFT).to_corner(UL, buff=0.7)
            g = shade(g, 0.6, 0.55)
            b.set_opacity(0)
            self.play(FadeIn(g[0]), FadeIn(a), run_time=0.4)
            till(self, vo, when(vo, "So is", "帕斯夸莱") - 0.1)
            self.play(b.animate.set_opacity(1), run_time=0.4)
        self.wait(1.6)
        self.sweep(run_time=0.5)
        self.wait(1.6)
        self.mark("street:off")
        self.film(None, dissolve=0.8)
        self.wait(0.8)
