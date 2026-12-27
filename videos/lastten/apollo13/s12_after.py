from videos.lastten.apollo13.common import *


class After(StoryScene):
    def construct(self):
        self.chapter("11", "The tank", "那个贮箱")
        self.mark("music:board")
        with self.voiceover("Two months later, the board of inquiry had its answer. It was not bad luck, they wrote. "
                            "<bookmark mark='a'/>It was “an unusual combination of mistakes, coupled with a somewhat deficient and unforgiving design.”") as vo:
            p = D.paper(10.4, 5.4).move_to([0, 0, 0])
            self.play(FadeIn(p), run_time=0.5)
            rp = VGroup(T("REPORT OF APOLLO 13 REVIEW BOARD", "阿波罗13号事故审查委员会报告", 36 if not ZH else 44, "#1E2A44", bold=True), T("June 15, 1970", "1970年6月15日", 38, "#5A6270")).arrange(DOWN, buff=0.4).move_to([0, 0.2, 0])
            self.play(FadeIn(rp), run_time=0.4)
            vo.wait_until("a")
            self.play(FadeOut(rp), run_time=0.3)
            q = lines(("“…an unusual combination", "“……种种失误，"), ("of mistakes, coupled with", "少见地凑到了一起，"), ("a somewhat deficient and", "再加上一个有缺陷、"), ("unforgiving design.”", "又不容人出错的设计。”"), size=50, color="#1E2A44", bold=True, buff=0.3).move_to([0, 0.1, 0])
            self.play(FadeIn(q), run_time=0.6)
        self.wait(1.8)
        self.sweep()
        with self.voiceover("One bolt left in. <bookmark mark='a'/>One tube knocked aside. <bookmark mark='b'/>One number changed on one page, and not on another. <bookmark mark='c'/>One needle at the end of its scale. "
                            "<bookmark mark='d'/>None of them was enough by itself.") as vo:
            bolt = VGroup(Rectangle(width=0.4, height=1.6, fill_color="#C8D0DA", fill_opacity=1, stroke_width=0), Rectangle(width=1.2, height=0.45, fill_color="#E3E8EE", fill_opacity=1, stroke_width=0).move_to([0, 0.95, 0]))
            pics = VGroup(bolt, A.tank(0.0, crooked=1.0).scale_to_fit_height(2.7), VGroup(A.plug("28", BLUE, 0.95), A.plug("65", RED, 0.95)).arrange(RIGHT, buff=0.12).scale(0.72), A.dial(1.0, r=1.25))
            for k, m in enumerate(pics):
                m.move_to([-5.1 + 3.4 * k, 0.5, 0])
                m.add(T(*(("the bolt", "螺栓"), ("the tube", "短管"), ("the number", "数字"), ("the needle", "指针"))[k], 36, SOFT, bold=True).move_to([-5.1 + 3.4 * k, -1.45, 0]))
            for q, m in zip((None, "a", "b", "c"), pics):
                if q:
                    vo.wait_until(q)
                self.play(FadeIn(m, shift=UP * 0.2), run_time=0.45)
                self.mark("hit:switch")
            vo.wait_until("d")
            ln = Line([-6.4, -2.3, 0], [6.4, -2.3, 0], color=RED, stroke_width=7)
            self.play(Create(ln), run_time=0.8)
        self.wait(1.5)
        self.sweep()
        with self.voiceover("NASA made the tank again. The fans went. The wires were sheathed in steel. <bookmark mark='a'/>And there was a third tank now, by itself, on the other side of the ship. "
                            "<bookmark mark='b'/>Ten months later, Apollo 14 landed at the place where these three had been going.") as vo:
            ring = Circle(2.6, color="#8693A5", stroke_width=9).set_fill("#141B28", 1).move_to([-3.0, 0, 0])
            cut = VGroup(*[Line([-3, 0, 0], [-3 + 2.6 * np.cos(a), 2.6 * np.sin(a), 0], color="#46536A", stroke_width=4) for a in np.arange(6) * PI / 3])
            ox = lambda x, y, n, c: VGroup(Circle(0.55).set_fill(c, 1).set_stroke("#E3E8EE", 4), T(n, None, 44, "#101722", bold=True)).move_to([x, y, 0])
            t1, t2 = ox(-3.62, 1.55, "1", "#C4CBD4"), ox(-2.38, 1.55, "2", "#C4CBD4")
            self.play(FadeIn(ring), FadeIn(cut), FadeIn(t1), FadeIn(t2), run_time=0.6)
            w = VGroup(*[T(e, z, 48, INK, bold=True) for e, z in (("no fans", "没有风扇"), ("wires in steel", "电线包进钢管"), ("a third tank", "第三个贮箱"))]).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to([1.4, 0, 0], aligned_edge=LEFT)
            till(self, vo, when(vo, "The fans went", "风扇拆掉") - 0.1)
            self.play(FadeIn(w[0]), run_time=0.35)
            till(self, vo, when(vo, "The wires", "电线包") - 0.1)
            self.play(FadeIn(w[1]), run_time=0.35)
            vo.wait_until("a")
            self.play(FadeIn(w[2].set_color(GREEN)), FadeIn(ox(-3.0, -1.6, "3", "#8FD6A4"), scale=1.4), run_time=0.45)
        self.wait(1.2)
        self.mark("music:none")
        self.sweep()
        self.film(shots.coast, dissolve=1.2)
        with self.voiceover("One thing more. That tank could have gone at any time. <bookmark mark='a'/>It went on the way out, with a whole second ship on the nose of the first, and its tanks full. "
                            "<bookmark mark='b'/>On the way home from the Moon, there would have been nothing there.") as vo:
            pass
        self.wait(2.6)
        self.film(shots.lovely, dissolve=1.6)
        self.mark("music:planet")
        self.wait(1.4)
        with self.voiceover("James Lovell never did walk on the Moon. What he wrote about was the end of it: <bookmark mark='a'/>“A beautiful landing in a blue-ink ocean, <bookmark mark='b'/>on a lovely, lovely planet.”") as vo:
            pass
        self.wait(6.0)
        self.mark("music:none")
        self.film(None, dissolve=1.6)
        self.wait(0.9)
        self.mark("music:rest")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 44, AMBER, bold=True)
        ttl = T("APOLLO 13", "阿波罗13号", 80, bold=True)
        src = lines(("From the report of the Apollo 13 Review Board (June 1970), NASA's Mission Report,", "依据阿波罗13号事故审查委员会的报告（1970年6月）、美国航天局的任务报告、"),
                    ("the Apollo Flight Journal's transcript, and James Lovell's own account (1975).", "《阿波罗飞行日志》的通话记录，以及詹姆斯·洛弗尔本人的回忆（1975年）。"),
                    ("The Moon is drawn from NASA's maps. The moving pictures are reconstructions.", "月球依据美国航天局的测绘数据绘制。动态画面均为复原。"), size=21, color=SOFT, buff=0.12)
        nxt = T("Next: the Mars Climate Orbiter", "下一集：火星气候探测者号", 32, INK, bold=True)
        g = VGroup(name, ttl, src, nxt).arrange(DOWN, buff=0.45)
        self.play(FadeIn(g[:2]), run_time=1.0)
        self.play(FadeIn(src), FadeIn(nxt), run_time=0.8)
        self.wait(6.5)
        self.play(FadeOut(g), run_time=1.0)
        self.wait(0.3)
