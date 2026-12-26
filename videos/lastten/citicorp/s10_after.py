from videos.lastten.citicorp.common import *


class After(StoryScene):
    def construct(self):
        self.chapter("9", "Seventeen years", "十七年")
        self.mark("music:doubt")
        with self.voiceover("Nobody went to court. LeMessurier's insurers paid the bank two million dollars. <bookmark mark='a'/>And the people who had worked in the tower that summer, and lived beside it, <bookmark mark='b'/>were not told.") as vo:
            yr = lambda s, x: VGroup(Dot([x, 0, 0], 0.13, color=INK), T(s, None, 48, bold=True).move_to([x, 0.6, 0]))
            ln = Line([-5.6, 0, 0], [5.6, 0, 0], color="#5D6B7C", stroke_width=5)
            a, b = yr("1978", -5.0), yr("1995", 5.0)
            self.play(Create(ln), FadeIn(a), run_time=0.8)
            vo.wait_until("b")
            n = T("17 years", "17年", 76, RED, bold=True).move_to([0, -1.2, 0])
            br = Line([-5.0, 0, 0], [5.0, 0, 0], color=RED, stroke_width=10)
            self.play(Create(br), run_time=1.0)
            self.play(FadeIn(n), run_time=0.4)
        self.wait(0.6)
        with self.voiceover("Not until nineteen ninety-five, when a magazine printed the story. <bookmark mark='a'/>Engineering schools have taught it ever since, as a lesson in owning up. "
                            "<bookmark mark='b'/>Others ask why, if it was so honest, it stayed a secret.") as vo:
            self.play(FadeIn(b), run_time=0.4)
            vo.wait_until("a")
            t1 = T("an engineer owned up", "一位工程师承认了错误", 40, GREEN, bold=True).move_to([-3.4, 2.4, 0])
            self.play(FadeIn(t1), run_time=0.4)
            vo.wait_until("b")
            t2 = T("the public was not told", "公众却不知情", 40, RED, bold=True).move_to([3.4, 2.4, 0])
            self.play(FadeIn(t2), run_time=0.4)
        self.wait(1.5)
        self.sweep()

        with self.voiceover("And the student? Nobody had kept the name. Two people have since been put forward. <bookmark mark='a'/>Diane Hartley wrote a thesis on the tower at Princeton, and had asked his New York office about the wind on the corners. "
                            "<bookmark mark='b'/>Lee DeCarolis, a first-year student in New Jersey, remembers making the call.") as vo:
            ph = A.telephone(3.2).move_to([0, 1.9, 0])
            self.play(FadeIn(ph), run_time=0.5)
            vo.wait_until("a")
            h = VGroup(T("Diane Hartley", None, 48, bold=True), T("Princeton", "普林斯顿大学", 32, SOFT)).arrange(DOWN, buff=0.2).move_to([-3.4, -1.3, 0])
            self.play(FadeIn(h), run_time=0.4)
            vo.wait_until("b")
            d = VGroup(T("Lee DeCarolis", None, 48, bold=True), T("New Jersey", "新泽西理工学院", 32, SOFT)).arrange(DOWN, buff=0.2).move_to([3.4, -1.3, 0])
            for m, n in zip(d, h):  # the two names stand on one line, whatever hangs below it
                m.align_to(n, UP)
            self.play(FadeIn(d), run_time=0.4)
        self.wait(1.4)
        self.sweep()

        with self.voiceover("There is one more turn. In twenty nineteen, government engineers worked it out again, on a model of much the same shape. <bookmark mark='a'/>The wind on the corner came out weaker than the wind on the flat side. Not stronger. "
                            "<bookmark mark='b'/>If they are right, the tower had never needed the plates.") as vo:
            bars = lambda v, x, c, en, zh: VGroup(Rectangle(width=1.7, height=v, fill_color=c, fill_opacity=1, stroke_width=0).move_to([x, -2.1, 0], aligned_edge=DOWN), T(en, zh, 34, bold=True).move_to([x, -2.6, 0]))
            hd = T("wind load, NIST, 2019", "风荷载，美国国家标准与技术研究院，2019年", 30, SOFT).move_to([0, 3.0, 0])
            f = bars(4.2, -2.4, BLUE, "flat side", "正面")
            g = bars(4.2 * 0.75, 2.4, RED, "corner", "墙角")
            year = T("2019", None, 150, INK, bold=True).move_to([0, 0.2, 0])
            self.play(FadeIn(year, scale=0.92), run_time=0.7)
            till(self, vo, when(vo, "worked it", "重新算") - 0.1)
            self.play(FadeOut(year, target_position=hd, scale=0.25), FadeIn(hd), run_time=0.6)
            self.play(GrowFromEdge(f[0], DOWN), FadeIn(f[1]), run_time=0.8)
            vo.wait_until("a")
            self.play(GrowFromEdge(g[0], DOWN), FadeIn(g[1]), run_time=0.8)
            m = T("20–30% less", "少20%–30%", 40, RED, bold=True).next_to(g[0], UP, buff=0.25)
            self.play(FadeIn(m), run_time=0.4)
        self.wait(1.3)
        with self.voiceover("Nobody outside can check it against the first tests. Those have never been published.") as vo:
            pass
        self.wait(1.0)
        self.mark("music:none")

        self.film(shots.today, dissolve=1.2)
        self.sweep(run_time=0.6)
        self.mark("city:on")
        self.wait(1.4)
        with self.voiceover("So he may have been wrong about the danger. <bookmark mark='a'/>But he could not know that. What he had was a sum, and it said that people could die. "
                            "<bookmark mark='b'/>He checked it. <bookmark mark='c'/>And then he told them.") as vo:
            vo.wait_until("c")
        self.wait(5.5)
        self.mark("city:off")
        self.film(None, dissolve=1.6)
        self.wait(0.9)
        self.mark("music:morning")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 44, AMBER, bold=True)
        ttl = T("THE TOWER AT CITICORP CENTER", "花旗中心大厦", 52 if not ZH else 80, bold=True)
        src = lines(("From Joe Morgenstern, “The Fifty-Nine-Story Crisis” (The New Yorker, 1995), the New York", "依据乔·摩根斯特恩《五十九层楼的危机》（《纽约客》，1995年）、"),
                    ("Landmarks Preservation Commission (2016), NIST (2019) and NOAA's hurricane records.", "纽约市地标保护委员会（2016年）和美国国家标准与技术研究院（2019年）的报告，"),
                    ("The moving pictures are reconstructions.", "以及美国国家海洋和大气管理局的飓风记录。动态画面均为复原。"), size=21, color=SOFT, buff=0.12)
        nxt = T("Next: The Tacoma Narrows Bridge", "下一集：塔科马海峡大桥", 32, INK, bold=True)
        g = VGroup(name, ttl, src, nxt).arrange(DOWN, buff=0.45)
        self.play(FadeIn(g[:2]), run_time=1.0)
        self.play(FadeIn(src), FadeIn(nxt), run_time=0.8)
        self.wait(6.5)
        self.play(FadeOut(g), run_time=1.0)
        self.wait(0.3)
