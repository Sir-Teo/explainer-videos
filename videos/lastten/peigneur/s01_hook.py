from videos.lastten.peigneur.common import *


class Hook(StoryScene):
    def construct(self):
        self.film(shots.dawn, dissolve=0)
        self.mark("music:bayou")
        self.mark("water:on")
        self.slate("Lake Peigneur, Louisiana", "路易斯安那州，佩尼尔湖", "Thursday 20 November 1980", "1980年11月20日，星期四", hold=5.5)
        self.wait(1.4)
        with self.voiceover("Louisiana, the twentieth of November, nineteen eighty. It is just after dawn, on a wide and shallow lake. <bookmark mark='a'/>And an oil rig is starting to lean.") as vo:
            vo.wait_until("a")
            note = T("The moving pictures are a reconstruction.", "片中的动态画面均为复原。", 24, "#D5D9E0").to_corner(DR, buff=0.6)
            passing(self, shade(note, 0.35, 0.55), 3.4)

        run = 14.5
        self.film(shots.rig_over, dissolve=0.7)
        self.mark("music:none")
        self.mark("hit:groan")
        self.play(FadeIn(clock("7:25")), run_time=0.6)
        with self.voiceover("At twenty-five past seven, two supervisors from the oil company watch it go over.") as vo:
            till(self, vo, 3.4)
            self.mark("hit:plunge")
        rest = run - self.film_time()
        if rest > 0.3:
            self.wait(rest)
        self.sweep(run_time=0.4)

        self.film(shots.rig_gone, dissolve=0.6)
        self.wait(0.6)
        with self.voiceover("The water here is less than eleven feet deep. <bookmark mark='a'/>A tower that falls into it should be lying there, with most of it in the air. "
                            "<bookmark mark='b'/>It is gone.") as vo:
            d = T("less than 11 feet deep", "水深不到3.4米", 44, BLUE, bold=True).to_corner(DL, buff=0.8)
            d = shade(d, 0.5, 0.5)
            till(self, vo, when(vo, "less", "不到") - 0.1)
            self.play(FadeIn(d), run_time=0.5)
            vo.wait_until("b")
            self.play(FadeOut(d), run_time=0.4)
        self.wait(1.3)

        self.film(shots.whirl, dissolve=1.0)
        self.mark("roar:on")
        self.mark("music:whirl")
        self.wait(0.5)
        with self.voiceover("Within hours the whole lake will follow it down. <bookmark mark='a'/>A thousand acres of water. Barges, trees, and the ground the trees stood on.") as vo:
            vo.wait_until("a")
            n = shade(T("1,000 acres", "4平方公里", 60, bold=True).to_corner(DL, buff=0.8), 0.6, 0.5)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(0.6)
        self.sweep(run_time=0.4)
        self.mark("roar:off")

        self.film(shots.rooms, dissolve=1.0)
        self.mark("mine:on")
        self.wait(0.6)
        with self.voiceover("Where does it all go? <bookmark mark='a'/>Under the lake there is a salt mine. This morning, fifty-one people are inside it.") as vo:
            vo.wait_until("a")
            till(self, vo, when(vo, "fifty-one", "五十一") - 0.1)
            n = shade(T("51", None, 130, bold=True).move_to([5.0, 1.8, 0]), 0.6, 0.45)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(0.8)
        self.dim(0.25, 1.2)
        self.play(FadeOut(n), run_time=0.8)
        self.mark("hit:low")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 44, AMBER, bold=True)
        ttl = T("LAKE PEIGNEUR", "佩尼尔湖", 110, bold=True)
        g = VGroup(name, ttl).arrange(DOWN, buff=0.4)
        rule = Line(LEFT * 1.4, RIGHT * 1.4, color=RED, stroke_width=4).next_to(g, DOWN, buff=0.5)
        year = T("1980", None, 44, "#D5D9E0").next_to(rule, DOWN, buff=0.38)
        VGroup(g, rule, year).move_to([0, 0.1, 0])
        self.play(FadeIn(name, shift=UP * 0.2), run_time=0.9)
        self.play(FadeIn(ttl, scale=1.05), Create(rule), run_time=1.3)
        self.play(FadeIn(year), run_time=0.5)
        self.wait(1.6)
        self.mark("mine:off")
        self.mark("water:off")
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.9)
        self.wait(0.2)
