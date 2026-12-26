from videos.lastten.tacoma.common import *


class Thursday(StoryScene):
    def construct(self):
        self.mark("gale:on")
        self.chapter("4", "Thursday morning", "星期四早晨", shot=shots.early)
        self.mark("music:thursday")
        with self.voiceover("Kenneth Arkin, who was in charge of the bridge, was woken by the wind at five. <bookmark mark='a'/>At half past seven he stood at the middle of the span and measured it: thirty-eight miles an hour. "
                            "<bookmark mark='b'/>The road was going up and down about three feet. He had seen it worse.") as vo:
            vo.wait_until("a")
            c = clock("7:30")
            self.play(FadeIn(c), run_time=0.4)
            till(self, vo, when(vo, "thirty-eight", "六十一") - 0.1)
            n = stamp(self, "38 mph", "时速61公里", 64, DL)
        self.wait(0.8)
        self.sweep(run_time=0.4)
        with self.voiceover("At half past eight, Clark Eldridge drove across. It was no different from other windy days. <bookmark mark='a'/>He went on to his office, and to the drawings that would cure it.") as vo:
            c = clock("8:30")
            self.play(FadeIn(c), run_time=0.4)
        self.wait(0.9)
        self.sweep(run_time=0.4)
        self.film(shots.last_cars, dissolve=0.9)
        with self.voiceover("Professor Farquharson had driven down from Seattle, to film the waves for his study. Cars were still paying the toll. "
                            "<bookmark mark='a'/>A van with two people in it. A student, who paid ten cents to walk out for the thrill. "
                            "<bookmark mark='b'/>And Leonard Coatsworth, an editor at the Tacoma paper, with a small black dog in the back.") as vo:
            c = clock("9:30")
            self.play(FadeIn(c), run_time=0.4)
            vo.wait_until("b")
        self.wait(1.0)
        with self.voiceover("The dog was a cocker spaniel, and belonged to his daughter. <bookmark mark='a'/>His name was Tubby.") as vo:
            vo.wait_until("a")
            n = stamp(self, "Tubby", "塔比", 64, DL)
        self.wait(1.3)
        self.sweep(run_time=0.4)
        self.mark("steel:on")
        self.film(shots.ties, dissolve=0.9)
        with self.voiceover("At the middle of the bridge, the ropes that tied the cables to the road were going slack, and snapping tight again. <bookmark mark='a'/>All of them hung from one steel collar on each cable.") as vo:
            pass
        till_film(self, 7.3)
        self.mark("hit:slip")
        self.wait(1.1)
        self.mark("music:none")
        with self.voiceover("And about ten o'clock, the collar on the north side began to slip.") as vo:
            pass
        self.wait(1.6)
