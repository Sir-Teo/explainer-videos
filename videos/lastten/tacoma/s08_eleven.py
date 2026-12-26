from videos.lastten.tacoma.common import *


class Eleven(StoryScene):
    def construct(self):
        self.chapter("7", "Eleven o'clock", "十一点钟", shot=shots.under)
        with self.voiceover("Pieces of the road had been dropping out of the middle for half an hour. A coast guard cutter had gone through underneath, with the concrete coming down around her.") as vo:
            pass
        self.wait(1.3)
        self.film(shots.first_fall, dissolve=0.9)
        c = clock("11:02")
        self.play(FadeIn(c), run_time=0.4)
        till_film(self, 3.0)
        self.mark("hit:break")
        till_film(self, 6.5)
        self.mark("hit:splash")
        till_film(self, 10.0)
        self.mark("steel:off")
        with self.voiceover("Six hundred feet of it, all at once.") as vo:
            pass
        self.wait(1.6)
        self.sweep(run_time=0.4)
        self.film(shots.waiting, dissolve=1.0)
        with self.voiceover("Then what was left went almost quiet. <bookmark mark='a'/>Some of the people watching thought that it might stay up.") as vo:
            pass
        self.wait(1.6)
        with self.voiceover("It began to turn again.") as vo:
            pass
        self.wait(1.4)
        self.film(shots.last_fall, dissolve=0.8)
        c = clock("11:10")
        self.play(FadeIn(c), run_time=0.4)
        till_film(self, 0.9)
        self.mark("hit:tear")
        till_film(self, 4.4)
        self.mark("hit:splash")
        till_film(self, 9.2)
        self.mark("hit:splash")
        self.wait(3.4)
        self.sweep(run_time=0.4)
        with self.voiceover("Farquharson was running for the shore. Twice the road under him fell away, sixty feet, and threw him up again. <bookmark mark='a'/>He kept to the line, and he got there.") as vo:
            pass
        self.wait(1.2)
        self.film(shots.ruin, dissolve=1.4)
        self.wait(2.6)
        with self.voiceover("Not one person was killed.") as vo:
            pass
        self.wait(2.4)
        self.mark("gale:off")
        with self.voiceover("That day, Leonard Coatsworth sat down at his paper, and wrote. <bookmark mark='a'/>“What appalls me most is that within a few hours I must tell my daughter that her dog is dead, <bookmark mark='b'/>when I might have saved him.”") as vo:
            self.dim(0.5, 0.8)
            vo.wait_until("a")
            q = lines(("“…I must tell my daughter", "“……我得告诉女儿，"), ("that her dog is dead,", "她的狗死了，"), ("when I might have saved him.”", "而我本来也许能救它。”"), size=54, bold=True).move_to([0, 0, 0])
            p = shade(q, 0.7, 0.45)
            self.play(FadeIn(p), run_time=0.7)
        self.wait(3.2)
        self.sweep(run_time=0.8)
