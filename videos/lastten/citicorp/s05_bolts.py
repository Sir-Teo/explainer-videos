from videos.lastten.citicorp.common import *


class Bolts(StoryScene):
    def construct(self):
        self.chapter("4", "Bolts", "螺栓")
        self.mark("music:doubt")
        with self.voiceover("In May he had been planning two towers for Pittsburgh. The steel company was worried about the price of all that welding. So he rang his New York office, to ask how the welds had gone at Citicorp. "
                            "<bookmark mark='a'/>“Oh, didn't you know?” they said. “They were changed.”") as vo:
            j = A.joint("weld", 8.0).move_to([0, 1.2, 0])
            self.play(FadeIn(j), run_time=0.5)
            l = T("welded", "焊接", 48, bold=True).next_to(j, DOWN, buff=0.4)
            self.play(FadeIn(l), run_time=0.3)
            vo.wait_until("a")
            b = D.bubble("", "", w=7.2, tail=-1, size=42, rows=[("“Oh, didn't you know?", "“哦，你不知道吗？"), ("They were changed.”", "已经改了。”")]).move_to([0, -2.1, 0])
            self.play(FadeIn(b, shift=UP * 0.15), run_time=0.5)
        self.wait(1.0)
        with self.voiceover("The builders had asked to use bolts. Bolts were cheaper, and quite good enough. His New York office had said yes, <bookmark mark='a'/>four years ago. Nobody had thought to tell him.") as vo:
            k = A.joint("bolt", 8.0).move_to(j)
            self.play(FadeOut(b), FadeOut(j[3]), FadeOut(l), run_time=0.4)
            self.play(FadeIn(k[3]), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(q, scale=1.7) for q in k.bolts], lag_ratio=0.12), run_time=0.9)
            l2 = T("bolted", "用螺栓", 48, bold=True).next_to(k, DOWN, buff=0.4)
            self.play(FadeIn(l2), run_time=0.3)
            vo.wait_until("a")
            y = T("1 August 1974", "1974年8月1日", 44, AMBER, bold=True).move_to([0, -2.2, 0])
            self.play(FadeIn(y), run_time=0.4)
        self.wait(1.2)
        self.mark("music:none")
        self.sweep()

        self.mark("music:leverage")
        s = A.Scale(-3.6, 1.35)
        u = s.U
        lab = lambda en, zh, y, c: T(en, zh, 34, c, bold=True).move_to([-4.0, y, 0], aligned_edge=RIGHT)
        num = lambda f, y, c: always_redraw(lambda: T(f"{f():.0f}", None, 60, c, bold=True).move_to([s.l + s.pull.get_value() * u + 0.35, y, 0], aligned_edge=LEFT))
        with self.voiceover("Here is why that mattered. The wind pulls a brace apart. <bookmark mark='a'/>The weight of the building squeezes it together. "
                            "<bookmark mark='b'/>The bolts have to hold only the difference.") as vo:
            head = T("the strain on one brace, in round numbers", "一根斜撑受的力（示意数字）", 28, SOFT).move_to([0, 3.1, 0])
            self.add(s)
            till(self, vo, when(vo, "The wind", "风要把") - 0.2)
            w = lab("wind", "风，往外拉", s.t, BLUE)
            self.play(FadeIn(w), FadeIn(head), s.pull.animate.set_value(100), run_time=1.0)
            n1 = num(s.pull.get_value, s.t, BLUE)
            self.play(FadeIn(n1), run_time=0.3)
            vo.wait_until("a")
            w2 = lab("weight", "重量，往里压", s.t - 1.5, "#B9C2CD")
            self.play(FadeIn(w2), s.push.animate.set_value(75), run_time=0.9)
            n2 = T("75", None, 60, "#B9C2CD", bold=True).move_to([s.l + 75 * u + 0.35, s.t - 1.5, 0], aligned_edge=LEFT)
            self.play(FadeIn(n2), run_time=0.3)
            vo.wait_until("b")
            w3 = lab("bolts", "留给螺栓", s.t - 3.0, RED)
            self.play(FadeIn(w3), s.shown.animate.set_value(1.0), run_time=0.7)
            n3 = always_redraw(lambda: T(f"{s.pull.get_value() - 75:.0f}", None, 60, RED, bold=True).move_to([s.l + s.pull.get_value() * u + 0.35, s.t - 3.0, 0], aligned_edge=LEFT))
            self.play(FadeIn(n3), run_time=0.3)
        self.wait(1.0)
        with self.voiceover("Now let the wind pull forty per cent harder. <bookmark mark='a'/>The building gets no heavier. "
                            "<bookmark mark='b'/>All of the extra lands on the bolts. <bookmark mark='c'/>Forty per cent for the brace is a hundred and sixty per cent for them.") as vo:
            till(self, vo, when(vo, "forty per cent", "百分之四十") - 0.2)
            self.play(s.pull.animate.set_value(140), run_time=1.6)
            vo.wait_until("a")
            self.play(Indicate(n2, color=INK), run_time=0.7)
            vo.wait_until("b")
            self.play(Indicate(w3, color=INK), run_time=0.7)
            vo.wait_until("c")
            till(self, vo, when(vo, "a hundred and", "百分之一百六") - 0.1)
            r = T("+160%", None, 78, RED, bold=True).move_to([s.l + 107 * u, s.t - 4.22, 0])
            self.play(FadeIn(r, scale=1.06), run_time=0.5)
        self.wait(2.0)
        self.sweep()

        with self.voiceover("On the twenty-fourth of July he went to New York, to see what they had allowed for. They had looked only at a wind from the front. "
                            "<bookmark mark='a'/>And they had put the braces in a class for which the rules ask no margin of safety. <bookmark mark='b'/>There were far too few bolts.") as vo:
            k = A.joint("bolt", 9.0).move_to([0, 0.9, 0])
            self.play(FadeIn(k), run_time=0.5)
            vo.wait_until("a")
            t = T("margin of safety: none", "安全余量：无", 52, AMBER, bold=True).move_to([0, -1.35, 0])
            till(self, vo, when(vo, "no margin", "安全余量") - 0.2)
            self.play(FadeIn(t), run_time=0.4)
            vo.wait_until("b")
            self.play(*[q[0].animate.set_fill(RED) for q in k.bolts], run_time=0.5)
        self.wait(1.7)
        self.mark("music:none")
        self.sweep()
        self.wait(0.4)
