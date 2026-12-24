from videos.lastten.gimli.common import *


class Hook(StoryScene):
    def construct(self):
        self.film(shots.camp, start=1.0, dissolve=0)
        self.mark("music:dusk")
        self.mark("wind:on")
        self.mark("crickets:on")
        self.slate("Gimli, Manitoba", "马尼托巴省 吉姆利", "Saturday 23 July 1983, after 8:30 pm", "1983年7月23日，星期六，晚8点半过后", hold=5.5)
        self.wait(1.2)
        with self.voiceover("Saturday evening, the twenty-third of July, 1983. At the end of an old air force runway in Gimli, Manitoba, families who have come "
                            "for the car racing are sitting outside their tents and caravans. <bookmark mark='a'/>Something large is coming down towards them, "
                            "and it makes almost no sound.") as vo:
            vo.wait_until("a")
        self.film(shots.overhead, start=2.2, dissolve=0.35)
        self.wait(1.4)
        with self.voiceover("It is an airliner, less than four months old. There are sixty-nine people on board, and it has run out of fuel."):
            pass
        self.film(shots.slip_from_front, start=1.0, dissolve=0.7)
        with self.voiceover("How does a new airliner run out of fuel halfway across a continent? <bookmark mark='a'/>And what do you do next, "
                            "if you are the one sitting at the front?") as vo:
            vo.wait_until("a")
        self.dim(0.30, 1.2)
        self.wait(0.5)
        self.mark("crickets:off")
        self.mark("hit:low")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 44, AMBER, bold=True)
        ttl = T("The Gimli Glider", "吉姆利滑翔机", 104, bold=True)
        g = VGroup(name, ttl).arrange(DOWN, buff=0.4)
        rule = Line(LEFT * 1.4, RIGHT * 1.4, color=RED, stroke_width=4).next_to(g, DOWN, buff=0.5)
        self.play(FadeIn(name, shift=UP * 0.2), run_time=0.9)
        self.play(FadeIn(ttl, scale=1.06), Create(rule), run_time=1.4)
        self.wait(2.2)
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.9)
        self.wait(0.2)
