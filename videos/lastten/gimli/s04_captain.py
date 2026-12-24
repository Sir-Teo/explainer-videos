from videos.lastten.gimli.common import *


class Captain(StoryScene):
    def construct(self):
        self.chapter("2", "What the captain saw", "机长看到了什么", shots.montreal)
        self.slate("Montreal, Quebec", "魁北克省 蒙特利尔", "Saturday afternoon", "星期六下午", hold=4.5)
        self.wait(0.6)
        with self.voiceover("Montreal, on Saturday afternoon. Two captains meet near the car park: the one who has just flown the aircraft in, "
                            "and Pearson, who will take it out again."):
            pass
        self.hush(0.26)
        weir = D.person("pilot", 2, 3.6, 1).move_to([-3.4, -1.7, 0])
        pearson = D.person("pilot", 0, 3.6, -1).move_to([3.4, -1.7, 0])
        said = D.bubble("", "", 5.2, -1, rows=[("There is a problem with", "燃油系统"), ("the fuel system.", "有点问题。")], size=30).move_to([-2.6, 1.75, 0])
        heard = D.bubble("", "", 5.2, 1, "#FFE9BF", rows=[("The gauges are out,", "油量表坏了，"), ("and have been all the way.", "一路上都是坏的。")], size=30).move_to([3.0, 1.75, 0])
        names = VGroup(T("Captain John Weir", "约翰·韦尔 机长", 24, SOFT).next_to(weir, DOWN, buff=0.16), T("Captain Robert Pearson", "罗伯特·皮尔逊 机长", 24, SOFT).next_to(pearson, DOWN, buff=0.16))
        VGroup(weir, pearson, names).shift(UP * 0.25)
        self.play(FadeIn(weir, shift=RIGHT * 0.3), FadeIn(pearson, shift=LEFT * 0.3), FadeIn(names), run_time=0.8)
        with self.voiceover("They talk for a few minutes. <bookmark mark='a'/>One remembers saying, in general terms, that there was a problem with the fuel system. "
                            "<bookmark mark='b'/>The other walks away sure that the gauges are dead, and have been dead all the way across the country.") as vo:
            vo.wait_until("a")
            self.play(FadeIn(said, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("b")
            self.play(FadeIn(heard, shift=UP * 0.15), run_time=0.6)
        self.sweep()

        tech = D.person("technician", 1, 3.4, 1).move_to([-5.2, -1.6, 0])
        name = T("Jean Ouellet", "让·韦莱", 24, SOFT).next_to(tech, DOWN, buff=0.14)
        g = D.fuel_gauges(scale=0.72).move_to([2.6, 1.75, 0])
        br = D.breaker("5", 0.62).move_to([0.4, -1.35, 0])
        tape = D.tape("INOPERATIVE", "不工作", 2.3, 0.44, 0.05, 23).next_to(br.base, DOWN, buff=0.04)
        br.cap.shift(D.out_shift(br))
        self.play(FadeIn(tech), FadeIn(name), FadeIn(g), FadeIn(br), FadeIn(tape), run_time=0.8)
        with self.voiceover("In the cockpit, meanwhile, a technician called Jean Ouellet is puzzled by the note in the log book. "
                            "<bookmark mark='a'/>To test the system he pushes the breaker back in, <bookmark mark='b'/>and the gauges go blank. "
                            "<bookmark mark='c'/>Then the fuel truck arrives. He turns to that, and he forgets to pull the breaker out again.") as vo:
            vo.wait_until("a")
            self.play(br.cap.animate.shift(-D.out_shift(br)), run_time=0.4)
            self.mark("hit:click")
            vo.wait_until("b")
            self.mark("hit:dark")
            self.play(g.digits.animate.set_opacity(0), run_time=0.18)
            vo.wait_until("c")
            cry = D.bubble("The fuel truck is here.", "加油车来了。", 4.4, 1, size=28).move_to([4.4, -1.1, 0])
            self.play(FadeIn(cry, shift=LEFT * 0.3), run_time=0.5)
            self.play(tech.animate.shift(LEFT * 3.6), name.animate.shift(LEFT * 3.6), run_time=2.2, rate_func=smooth)
        self.play(FadeOut(cry), run_time=0.3)

        self.film(None, dissolve=0.8)
        self.sweep()
        gg = D.fuel_gauges(scale=0.40).move_to([-4.4, 1.15, 0])
        gg.digits.set_opacity(0)
        b2 = D.breaker("5", 0.40)
        t2 = D.tape("INOPERATIVE", "不工作", 1.9, 0.36, 0.05, 18).next_to(b2.base, DOWN, buff=0.02)
        two = VGroup(b2, t2).move_to([0, 1.15, 0])
        page = VGroup(D.paper(2.5, 1.9), lines(("Fuel system:", "燃油系统："), ("channel 2 fault", "通道2 故障"), size=23, color=D.PENCIL)).move_to([4.4, 1.15, 0])
        page[0][3].set_stroke(opacity=0)
        words = [T("blank gauges", "油量表不亮", 30), T("tape on a breaker", "断路器上有胶带", 30), T("a note in the log", "日志里有记录", 30)]
        cards, frames = VGroup(), VGroup()
        for pic, w, x in zip((gg, two, page), words, (-4.4, 0, 4.4)):
            card = D.rrect(3.9, 3.7, 0.16).move_to([x, 0.85, 0])
            cards.add(VGroup(pic, w.move_to([x, -0.62, 0])))
            frames.add(card)
        belief = T("“Out all day, and it has been flying like that.”", "“油量表坏了一整天，飞机一直就这么飞的。”", 31, AMBER).move_to([0, -2.0, 0])
        truth = T("Not true.", "事实并非如此。", 46, RED, bold=True).move_to([0, -2.95, 0])
        with self.voiceover("So this is what the captain sees when he sits down. <bookmark mark='a'/>Blank gauges. <bookmark mark='b'/>Tape on a breaker. "
                            "<bookmark mark='c'/>A note in the log. <bookmark mark='d'/>Every clue agrees with what he already believes: "
                            "the gauges have been out all day, and the last crew flew with them like that. <bookmark mark='e'/>It isn't true.") as vo:
            self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.15) for f in frames], lag_ratio=0.2), run_time=0.9)
            for m, c in zip("abc", cards):
                vo.wait_until(m)
                self.play(FadeIn(c, shift=UP * 0.25), run_time=0.5)
            vo.wait_until("d")
            self.play(FadeIn(belief, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("e")
            self.play(FadeIn(truth, scale=1.2), run_time=0.4)
        self.sweep()

        rule = T("At least 2 of the 3 fuel gauges must work.", "三个燃油表中，至少要有两个正常。", 42, bold=True).move_to([0, 1.75, 0])
        small = T("the airline's own equipment list", "航空公司自己的设备清单", 25, SOFT).next_to(rule, UP, buff=0.3)
        dots = VGroup(*[D.rrect(1.7, 0.95, 0.08, D.DEAD, "#5B667B", 4) for _ in range(3)]).arrange(RIGHT, buff=0.4).move_to([0, 0.25, 0])
        have = T("working: 0", "正常的：0个", 34, RED, bold=True).next_to(dots, DOWN, buff=0.3)
        quote = lines(("He was told it had been cleared to go, he testified.", "他作证说，有人告诉他，飞机已获准放行。"),
                      ("The inquiry found that no such clearance was given.", "调查发现，根本没有人批准过。"), size=30, buff=0.28).move_to([0, -2.25, 0])
        quote[1].set_color(AMBER)
        self.play(FadeIn(dots), FadeIn(have), run_time=0.6)
        with self.voiceover("There is a rule for this. <bookmark mark='a'/>At least two of the three gauges must work, and Pearson knows it. "
                            "<bookmark mark='b'/>He later testified that someone told him maintenance had cleared the aircraft to go. "
                            "<bookmark mark='c'/>The inquiry found that no such clearance had been given.") as vo:
            vo.wait_until("a")
            self.play(FadeIn(small), FadeIn(rule, shift=UP * 0.15), run_time=0.7)
            vo.wait_until("b")
            self.play(FadeIn(quote[0], shift=UP * 0.1), run_time=0.5)
            vo.wait_until("c")
            self.play(FadeIn(quote[1], shift=UP * 0.1), run_time=0.5)
        self.wait(0.3)
        self.sweep()
