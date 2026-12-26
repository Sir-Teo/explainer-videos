from videos.lastten.citicorp.common import *


class Ella(StoryScene):
    def construct(self):
        self.chapter("8", "Ella", "艾拉", shot=shots.coming)
        self.mark("music:watch")
        ny = map_mark((40.758, -73.970), "New York", "纽约", 34)
        self.play(FadeIn(ny), run_time=0.4)
        with self.voiceover("Friday the first of September. Before it was light, the forecasters brought the news that everybody had been dreading. <bookmark mark='a'/>Ella: winds of a hundred and twenty-five miles an hour, and New York ahead of it.") as vo:
            vo.wait_until("a")
            till(self, vo, when(vo, "a hundred and", "时速两百") - 0.1)
            n = shade(T("125 miles an hour", "时速200公里", 54, bold=True).to_corner(DL, buff=0.8), 0.5, 0.5)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(1.2)
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.8)
        with self.voiceover("At half past six the emergency group met. “Everybody was sweating blood,” said LeMessurier. <bookmark mark='a'/>How strong was the tower now? <bookmark mark='b'/>The worst joints were done. "
                            "<bookmark mark='c'/>With the block working, he told them, it would stand a storm that comes once in two hundred years.") as vo:
            c = clock("6:30")
            self.play(FadeIn(c), run_time=0.4)
            tw = A.Tower(6.6, (-2.9, -3.45))
            self.play(FadeIn(VGroup(tw.ground, tw.core, tw.legs, tw.frame)), run_time=0.6)
            vo.wait_until("b")
            self.play(LaggedStart(*[tw.braces[k].animate.set_color(GREEN) for k in (2, 3, 1)], lag_ratio=0.5), run_time=1.5)
            vo.wait_until("c")
            till(self, vo, when(vo, "once in two", "两百年") - 0.1)
            n = VGroup(T("200 years", "200年一次", 76, GREEN, bold=True), T("in July: 16, or 55 with the block", "7月时：16年；滑块运转时55年", 32, SOFT)).arrange(DOWN, buff=0.3).move_to([3.3, 0.2, 0])
            self.play(FadeIn(n), run_time=0.5)
        self.wait(1.4)
        with self.voiceover("Nobody could say that Ella was not that storm. <bookmark mark='a'/>There was nothing left to do but watch.") as vo:
            pass
        self.wait(0.8)
        self.sweep(run_time=0.5)

        self.film(shots.ella, dissolve=0.9)
        path = track(self)
        day = always_redraw(lambda: shade(T(*date_of(shots.day_run(self.film_time())), 44, AMBER, bold=True).move_to([-6.5, 3.3, 0], aligned_edge=UL), 0.4, 0.5))
        self.add(path, day)
        self.play(FadeIn(ny), run_time=0.4)
        till_film(self, 4.6)
        with self.voiceover("Off the Carolinas, it slowed. For a day it hardly moved. <bookmark mark='a'/>Then it turned away, north-east, out to sea.") as vo:
            pass
        till_film(self, 15.2)
        with self.voiceover("At its nearest it was more than four hundred miles off.") as vo:
            pass
        till_film(self, 18.4)
        path.clear_updaters()
        self.mark("music:none")
        self.sweep(run_time=0.4)

        self.film(shots.saturday, dissolve=1.2)
        self.mark("music:morning")
        self.wait(1.2)
        with self.voiceover("“Saturday,” said LeMessurier, <bookmark mark='a'/>“was the most beautiful day that the world's ever seen.”") as vo:
            pass
        self.wait(2.6)
        with self.voiceover("On the thirteenth of September the watch was called off. In October the last plate was welded on. <bookmark mark='a'/>By then the tower could stand a storm that comes once in seven hundred years.") as vo:
            vo.wait_until("a")
            till(self, vo, when(vo, "once in seven", "七百年") - 0.1)
            n = shade(T("700 years", "700年一次", 64, bold=True).to_corner(DL, buff=0.75), 0.6, 0.55)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(2.2)
        self.mark("music:none")
        self.sweep()
        self.film(None, dissolve=1.0)
        self.wait(0.6)
