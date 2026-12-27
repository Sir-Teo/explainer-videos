from videos.lastten.apollo13.common import *


class Blackout(StoryScene):
    def clock(self, start: float, rate: float = 1.0, color=AMBER):
        """Minutes and seconds since they met the air, running."""
        t = [start]
        m = always_redraw(lambda: shade(T(f"{int(t[0]) // 60}:{int(t[0]) % 60:02d}", None, 84, color, bold=True).to_corner(UR, buff=0.75), 0.4, 0.45))
        m.add_updater(lambda _, dt: t.__setitem__(0, t[0] + rate * dt), index=0)
        m.t = t
        return m

    def construct(self):
        self.chapter("10", "No signal", "没有信号", shot=shots.alone)
        with self.voiceover("Now there was only one small cabin, falling. <bookmark mark='a'/>When it met the air, the air round it would glow, and no radio can be heard through that. <bookmark mark='b'/>It should last a little over three minutes.") as vo:
            vo.wait_until("b")
            till(self, vo, when(vo, "a little over", "三分多钟") - 0.1)
            stamp(self, "silence: until 3:38", "无声：到3分38秒为止", 52, DL, BLUE)
        self.wait(0.8)
        self.sweep(run_time=0.4)
        with self.voiceover("Shortly before, Swigert had spoken to Houston. “I know all of us here want to thank all you guys down there, <bookmark mark='a'/>for the very fine job you did.”") as vo:
            vo.wait_until("a")
            said(self, "“…for the very fine job you did.”", "“……你们干得真好。”")
        self.wait(1.4)
        self.sweep(run_time=0.4)
        self.film(shots.entry, dissolve=0.9)
        self.mark("fire:on")
        self.wait(1.0)
        c = self.clock(0)
        self.play(FadeIn(c), run_time=0.3)
        self.wait(8.0)
        self.mark("fire:off")
        self.play(FadeOut(c), run_time=0.3)
        self.film(shots.room_uneasy, dissolve=0.9)
        c = self.clock(3 * 60 + 31)
        self.add(c)
        with self.voiceover("Three minutes. Three and a half. <bookmark mark='a'/>Now.") as vo:
            pass
        self.wait(2.4)
        c.clear_updaters()
        self.remove(c)
        self.film(shots.empty_sky, dissolve=0.9)
        c = self.clock(4 * 60 + 8, color=RED)
        self.add(c)
        with self.voiceover("Nobody answered.") as vo:
            pass
        self.wait(5.0)
        self.remove(c)
        self.film(shots.room_low, dissolve=0.9)
        c = self.clock(5 * 60 + 11.2, color=RED)
        self.add(c)
        self.wait(4.2)
        with self.voiceover("“Odyssey, Houston, standing by.”") as vo:
            said(self, "“Odyssey, Houston standing by. Over.”", "“奥德赛，休斯敦在等你。请讲。”")
        self.wait(2.2)
        self.sweep(c, run_time=0.25)
        with self.voiceover("“Okay, Joe.”") as vo:
            m = said(self, "“Okay, Joe.”", "“好的，乔。”", GREEN, 66)
        self.mark("music:down")
        self.wait(2.4)
        self.sweep(run_time=0.4)
        self.film(shots.room, dissolve=1.0, start=14.0)
        with self.voiceover("It was Swigert. They were a minute and three quarters late, and it has never been quite settled why. <bookmark mark='a'/>As the ship slowed down, it had rained in the cabin: all the water on the cold walls came down at once.") as vo:
            vo.wait_until("a")
            self.film(shots.empty_sky, dissolve=1.0, start=12.0)
        self.wait(0.6)
        self.film(shots.chutes_below, dissolve=1.0)
        with self.voiceover("Everybody could see them now, <bookmark mark='a'/>under three good parachutes.") as vo:
            vo.wait_until("a")
            self.film(shots.chutes, dissolve=1.0)
        self.wait(3.0)
        self.film(shots.splash, dissolve=0.8, start=0.0, at=3.6)
        till_film(self, 3.6)
        self.mark("hit:sea")
        self.wait(3.2)
        with self.voiceover("It was seven minutes past noon in Houston. <bookmark mark='a'/>They had been gone for not quite six days.") as vo:
            pass
        self.wait(1.4)
        self.film(shots.afloat, dissolve=1.2)
        self.wait(5.6)
        self.mark("music:none")
        self.film(None, dissolve=1.2)
        self.wait(0.8)
