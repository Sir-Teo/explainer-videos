from videos.lastten.molasses.common import *


class Works(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("1", "Six inches of water", "十五厘米的水", shots.ship_in, start=0.0)
        self.mark("music:works")
        self.wait(0.3)
        with self.voiceover("Very little of this molasses was for eating. <bookmark mark='a'/>It came from the Caribbean by steamer, on its way to a distillery.") as vo:
            self.mark("hit:horn")
        self.wait(0.4)
        self.film(None, dissolve=0.8)
        cards = VGroup(*[VGroup(p, T(e, z, 40, bold=True)).arrange(DOWN, buff=0.45) for p, e, z in ((A.cask(2.7), "molasses", "糖蜜"), (A.still(2.7), "alcohol", "酒精"), (A.shell(2.7), "munitions", "军火"))]).arrange(RIGHT, buff=2.1).move_to([0, 0.1, 0])
        with self.voiceover("Distilled, it gave alcohol, <bookmark mark='a'/>and in those years the alcohol went into munitions. There was a war in Europe, and it paid.") as vo:
            self.play(FadeIn(cards[0]), run_time=0.4)
            till(self, vo, when(vo, "alcohol", "酒精") - 0.4)
            ar = [Arrow(cards[k][0].get_right() + RIGHT * 0.25, cards[k + 1][0].get_left() + LEFT * 0.25, buff=0, color=AMBER, stroke_width=7) for k in (0, 1)]
            self.play(FadeIn(ar[0], shift=RIGHT * 0.3), FadeIn(cards[1]), run_time=0.6)
            till(self, vo, when(vo, "munitions", "军火") - 0.5)
            self.play(FadeIn(ar[1], shift=RIGHT * 0.3), FadeIn(cards[2]), run_time=0.6)
        self.wait(0.7)
        self.film(shots.building, dissolve=0.9)
        self.sweep(run_time=0.5)

        with self.voiceover("So in nineteen fifteen the Purity Distilling Company put up a tank of its own beside the harbour. <bookmark mark='a'/>The man in charge was its treasurer, Arthur Jell. "
                            "He was not an engineer. <bookmark mark='b'/>One builder was asked for a price, and got the job.") as vo:
            vo.wait_until("a")
            n = shade(VGroup(T("Arthur Jell", "阿瑟·杰尔", 48, bold=True), T("treasurer", "公司司库", 32, "#D5D9E0")).arrange(DOWN, buff=0.18, aligned_edge=LEFT).to_corner(DL, buff=0.7), 0.6, 0.55)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(0.5)
        with self.voiceover("If it was finished by the end of the year, he could expect a promotion. <bookmark mark='a'/>And on New Year's Eve a ship was due, with seven hundred thousand gallons on board.") as vo:
            self.sweep(run_time=0.4)
            vo.wait_until("a")
            d = shade(T("31 December 1915", "1915年12月31日", 56, AMBER, bold=True).to_corner(UL, buff=0.7), 0.6, 0.5)
            self.play(FadeIn(d), run_time=0.5)
        self.wait(0.9)
        self.mark("music:none")
        self.sweep(run_time=0.4)

        self.film(shots.six_inches, dissolve=1.0)
        self.mark("mine:on")
        self.wait(0.6)
        with self.voiceover("To find out whether a tank is sound, you fill it with water, and you look. <bookmark mark='a'/>That would have taken days, perhaps weeks. "
                            "<bookmark mark='b'/>So they let in six inches. <bookmark mark='c'/>It did not leak.") as vo:
            vo.wait_until("b")
            t = shade(T("6 inches", "15厘米", 80, bold=True).move_to([-4.3, 2.4, 0]), 0.6, 0.5)
            self.play(FadeIn(t), run_time=0.5)
        self.wait(1.5)
        self.mark("mine:off")
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.5)

        k = A.Tank(8.4, A.WATER, (-1.6, -2.7))
        k.deep.set_value(0.5)
        self.mark("music:load")
        with self.voiceover("Here is the tank in section, with the test in it: that blue line on the floor. <bookmark mark='a'/>And this is what it was built to hold. "
                            "<bookmark mark='b'/>Full, it would strain the lowest plates a hundred and forty times harder than the test had.") as vo:
            self.play(FadeIn(k), run_time=0.6)
            till(self, vo, when(vo, "that blue line", "那条蓝线") - 0.1)
            w = VGroup(T("the test", "试验", 34, BLUE, bold=True), T("6 inches of water", "15厘米深的水", 28, BLUE)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([5.2, -0.7, 0])
            ln = Line(w.get_corner(DL) + DOWN * 0.1 + RIGHT * 0.1, [k.base[0] + 4.12, k.y(0.4), 0], color=BLUE, stroke_width=4)
            self.play(FadeIn(w), Create(ln), run_time=0.5)
            vo.wait_until("a")
            self.play(FadeOut(VGroup(w, ln)), run_time=0.3)
            k.remove(k.inside)
            full = A.Tank(8.4, A.SYRUP, (-1.6, -2.7))
            self.remove(k)
            full.deep.set_value(0.5)
            self.add(full)
            self.play(full.deep.animate.set_value(C.DEEP), run_time=2.6, rate_func=smooth)
            f = VGroup(T("full", "装满", 34, AMBER, bold=True), T("48 ft 10 in", "14.9米", 40, AMBER, bold=True), T("of molasses", "深的糖蜜", 28, AMBER)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([5.2, 0.6, 0])
            self.play(FadeIn(f), run_time=0.4)
            vo.wait_until("b")
            till(self, vo, when(vo, "a hundred and", "一百四十") - 0.1)
            x = T("× 140", None, 120, RED, bold=True).move_to([-1.6, -0.6, 0])
            self.play(FadeIn(x, scale=1.1), run_time=0.4)
            s = T("our own sum, from the engineers' figures", "按当年工程师的数字算出", 22, SOFT).to_corner(DR, buff=0.35)
            self.play(FadeIn(s), run_time=0.3)
        self.wait(1.6)
        full.inside.clear_updaters()
        self.mark("music:none")
        self.sweep()
