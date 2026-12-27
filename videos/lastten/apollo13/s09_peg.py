from videos.lastten.apollo13.common import *


class Peg(StoryScene):
    def construct(self):
        self.chapter("8", "A square peg", "方木塞，圆窟窿")
        hand = ValueTracker(0.12)
        gauge = lambda x, y, r: always_redraw(lambda: A.dial(hand.get_value(), "CO₂", r).move_to([x, y, 0]))
        self.mark("music:peg")
        with self.voiceover("There was something worse than the cold. Three men were breathing in there, <bookmark mark='a'/>and the air was slowly going bad with what they breathed out.") as vo:
            g = gauge(0, 0.2, 2.3)
            self.play(FadeIn(g), run_time=0.5)
            self.play(hand.animate(rate_func=linear).set_value(0.62), run_time=max(1.0, vo.duration - vo.elapsed()))
        self.wait(0.6)
        self.sweep()
        with self.voiceover("Canisters clean the air, and those of Aquarius would not last. There were plenty more in Odyssey. <bookmark mark='a'/>But Odyssey's were square, <bookmark mark='b'/>and the holes in Aquarius were round.") as vo:
            sq, ro = A.canister().scale(1.35).move_to([-3.2, 0.2, 0]), A.round_hole().scale(1.15).move_to([3.2, 0.2, 0])
            sl, rl = T("Odyssey", "奥德赛号", 44, SOFT, bold=True).next_to(sq, DOWN, buff=0.4), T("Aquarius", "宝瓶座号", 44, SOFT, bold=True).next_to(ro, DOWN, buff=0.4)
            till(self, vo, when(vo, "There were plenty", "奥德赛") - 0.1)
            self.play(FadeIn(sq), FadeIn(sl), run_time=0.4)
            vo.wait_until("b")
            self.play(FadeIn(ro), FadeIn(rl), run_time=0.4)
            self.bring_to_front(sq)
            self.play(sq.animate.move_to([3.2, 0.2, 0]), FadeOut(sl), run_time=0.7)
            self.play(sq.animate.move_to([-0.6, 0.0, 0]).rotate(0.14), run_time=0.45)
        self.wait(0.9)
        self.sweep(run_time=0.4)
        self.film(shots.room_uneasy, start=22.0, dissolve=0.7)
        box, arch, bag, tape, hose = A.box3(), A.card_arch(), A.bag(), A.tape(), A.hose()
        for m in (box, arch, bag, tape, hose):
            m.shift([2.6, -0.5, 0])
        names = VGroup(*[T(e, z, 46, INK, bold=True) for e, z in (("square canister", "方形的罐子"), ("checklist card", "手册的硬纸封面"), ("plastic bag", "塑料袋"), ("suit hose", "宇航服上的软管"), ("grey tape", "灰色胶带"))]).arrange(DOWN, buff=0.52, aligned_edge=LEFT)
        for k, m in enumerate(names):
            m.move_to([-6.2, 2.0 - 1.0 * k, 0], aligned_edge=LEFT)
        with self.voiceover("On the ground, engineers put together something that would work, using only what the men had with them. <bookmark mark='a'/>The canister. <bookmark mark='b'/>A stiff card from a checklist. "
                            "<bookmark mark='c'/>A plastic bag. <bookmark mark='d'/>A hose from a spacesuit. <bookmark mark='e'/>And grey tape.") as vo:
            vo.wait_until("a")
            self.film(None, dissolve=0.4)
            for q, m, n in zip("abcde", (box, arch, bag, hose, tape), names):
                vo.wait_until(q)
                self.play(FadeIn(m, shift=DOWN * 0.35), FadeIn(n), run_time=0.45)
            self.bring_to_front(bag)
        self.wait(1.2)
        with self.voiceover("Then somebody had to tell them how to build it, by radio, one step at a time. <bookmark mark='a'/>It took an hour.") as vo:
            pass
        self.wait(0.7)
        whole = VGroup(box, arch, bag, hose, tape)
        with self.voiceover("They tried it. <bookmark mark='a'/>The needle came down, and down, almost to nothing. <bookmark mark='b'/>“The contraption wasn't very handsome,” Lovell wrote. “But it worked.”") as vo:
            hand.set_value(0.62)
            g = gauge(-3.7, 0.1, 2.0)
            self.play(FadeOut(names), FadeIn(g), run_time=0.5)
            vo.wait_until("a")
            self.play(hand.animate.set_value(0.02), run_time=max(1.5, vo.mark_time("b") - vo.elapsed()))
            till(self, vo, when(vo, "But it worked", "但是管用") - 0.1)
            w = T("“…but it worked.”", "“……但是管用。”", 54, GREEN, bold=True).move_to([0, -3.1, 0])
            self.play(FadeIn(w), run_time=0.4)
        self.wait(1.8)
        self.mark("music:none")
        self.sweep()
