from videos.lastten.molasses.common import *


class Hook(StoryScene):
    def construct(self):
        self.film(shots.noon, dissolve=0)
        self.mark("music:noonday")
        self.mark("street:on")
        self.slate("Commercial Street, Boston", "波士顿，商业街", "Wednesday 15 January 1919", "1919年1月15日，星期三", hold=5.5)
        self.wait(1.2)
        with self.voiceover("Boston, the fifteenth of January, nineteen nineteen. It is mild for the middle of winter, and the city is at its lunch. "
                            "<bookmark mark='a'/>The big brown tank beside the elevated railway is full of molasses: two million three hundred thousand gallons of it.") as vo:
            till(self, vo, 6.2)
            note = T("The moving pictures are a reconstruction.", "片中的动态画面均为复原。", 24, "#D5D9E0").to_corner(DR, buff=0.6)
            passing(self, shade(note, 0.35, 0.55), 3.6)
            vo.wait_until("a")
            till(self, vo, when(vo, "two million", "八百七十万") - 0.1)
            n = shade(T("2,300,000 gallons", "870万升", 60, bold=True).to_corner(UL, buff=0.7), 0.6, 0.5)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(0.9)
        self.mark("music:none")
        self.sweep(run_time=0.4)

        self.mark("hit:rumble")
        with self.voiceover("At about half past twelve, people near it hear a rumble. <bookmark mark='a'/>They think it is a train.") as vo:
            c = clock("12:30")
            self.play(FadeIn(c), run_time=0.4)
            vo.wait_until("a")
        self.wait(0.7)
        self.mark("street:off")
        self.film(shots.burst, dissolve=0.35)
        self.mark("hit:rivets")
        self.wait(1.3)
        self.mark("hit:burst")
        self.mark("flood:on")
        self.play(FadeOut(c), run_time=0.3)
        self.wait(6.2)

        self.film(shots.spread, dissolve=0.8)
        self.wait(0.4)
        with self.voiceover("A wave of molasses goes out into the streets. <bookmark mark='a'/>By the usual estimate, it is moving at thirty-five miles an hour.") as vo:
            self.mark("hit:crash")
            vo.wait_until("a")
            till(self, vo, when(vo, "thirty-five", "五十六") - 0.1)
            n = shade(T("35 miles an hour", "时速56公里", 60, bold=True).to_corner(UL, buff=0.7), 0.6, 0.5)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(1.4)
        self.sweep(run_time=0.4)
        self.mark("flood:off")
        self.hush(0.22, 0.25)
        self.wait(0.5)

        with self.voiceover("Everybody knows the saying: as slow as molasses in January. <bookmark mark='a'/>So how could it catch people who were running? "
                            "<bookmark mark='b'/>And who had known that the tank was not safe?") as vo:
            q = T("as slow as molasses in January", "“慢得像一月里的糖蜜”", 56, AMBER, bold=True).move_to([0, 1.9, 0])
            till(self, vo, when(vo, "as slow", "慢得像") - 0.2)
            self.play(FadeIn(q), run_time=0.7)
            vo.wait_until("a")
            a = T("How could it catch them?", "人为什么跑不过它？", 50).move_to([0, 0.1, 0])
            self.play(FadeIn(a, shift=UP * 0.12), run_time=0.5)
            vo.wait_until("b")
            b = T("Who had known?", "谁早就知道？", 50).move_to([0, -1.25, 0])
            self.play(FadeIn(b, shift=UP * 0.12), run_time=0.5)
        self.wait(1.3)
        self.sweep(run_time=0.5)

        self.film(None, dissolve=0.9)
        self.mark("music:noonday")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 46, AMBER, bold=True)
        ttl = T("THE MOLASSES FLOOD", "糖蜜洪水", 104 if not ZH else 130, bold=True)
        rule = Line(LEFT * 1.5, RIGHT * 1.5, color=RED, stroke_width=6)
        year = T("Boston, 1919", "波士顿，1919年", 40, SOFT)
        g = VGroup(name, ttl, rule, year).arrange(DOWN, buff=0.42)
        self.play(FadeIn(name, shift=UP * 0.15), FadeIn(ttl, shift=UP * 0.2), run_time=0.9)
        self.play(Create(rule), FadeIn(year), run_time=0.6)
        self.wait(3.6)
        self.sweep(run_time=0.8)
