from videos.lastten.molasses.common import *


class Wave(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("5", "The wave", "巨浪")
        self.film(shots.window, dissolve=1.0)
        self.mark("hit:rumble")
        with self.voiceover("Across the street from the tank, Robert Burnett is at dinner with his family. He hears a rumble, and takes it for a train.") as vo:
            pass
        rest = shots.WINDOW_AT - self.film_time()
        if rest > 0:
            self.wait(rest)
        self._film.now[1] = max(self._film.now[1], shots.WINDOW_AT)
        self.mark("hit:burst")
        self.mark("flood:on")
        self.wait(0.5)
        with self.voiceover("“Then it became dark,” he said. <bookmark mark='a'/>“I looked out the windows, and saw this great black wave coming.”") as vo:
            vo.wait_until("a")
            q = lines(*((("", "“我朝窗外一看，"), ("", "一道巨大的黑浪，"), ("", "正涌过来。”")) if ZH else (("“I looked out", ""), ("the windows,", ""), ("and saw this", ""), ("great black", ""), ("wave coming.”", ""))), size=44, buff=0.2)
            q.move_to([-6.6, 0.3, 0], aligned_edge=LEFT)
            self.play(FadeIn(q), run_time=0.6)
        self.wait(0.9)
        with self.voiceover("They ran for the stairs, but the molasses was already at the top of them. <bookmark mark='a'/>So they went up, on to the roof.") as vo:
            self.mark("hit:crash")
        self.sweep(run_time=0.4)
        self.mark("flood:off")

        self.film(shots.track, dissolve=0.7)
        self.mark("hit:elevated")
        self.wait(1.2)
        self.mark("hit:burst")
        self.mark("flood:on")
        self.wait(0.7)
        self.mark("hit:brakes")
        with self.voiceover("On the elevated railway a train is coming. A plate of the tank is thrown against the line, and shears through one of the columns. <bookmark mark='a'/>The track sags. "
                            "<bookmark mark='b'/>The train stops just short of it.") as vo:
            pass
        self.wait(1.6)

        self.film(shots.plan, dissolve=0.8)
        self.mark("music:load")
        secs = always_redraw(lambda: T(f"{max(0.0, min(99, self.film_time() - shots.PLAN_FROM)):.0f} s", f"{max(0.0, min(99, self.film_time() - shots.PLAN_FROM)):.0f}秒", 64, AMBER, bold=True).move_to([-6.7, 3.6, 0], aligned_edge=UL))
        with self.voiceover("This is our own calculation, on the engineers' plan, at its real speed. <bookmark mark='a'/>It crosses Commercial Street in two seconds. "
                            "<bookmark mark='b'/>In five, it is fifty metres from where the tank stood.") as vo:
            names = VGroup(T("Commercial Street", "商业街", 27, bold=True).rotate(-0.30).move_to(shots.on_plan(88, -55)), T("harbour", "港口", 27, "#8FC1E6", bold=True).move_to(shots.on_plan(66, 54)),
                           T("elevated", "高架铁路", 24, "#8FD6C6", bold=True).move_to(shots.on_plan(-66, -58)), T("paving yard", "铺路工场", 24, bold=True).move_to(shots.on_plan(44, -8)))
            self.play(FadeIn(names), FadeIn(secs), run_time=0.4)
        self.wait(1.0)
        with self.voiceover("How does molasses move like that? Because it was standing five storeys high, and it is half as heavy again as water. "
                            "<bookmark mark='a'/>When the wall goes, all that weight falls outwards. For the first few seconds, being sticky hardly holds it back. "
                            "<bookmark mark='b'/>It comes at you as water would. Then, when you are in it, it is molasses again.") as vo:
            till(self, vo, when(vo, "half as heavy", "重将近") - 0.3)
            w = shade(T("44% heavier than water", "比水重44%", 44, bold=True).move_to([3.7, -1.2, 0]), 0.4, 0.7)
            self.play(FadeIn(w), run_time=0.5)
            vo.wait_until("b")
            self.play(FadeOut(w), run_time=0.4)
        self.wait(1.0)
        secs.clear_updaters()
        self.mark("music:none")
        self.mark("flood:off")

        self.film(shots.aftermath, dissolve=1.0)
        self.sweep(run_time=0.6)
        self.wait(0.6)
        with self.voiceover("Patrolman Frank McManus was a hundred feet away when something wet hit him in the back. He turned, saw the tank coming down on the railway, and ran up a side street. "
                            "<bookmark mark='a'/>Then he found a telephone.") as vo:
            pass
        self.wait(0.9)
        self.film(shots.house, dissolve=0.9)
        with self.voiceover("Martin Clougherty had been asleep, on the third floor. “I awoke in several feet of molasses,” he said. “I thought I was overboard.” "
                            "<bookmark mark='a'/>The wave had thrown his house against the railway. <bookmark mark='b'/>His mother, Bridget, was dead.") as vo:
            till(self, vo, when(vo, "I awoke", "我醒来") - 0.2)
            q = shade(VGroup(lines(("“I awoke in several feet", "“我醒来的时候，泡在"), ("of molasses.”", "几尺深的糖蜜里。”"), size=46, buff=0.16), T("Martin Clougherty", "马丁·克洛赫蒂", 27, "#D5D9E0")).arrange(DOWN, buff=0.25, aligned_edge=LEFT).to_corner(UL, buff=0.75), 0.6, 0.6)
            self.play(FadeIn(q), run_time=0.5)
            vo.wait_until("a")
            self.play(FadeOut(q), run_time=0.4)
        self.wait(1.4)
        self.film(None, dissolve=1.2)
        with self.voiceover("Maria Di Stasio had her brother Antonio with her. “Mary ran toward the tank,” he said. “I ran the other way.” "
                            "<bookmark mark='a'/>It threw him down, and he lived. <bookmark mark='b'/>Maria and Pasquale did not.") as vo:
            till(self, vo, when(vo, "Mary ran", "玛丽往") - 0.2)
            q = VGroup(lines(("“Mary ran toward the tank.", "“玛丽往罐子那边跑。"), ("I ran the other way.”", "我往另一边跑。”"), size=54, buff=0.2), T("Antonio Di Stasio", "安东尼奥·迪斯塔西奥", 30, SOFT)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
            self.play(FadeIn(q), run_time=0.7)
        self.wait(2.2)
        self.sweep(run_time=0.9)
