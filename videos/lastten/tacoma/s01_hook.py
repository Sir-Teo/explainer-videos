from videos.lastten.tacoma.common import *


class Hook(StoryScene):
    def construct(self):
        self.film(shots.ribbon, dissolve=0)
        self.mark("gale:on")
        self.mark("steel:on")
        self.slate("Tacoma, Washington", "美国华盛顿州，塔科马", "Thursday 7 November 1940", "1940年11月7日，星期四", hold=5.5)
        self.wait(1.4)
        with self.voiceover("Puget Sound, in the state of Washington. The seventh of November, nineteen forty, a little after ten in the morning. "
                            "<bookmark mark='a'/>This is the third-longest bridge in the world, and it is four months old.") as vo:
            till(self, vo, 5.6)
            note = T("The moving pictures are a reconstruction.", "片中的动态画面均为复原。", 24, "#D5D9E0").to_corner(DR, buff=0.6)
            passing(self, shade(note, 0.35, 0.55), 3.2)
            vo.wait_until("a")
            till(self, vo, when(vo, "four months", "四个月") - 0.15)
            n = stamp(self, "4 months old", "建成四个月", 58, UL)
        self.wait(0.8)
        self.sweep(run_time=0.4)

        self.film(shots.along, dissolve=0.8)
        with self.voiceover("The roadway is concrete and steel, and it is turning over like a ribbon. <bookmark mark='a'/>One edge stands twenty-eight feet above the other. "
                            "<bookmark mark='b'/>Then it goes back, and over to the other side, every five seconds.") as vo:
            vo.wait_until("a")
            n = stamp(self, "28 feet", "8.5米", 70, DL)
            vo.wait_until("b")
            till(self, vo, when(vo, "every five", "每五秒") - 0.1)
            n2 = stamp(self, "every 5 seconds", "5秒一次", 70, DR, by=0.62 if not ZH else 0.75)
        self.wait(1.0)
        self.sweep(run_time=0.4)

        self.film(shots.left_behind, dissolve=0.7)
        with self.voiceover("There is a car on it. The driver has climbed out, and is crawling away on his hands and knees. <bookmark mark='a'/>His daughter's dog is still inside.") as vo:
            pass
        self.wait(1.6)

        self.film(shots.far_side, dissolve=0.8)
        self.mark("music:gale")
        with self.voiceover("The wind is blowing at forty-two miles an hour. <bookmark mark='a'/>The bridge was built to stand a hundred.") as vo:
            till(self, vo, when(vo, "forty-two", "六十八") - 0.1)
            a = T("wind today: 42 mph", "今天的风：时速68公里", 50, INK, bold=True)
            b = T("built for: 100 mph", "设计能承受：时速160公里", 50, BLUE, bold=True)
            g = VGroup(a, b).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_corner(DL, buff=0.75)
            pa, pb = shade(a, 0.5, 0.45), shade(b, 0.5, 0.45)
            self.play(FadeIn(pa), run_time=0.4)
            vo.wait_until("a")
            self.play(FadeIn(pb), run_time=0.4)
        self.wait(0.9)
        self.sweep(run_time=0.4)
        self.hush(0.26, 0.4)
        with self.voiceover("So why is it tearing itself apart? <bookmark mark='a'/>And there is a man standing on it, this morning, who has seen this before. <bookmark mark='b'/>Why has he come too late?") as vo:
            q = T("Why is it tearing itself apart?", "它为什么会把自己撕碎？", 54, bold=True).move_to([0, 1.1, 0])
            self.play(FadeIn(q, shift=UP * 0.12), run_time=0.5)
            vo.wait_until("b")
            r = T("Who knew, and why was it too late?", "谁早就知道？为什么还是晚了？", 54, bold=True).move_to([0, -0.9, 0])
            self.play(FadeIn(r, shift=UP * 0.12), run_time=0.5)
        self.wait(1.3)
        self.mark("steel:off")
        self.mark("gale:off")
        self.sweep(run_time=0.5)

        self.film(None, dissolve=0.9)
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 46, AMBER, bold=True)
        ttl = lines(("THE TACOMA", ""), ("NARROWS BRIDGE", ""), size=80, bold=True, align=ORIGIN) if not ZH else T("", "塔科马海峡大桥", 108, bold=True)
        rule = Line(LEFT * 1.5, RIGHT * 1.5, color=RED, stroke_width=6)
        year = T("Washington State, 1940", "美国华盛顿州，1940年", 40, SOFT)
        g = VGroup(name, ttl, rule, year).arrange(DOWN, buff=0.42)
        self.play(FadeIn(name, shift=UP * 0.15), FadeIn(ttl, shift=UP * 0.2), run_time=0.9)
        self.play(Create(rule), FadeIn(year), run_time=0.6)
        self.wait(3.8)
        self.sweep(run_time=0.8)
