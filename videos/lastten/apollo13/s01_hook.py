from videos.lastten.apollo13.common import *


class Hook(StoryScene):
    def construct(self):
        self.film(shots.coast, dissolve=0)
        self.mark("hum:on")
        self.slate("On the way to the Moon", "飞往月球途中", "Monday 13 April 1970", "1970年4月13日，星期一", hold=5.5)
        self.wait(1.4)
        with self.voiceover("The thirteenth of April, nineteen seventy, two hundred thousand miles from the Earth. "
                            "<bookmark mark='a'/>Three men on their way to the Moon have just said good night to everybody at home, on television.") as vo:
            till(self, vo, 5.4)
            note = T("The moving pictures are a reconstruction.", "片中的动态画面均为复原。", 24, "#D5D9E0").to_corner(DR, buff=0.6)
            passing(self, shade(note, 0.35, 0.55), 3.0)
        self.wait(0.6)
        self.film(None, dissolve=0.6)
        with self.voiceover("Hardly anybody saw it. Men had already walked on the Moon twice, <bookmark mark='a'/>and none of the American networks had put them on the air.") as vo:
            tv = A.television(7.6).move_to([0, 0.1, 0])
            self.play(FadeIn(tv), run_time=0.4)
            vo.wait_until("a")
            ball = VGroup(tv.picture[0].copy().set_fill("#3E7A45", 1), Circle(1.0).set_fill("#A9794B", 1).set_stroke(width=0).stretch(1.5, 0).move_to(tv.picture[0]).shift(DOWN * 0.4), Circle(0.36).set_fill("#F4F4F0", 1).set_stroke("#C4392B", 4).move_to(tv.picture[0]).shift(UP * 0.75))
            word = T("BASEBALL", "棒球赛", 38, INK, bold=True).move_to(tv.picture[0]).shift(DOWN * 1.05)
            self.play(FadeOut(tv.picture), FadeIn(VGroup(ball, word)), run_time=0.25)
            self.bring_to_front(tv.scan)
        self.wait(0.8)
        self.sweep(run_time=0.4)

        self.film(shots.room, dissolve=0.7)
        with self.voiceover("In Houston, the controllers had one more small thing to ask of them before they went to sleep. <bookmark mark='a'/>Would they please stir up their oxygen tanks?") as vo:
            till(self, vo, 0.4)
            self.slate("Mission Control, Houston", "休斯敦，任务控制中心", hold=3.6)
            vo.wait_until("a")
            q = said(self, "“…stir up your cryo tanks.”", "“……搅一搅低温贮箱。”")
        self.wait(0.9)
        self.sweep(run_time=0.4)
        self.film(shots.bang, dissolve=0.7, start=0.0, at=11.3)
        with self.voiceover("One of them turned a switch. <bookmark mark='a'/>For a minute and a half, nothing happened.") as vo:
            pass
        self.mark("hum:off")
        till_film(self, 11.28)
        self.mark("hit:bang")
        self.wait(4.6)
        self.mark("music:lost")
        with self.voiceover("“Houston,” said the commander, James Lovell, “we've had a problem.”") as vo:
            q = said(self, "“Houston, we've had a problem.”", "“休斯敦，我们出问题了。”", AMBER, 50)
        self.wait(1.0)
        self.sweep(run_time=0.4)
        self.film(shots.window, dissolve=0.9)
        with self.voiceover("Fourteen minutes later he looked out of the window, and saw something streaming away from his ship, into the dark. <bookmark mark='a'/>It was their oxygen.") as vo:
            pass
        self.wait(1.6)
        self.hush(0.30, 0.4)
        with self.voiceover("What had happened to that tank, before it ever left the ground? <bookmark mark='a'/>And how do three people come home from the Moon in half a ship?") as vo:
            q = T("What had happened to the tank?", "那个贮箱，出过什么事？", 50 if not ZH else 58, bold=True).move_to([0, 1.1, 0])
            self.play(FadeIn(q, shift=UP * 0.12), run_time=0.5)
            vo.wait_until("a")
            r = T("How do you come home in half a ship?", "只剩半艘船，怎么回家？", 50 if not ZH else 58, bold=True).move_to([0, -0.9, 0])
            self.play(FadeIn(r, shift=UP * 0.12), run_time=0.5)
        self.wait(1.3)
        self.sweep(run_time=0.5)

        self.film(None, dissolve=0.9)
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 46, AMBER, bold=True)
        ttl = T("APOLLO 13", "阿波罗13号", 120, bold=True)
        rule = Line(LEFT * 1.5, RIGHT * 1.5, color=RED, stroke_width=6)
        year = T("11 – 17 April 1970", "1970年4月11日至17日", 40, SOFT)
        g = VGroup(name, ttl, rule, year).arrange(DOWN, buff=0.42)
        self.play(FadeIn(name, shift=UP * 0.15), FadeIn(ttl, shift=UP * 0.2), run_time=0.9)
        self.play(Create(rule), FadeIn(year), run_time=0.6)
        self.wait(3.8)
        self.sweep(run_time=0.8)
