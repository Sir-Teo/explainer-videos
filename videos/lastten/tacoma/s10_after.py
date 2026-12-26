from videos.lastten.tacoma.common import *


class After(StoryScene):
    def construct(self):
        self.chapter("9", "“It was my bridge”", "“那是我的桥”")
        self.mark("music:narrows")
        with self.voiceover("Within the hour, workmen had covered up the bank's advertisement. <bookmark mark='a'/>An insurance agent had written one of the policies on the bridge, and kept the money for himself, since nothing could possibly happen to it. <bookmark mark='b'/>He went to prison.") as vo:
            b = A.billboard("“As secure as the Narrows Bridge.”", "“像海峡大桥一样牢靠。”").move_to([0, 0.2, 0])
            self.play(FadeIn(b), run_time=0.4)
            sheet = VGroup(*[Rectangle(width=2.2, height=2.8, fill_color="#F4F2EC", fill_opacity=1, stroke_color="#D8D4C8", stroke_width=2).move_to([-3.2 + 2.13 * k, 0.2, 0]) for k in range(4)])
            till(self, vo, when(vo, "covered", "盖住") - 0.1)
            self.play(LaggedStart(*[GrowFromEdge(q, UP) for q in sheet], lag_ratio=0.35), run_time=1.8)
            vo.wait_until("a")
            self.play(FadeOut(VGroup(b, sheet)), run_time=0.4)
            p = VGroup(D.paper(4.6, 5.0), T("$800,000", "80万美元", 50, "#1E3A5C", bold=True), T("premium: $8,000", "保费：8000美元", 34, "#5A6270"))
            p[0].move_to([0, 0, 0]), p[1].move_to([0, 0.6, 0]), p[2].move_to([0, -0.4, 0])
            self.play(FadeIn(p), run_time=0.5)
            vo.wait_until("b")
            x = T("GUILTY", "有罪", 76, RED, bold=True).rotate(0.18).move_to([0.2, -1.5, 0])
            self.play(FadeIn(x, scale=1.2), run_time=0.3)
        self.wait(1.1)
        self.sweep()
        with self.voiceover("Leon Moisseiff said that he was completely at a loss to explain it. The report did not blame him; <bookmark mark='a'/>he had followed the best knowledge that the whole profession had. <bookmark mark='b'/>He died three years later.") as vo:
            a = VGroup(T("Leon Moisseiff", "利昂·莫伊塞夫", 72, bold=True), T("1872 – 1943", None, 46, SOFT)).arrange(DOWN, buff=0.3).move_to([0, 0.9, 0])
            self.play(FadeIn(a[0]), run_time=0.5)
            till(self, vo, when(vo, "completely", "完全") - 0.1)
            q = T("“completely at a loss”", "“完全无法解释”", 50, BLUE, bold=True).move_to([0, -1.3, 0])
            self.play(FadeIn(q), run_time=0.4)
            vo.wait_until("b")
            self.play(FadeIn(a[1]), run_time=0.5)
        self.wait(1.6)
        self.sweep()
        with self.voiceover("Clark Eldridge took a job on the island of Guam. A few months later came the war, and he was taken prisoner. <bookmark mark='a'/>In the camp in Japan, an officer walked up to him, who had once been a student in America. "
                            "<bookmark mark='b'/>He knew that face. He said two words: <bookmark mark='c'/>“Tacoma Bridge.”") as vo:
            a = T("Clark Eldridge", "克拉克·埃尔德里奇", 72, bold=True).move_to([0, 2.0, 0])
            self.play(FadeIn(a), run_time=0.5)
            till(self, vo, when(vo, "island of Guam", "关岛") - 0.1)
            b = T("Guam, 1941", "关岛，1941年", 44, SOFT).move_to([0, 0.95, 0])
            self.play(FadeIn(b), run_time=0.4)
            vo.wait_until("c")
            c = T("“Tacoma Bridge!”", "“塔科马大桥！”", 88, RED, bold=True).move_to([0, -1.2, 0])
            self.play(FadeIn(c), run_time=0.3)
        self.wait(1.8)
        self.mark("music:none")
        self.sweep()

        self.film(shots.new_bridge, dissolve=1.2)
        self.mark("music:fifty")
        self.wait(0.8)
        with self.voiceover("In nineteen fifty, a new bridge opened, on the piers that he had designed for the old one. <bookmark mark='a'/>Under its road there is a steel truss, thirty-three feet deep, and the wind goes through it. "
                            "<bookmark mark='b'/>A model of it was tried in a wind tunnel first. That is how it is done now.") as vo:
            vo.wait_until("a")
            till(self, vo, when(vo, "thirty-three", "十米") - 0.1)
            a = stamp(self, "a truss 33 feet deep", "10米高的钢桁架", 54, DL)
        self.wait(1.2)
        self.sweep(run_time=0.4)
        self.film(shots.last_drive, dissolve=1.2)
        self.wait(1.0)
        with self.voiceover("Eldridge lived to be a very old man. “I go over the Tacoma Bridge frequently,” he wrote, <bookmark mark='a'/>“and always with an ache in my heart. <bookmark mark='b'/>It was my bridge.”") as vo:
            vo.wait_until("b")
        self.wait(5.0)
        self.mark("music:none")
        self.film(None, dissolve=1.6)
        self.wait(0.9)
        self.mark("music:ebb")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 44, AMBER, bold=True)
        ttl = T("THE TACOMA NARROWS BRIDGE", "塔科马海峡大桥", 56 if not ZH else 80, bold=True)
        src = lines(("From Ammann, von Kármán and Woodruff's report to the Federal Works Agency (1941) and the", "依据阿曼、冯·卡门和伍德拉夫提交的调查报告（1941年）、"),
                    ("Washington State Department of Transportation's history of the bridge. The wind after Larsen, and", "华盛顿州交通部整理的大桥历史，以及拉森、格林和昂鲁对风的研究。"),
                    ("Green and Unruh (2006). The moving pictures are reconstructions.", "动态画面均为复原。"), size=21, color=SOFT, buff=0.12)
        nxt = T("Next: Apollo 13", "下一集：阿波罗13号", 32, INK, bold=True)
        g = VGroup(name, ttl, src, nxt).arrange(DOWN, buff=0.45)
        self.play(FadeIn(g[:2]), run_time=1.0)
        self.play(FadeIn(src), FadeIn(nxt), run_time=0.8)
        self.wait(6.5)
        self.play(FadeOut(g), run_time=1.0)
        self.wait(0.3)
