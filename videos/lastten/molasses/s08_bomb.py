from videos.lastten.molasses.common import *


class Bomb(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("7", "A bomb", "一颗炸弹")
        self.mark("music:hearing")
        b = A.bomb(3.0).move_to([-3.6, 0.3, 0])
        with self.voiceover("The company had an explanation. <bookmark mark='a'/>Anarchists, it said, had put a bomb in the tank.") as vo:
            vo.wait_until("a")
            self.play(FadeIn(b, shift=UP * 0.15), run_time=0.6)
            w = VGroup(T("what the company said:", "公司的说法：", 32, SOFT), T("anarchists", "无政府主义者", 60, BLUE, bold=True), T("and a bomb", "放了炸弹", 60, BLUE, bold=True)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([2.6, 0.4, 0])
            self.play(FadeIn(w), run_time=0.5)
        self.wait(0.8)
        with self.voiceover("It was taken to court. The hearings filled three hundred and forty-one days, with nearly a thousand witnesses. "
                            "<bookmark mark='a'/>Nobody had seen a bomb. <bookmark mark='b'/>There was no trace of one. In the end the company's own lawyer conceded that there was no evidence.") as vo:
            self.play(FadeOut(w), run_time=0.4)
            self.mark("hit:gavel")
            till(self, vo, when(vo, "three hundred", "三百四十一") - 0.1)
            n = VGroup(T("341 days", "341天", 72, bold=True), T("nearly 1,000 witnesses", "近1000名证人", 40, bold=True)).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([2.7, 0.9, 0])
            self.play(FadeIn(n[0]), run_time=0.4)
            till(self, vo, when(vo, "nearly a thousand", "近一千") - 0.1)
            self.play(FadeIn(n[1]), run_time=0.4)
            vo.wait_until("a")
            e = T("no evidence of a bomb", "没有炸弹的证据", 40, RED, bold=True).next_to(n, DOWN, buff=0.7, aligned_edge=LEFT)
            till(self, vo, vo.mark_time("b") + 0.2)
            self.play(FadeIn(e), run_time=0.5)
            x = A.cross(1.15).move_to(b.get_center() + DOWN * 0.2)
            till(self, vo, when(vo, "no evidence", "没有证据") - 0.2)
            self.play(Create(x[0]), Create(x[1]), run_time=0.5)
        self.wait(1.3)
        self.sweep()

        base, top = -2.55, 2.75
        yy = lambda psi: base + (top - base) * psi / 62000
        with self.voiceover("On the other side was the sum. <bookmark mark='a'/>The steel was thought safe up to about sixteen thousand pounds on each square inch. "
                            "<bookmark mark='b'/>The engineers found thirty-one thousand. <bookmark mark='c'/>At the joints it was worse, close to the point where such steel breaks.") as vo:
            ax = Line([-4.9, base, 0], [3.9, base, 0], color=FAINT, stroke_width=4)
            u = T("pounds on each square inch of steel", "每平方英寸钢板承受的磅数", 26, SOFT).move_to([-4.9, 3.35, 0], aligned_edge=LEFT)
            self.play(Create(ax), FadeIn(u), run_time=0.6)
            bars = []
            for x_, v, col, (en, zh), num in ((-3.6, 16000, BLUE, ("safe", "安全值"), "16,000"), (-0.7, 31000, AMBER, ("the plates", "钢板"), "31,000"), (2.2, 50000, RED, ("the joints", "接缝"), "50,000")):
                r = Rectangle(width=1.7, height=yy(v) - base, fill_color=col, fill_opacity=1, stroke_width=0).move_to([x_, base, 0], aligned_edge=DOWN)
                bars.append((r, T(en, zh, 34, bold=True).next_to([x_, base, 0], DOWN, buff=0.22), T(num if not ZH else num.replace(",", ""), None, 32, "#0B1220", bold=True).move_to(r.get_top() + DOWN * 0.38)))
            for m, (r, a, b_) in zip("abc", bars):
                vo.wait_until(m)
                r0 = r.copy().stretch_to_fit_height(0.02).move_to([r.get_center()[0], base, 0], aligned_edge=DOWN)
                r.save_state()
                r.become(r0)
                self.add(r)
                self.play(r.animate.restore(), FadeIn(a), run_time=0.8)
                self.play(FadeIn(b_), run_time=0.25)
            br = VGroup(DashedLine([-4.9, yy(55000), 0], [3.9, yy(55000), 0], color=INK, stroke_width=4, dash_length=0.16), T("where such steel breaks", "这种钢大约在此断裂", 30, INK, bold=True).move_to([-4.9, yy(55000) - 0.35, 0], aligned_edge=LEFT))
            self.play(FadeIn(br), run_time=0.5)
        self.wait(1.4)
        self.sweep()

        with self.voiceover("In April nineteen twenty-five the auditor, Hugh Ogden, found against the company. <bookmark mark='a'/>“If leaking in the joints was plain to third parties,” he wrote, “it should have been plain to the defendant.”") as vo:
            self.mark("hit:gavel")
            h = T("April 1925", "1925年4月", 40, AMBER, bold=True).move_to([0, 2.7, 0])
            self.play(FadeIn(h), run_time=0.4)
            vo.wait_until("a")
            q = lines(("“If leaking in the joints", "“如果外人都看得出"), ("was plain to third parties,", "接缝在漏，"), ("it should have been plain", "被告就更应该"), ("to the defendant.”", "看得出来。”"), size=54, buff=0.22, bold=True).move_to([0, 0.35, 0])
            by = T("Hugh W. Ogden, auditor", "休·奥格登，法院指定的审计官", 28, SOFT).next_to(q, DOWN, buff=0.45)
            self.play(FadeIn(q), FadeIn(by), run_time=0.7)
        self.wait(1.8)
        self.sweep(run_time=0.5)
        with self.voiceover("The families of the dead got about seven thousand dollars each.") as vo:
            m = VGroup(T("$7,000", "7000美元", 120, bold=True), T("to each family, about", "每个家庭，大约", 40, SOFT)).arrange(DOWN, buff=0.35)
            till(self, vo, when(vo, "seven thousand", "七千") - 0.2)
            self.play(FadeIn(m), run_time=0.5)
        self.wait(1.8)
        self.mark("music:none")
        self.sweep()
