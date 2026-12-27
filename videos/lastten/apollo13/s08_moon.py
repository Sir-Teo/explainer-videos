from videos.lastten.apollo13.common import *


class RoundMoon(StoryScene):
    def construct(self):
        self.chapter("7", "Round the Moon", "绕过月球", shot=shots.far_side)
        with self.voiceover("The next evening, they went behind the Moon. <bookmark mark='a'/>Houston could not hear them any more.") as vo:
            pass
        self.wait(2.6)
        self.film(shots.far_on, dissolve=1.2)
        with self.voiceover("Swigert and Haise had never seen it before, and they stood at the windows with their cameras. <bookmark mark='a'/>Lovell had, and he was thinking of the next burn. "
                            "<bookmark mark='b'/>“If we don't make this next maneuver correctly,” he said, “you won't get your pictures developed.”") as vo:
            till(self, vo, when(vo, "you won't get", "你们的照片") - 0.1)
            said(self, "“…you won't get your pictures developed!”", "“……你们的照片，就没人冲洗了！”")
        self.wait(0.9)
        self.sweep(run_time=0.4)
        with self.voiceover("“Well,” they said, “you've been here before, and we haven't.”") as vo:
            pass
        self.wait(1.4)
        self.film(shots.earthrise, dissolve=1.2)
        self.mark("music:home")
        self.wait(1.2)
        with self.voiceover("Then they came round the edge of it. <bookmark mark='a'/>And there was home.") as vo:
            pass
        self.wait(3.2)
        self.film(shots.burn, dissolve=1.0)
        with self.voiceover("Two hours later the engine burned again, for four minutes and a half. It saved them ten hours. <bookmark mark='a'/>They were going to need them.") as vo:
            till(self, vo, when(vo, "ten hours", "十个小时") - 0.1)
            stamp(self, "10 hours sooner", "早到10小时", 60, DL, GREEN)
        self.wait(1.2)
        self.sweep(run_time=0.4)
        self.film(shots.homeward, dissolve=1.0)
        self.mark("music:cold")
        with self.voiceover("To make the batteries last, they turned off nearly everything: the computer, the heaters, most of the lights. "
                            "<bookmark mark='a'/>Now Aquarius lived on less than four hundred watts: <bookmark mark='b'/>about as much as a few light bulbs.") as vo:
            vo.wait_until("a")
            self.hush(0.25, 0.4)
            b = VGroup(*[A.bulb(1.0) for _ in range(5)]).arrange(RIGHT, buff=0.55).scale(0.95).move_to([0, 0.7, 0])
            n = T("less than 400 watts", "不到400瓦", 64, AMBER, bold=True).move_to([0, -1.6, 0])
            self.play(FadeIn(n), run_time=0.4)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(q) for q in b], lag_ratio=0.25), run_time=1.0)
        self.wait(0.9)
        self.sweep()
        self.film(shots.wet, dissolve=0.9)
        with self.voiceover("It grew cold. In Odyssey it went down to forty-three degrees, and the walls ran with water. <bookmark mark='a'/>They were drinking six ounces a day, each: less than one cup. <bookmark mark='b'/>And they hardly slept.") as vo:
            till(self, vo, when(vo, "forty-three", "六摄氏度") - 0.1)
            a = stamp(self, "43 °F", "6℃", 76, DL, BLUE)
            vo.wait_until("a")
            b = stamp(self, "6 oz of water a day", "每天180毫升水", 50, DR, BLUE)
        self.wait(2.0)
        self.mark("music:none")
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.8)
        self.wait(0.3)
