from videos.lastten.citicorp.common import *


class Telling(StoryScene):
    def construct(self):
        self.chapter("6", "Whom do you tell?", "告诉谁？", shot=shots.island, start=17.0)
        self.hush(0.30, 0.5)
        with self.voiceover("“I had information that nobody else in the world had,” he said later. <bookmark mark='a'/>He thought about keeping quiet. That meant betting other people's lives. "
                            "<bookmark mark='b'/>And then, he said, he was almost thankful. The problem was so clear that there was no choice to make.") as vo:
            q = lines(("“I had information that", "“我知道一件事，"), ("nobody else in the world had.”", "全世界没有别人知道。”"), size=54, bold=True).move_to([0, 1.2, 0])
            self.play(FadeIn(q), run_time=0.6)
            vo.wait_until("b")
            till(self, vo, when(vo, "no choice", "不用再选") - 0.2)
            a = T("“There's no choice to make.”", "“没有什么可选的。”", 54, AMBER, bold=True).move_to([0, -1.6, 0])
            self.play(FadeIn(a), run_time=0.6)
        self.wait(1.6)
        self.sweep()
        self.film(None, dissolve=0.8)

        self.mark("music:telling")
        coats = ("#3B4048", "#5A4632", "#2B4468", "#4A3A4E")
        who = VGroup()
        for c, (en, zh, d1, d2) in zip(coats, (("the lawyers", "律师", "31 July", "7月31日"), ("the architect", "建筑师", "1 August", "8月1日"), ("the bank", "银行", "2 August", "8月2日"), ("the city", "市政府", "8 August", "8月8日"))):
            m = A.sitter(2.6, c)
            who.add(VGroup(m, T(en, zh, 34, bold=True), T(d1, d2, 28, SOFT)).arrange(DOWN, buff=0.18))
        VGroup(*who[:3]).arrange(RIGHT, buff=1.7, aligned_edge=UP).move_to([0, -0.6, 0])
        for m in who[:3]:
            m[1].set_y(who[0][1].get_y())
            m[2].set_y(who[0][2].get_y())
        with self.voiceover("He told the lawyers and the insurers. He thought it might be the end of him. <bookmark mark='a'/>He told the architect, who winced. "
                            "<bookmark mark='b'/>And on the second of August he sat down in the bank, across the street from the tower, and said: <bookmark mark='c'/>“I have a real problem for you, sir.”") as vo:
            self.play(FadeIn(who[0], shift=UP * 0.15), run_time=0.5)
            vo.wait_until("a")
            self.play(FadeIn(who[1], shift=UP * 0.15), run_time=0.5)
            vo.wait_until("b")
            self.play(FadeIn(who[2], shift=UP * 0.15), run_time=0.5)
            vo.wait_until("c")
            b = D.bubble("", "", w=8.6, tail=1, color="#F2C14E", size=40, rows=[("“I have a real problem for you, sir.”", "“先生，我给您带来了一个大麻烦。”")]).move_to([1.2, 2.75, 0])
            self.play(FadeIn(b, shift=UP * 0.1), run_time=0.4)
        self.wait(1.5)
        self.sweep(run_time=0.5)

        with self.voiceover("The head of the bank, Walter Wriston, did not shout. He asked for something to write on. <bookmark mark='a'/>“All wars,” he said, “are won by generals writing on yellow pads.”") as vo:
            pd = A.pad(3.7).move_to([-4.0, 0, 0])
            self.play(FadeIn(pd, shift=UP * 0.2), run_time=0.5)
            sc = VGroup(*[D.smooth_path([(-1.1 + 0.18 * k, y + 0.09 * np.sin(2.3 * k + 5 * y)) for k in range(n)]).set_fill(opacity=0).set_stroke("#27324A", 4).shift(pd.get_center() + RIGHT * 0.15) for y, n in ((1.35, 13), (0.67, 11), (0.0, 13), (-0.68, 7))])
            till(self, vo, when(vo, "something to", "要一样东西") + 0.2)
            self.mark("hit:pen")
            self.play(LaggedStart(*[Create(x) for x in sc], lag_ratio=0.6), run_time=1.6)
            vo.wait_until("a")
            q = lines(("“All wars are won", "“所有的仗，都是"), ("by generals writing", "在黄色便笺本上写字的"), ("on yellow pads.”", "将军打赢的。”"), size=50, bold=True).move_to([2.3, 0.2, 0])
            self.play(FadeIn(q), run_time=0.5)
        self.wait(1.5)
        self.sweep(run_time=0.5)

        with self.voiceover("They would weld steel plates over the joints, all of them, at night. <bookmark mark='a'/>And the public would be told this. Some connections were to be strengthened. The engineers <bookmark mark='b'/>“have assured us that there is no danger.”") as vo:
            k = A.joint("bolt", 7.4).move_to([0, 1.4, 0])
            self.play(FadeIn(k), run_time=0.4)
            np_ = RoundedRectangle(corner_radius=0.06, width=4.6, height=1.26, fill_color="#B9C2CD", fill_opacity=1, stroke_color="#5D6B7C", stroke_width=3).move_to(k)
            self.play(FadeIn(np_, shift=DOWN * 0.6), run_time=0.6)
            vo.wait_until("a")
            sh = VGroup(Rectangle(width=10.4, height=2.9, fill_color="#EFE8D8", fill_opacity=1, stroke_width=0), T("Citibank, 8 August 1978", "花旗银行，1978年8月8日", 26, "#5C5545"),
                        lines(("“…have assured us that", "“……已向我们保证，"), ("there is no danger.”", "没有危险。”"), size=46, color="#1F2430", bold=True)).move_to([0, -1.75, 0])
            sh[1].move_to(sh[0].get_corner(UL) + np.array([0.35, -0.3, 0]), aligned_edge=UL)
            sh[2].move_to(sh[0].get_center() + DOWN * 0.32)
            self.play(FadeIn(sh[:2], shift=UP * 0.2), run_time=0.5)
            vo.wait_until("b")
            self.play(FadeIn(sh[2]), run_time=0.4)
        self.wait(1.6)
        self.sweep(run_time=0.5)
        with self.voiceover("That same afternoon LeMessurier told the city's officials the whole truth. One of them thanked him for it. <bookmark mark='a'/>But the public had only the bank's word.") as vo:
            self.play(FadeIn(who[3].move_to([0, 0, 0]).scale(1.35)), run_time=0.5)
            vo.wait_until("a")
        self.wait(0.8)
        self.sweep(run_time=0.5)
        self.mark("music:none")

        pg = A.newspaper(4.7).move_to([-3.4, 0, 0])
        with self.voiceover("The next evening there was a message at his hotel. A reporter from The New York Times had been trying to reach him all afternoon. <bookmark mark='a'/>At two minutes past six he rang back, <bookmark mark='b'/>and heard a recording.") as vo:
            self.play(FadeIn(pg), run_time=0.5)
            vo.wait_until("a")
            c = T("6:02 pm", "18:02", 64, AMBER, bold=True).move_to([3.3, 1.4, 0])
            self.play(FadeIn(c), run_time=0.4)
            vo.wait_until("b")
        self.wait(0.2)
        self.mark("hit:tone")
        self.wait(1.2)
        self.mark("hit:presses")
        with self.voiceover("The city's big newspapers had just gone on strike. <bookmark mark='a'/>The strike lasted eighty-eight days.") as vo:
            self.play(pg.animate.set_opacity(0.13), run_time=1.6)
            vo.wait_until("a")
            n = VGroup(T("88 days", "88天", 84, bold=True), T("without the Times", "没有《纽约时报》", 36, SOFT)).arrange(DOWN, buff=0.25).move_to([3.3, -0.9, 0])
            self.play(FadeIn(n), run_time=0.5)
        self.wait(1.8)
        self.sweep()
        self.wait(0.3)
