from videos.lastten.tacoma.common import *


class Ten(StoryScene):
    def construct(self):
        self.chapter("5", "Ten o'clock", "十点钟", shot=shots.ten_oclock)
        t0 = shots.TURN_AT
        till_film(self, t0 + 0.2)
        self.mark("hit:turn")
        self.wait(2.2)
        with self.voiceover("It happened in a moment. The waves were gone. One half of the bridge tipped to the left, and the other half to the right, <bookmark mark='a'/>and then they changed places.") as vo:
            c = clock("10:03")
            self.play(FadeIn(c), run_time=0.4)
        self.wait(1.4)
        self.mark("music:ten")
        with self.voiceover("It was the motion the professor had seen on his model.") as vo:
            pass
        self.wait(1.0)
        self.sweep(run_time=0.4)
        self.film(shots.crawling, dissolve=0.7)
        with self.voiceover("Coatsworth had just passed the tower. The road tipped, his car slid into the kerb, and he was thrown out on to his face. "
                            "<bookmark mark='a'/>He got up, and was thrown down again. <bookmark mark='b'/>So he crawled. The tower was a hundred and fifty yards away.") as vo:
            pass
        self.wait(1.0)
        with self.voiceover("“On hands and knees most of the time,” he wrote. <bookmark mark='a'/>“My breath was coming in gasps; my knees were raw and bleeding, <bookmark mark='b'/>my hands bruised and swollen from gripping the concrete.”") as vo:
            self.dim(0.62, 0.6)
            q = lines(("“My breath was coming in gasps;", "“我大口大口地喘气，"), ("my knees were raw and bleeding…”", "膝盖磨破了，流着血……”"), size=50, bold=True)
            vo.wait_until("a")
            p = shade(q.to_corner(DR, buff=0.75), 0.6, 0.5)
            self.play(FadeIn(p), run_time=0.5)
        self.wait(1.1)
        self.sweep(run_time=0.4)
        self.film(shots.along, start=9.0, dissolve=0.8)
        with self.voiceover("On the far side the van had gone over, a moment after the two inside it jumped. They held on to the kerb, <bookmark mark='a'/>until two workmen backed a truck out along the road and picked them up.") as vo:
            pass
        self.wait(0.9)
        with self.voiceover("They were bruised, and alive. <bookmark mark='a'/>Coatsworth reached the tower, and looked back at his car. He had not been able to get the dog out.") as vo:
            pass
        self.wait(1.4)
        self.hush(0.25, 0.35)
        self.mark("hit:phone")
        with self.voiceover("A few minutes after ten, the telephone rang in Eldridge's office. <bookmark mark='a'/>The bridge, it said, was about to go.") as vo:
            ph = A.telephone(3.6).move_to([0, 0.1, 0])
            self.play(FadeIn(ph), run_time=0.35)
            home, t = ph.hand.get_center(), [0.0]

            def ring(m, dt):
                t[0] += dt
                on = t[0] % 2.0 < 1.0
                m.move_to(home + np.array([0.035 * np.sin(2 * PI * 11 * t[0]) * on, 0.05 * on, 0]))
            ph.hand.add_updater(ring)
            vo.wait_until("a")
            ph.hand.clear_updaters()
            self.play(ph.animate.scale(0.62).move_to([0, 1.9, 0]), run_time=0.5)
            till(self, vo, when(vo, "about to go", "快要塌") - 0.1)
            m = T("“about to go”", "“快要塌了”", 104, AMBER, bold=True).move_to([0, -0.9, 0])
            self.play(FadeIn(m), run_time=0.4)
        self.wait(1.4)
        self.mark("music:none")
        self.sweep(run_time=0.5)
