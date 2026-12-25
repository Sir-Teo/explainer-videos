from videos.lastten.peigneur.common import *


class Stuck(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("3", "Twenty to five", "四点四十分", shots.rig_night, start=4.0)
        self.mark("rigs:on")
        self.play(FadeIn(clock("4:40")), run_time=0.5)
        with self.voiceover("Thursday, twenty to five in the morning. High on the derrick, someone whistles to the driller. <bookmark mark='a'/>The pipe is stuck, more than twelve hundred feet down.") as vo:
            vo.wait_until("a")
            self.mark("hit:groan")
            t = shade(T("stuck at 1,228 feet", "卡在约375米深处", 44, INK, bold=True).to_corner(DR, buff=0.8), 0.5, 0.5)
            self.play(FadeIn(t), run_time=0.5)
        self.wait(0.8)
        self.hush(0.16)
        self.sweep(run_time=0.5)

        mud = A.Mud().move_to([0, 0, 0]).scale(0.98)
        with self.voiceover("Something else is wrong. When you drill, you pump mud down the pipe, and it comes back up around the outside. <bookmark mark='a'/>Now the mud goes down, "
                            "<bookmark mark='b'/>and it does not come back.") as vo:
            self.play(FadeIn(mud), run_time=0.6)
            vo.wait_until("a")
            mud.lose()
            vo.wait_until("b")
            t = lines(("the mud", "泥浆"), ("is going", "漏到"), ("somewhere", "别处去了"), size=40, color=RED, bold=True).move_to([5.1, -1.6, 0])
            self.play(FadeIn(t), run_time=0.5)
        self.wait(1.4)
        mud.clear_updaters()
        self.play(FadeOut(mud), FadeOut(t), run_time=0.5)

        self.level()
        self.creep(0.0012)
        g = A.Gauge(2.6)
        self.mark("music:stuck")
        with self.voiceover("They pull. The pipe itself weighs seventy-eight thousand pounds. <bookmark mark='a'/>The needle swings past two hundred thousand. They let the line go slack, and it drops. "
                            "<bookmark mark='b'/>And then, while nobody is pulling, it starts to climb again.") as vo:
            self.play(FadeIn(g), run_time=0.5)
            own = lines(("the pipe's", "钻杆"), ("own weight", "自重"), size=36, color=SOFT).move_to([-4.7, 0.6, 0])
            self.play(FadeIn(own), run_time=0.4)
            vo.wait_until("a")
            self.play(FadeOut(own), run_time=0.2)
            g.goal = 225
            self.mark("hit:groan")
            till(self, vo, when(vo, "They let", "他们放松") - 0.1)
            g.goal = 40
            vo.wait_until("b")
            g.goal = 100
            q = lines(("“to the", "“让井队"), ("amazement", "大为吃惊”"), *([] if ZH else [("of the crew”", "")]), size=38, color=INK).move_to([4.95, 0.6, 0])
            self.play(FadeIn(q), run_time=0.6)
        self.wait(1.2)
        self.play(FadeOut(q), run_time=0.3)

        with self.voiceover("At a quarter to six a fresh crew comes on. From under the rig they hear popping sounds. <bookmark mark='a'/>The needle passes four hundred thousand.") as vo:
            self.play(FadeIn(clock("5:45")), run_time=0.4)
            pop = when(vo, "popping", "噼啪")
            till(self, vo, pop - 0.1)
            self.mark("hit:pops")
            g.goal = 240
            vo.wait_until("a")
            g.goal = 432
        self.wait(1.0)

        self.film(shots.rig_lean, dissolve=0.8)
        self.sweep(run_time=0.5)
        self.mark("hit:groan")
        self.wait(0.4)
        with self.voiceover("And the platform begins to lean. That can happen: a few piles sink, and somebody comes and levels it. <bookmark mark='a'/>But the foreman thinks this is far worse. "
                            "<bookmark mark='b'/>The barges are cut loose, a tug pulls them clear, and everybody gets off.") as vo:
            vo.wait_until("b")
        self.wait(2.2)
        self.mark("rigs:off")

        self.mark("music:none")
        self.film(shots.headframe, dissolve=1.0)
        self.wait(0.5)
        self.play(FadeIn(clock(tr("just before 7:00", "快到7:00"))), run_time=0.5)
        with self.voiceover("On the shore, just before seven, the day shift goes down the mine. Forty-eight miners, and three visitors from the university. "
                            "<bookmark mark='a'/>The report records no warning from the rig.") as vo:
            till(self, vo, when(vo, "Forty-eight", "四十八") - 0.1)
            n = VGroup(T("48", None, 72, bold=True), T("+ 3", None, 72, "#9CC7E6", bold=True)).arrange(RIGHT, buff=0.35)
            self.play(FadeIn(shade(n.move_to([5.0, 2.9, 0]), 0.5, 0.5)), run_time=0.5)
            vo.wait_until("a")
        self.wait(2.0)
        self.film(None, dissolve=0.7)
        self.sweep(run_time=0.6)

        self.film(shots.rig_over, start=2.6, dissolve=0.6)
        self.play(FadeIn(clock("7:25")), run_time=0.4)
        self.wait(0.6)
        self.mark("hit:plunge")
        with self.voiceover("Twenty-five minutes later, the rig is gone.") as vo:
            pass
        self.wait(max(0.3, 13.6 - self.film_time()))
        self.film(None, dissolve=0.8)
        self.sweep(run_time=0.7)
