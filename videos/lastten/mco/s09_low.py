from videos.lastten.mco.common import *


class TooLow(StoryScene):
    def construct(self):
        self.chapter("8", "Too low", "太低了", shot=shots.limb)
        base = VGroup(A.rung(C.AIM, BLUE, dashed=True, width=4), A.rung(C.SURVIVES, RED, dashed=True))
        self.mark("music:ladder")
        now = [None]

        def show(alt, day_en, day_zh, at=-3.2, rt=0.7):
            g = A.rung(alt, AMBER, at=at, size=58)
            d = T(day_en, day_zh, 34, SOFT, bold=True).set_stroke("#05070B", 6, 0.8, background=True).next_to(g.word, LEFT, buff=0.35).align_to(g.word, DOWN)
            g.add(d)
            old = now[0]
            self.play(*([FadeOut(old)] if old else []), FadeIn(g, shift=(UP if old and alt > now[1] else DOWN) * 0.25), run_time=rt)
            now[:] = [g, alt]
        with self.voiceover("Two days later, they worked out again how close it would come. <bookmark mark='a'/>Not two hundred and twenty-six. <bookmark mark='b'/>A hundred and sixty-four.") as vo:
            self.play(FadeIn(base), run_time=0.5)
            vo.wait_until("b")
            show(C.AFTER_FOURTH[0], "17 Sept", "9月17日")
        self.wait(1.0)
        with self.voiceover("The day after, it was a hundred and seventy-three. <bookmark mark='a'/>Then a hundred and sixty-one. The answers would not stand still. <bookmark mark='b'/>And the lowest that anybody could make of it was a hundred and forty.") as vo:
            till(self, vo, when(vo, "a hundred and seventy-three", "一百七十三") - 0.3)
            show(C.AFTER_FOURTH[1], "18 Sept", "9月18日", rt=0.4)
            vo.wait_until("a")
            show(C.AFTER_FOURTH[2], "18 Sept", "9月18日", rt=0.4)
            vo.wait_until("b")
            till(self, vo, when(vo, "a hundred and forty", "一百四十") - 0.3)
            show(C.WORST_SAID, "the lowest", "最低估计", at=-2.4, rt=0.4)
        self.wait(1.0)
        self.sweep(run_time=0.4)
        self.film(shots.pasadena_uneasy, dissolve=0.9)
        with self.voiceover("There was time for one more correction, a fifth. That Saturday, they talked about it. <bookmark mark='a'/>A hundred and forty was low. But it was a long way from eighty. <bookmark mark='b'/>They decided to do without.") as vo:
            till(self, vo, when(vo, "a fifth", "第五次") - 0.1)
            a = stamp(self, "a fifth correction?", "第五次修正？", 56, DL, AMBER)
            vo.wait_until("b")
            self.play(FadeOut(a), run_time=0.2)
            stamp(self, "no", "不做了", 80, DL, RED)
        self.wait(1.4)
        self.mark("music:none")
        self.sweep(run_time=0.4)
        self.film(shots.alone, dissolve=0.9)
        with self.voiceover("An expert in navigation said afterwards that numbers which jump about like that “should have people screaming down the halls”.") as vo:
            till(self, vo, when(vo, "should have", "就该有人") - 0.1)
            said(self, "“…should have people screaming down the halls.”", "“……就该有人在走廊里大喊大叫了。”", AMBER, 36 if not ZH else 44)
        self.wait(1.0)
        self.sweep(run_time=0.4)
        with self.voiceover("Nobody screamed. The board of inquiry found a feeling in those rooms, <bookmark mark='a'/>and put it into four words. <bookmark mark='b'/>“Orbiting Mars is routine.”") as vo:
            vo.wait_until("b")
            self.hush(0.25, 0.4)
            q = T("“Orbiting Mars is routine.”", "“绕火星飞行，是家常便饭。”", 68, INK, bold=True)
            self.play(FadeIn(q), run_time=0.5)
        self.wait(2.0)
        self.sweep()
        self.film(None, dissolve=0.6)
        self.wait(0.3)
