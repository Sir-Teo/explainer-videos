from videos.lastten.mco.common import *


class LastNight(StoryScene):
    def construct(self):
        self.chapter("9", "The last night", "最后一夜", shot=shots.nearing)
        self.mark("music:lastnight")
        with self.voiceover("On the last evening, Mars took hold of it. <bookmark mark='a'/>A planet pulls hard, and that the radio hears at once. Now, for the first time, they could really tell where it was going.") as vo:
            pass
        self.wait(0.6)
        self.film(shots.limb, dissolve=0.9)
        with self.voiceover("An hour before the engine was to fire, the answer was <bookmark mark='a'/>a hundred and ten kilometres.") as vo:
            b = VGroup(A.rung(C.AIM, BLUE, dashed=True, width=4), A.rung(C.SURVIVES, RED, dashed=True, below=True, size=32, gap=0.1))
            self.play(FadeIn(b), run_time=0.5)
            vo.wait_until("a")
            self.mark("hit:wrong")
            self.play(FadeIn(A.rung(C.HOUR_BEFORE, AMBER, at=-3.2, size=62), shift=DOWN * 0.3), run_time=0.5)
        self.wait(1.3)
        self.sweep(run_time=0.4)
        self.film(shots.pasadena_low, dissolve=0.9)
        with self.voiceover("It was too late to change the road. <bookmark mark='a'/>But a hundred and ten was still above eighty. They began to plan how to lift it higher, afterwards.") as vo:
            pass
        self.wait(0.8)
        self.film(shots.burning_near, dissolve=0.9)
        self.mark("carrier:on")
        with self.voiceover("At forty-six seconds past two, the news arrived that the engine was burning. <bookmark mark='a'/>It was exactly on time.") as vo:
            till(self, vo, 0.3)
            stamp(self, "2:00:46", "2:00:46", 76, DL, GREEN)
        self.wait(1.6)
        self.sweep(run_time=0.4)
        self.film(shots.occult, dissolve=0.9, start=0.0, at=6.5)
        with self.voiceover("It was supposed to go behind Mars nearly five minutes later.") as vo:
            pass
        till_film(self, 6.5)
        self.mark("music:none")
        self.mark("carrier:off")
        self.mark("hit:gone")
        self.wait(1.4)
        with self.voiceover("At four minutes and fifty-two seconds past two, the voice stopped.") as vo:
            stamp(self, "2:04:52", "2:04:52", 76, DL, RED)
        self.wait(2.2)
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.8)
        with self.voiceover("Forty-nine seconds early. Why early? <bookmark mark='a'/>Because the lower you fly round a ball, <bookmark mark='b'/>the sooner you are behind it.") as vo:
            c = np.array([0.4, -1.2, 0])
            r = 1.9
            m = A.planet(r).move_to(c)
            hi, lo = A.ways(c, r, 1.25, 7.4, BLUE, 6), A.ways(c, r, 0.18, 7.4, RED, 6)
            e = T("the Earth is over there", "地球在那边", 34, SOFT).move_to([-6.6, 3.3, 0], aligned_edge=LEFT)
            ar = Arrow([-4.9, 2.5, 0], [-6.6, 2.5, 0], color=SOFT, stroke_width=7, buff=0)
            # what lies behind the planet, seen from far to the left
            sh = Rectangle(width=8 - c[0] + 0.2, height=2 * r, fill_color="#05070B", fill_opacity=0.75, stroke_width=0).move_to([c[0] + (8 - c[0]) / 2, c[1], 0])
            self.play(FadeIn(sh), FadeIn(m), FadeIn(e), FadeIn(ar), run_time=0.5)
            hid = T("out of hearing", "听不见的地方", 36, FAINT, bold=True).move_to([4.6, c[1] - 1.15, 0])
            self.play(FadeIn(hid), run_time=0.3)
            vo.wait_until("a")
            self.bring_to_front(m)
            self.play(Create(hi), Create(lo), run_time=0.7)
            d1, d2 = [Circle(0.15).set_fill(q, 1).set_stroke("#FFFFFF", 3) for q in (BLUE, RED)]
            k = ValueTracker(0.0)

            def hidden(p):
                return p[0] > c[0] and abs(p[1] - c[1]) < r
            for d, p in ((d1, hi), (d2, lo)):
                d.add_updater(lambda q, p=p: (q.move_to(p.point_from_proportion(k.get_value())), q.set_opacity(0.25 if hidden(q.get_center()) else 1)))
            self.add(d1, d2)
            self.play(k.animate(rate_func=linear).set_value(0.98), run_time=4.6)
        self.wait(0.7)
        with self.voiceover("It was lower than anybody had thought.") as vo:
            pass
        self.wait(1.4)
        self.sweep()
        self.wait(0.3)
