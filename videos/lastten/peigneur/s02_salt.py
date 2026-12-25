from videos.lastten.peigneur.common import *


class Salt(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("1", "Under the island", "小岛下面", shots.island, start=0.0)
        self.mark("music:salt")
        self.wait(0.4)
        with self.voiceover("Beside the lake is Jefferson Island. It is not an island in the sea. It is a low hill in flat country, with old oaks and gardens on it. "
                            "<bookmark mark='a'/>The hill is there because of what is under it.") as vo:
            names = VGroup(shade(T("Jefferson Island", "杰斐逊岛", 34, bold=True).move_to([4.3, 0.55, 0]), 0.3, 0.45), shade(T("Lake Peigneur", "佩尼尔湖", 34, BLUE, bold=True).move_to([-4.3, 0.9, 0]), 0.3, 0.45))
            self.play(FadeIn(names), run_time=0.6)
            till(self, vo, when(vo, "It is a low hill", "而是平原上") - 0.2)
            self.film(shots.gardens, dissolve=0.7)
            self.play(FadeOut(names), run_time=0.4)
            vo.wait_until("a")

        sec = A.section(rig=False)
        self.film(None, dissolve=0.8)
        self.sweep(run_time=0.2)
        with self.voiceover("Salt. A plug of it, thousands of feet tall, has pushed up through the ground. <bookmark mark='a'/>The Diamond Crystal Salt Company digs it out, "
                            "<bookmark mark='b'/>on levels a thousand, <bookmark mark='c'/>thirteen hundred, <bookmark mark='d'/>and fifteen hundred feet down.") as vo:
            self.play(FadeIn(VGroup(sec.earth, *sec[1:2], sec.lake)), run_time=0.6)
            self.play(FadeIn(sec.dome, shift=UP * 0.9), run_time=1.6)
            word = T("salt", "盐", 60, "#2B313B", bold=True).move_to([1.6, 1.25, 0])
            self.play(FadeIn(word), run_time=0.4)
            vo.wait_until("a")
            self.play(FadeOut(word), FadeIn(sec.head), FadeIn(sec.shaft), run_time=0.7)
            tags = VGroup(A.feet(1000, 5.85, "约300米", "#2B313B"), A.feet(1300, 5.85, "约400米", "#2B313B"), A.feet(1500, 5.85, "约460米", "#2B313B"))
            for m, lv, tg in zip("bcd", sec.levels, tags):
                vo.wait_until(m)
                self.play(FadeIn(lv, shift=LEFT * 0.4), FadeIn(tg), run_time=0.5)
        self.wait(0.5)
        with self.voiceover("And over the far end of the mine lies the lake. <bookmark mark='a'/>This drawing is to scale. That thin blue line is all the water there is.") as vo:
            glow = Line([-7.6, A.TOP, 0], [1.3, A.TOP, 0], color=BLUE, stroke_width=16, stroke_opacity=0.55)
            self.play(Create(glow), run_time=1.0)
            self.play(FadeOut(glow), run_time=0.6)
            vo.wait_until("a")
            fr = self.camera.frame
            lab = T("the lake: 4 to 15 feet", "湖：水深1.2到4.6米", 30, INK, bold=True).move_to([-3.2, 3.32, 0])
            self.play(FadeIn(lab), run_time=0.5)
            note = T("to scale", "按比例绘制", 24, "#DDE1E8").move_to([-5.7, -3.4, 0])
            self.play(FadeIn(note), Indicate(sec.lake, color="#9FD6F7", scale_factor=1.0), run_time=0.8)
        self.wait(0.9)

        self.film(shots.rooms, start=2.0, dissolve=0.8)
        self.mark("mine:on")
        self.sweep(run_time=0.6)
        self.wait(0.3)
        with self.voiceover("On the lowest level the rooms are a hundred and sixty feet wide and seventy-five feet high. <bookmark mark='a'/>Between them, the miners leave thick pillars of salt, "
                            "to hold up everything above.") as vo:
            w_ = shade(T("160 feet wide", "宽约50米", 42, AMBER, bold=True).move_to([-3.9, -3.1, 0]), 0.4, 0.5)
            h_ = shade(T("75 feet high", "高约23米", 42, AMBER, bold=True).move_to([4.2, -3.1, 0]), 0.4, 0.5)
            till(self, vo, when(vo, "a hundred and sixty", "宽") - 0.1)
            self.play(FadeIn(w_), run_time=0.4)
            till(self, vo, when(vo, "seventy-five", "高二十") - 0.1)
            self.play(FadeIn(h_), run_time=0.4)
            vo.wait_until("a")
            self.play(FadeOut(w_), FadeOut(h_), run_time=0.4)
        self.wait(0.8)

        self.hush(0.22)
        with self.voiceover("In nineteen seventy-one, engineers whom the company had hired wrote it a letter. <bookmark mark='a'/>The salt above the thirteen-hundred-foot level, they said, was not stable.") as vo:
            page = D.paper(8.4, 5.0)
            date = T("27 December 1971", "1971年12月27日", 28, "#555B66").move_to([-1.75, 1.95, 0])
            q = lines(("“the entire structure of the", "“1300英尺标高以上的"), ("salt dome above the", "整个盐丘结构"), *([] if ZH else [("1,300-foot elevation", "")]), ("is not stable”", "是不稳定的”"), size=40, color="#23262D", buff=0.14).move_to([-0.1, -0.35, 0])
            self.play(FadeIn(page, shift=UP * 0.2), FadeIn(date), run_time=0.7)
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(x) for x in q], lag_ratio=0.5), run_time=2.2)
            self.play(q[-1].animate.set_color("#B4231C"), run_time=0.5)
        self.wait(1.0)
        with self.voiceover("In January nineteen eighty, they marked a critical zone at the western end of the dome. <bookmark mark='a'/>The mine went on working.") as vo:
            self.play(FadeOut(VGroup(page, date, q)), run_time=0.4)
            p = A.plan(8.6).move_to([0.9, 0.15, 0])
            zone = D.smooth_path([(-3.6, 1.2), (-2.5, 2.4), (-1.0, 2.0), (-0.5, 0.2), (-0.8, -2.0), (-2.3, -2.8), (-3.6, -1.6)], closed=True).set_fill(RED, 0.30).set_stroke(RED, 6)
            lab = T("critical zone", "危险区", 38, "#FF8D86", bold=True).move_to([-4.9, 2.6, 0])
            self.play(FadeIn(p), run_time=0.6)
            till(self, vo, when(vo, "a critical", "危险区") - 0.1)
            self.play(Create(zone), FadeIn(lab), run_time=1.1)
            sch = T("from above, schematic", "俯视图，示意", 22, FAINT).to_corner(DR, buff=0.4)
            self.add(sch)
            vo.wait_until("a")
        self.wait(1.5)
        self.mark("mine:off")
        self.film(None, dissolve=0.8)
        self.sweep(run_time=0.7)
