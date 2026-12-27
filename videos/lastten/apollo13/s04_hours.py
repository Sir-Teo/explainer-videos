from videos.lastten.apollo13.common import *


class Hours(StoryScene):
    def construct(self):
        self.chapter("3", "Eight hours", "八个小时", shot=shots.pad_evening)
        self.mark("music:pad")
        with self.voiceover("March nineteen seventy, at the Cape. The rocket was on its pad, and all of its tanks were filled for a rehearsal. <bookmark mark='a'/>Afterwards the oxygen had to come out again. "
                            "<bookmark mark='b'/>Tank number one did as it was told. <bookmark mark='c'/>Number two would not.") as vo:
            vo.wait_until("b")
            a = shade(T("No. 1: half emptied", "一号：放掉一半", 48, INK, bold=True), 0.45, 0.45)
            b = shade(T("No. 2: still 92 % full", "二号：还剩92%", 48, RED, bold=True), 0.45, 0.45)
            VGroup(a, b).arrange(DOWN, buff=-0.35, aligned_edge=LEFT).to_corner(DL, buff=0.1)
            self.play(FadeIn(a), run_time=0.4)
            vo.wait_until("c")
            self.play(FadeIn(b), run_time=0.4)
        self.wait(0.9)
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.7)
        lev, hot, char = ValueTracker(0.92), ValueTracker(0.0), ValueTracker(0.0)
        tk = always_redraw(lambda: A.tank(lev.get_value(), hot.get_value(), char.get_value(), crooked=1.0).move_to([-3.6, -0.3, 0]))
        with self.voiceover("In space, nobody would ever need to empty it. And to change the shelf would take two days, and might break something else. <bookmark mark='a'/>So they thought of another way: "
                            "<bookmark mark='b'/>switch the heater on, and boil it dry.") as vo:
            self.play(FadeIn(tk), run_time=0.5)
            till(self, vo, when(vo, "two days", "两天") - 0.1)
            c = T("change it: 45 hours", "更换：至少45小时", 44, SOFT, bold=True).move_to([3.2, 1.9, 0])
            self.play(FadeIn(c), run_time=0.4)
            vo.wait_until("b")
            h = T("or boil it dry", "或者：把它煮干", 52, "#FF9A62", bold=True).move_to([3.2, 0.7, 0])
            self.play(FadeIn(h), hot.animate.set_value(0.32), run_time=0.9)
        self.wait(0.5)
        with self.voiceover("It took eight hours. <bookmark mark='a'/>And it should have been safe, because on the heater there was a small switch. At the warmth of a summer's day, it would open, <bookmark mark='b'/>and cut the power off.") as vo:
            self.play(FadeOut(VGroup(c, h)), lev.animate.set_value(0.62), run_time=1.2)
            vo.wait_until("a")
            op = ValueTracker(0.0)
            sw = always_redraw(lambda: A.contacts(op.get_value(), 5.6).move_to([3.2, 0.9, 0]))
            till(self, vo, when(vo, "small switch", "小开关") - 0.2)
            self.play(FadeIn(sw), run_time=0.4)
            t = T("opens at 80 °F", "27℃时断开", 48, BLUE, bold=True).move_to([3.2, -1.2, 0])
            till(self, vo, when(vo, "summer's", "夏天") - 0.1)
            self.play(FadeIn(t), run_time=0.4)
            vo.wait_until("b")
            self.play(op.animate.set_value(1.0), run_time=0.4)
        self.wait(1.0)
        self.sweep()
        with self.voiceover("But years before, a number had been changed. In flight, the heaters would run on twenty-eight volts. At the launch pad, they would now be given sixty-five. "
                            "<bookmark mark='a'/>The order went out to alter the tank to suit. <bookmark mark='b'/>The switch was never altered. "
                            "<bookmark mark='c'/>The firm that made the tank missed it. The firm that made the ship missed it. And NASA missed it.") as vo:
            p, q = A.plug("28", BLUE).move_to([-2.6, 1.4, 0]), A.plug("65", RED).move_to([2.6, 1.4, 0])
            pl, ql = T("volts, in flight", "伏，飞行中", 36, SOFT).next_to(p, DOWN, buff=0.25), T("volts, on the pad", "伏，发射台上", 36, SOFT).next_to(q, DOWN, buff=0.25)
            self.play(FadeIn(p, scale=0.8), run_time=0.6)
            till(self, vo, when(vo, "twenty-eight", "二十八") - 0.5)
            self.play(FadeIn(pl), run_time=0.4)
            till(self, vo, when(vo, "sixty-five", "六十五") - 0.4)
            self.play(FadeIn(q), FadeIn(ql), run_time=0.4)
            vo.wait_until("b")
            n = T("the switch: made for 30", "那个开关：只按30伏造的", 50, INK, bold=True).move_to([0, -1.55, 0])
            self.play(FadeIn(n), run_time=0.4)
            who = VGroup(*[T(e, z, 40, SOFT, bold=True) for e, z in (("Beech", "贮箱厂"), ("North American", "飞船厂"), ("NASA", "航天局"))]).arrange(RIGHT, buff=1.1).move_to([0, -2.85, 0])
            vo.wait_until("c")
            for m, e, z in zip(who, ("The firm that made the tank", "The firm that made the ship", "And NASA"), ("造贮箱的", "造飞船的", "航天局")):
                till(self, vo, when(vo, e, z) - 0.05)
                self.play(FadeIn(m), run_time=0.3)
        self.wait(1.5)
        self.sweep()
        with self.voiceover("So when the tank grew warm, and the switch began to open, there were sixty-five volts across the gap. <bookmark mark='a'/>A spark jumped, and two points of metal melted into one. "
                            "<bookmark mark='b'/>From that moment, nothing would turn the heat off.") as vo:
            op, weld, spark = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
            k = [0]

            def draw():
                k[0] += 1
                return A.contacts(op.get_value(), 5.8, weld.get_value(), spark.get_value(), k[0] // 2).scale(1.7).move_to([0, 0.3, 0])
            sw = always_redraw(draw)
            self.play(FadeIn(sw), run_time=0.5)
            till(self, vo, when(vo, "began to open", "刚要断开") - 0.1)
            self.play(op.animate.set_value(0.16), run_time=0.9)
            till(self, vo, when(vo, "sixty-five", "六十五") - 0.1)
            v = T("65 volts", "65伏", 56, RED, bold=True).move_to([0, -2.95, 0])
            self.play(FadeIn(v), run_time=0.3)
            vo.wait_until("a")
            self.mark("hit:spark")
            spark.set_value(1.0)
            self.play(weld.animate.set_value(1.0), op.animate.set_value(0.0), run_time=0.9)
            self.play(spark.animate.set_value(0.0), run_time=0.4)
            vo.wait_until("b")
            w = T("welded shut", "焊死了", 60, RED, bold=True).move_to([0, -2.95, 0])
            self.play(FadeOut(v), FadeIn(w), run_time=0.4)
        self.wait(1.5)
        self.sweep()
        with self.voiceover("There was a gauge. Its needle went up to the end of the scale, and stayed there, <bookmark mark='a'/>and nobody saw what that meant. "
                            "<bookmark mark='b'/>Inside, the heater was still climbing, probably to a thousand degrees. <bookmark mark='c'/>It baked the covering of the wires, until it cracked, and fell away.") as vo:
            lev, hot, char, hand = ValueTracker(0.35), ValueTracker(0.35), ValueTracker(0.0), ValueTracker(0.3)
            tk = always_redraw(lambda: A.tank(lev.get_value(), hot.get_value(), char.get_value(), crooked=1.0).move_to([-3.6, -0.3, 0]))
            dl = always_redraw(lambda: A.dial(hand.get_value(), r=1.75).move_to([3.3, 1.2, 0]))
            self.play(FadeIn(tk), FadeIn(dl), run_time=0.5)
            self.play(hand.animate.set_value(1.0), run_time=2.0)
            e = T("the end of the scale", "到头了", 42, BLUE, bold=True).move_to([3.3, -1.05, 0])
            vo.wait_until("a")
            self.play(FadeIn(e), run_time=0.4)
            vo.wait_until("b")
            self.play(hot.animate.set_value(1.0), lev.animate.set_value(0.0), run_time=1.8)
            n = T("1,000 °F", "540℃", 76, RED, bold=True).move_to([3.3, -2.3, 0])
            self.play(FadeIn(n), run_time=0.4)
            vo.wait_until("c")
            self.play(char.animate.set_value(1.0), run_time=max(1.0, vo.duration - vo.elapsed() - 0.3))
        self.wait(1.6)
        self.sweep()
        self.film(shots.pad_near, dissolve=0.9)
        with self.voiceover("Then they filled it with oxygen again. <bookmark mark='a'/>Lovell had been told about the trouble with it. He could have asked them to change it. <bookmark mark='b'/>“The truth is,” he wrote, “I went along.”") as vo:
            vo.wait_until("b")
            till(self, vo, when(vo, "I went along", "我也就同意") - 0.1)
            said(self, "“I went along.”", "“我也就同意了。”", INK, 54)
        self.mark("music:none")
        self.wait(1.0)
        self.sweep(run_time=0.4)
        self.film(shots.liftoff, dissolve=0.6)
        self.mark("rocket:on")
        self.wait(2.2)
        with self.voiceover("On the eleventh of April, they flew.") as vo:
            pass
        self.wait(4.2)
        self.mark("rocket:off")
        self.film(None, dissolve=1.0)
        self.wait(0.8)
