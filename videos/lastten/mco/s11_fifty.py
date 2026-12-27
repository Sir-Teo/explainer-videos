from videos.lastten.mco.common import *


class FiftySeven(StoryScene):
    def construct(self):
        self.chapter("10", "Fifty-seven", "五十七", shot=shots.limb)
        with self.voiceover("While they waited for it to come round, the last hour of radio was worked through. <bookmark mark='a'/>Ninety-five kilometres. <bookmark mark='b'/>And then, fifty-seven.") as vo:
            b = VGroup(A.rung(C.AIM, BLUE, dashed=True, width=4), A.rung(C.SURVIVES, RED, dashed=True, below=True, size=32, gap=0.1))
            self.play(FadeIn(b), run_time=0.5)
            vo.wait_until("a")
            g = A.rung(C.WAITING, AMBER, at=-3.2, size=62)
            self.play(FadeIn(g, shift=DOWN * 0.25), run_time=0.4)
            till(self, vo, when(vo, "fifty-seven", "五十七") - 0.15)
            r = A.rung(C.TRUE, RED, at=-3.2, size=74, width=9, below=True)
            self.mark("hit:wrong")
            self.play(FadeOut(g), FadeIn(r, shift=DOWN * 0.3), run_time=0.35)
        self.wait(2.4)
        self.sweep(run_time=0.5)
        self.film(shots.skim, dissolve=1.0)
        self.mark("music:thinair")
        with self.voiceover("Nobody saw what happened there. It may have been like this. <bookmark mark='a'/>At nearly twenty thousand kilometres an hour, even thin air grows hot.") as vo:
            till(self, vo, when(vo, "It may have been", "也许是这样") - 0.1)
            note = T("A reconstruction. Nobody knows.", "复原画面。没有人知道实情。", 27, "#D5D9E0").to_corner(DR, buff=0.6)
            passing(self, shade(note, 0.35, 0.55), 4.5)
        self.wait(1.0)
        self.mark("fire:on")
        self.film(shots.torn, dissolve=0.7, at=4.2)
        with self.voiceover("The wing would have gone first. <bookmark mark='a'/>And then the rest.") as vo:
            pass
        till_film(self, 4.2)
        self.mark("hit:tear")
        self.wait(3.0)
        self.film(shots.streak, dissolve=0.9)
        with self.voiceover("Perhaps it burned up, and what was left came down.") as vo:
            pass
        self.mark("fire:off")
        self.wait(1.2)
        self.film(shots.adrift, dissolve=1.0)
        with self.voiceover("Perhaps some of it flew out again, past Mars, and round the Sun. <bookmark mark='a'/>To this day, nobody knows.") as vo:
            pass
        self.wait(1.6)
        self.mark("music:none")
        self.film(shots.listening_near, dissolve=1.0)
        self.mark("carrier:on")
        with self.voiceover("At twenty-seven minutes past two, the great dishes listened at the edge of Mars. <bookmark mark='a'/>There was only the hiss of the sky.") as vo:
            till(self, vo, 0.3)
            stamp(self, "2:27", "2:27", 76, DL)
        self.mark("carrier:off")
        self.wait(2.2)
        self.sweep(run_time=0.4)
        self.film(shots.dawn, dissolve=1.4)
        self.mark("music:waiting")
        with self.voiceover("The sun came up. They went on calling, all that day, and the next. <bookmark mark='a'/>Then they stopped.") as vo:
            pass
        self.wait(2.6)
        self.mark("music:none")
        self.film(None, dissolve=1.0)
        self.wait(0.8)
