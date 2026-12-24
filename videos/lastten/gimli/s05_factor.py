from videos.lastten.gimli.common import *


class Factor(StoryScene):
    def construct(self):
        self.chapter("3", "One point seven seven", "一点七七", shots.under_wing)
        self.wait(0.4)
        with self.voiceover("With no gauges, there is an older way to find out how much fuel you have. You walk under the wing."):
            pass
        self.hush(0.26)
        w = D.wing_tank(0.5, 9.0, 2.7).move_to([-0.6, 1.0, 0])
        fuel_note = T("fuel", "燃油", 28, "#1A1408", bold=True).move_to(w.fuel.get_center() + RIGHT * 1.6)
        self.play(FadeIn(w), FadeIn(fuel_note), run_time=0.7)
        read = VGroup(T("62 cm", "62 厘米", 38, bold=True), T("64 cm", "64 厘米", 38, bold=True)).arrange(DOWN, buff=0.2).move_to([3.6, -2.35, 0])
        tags = VGroup(T("one wing", "一侧机翼", 24, SOFT).next_to(read[0], RIGHT, buff=0.3), T("the other", "另一侧", 24, SOFT).next_to(read[1], RIGHT, buff=0.3))
        total = T("7,682 litres", "7,682 升", 54, AMBER, bold=True).move_to([-3.6, -2.75, 0])
        with self.voiceover("A measuring stick slides out from the bottom of the tank. <bookmark mark='a'/>You read the depth in centimetres, "
                            "<bookmark mark='b'/>and a printed table turns it into litres. That part goes well: seven thousand, six hundred and eighty-two.") as vo:
            self.play(w.stick.animate.shift(DOWN * w.drop), run_time=1.6)
            vo.wait_until("a")
            self.play(FadeIn(read), FadeIn(tags), run_time=0.5)
            vo.wait_until("b")
            self.play(FadeIn(total, shift=UP * 0.2), run_time=0.5)
        self.film(None, dissolve=0.8)
        self.sweep()

        self.mark("music:sums")
        jug = VGroup(D.rrect(1.5, 2.0, 0.14, "#0C1119", "#6B768A", 3), Rectangle(width=1.34, height=1.45, fill_color="#D99A35", fill_opacity=0.95, stroke_width=0).shift(DOWN * 0.19))
        jug.add(T("1 litre", "1 升", 26, "#1A1408", bold=True).move_to(jug[1]))
        jug.scale(1.5).move_to([-3.6, 0.75, 0])
        q = T("=  ?  kg", "=  ?  千克", 60, bold=True).next_to(jug, RIGHT, buff=0.6)
        need = T("The flight needs 22,300 kilograms", "这趟航班需要 22,300 千克燃油", 42, INK, bold=True).move_to([0, 3.05, 0])
        with self.voiceover("But an aircraft is not planned in litres. It is planned in weight, and tonight's flight needs twenty-two thousand, three hundred kilograms. "
                            "<bookmark mark='a'/>So there is one more thing to know. What does a litre of fuel weigh?") as vo:
            self.play(FadeIn(jug, scale=0.9), run_time=0.6)
            craft = D.topview(3.7).rotate(-PI / 2).move_to([2.6, 0.4, 0])
            self.play(FadeIn(craft, shift=LEFT * 0.4), run_time=0.7)
            self.play(craft.animate(rate_func=there_and_back).shift(DOWN * 0.18), run_time=1.6)
            self.play(FadeIn(need, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("a")
            self.play(FadeOut(craft, shift=RIGHT * 0.6), run_time=0.4)
            self.play(FadeIn(q), run_time=0.5)
        num = T("1.77", None, 120, AMBER, bold=True).move_to([2.6, 1.0, 0])
        eq = T("=", None, 80).move_to([-0.9, 0.95, 0])
        lb = T("pounds", "磅", 48, AMBER).next_to(num, DOWN, buff=0.25)
        kg = VGroup(T("in kilograms, it is about", "换成千克，大约是", 30, SOFT), T("0.8", None, 60, GREEN, bold=True)).arrange(RIGHT, buff=0.3).move_to([0, -2.6, 0])
        with self.voiceover("The answer they are given is one point seven seven. <bookmark mark='a'/>For the airline's older aircraft, that is the right number. "
                            "<bookmark mark='b'/>A litre weighs one point seven seven pounds. <bookmark mark='c'/>But this is the first type Air Canada has ever measured in kilograms, "
                            "and in kilograms, a litre weighs about point eight.") as vo:
            self.play(FadeOut(q), FadeIn(eq), FadeIn(num, scale=1.15), run_time=0.6)
            vo.wait_until("b")
            self.play(FadeIn(lb, shift=DOWN * 0.15), run_time=0.5)
            vo.wait_until("c")
            self.play(FadeIn(kg, shift=UP * 0.15), run_time=0.6)
        self.sweep()

        sheet = D.paper(8.7, 7.0)
        sheet.move_to([-2.0, 0, 0])
        x0 = -5.4
        f = C.fuel()
        rows = [("7682 × 1.77", "= 13597"), ("22300 - 13597", "= 8703"), ("8703 ÷ 1.77", "= 4917")]
        note = [("in the tanks", "油箱里有"), ("still needed", "还缺"), ("to order", "要加")]
        unit = [("kg", "千克"), ("kg", "千克"), ("litres", "升")]
        made = []
        for k, ((a, b), n, u) in enumerate(zip(rows, note, unit)):
            y = 2.3 - 1.85 * k
            top = T(*n, 24, "#7A6A55").move_to([x0, y + 0.55, 0], aligned_edge=LEFT)
            left = D.figures(a, 37).move_to([x0, y, 0], aligned_edge=LEFT)
            right = D.figures(b, 37).move_to([-1.12, y, 0], aligned_edge=LEFT)
            made.append((top, left, right, T(*u, 31, D.PENCIL, bold=True).next_to(right, RIGHT, buff=0.22, aligned_edge=DOWN)))
        self.play(FadeIn(sheet, shift=UP * 0.4), run_time=0.7)
        order = VGroup(T("5,000", None, 66, AMBER, bold=True), T("litres ordered", "升，这是订的油", 26, SOFT)).arrange(DOWN, buff=0.14).move_to([4.7, 1.2, 0])
        right_ = VGroup(T("20,000", None, 66, GREEN, bold=True), T("litres needed", "升，这是真正要的", 26, SOFT)).arrange(DOWN, buff=0.14).move_to([4.7, -1.5, 0])
        with self.voiceover("Nobody says the word pounds. <bookmark mark='a'/>Seven thousand, six hundred and eighty-two, times one point seven seven, is thirteen thousand, "
                            "five hundred and ninety-seven. They write it down as kilograms. <bookmark mark='b'/>That leaves eight thousand, seven hundred still to find. "
                            "<bookmark mark='c'/>Divide by one point seven seven again, <bookmark mark='d'/>and order five thousand litres. "
                            "<bookmark mark='e'/>They needed twenty thousand.") as vo:
            for m, row in zip("abc", made):
                vo.wait_until(m)
                self.mark("hit:pencil")
                self.play(FadeIn(row[0]), Write(row[1]), run_time=0.8)
                self.play(Write(row[2]), FadeIn(row[3]), run_time=0.8)
            vo.wait_until("d")
            self.play(FadeIn(order, shift=LEFT * 0.3), run_time=0.5)
            vo.wait_until("e")
            self.play(FadeIn(right_, shift=LEFT * 0.3), run_time=0.5)
        assert round(f["thought_kg"]) == 13597 and f["to_add"] == 8703 and f["add_l"] == 4917
        rings = VGroup(*[Circle(0.42, color=RED, stroke_width=5).scale([1, 0.75, 1]).move_to(r[3]) for r in made[:1]])
        stamp = VGroup(D.rrect(5.9, 0.8, 0.1, "#EFE8D8", "#2F7A4D", 5, 0.96), T("“mathematically correct”", "“计算正确”", 31, "#2F7A4D", bold=True)).rotate(0.05).move_to([-1.9, -2.6, 0])
        self.play(FadeOut(order), FadeOut(right_), run_time=0.4)
        crew = VGroup(D.person("technician", 1, 1.9, -1), D.person("technician", 3, 1.9, -1), D.person("pilot", 2, 1.9, -1), D.person("pilot", 0, 1.9, -1)).arrange_in_grid(2, 2, buff=(0.35, 0.3)).move_to([4.75, 0.3, 0])
        with self.voiceover("Four people work on that sum. <bookmark mark='a'/>One technician runs out of paper. <bookmark mark='b'/>Another gives up. "
                            "<bookmark mark='c'/>Quintal does the multiplication, <bookmark mark='d'/>and Pearson checks it on his slide rule. "
                            "<bookmark mark='e'/>He finds it mathematically correct, and so it is. <bookmark mark='f'/>The mistake is not in the sum. It is in the one word that nobody wrote down.") as vo:
            for m, p in zip("abcd", crew):
                vo.wait_until(m)
                self.play(FadeIn(p, shift=LEFT * 0.2), run_time=0.4)
            vo.wait_until("e")
            self.play(FadeIn(stamp, scale=1.5), run_time=0.3)
            self.mark("hit:click")
            vo.wait_until("f")
            self.play(Create(rings), run_time=0.7)
        self.sweep()

        tanks = D.tank_pair(h=4.0, gap=5.4).shift(DOWN * 0.15)
        self.play(FadeIn(tanks), run_time=0.6)
        with self.voiceover("So this is what they thought they had when they left Montreal: more than twenty-two thousand kilograms. "
                            "<bookmark mark='a'/>And this is what was there. Ten.") as vo:
            self.play(tanks.thought.animate.set_value(f["montreal_thought"]), run_time=min(3.0, vo.until("a") - 0.2))
            vo.wait_until("a")
            self.play(tanks.true.animate.set_value(f["montreal_true"]), run_time=1.3)
        self.wait(1.0)
        self.sweep()
