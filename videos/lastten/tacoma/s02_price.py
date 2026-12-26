from videos.lastten.tacoma.common import *


class Price(StoryScene):
    def construct(self):
        self.chapter("1", "A bridge to fit a price", "按价钱造的桥", shot=shots.narrows)
        self.mark("music:narrows")
        with self.voiceover("West of Tacoma, the sea runs through a channel a little less than a mile wide. <bookmark mark='a'/>For years the only way over was a ferry, and people on both shores wanted a bridge.") as vo:
            pass
        self.wait(0.8)
        self.film(shots.plan_state, dissolve=1.0)
        with self.voiceover("The state's bridge engineer, Clark Eldridge, drew one. <bookmark mark='a'/>Under its road ran a steel truss, twenty-five feet deep: tall, stiff, and open to the wind. "
                            "<bookmark mark='b'/>It would cost eleven million dollars.") as vo:
            vo.wait_until("a")
            till(self, vo, when(vo, "twenty-five", "七米六") - 0.1)
            a = stamp(self, "a truss 25 feet deep", "7.6米高的钢桁架", 54, DL)
            vo.wait_until("b")
            till(self, vo, when(vo, "eleven", "一千一百万") - 0.1)
            b = stamp(self, "$11 million", "1100万美元", 64, UR)
        self.wait(1.0)
        self.sweep(run_time=0.4)
        self.hush(0.22, 0.3)
        with self.voiceover("The money was to come from the government in the other Washington, and for the government that was too much. <bookmark mark='a'/>Engineers in New York had said that they could do it for seven.") as vo:
            n = T("$11 million", "1100万美元", 74, INK, bold=True).move_to([0, 1.2, 0])
            self.play(FadeIn(n), run_time=0.5)
            vo.wait_until("a")
            till(self, vo, when(vo, "seven", "七百万") - 0.2)
            cut = Line(n.get_left() + LEFT * 0.2, n.get_right() + RIGHT * 0.2, color=RED, stroke_width=9)
            m = T("$7 million", "700万美元", 92, BLUE, bold=True).move_to([0, -0.9, 0])
            self.play(Create(cut), FadeIn(m, shift=UP * 0.15), run_time=0.5)
        self.wait(0.9)
        self.sweep(run_time=0.4)
        with self.voiceover("The one who designed it was Leon Moisseiff. <bookmark mark='a'/>He had had a hand in almost every great suspension bridge of the age, <bookmark mark='b'/>and there was no bigger name.") as vo:
            nm = T("Leon Moisseiff", "利昂·莫伊塞夫", 72, bold=True).move_to([0, 2.5, 0])
            self.play(FadeIn(nm), run_time=0.5)
            vo.wait_until("a")
            rows = lines(("Manhattan Bridge, 1909", "曼哈顿大桥，1909年"), ("George Washington Bridge, 1931", "乔治·华盛顿大桥，1931年"), ("Golden Gate Bridge, 1937", "金门大桥，1937年"), ("Bronx–Whitestone Bridge, 1939", "布朗克斯－白石大桥，1939年"), size=42, color=SOFT, buff=0.24, align=LEFT).move_to([0, -0.7, 0])
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.5), run_time=2.4)
        self.wait(0.9)
        self.sweep(run_time=0.4)

        self.film(shots.plan_built, dissolve=1.0)
        with self.voiceover("He took the truss away. In its place he put two plain steel plates, one along each side of the road, <bookmark mark='a'/>only eight feet deep. "
                            "<bookmark mark='b'/>Bridges had been growing slimmer for thirty years, and this was the slimmest of all. <bookmark mark='c'/>He called it the most beautiful in the world.") as vo:
            vo.wait_until("a")
            a = stamp(self, "plates 8 feet deep", "2.4米高的钢板", 54, DL)
            vo.wait_until("b")
            till(self, vo, when(vo, "slimmest of all", "最纤细的一座") - 0.3)
            self.sweep(run_time=0.3)
            self.film(shots.slender, dissolve=0.9)
        self.wait(1.3)
        self.film(None, dissolve=0.9)
        self.wait(0.5)
        with self.voiceover("His reasoning was good, as far as it went. A long bridge is so heavy that its own weight holds it steady, so it hardly needs stiffening. "
                            "<bookmark mark='a'/>And he checked it against the wind: a hundred miles an hour, pushing from the side and never letting up. <bookmark mark='b'/>It would lean over a little, and hold.") as vo:
            s = A.section("plate", 6.4).move_to([1.2, 0.1, 0])
            self.play(FadeIn(s), run_time=0.6)
            wt = Arrow([1.2, -1.0, 0], [1.2, -3.0, 0], color=INK, stroke_width=12, buff=0)
            wl = T("its own weight", "自身重量", 36, INK).next_to(wt, RIGHT, buff=0.3)
            till(self, vo, when(vo, "own weight", "自身的重量") - 0.1)
            self.play(GrowFromEdge(wt, UP), FadeIn(wl), run_time=0.6)
            vo.wait_until("a")
            ar = VGroup(*[Arrow([-6.4, y, 0], [-2.7, y, 0], color=BLUE, stroke_width=11, buff=0) for y in (0.75, 0.05, -0.65)])
            al = T("100 mph, steady", "时速160公里，持续不断", 36, BLUE, bold=True).next_to(ar, UP, buff=0.35).align_to(ar, LEFT)
            self.play(LaggedStart(*[GrowFromEdge(q, LEFT) for q in ar], lag_ratio=0.15), FadeIn(al), run_time=0.8)
            vo.wait_until("b")
            self.play(VGroup(s).animate.shift(RIGHT * 0.45), VGroup(wt, wl).animate.shift(RIGHT * 0.45), run_time=0.8)
            ok = T("it holds", "撑得住", 48, BLUE, bold=True).move_to([1.65, 2.2, 0])
            self.play(FadeIn(ok), run_time=0.4)
        self.wait(1.1)
        self.sweep()

        with self.voiceover("One man was uneasy. An engineer named Condron read the plans for the people lending the money, and noticed how narrow it was. <bookmark mark='a'/>The Golden Gate Bridge is forty-seven times as long as it is wide. "
                            "<bookmark mark='b'/>This one was seventy-two. Nobody had ever built such a thing.") as vo:
            r = A.ribbons().move_to([0, 0.1, 0])
            self.play(FadeIn(r[0]), run_time=0.5)
            vo.wait_until("a")
            self.play(FadeIn(r[1]), run_time=0.5)
            vo.wait_until("b")
            self.play(FadeIn(r[2]), run_time=0.5)
        self.wait(1.0)
        with self.voiceover("He advised them to make it wider. But in view of Mr. Moisseiff's reputation, he wrote, <bookmark mark='a'/>“I hesitate to make any criticism.” <bookmark mark='b'/>It was built as drawn.") as vo:
            vo.wait_until("a")
            self.play(FadeOut(r[0]), FadeOut(r[1]), r[2].animate.move_to([0, 1.6, 0]), run_time=0.6)
            q = T("“I hesitate to make any criticism…”", "“我不大愿意提出批评……”", 52, BLUE, bold=True).move_to([0, -0.5, 0])
            c = T("T. L. Condron, September 1938", "康德伦，1938年9月", 28, SOFT).next_to(q, DOWN, buff=0.35)
            self.play(FadeIn(q), FadeIn(c), run_time=0.5)
        self.wait(1.4)
        self.mark("music:none")
        self.sweep()
