from videos.lastten.citicorp.common import *


class Hook(StoryScene):
    def construct(self):
        self.film(shots.before_dawn, dissolve=0)
        self.mark("music:midtown")
        self.mark("city:on")
        self.slate("Midtown Manhattan", "纽约，曼哈顿中城", "Friday 1 September 1978", "1978年9月1日，星期五", hold=5.5)
        self.wait(1.2)
        with self.voiceover("New York, the first of September, nineteen seventy-eight, an hour before dawn. "
                            "<bookmark mark='a'/>The silver tower with the sloping top is the seventh-tallest building in the world. It opened less than a year ago.") as vo:
            till(self, vo, 6.2)
            note = T("The moving pictures are a reconstruction.", "片中的动态画面均为复原。", 24, "#D5D9E0").to_corner(DR, buff=0.6)
            passing(self, shade(note, 0.35, 0.55), 3.4)
            vo.wait_until("a")
            till(self, vo, when(vo, "seventh-tallest", "世界第七") - 0.1)
            n = shade(T("7th-tallest in the world", "世界第七高楼", 54, bold=True).to_corner(UL, buff=0.7), 0.6, 0.5)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(1.0)
        self.mark("music:none")
        self.mark("city:off")
        self.sweep(run_time=0.4)

        self.film(shots.coming, dissolve=0.9)
        self.mark("music:watch")
        with self.voiceover("Seven hundred miles to the south there is a hurricane. <bookmark mark='a'/>Its name is Ella, and it is heading for New York.") as vo:
            ny = map_mark((40.758, -73.970), "New York", "纽约", 34)
            self.play(FadeIn(ny), run_time=0.5)
            vo.wait_until("a")
            el = shade(T("Ella", "艾拉", 48, RED, bold=True).move_to([3.7, -2.65, 0]), 0.45, 0.45)
            self.play(FadeIn(el), run_time=0.4)
        self.wait(1.6)
        self.sweep(run_time=0.4)

        self.film(shots.close_night, dissolve=0.9)
        self.mark("arc:on")
        with self.voiceover("And for three weeks, every night, while the city sleeps, men have been welding inside that tower. "
                            "<bookmark mark='a'/>Its own engineer has worked out that a storm strong enough to bring it down, if the power failed, <bookmark mark='b'/>comes to New York about once every sixteen years.") as vo:
            vo.wait_until("b")
            till(self, vo, when(vo, "once every", "每十六年") - 0.15)
            n = shade(T("once every 16 years", "16年一次", 64, bold=True).to_corner(DL, buff=0.75), 0.6, 0.55)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(1.5)
        self.sweep(run_time=0.4)
        self.mark("arc:off")
        self.hush(0.20, 0.25)
        self.wait(0.4)

        with self.voiceover("The people who work there have been told that there is no danger. <bookmark mark='a'/>So how does a finished tower turn out to be too weak? "
                            "<bookmark mark='b'/>And if you were the first to know it, whom would you tell?") as vo:
            till(self, vo, when(vo, "there is no", "没有危险") - 0.2)
            q = T("“There is no danger.”", "“没有危险。”", 60, BLUE, bold=True).move_to([0, 1.9, 0])
            self.play(FadeIn(q), run_time=0.6)
            vo.wait_until("a")
            a = T("How can a finished tower be too weak?", "建好的大楼，怎么会不够结实？", 46).move_to([0, 0.1, 0])
            self.play(FadeIn(a, shift=UP * 0.12), run_time=0.5)
            vo.wait_until("b")
            b = T("Whom would you tell?", "你会告诉谁？", 46).move_to([0, -1.2, 0])
            self.play(FadeIn(b, shift=UP * 0.12), run_time=0.5)
        self.wait(1.4)
        self.sweep(run_time=0.5)

        self.film(None, dissolve=0.9)
        self.mark("music:midtown")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 46, AMBER, bold=True)
        ttl = lines(("THE TOWER AT", "花旗中心"), ("CITICORP CENTER", "大厦"), size=80 if not ZH else 110, bold=True, align=ORIGIN) if not ZH else T("", "花旗中心大厦", 116, bold=True)
        rule = Line(LEFT * 1.5, RIGHT * 1.5, color=RED, stroke_width=6)
        year = T("New York, 1978", "纽约，1978年", 40, SOFT)
        g = VGroup(name, ttl, rule, year).arrange(DOWN, buff=0.42)
        self.play(FadeIn(name, shift=UP * 0.15), FadeIn(ttl, shift=UP * 0.2), run_time=0.9)
        self.play(Create(rule), FadeIn(year), run_time=0.6)
        self.wait(3.8)
        self.sweep(run_time=0.8)
