from videos.lastten.peigneur.common import *


class Cause(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("6", "Who did it?", "是谁干的？", shots.empty, start=0.0)
        self.mark("music:map")
        self.film(None, dissolve=0.8)

        p = A.plan(8.8).move_to([0.9, -0.1, 0])
        at = p.get_center() * 0 + np.array([0.9, -0.1, 0]) + p.x_at
        with self.voiceover("That same afternoon, Texaco gave the position of its well, and somebody drew it on the salt company's own map of the mine. "
                            "<bookmark mark='a'/>They marked it with an X. <bookmark mark='b'/>It fell just inside a part that had already been dug out.") as vo:
            self.play(FadeIn(p), run_time=0.7)
            lab = VGroup(T("the 1,300-foot level", "1300英尺（约400米）层", 32, INK, bold=True).move_to([1.2, 3.25, 0]), T("from above, schematic", "俯视图，示意", 22, FAINT).to_corner(DR, buff=0.35))
            self.play(FadeIn(lab), run_time=0.4)
            vo.wait_until("a")
            x = A.cross(0.30).move_to(at)
            self.play(Create(x[0]), run_time=0.22)
            self.mark("hit:pencil")
            self.play(Create(x[1]), run_time=0.22)
            vo.wait_until("b")
            t = T("well no. 20", "二十号井", 34, RED, bold=True).move_to([-5.35, at[1] + 0.05, 0])
            self.play(FadeIn(t), Create(Line(t.get_right() + RIGHT * 0.1, x.get_left() + LEFT * 0.1, color=RED, stroke_width=4)), run_time=0.5)
        self.wait(1.2)

        with self.voiceover("So the drill went through the roof, and the lake went through the hole. That is how the story is usually told. <bookmark mark='a'/>The investigators did not say that.") as vo:
            vo.wait_until("a")
            self.sweep(run_time=0.5)
            t = T("The report does not say that.", "调查报告没有这么说。", 60, bold=True)
            self.play(FadeIn(t), run_time=0.6)
        self.wait(1.3)
        self.play(FadeOut(t), run_time=0.4)

        cards = VGroup(*[A.corner(k) for k in ("roof", "drill", "both")]).arrange(RIGHT, buff=0.55).move_to([0, 0.55, 0])
        names = VGroup(*[T(e, z, 38, bold=True).next_to(c, DOWN, buff=0.35) for c, (e, z) in zip(cards, (("the mine", "矿井自身"), ("the drill", "钻井"), ("both", "两者都有")))])
        with self.voiceover("They could not rule out the mine. Its own consultants had called the salt unstable. <bookmark mark='a'/>The roof may have begun to fail by itself.") as vo:
            quiet(cards[0])
            self.play(FadeIn(cards[0]), FadeIn(names[0]), run_time=0.6)
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(m) if i < 3 else FadeIn(m, shift=DOWN * 0.5) for i, m in enumerate(cards[0].act)], lag_ratio=0.18), run_time=1.8)
        self.wait(0.5)
        with self.voiceover("They could not ignore the drill. If the X was in the right place, it was there. <bookmark mark='a'/>And it need not even have broken through. Coming close might have been enough.") as vo:
            quiet(cards[1])
            self.play(FadeIn(cards[1]), FadeIn(names[1]), run_time=0.6)
            till(self, vo, when(vo, "If the X", "要是那个") - 0.1)
            bit = cards[1].act
            self.play(Create(bit[0]), run_time=1.0)
            self.play(FadeIn(bit[1]), run_time=0.2)
            vo.wait_until("a")
            top, x = bit[0].get_start(), bit[0].get_start()[0]
            y = cards[1].get_center()[1] + 0.22
            self.play(bit[0].animate.put_start_and_end_on(top, [x, y, 0]), bit[1].animate.move_to([x, y - 0.1, 0]), run_time=0.8)
            gap = VGroup(*[Arc(radius=r, start_angle=-PI * 0.9, angle=PI * 0.8, color=RED, stroke_width=5).move_to(bit[1].get_center() + DOWN * (0.10 + 0.55 * r)) for r in (0.22, 0.40)])
            self.play(LaggedStart(*[FadeIn(q) for q in gap], lag_ratio=0.5), run_time=0.8)
        self.wait(0.5)
        with self.voiceover("Or it was both: a weak roof, with a drill beside it.") as vo:
            quiet(cards[2])
            self.play(FadeIn(cards[2]), FadeIn(names[2]), run_time=0.5)
            self.play(LaggedStart(*[Create(m) if isinstance(m, Line) or i < 3 else FadeIn(m) for i, m in enumerate(cards[2].act)], lag_ratio=0.14), run_time=1.7)
        self.wait(1.2)
        self.mark("music:none")
        self.film(shots.now, dissolve=1.0)
        self.sweep(run_time=0.6)
        self.mark("water:on")
        self.wait(0.6)
        with self.voiceover("Nobody could go and look. The mine was full of water. <bookmark mark='a'/>“It was not possible,” they wrote, “to determine the exact cause.”") as vo:
            vo.wait_until("a")
            q = lines(("“it was not possible", "“无法确定"), ("to determine the exact cause", "这次淹井的"), ("of the inundation”", "确切原因”"), size=50, buff=0.18).move_to([1.7, 2.0, 0])
            self.play(FadeIn(shade(q, 0.6, 0.6)), run_time=0.8)
        self.wait(2.2)
        self.mark("water:off")
        self.film(None, dissolve=0.8)
        self.sweep(run_time=0.5)

        self.mark("music:map")
        with self.voiceover("In nineteen eighty-three the companies settled out of court. Texaco and its drilling contractor paid the salt company thirty-two million dollars. "
                            "<bookmark mark='a'/>The contractor's lawyer still said that a number of experts had concluded the well did not drill into the mine. "
                            "<bookmark mark='b'/>The lawsuits brought by the miners had not been settled.") as vo:
            y = T("1983", "1983年", 40, SOFT, bold=True).move_to([0, 3.35, 0])
            self.play(FadeIn(y), run_time=0.5)
            till(self, vo, when(vo, "Texaco", "德士古") - 0.2)
            who = VGroup(T("Texaco + drilling contractor", "德士古 ＋ 钻井承包商", 36, bold=True), Arrow([0, 0, 0], [1.3, 0, 0], buff=0, color=AMBER, stroke_width=6),
                         T("salt company", "盐业公司", 36, bold=True)).arrange(RIGHT, buff=0.4).move_to([0, 2.45, 0])
            self.play(FadeIn(who[0]), run_time=0.5)
            self.play(FadeIn(who[1], shift=RIGHT * 0.3), FadeIn(who[2]), run_time=0.7)
            till(self, vo, when(vo, "thirty-two", "三千二百万") - 0.2)
            m = T("$32,000,000", "3200万美元", 96, AMBER, bold=True).move_to([0, 1.25, 0])
            self.play(FadeIn(m, scale=1.06), run_time=0.5)
            vo.wait_until("a")
            q = lines(("“the well did not drill", "“这口井并没有"), ("into the salt mine”", "钻进盐矿”"), size=44, buff=0.16).move_to([0, -0.55, 0])
            by = T("the contractor's lawyer, 1983", "钻井承包商的律师，1983年", 25, SOFT).next_to(q, DOWN, buff=0.3)
            self.play(FadeIn(q), FadeIn(by), run_time=0.6)
            vo.wait_until("b")
            w = T("the miners: still waiting", "矿工们：还在等", 42, RED, bold=True).move_to([0, -2.75, 0])
            self.play(FadeIn(w), run_time=0.6)
        self.wait(1.8)
        self.sweep()


def quiet(card):
    """Take the moving parts off a card until they are told."""
    card.remove(card.act)
