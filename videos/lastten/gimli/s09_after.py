from videos.lastten.gimli.common import *


class After(StoryScene):
    def construct(self):
        self.film(shots.at_rest, dissolve=0.6, people=True)
        self.mark("music:after")
        self.wait(1.2)
        self.mark("hit:hiss")
        with self.voiceover("There is a little smoke at the nose, and people from the race track come running with fire extinguishers. The tail is so high in the air that the rear slides "
                            "hang almost straight down, and a few people are hurt a little on the way out. <bookmark mark='a'/>All sixty-nine walk away. So does everyone on the ground.") as vo:
            vo.wait_until("a")
            self.dim(0.6, 1.5)
            n = T("69 of 69", "69人，全部生还", 84 if not ZH else 64, bold=True).move_to([2.9, 2.8, 0])
            self.play(FadeIn(n, shift=UP * 0.2), run_time=0.7)
        self.wait(0.6)
        self.mark("crickets:off")
        self.hush(0.24)
        self.sweep()
        self.chapter("7", "What the inquiry found", "调查的结论")

        rows = [("The spare computer that was not there.", "不在手边的备用计算机。"), ("The breaker that was pushed back in.", "被推回去的断路器。"),
                ("The talk that two people remember differently.", "两个人记忆不同的谈话。"), ("The number that did not say what it was.", "没有写明单位的数字。")]
        pics = [D.processor(0.27), D.breaker("5", 0.26), D.bubble("?", "？", 1.75, size=60).scale(0.55), D.figures("1.77", 30, AMBER)]
        tiles = VGroup()
        for k, (r, p) in enumerate(zip(rows, pics)):
            card = D.rrect(12.0, 1.16, 0.14).move_to([0, 2.35 - 1.36 * k, 0])
            tiles.add(VGroup(card, p.move_to([-5.1, card.get_y(), 0]), T(*r, 32).move_to([-4.1, card.get_y(), 0], aligned_edge=LEFT)))
        with self.voiceover("The inquiry sat for sixty-five days and heard a hundred and twenty-one witnesses. What it found was a chain. <bookmark mark='a'/>The spare computer that was not there. "
                            "<bookmark mark='b'/>The breaker that was pushed back in. <bookmark mark='c'/>The talk that two people remember differently. "
                            "<bookmark mark='d'/>The number that did not say what it was. <bookmark mark='e'/>Break it anywhere, and this is probably an ordinary Saturday flight.") as vo:
            count = T("65 days · 121 witnesses", "65天 · 121名证人", 50, bold=True)
            self.play(FadeIn(count, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("a")
            self.play(FadeOut(count), FadeIn(tiles[0], shift=RIGHT * 0.3), run_time=0.5)
            for m, t in zip("bcd", tiles[1:]):
                vo.wait_until(m)
                self.play(FadeIn(t, shift=RIGHT * 0.3), run_time=0.5)
            vo.wait_until("e")
            links = VGroup(*[Line(tiles[i][0].get_bottom() + LEFT * 5.1, tiles[i + 1][0].get_top() + LEFT * 5.1, color=RED, stroke_width=9) for i in range(3)])
            self.play(Create(links), run_time=0.6)
        self.sweep()
        said = (["“重要的是，不能只去责怪", "少数几个直接参与其中的人，", "而不往更深处看。”"] if ZH else
                ["“It is important not simply to blame", "the few individuals who were", "immediately involved without", "looking beyond them.”"])
        q = lines(*[(x, x) for x in said], size=50, bold=True, buff=0.28)
        by = T("Mr. Justice George Lockwood, Final Report, 1985", "乔治·洛克伍德法官，《最终报告》，1985年", 26, SOFT)
        qq = VGroup(q, by).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        with self.voiceover("The judge wrote that it was important not simply to blame the few individuals who were immediately involved, without looking beyond them, "
                            "to the airline, the regulator and the makers. <bookmark mark='a'/>And he gave the crew their due. Their skill, he said, had averted a major disaster.") as vo:
            self.play(FadeIn(qq, shift=UP * 0.2), run_time=0.9)
            vo.wait_until("a")
            self.play(q.animate.set_color(SOFT), run_time=0.8)
        self.sweep()

        self.film(shots.cruise, start=20.0, dissolve=0.9)
        self.slate("January 2008", "2008年1月", "Its last flight", "最后一次飞行", hold=6)
        self.wait(0.4)
        with self.voiceover("The aircraft was repaired, and it flew for almost twenty-five more years. On its last flight, to a desert in California, there were two passengers "
                            "who knew it well: Robert Pearson and Maurice Quintal."):
            pass
        self.hush(0.20, shot=shots.through_cloud, start=30.0)
        self.sweep()
        big = T("1.77", None, 190, AMBER, bold=True).move_to([0, 0.5, 0])
        what = T("pounds per litre", "磅／升", 50, INK).next_to(big, DOWN, buff=0.45)
        with self.voiceover("And the number was never wrong. <bookmark mark='a'/>It was one point seven seven. <bookmark mark='b'/>It just didn't say of what.") as vo:
            self.play(FadeIn(big, scale=1.08), run_time=0.8)
            vo.wait_until("a")
            self.play(Indicate(big, color=INK, scale_factor=1.06), run_time=0.9)
            vo.wait_until("b")
        self.wait(0.7)
        self.play(FadeIn(what, shift=UP * 0.15), run_time=0.8)
        self.wait(1.8)
        self.film(None, dissolve=1.0)
        self.sweep()
        name = T("THE LAST TEN MINUTES", "最后十分钟", 62 if not ZH else 76, bold=True)
        rule = Line(LEFT * 1.4, RIGHT * 1.4, color=RED, stroke_width=4)
        nxt = T("Next: the Vasa, 1628", "下一集：瓦萨号，1628年", 34, AMBER)
        src = lines(("Source: Final Report of the Board of Inquiry, Government of Canada, April 1985.", "资料来源：加拿大政府调查委员会《最终报告》，1985年4月。"),
                    ("Pictures and map are reconstructions. Every sound was computed.", "画面与地图均为复原。所有声音均由程序合成。"), size=22, color=SOFT, buff=0.16, align=ORIGIN)
        g = VGroup(name, rule, nxt).arrange(DOWN, buff=0.5).move_to([0, 0.7, 0])
        src.move_to([0, -2.7, 0])
        self.play(FadeIn(g), FadeIn(src), run_time=1.0)
        self.wait(7.0)
        self.sweep(run_time=1.2)
        self.wait(1.0)
