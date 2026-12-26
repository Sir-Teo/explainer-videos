from videos.lastten.citicorp.common import *


class Nights(StoryScene):
    def construct(self):
        self.chapter("7", "The night shift", "夜班", shot=shots.flicker)
        self.mark("music:welders")
        self.mark("city:on")
        self.wait(0.6)
        with self.voiceover("Every afternoon at five, when the offices emptied, the night shift came in.") as vo:
            pass
        self.wait(0.8)
        self.mark("city:off")
        self.film(None, dissolve=0.7)
        with self.voiceover("First the carpenters. They took down the wall in front of a joint, <bookmark mark='z'/>and built a little house of plywood round it. <bookmark mark='a'/>At eight the welders began, with the fire alarms switched off, and they went on until four in the morning. "
                            "<bookmark mark='b'/>Then the cleaners, so that all of it was gone when the first secretaries arrived.") as vo:
            r = A.night_ring(2.5).move_to([-3.0, 0, 0])
            r.parts.set_opacity(0)
            self.play(FadeIn(r), run_time=0.5)
            names = VGroup(*[T(e, z, 48, c, bold=True) for e, z, c in (("carpenters", "木工", "#D9A45E"), ("welders", "焊工", "#9CCBFF"), ("cleaners", "清洁工", "#7DBB8E"))]).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to([3.4, 0, 0])
            on = lambda i: self.play(r.parts[i].animate.set_opacity(1), FadeIn(names[i]), run_time=0.6)
            on(0)
            vo.wait_until("a")
            on(1)
            vo.wait_until("b")
            on(2)
        self.wait(1.1)
        self.sweep(run_time=0.5)

        self.film(shots.office, dissolve=0.7)
        self.mark("arc:on")
        self.wait(3.6)
        self.film(shots.joint, dissolve=0.7)
        with self.voiceover("Over every bolted joint they laid a plate of steel two inches thick, <bookmark mark='a'/>and welded it down. <bookmark mark='b'/>There were more than two hundred.") as vo:
            till(self, vo, 4.4)
            self.mark("hit:plate")
            vo.wait_until("b")
            n = shade(T("more than 200 joints", "200多个接头", 56, bold=True).to_corner(DL, buff=0.7), 0.6, 0.55)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(max(1.2, 13.5 - self.film_time()))
        self.sweep(run_time=0.4)
        self.mark("arc:off")

        self.film(shots.damper, dissolve=0.8, start=4.0)
        with self.voiceover("At the top of the tower, technicians and spare generators stood by, to keep the block moving. Weather forecasters reported four times a day.") as vo:
            pass
        self.wait(0.9)
        self.film(shots.above, dissolve=0.8)
        with self.voiceover("And there was a plan that was not made public. If the wind came, the police would empty the tower, <bookmark mark='a'/>and the streets around it. "
                            "<bookmark mark='b'/>The Red Cross was ready to call out as many as two thousand people.") as vo:
            vo.wait_until("a")
            ring = Circle(0.2, color=RED, stroke_width=7).move_to([0.05, 0, 0])
            self.add(ring)
            self.play(ring.animate.set(width=6.2), run_time=1.6)
            vo.wait_until("b")
        self.wait(1.3)
        self.sweep(run_time=0.4)
        self.mark("music:none")

        self.film(shots.from_plane, dissolve=1.0)
        self.mark("hit:jet")
        self.wait(1.2)
        with self.voiceover("One Sunday night in August, LeMessurier flew home with his wife from a weekend in Maine. As the plane came in to land, he saw his tower. <bookmark mark='a'/>“Nobody knows what's going on,” he told her. "
                            "<bookmark mark='b'/>“But we know, and we can see it light up the sky.”") as vo:
            vo.wait_until("b")
        self.wait(3.2)
        self.film(None, dissolve=1.2)
        self.wait(1.0)
