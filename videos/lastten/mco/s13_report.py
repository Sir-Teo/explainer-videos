from videos.lastten.mco.common import *


class Report(StoryScene):
    def construct(self):
        self.chapter("12", "The weather on Mars", "火星的天气", shot=shots.planet)
        with self.voiceover("The lander that was following it was lost too, ten weeks later, when it tried to land. <bookmark mark='a'/>That was another mistake altogether.") as vo:
            pass
        self.wait(1.6)
        self.film(shots.later, dissolve=1.2)
        self.mark("music:report")
        with self.voiceover("Then, in two thousand and six, a new ship went into orbit round Mars. <bookmark mark='a'/>It carried a camera built as a copy of the one that was lost, and an instrument to do the work of the other.") as vo:
            till(self, vo, 0.4)
            self.slate("Mars Reconnaissance Orbiter", "火星勘测轨道飞行器", "2006", "2006年", hold=4.5)
        self.wait(1.0)
        self.film(shots.planet_low, dissolve=1.2)
        with self.voiceover("It saw the dust, and the clouds, and the ice at the poles come and go. <bookmark mark='a'/>And every week, there was a weather report from Mars.") as vo:
            pass
        self.wait(2.4)
        self.mark("music:none")
        self.film(shots.sundown, dissolve=1.6)
        self.wait(1.0)
        self.mark("music:sundown")
        with self.voiceover("Somewhere on that red ground, or somewhere round the Sun, is what is left of the first one. <bookmark mark='a'/>It had done its sums correctly, all the way.") as vo:
            pass
        till_film(self, 20.0)
        self.wait(4.5)
        self.mark("music:none")
        self.film(None, dissolve=1.6)
        self.wait(0.9)
        self.mark("music:rest")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 44, AMBER, bold=True)
        ttl = T("MARS CLIMATE ORBITER", "火星气候探测者号", 68 if not ZH else 80, bold=True)
        src = lines(("From the reports of NASA's Mishap Investigation Board (1999, 2000), NASA's press kits and releases,", "依据美国航天局事故调查委员会的两份报告（1999年、2000年）、该局的新闻资料，"),
                    ("James Oberg in IEEE Spectrum (1999), and Euler, Jolly and Curtis of the project (2001).", "詹姆斯·奥伯格在《科技纵览》上的调查（1999年），以及项目成员的回顾论文（2001年）。"),
                    ("Mars is drawn from NASA's MOLA heights and Solar System Scope's map (CC BY 4.0).", "火星依据美国航天局的激光测高数据和 Solar System Scope 的地图（CC BY 4.0）绘制。"),
                    ("The moving pictures are reconstructions.", "动态画面均为复原。"), size=19 if not ZH else 21, color=SOFT, buff=0.13)
        end = T("The end of the first season", "第一季 完", 32, INK, bold=True)
        g = VGroup(name, ttl, src, end).arrange(DOWN, buff=0.45)
        self.play(FadeIn(g[:2]), run_time=1.0)
        self.play(FadeIn(src), FadeIn(end), run_time=0.8)
        self.wait(6.5)
        self.play(FadeOut(g), run_time=1.0)
        self.wait(0.3)
