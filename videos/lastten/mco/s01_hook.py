from videos.lastten.mco.common import *


class Hook(StoryScene):
    def construct(self):
        self.film(shots.burning, dissolve=0)
        self.mark("carrier:on")
        self.slate("Mars", "火星", "Thursday 23 September 1999", "1999年9月23日，星期四", hold=5.5)
        self.wait(1.0)
        self.mark("music:arrive")
        with self.voiceover("The twenty-third of September, nineteen ninety-nine. In California it is two o'clock in the morning. "
                            "<bookmark mark='a'/>Near Mars, a small spacecraft has turned its engine to the front, and is firing it.") as vo:
            till(self, vo, 5.6)
            note = T("The moving pictures are a reconstruction.", "片中的动态画面均为复原。", 24, "#D5D9E0").to_corner(DR, buff=0.6)
            passing(self, shade(note, 0.35, 0.55), 3.0)
        self.wait(0.6)
        self.film(shots.burning_near, dissolve=0.9)
        with self.voiceover("It has come six hundred and sixty-nine million kilometres. <bookmark mark='a'/>Now it has sixteen minutes to slow down enough to stay.") as vo:
            till(self, vo, when(vo, "six hundred", "六亿") - 0.1)
            g = stamp(self, "669 million km", "6.69亿公里", 60, DL)
            vo.wait_until("a")
            self.play(FadeOut(g), run_time=0.3)
            stamp(self, "16 minutes", "16分钟", 60, DL, AMBER)
        self.wait(0.6)
        self.sweep(run_time=0.4)
        self.film(shots.occult, dissolve=0.9, at=5.0)
        with self.voiceover("Four minutes later, its voice disappears. <bookmark mark='a'/>That was expected. It has gone behind the planet.") as vo:
            pass
        till_film(self, 5.0)
        self.mark("carrier:off")
        self.mark("hit:gone")
        self.mark("music:none")
        self.wait(1.6)
        self.film(shots.pasadena, dissolve=0.9)
        with self.voiceover("Only, it went <bookmark mark='a'/>forty-nine seconds too soon.") as vo:
            vo.wait_until("a")
            stamp(self, "49 seconds early", "早了49秒", 66, DL, RED)
        self.wait(1.5)
        self.sweep(run_time=0.4)
        self.film(shots.listening, dissolve=0.9)
        self.mark("music:waiting")
        with self.voiceover("In twenty-one minutes it should come out on the other side, and call. <bookmark mark='a'/>Twenty-one minutes passed.") as vo:
            pass
        self.wait(1.0)
        self.film(shots.empty, dissolve=1.0)
        self.wait(1.4)
        with self.voiceover("Nothing came.") as vo:
            pass
        self.wait(1.8)
        self.hush(0.30, 0.4)
        with self.voiceover("Where was it? <bookmark mark='a'/>And how do you lose a spacecraft because two rooms full of clever people did not mean the same thing by a number?") as vo:
            q = T("Where was it?", "它在哪里？", 58 if not ZH else 66, bold=True).move_to([0, 1.3, 0])
            self.play(FadeIn(q, shift=UP * 0.12), run_time=0.5)
            vo.wait_until("a")
            r = VGroup(T("How do you lose a spacecraft", "怎么会因为一个数字，", 50 if not ZH else 58, bold=True), T("over the meaning of a number?", "丢掉一艘飞船？", 50 if not ZH else 58, bold=True)).arrange(DOWN, buff=0.28).move_to([0, -0.9, 0])
            self.play(FadeIn(r, shift=UP * 0.12), run_time=0.5)
        self.wait(1.3)
        self.mark("music:none")
        self.sweep(run_time=0.5)

        self.film(None, dissolve=0.9)
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 46, AMBER, bold=True)
        ttl = T("MARS CLIMATE ORBITER", "火星气候探测者号", 72 if not ZH else 104, bold=True)
        rule = Line(LEFT * 1.5, RIGHT * 1.5, color=RED, stroke_width=6)
        year = T("23 September 1999", "1999年9月23日", 40, SOFT)
        g = VGroup(name, ttl, rule, year).arrange(DOWN, buff=0.42)
        self.play(FadeIn(name, shift=UP * 0.15), FadeIn(ttl, shift=UP * 0.2), run_time=0.9)
        self.play(Create(rule), FadeIn(year), run_time=0.6)
        self.wait(3.8)
        self.sweep(run_time=0.8)
