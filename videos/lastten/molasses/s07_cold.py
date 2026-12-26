from videos.lastten.molasses.common import *


class Cold(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("6", "Cold", "冷", shots.cadets, start=0.0)
        self.mark("mine:on")
        self.wait(0.4)
        with self.voiceover("The first to get there are sailors: a hundred and sixteen cadets, off a training ship. <bookmark mark='a'/>They wade straight in.") as vo:
            till(self, vo, when(vo, "a hundred and sixteen", "一百一十六") - 0.1)
            n = shade(T("116 cadets", "116名学员", 52, bold=True).to_corner(UR, buff=0.7), 0.5, 0.55)
            self.play(FadeIn(n), run_time=0.4)
        self.wait(1.0)
        self.sweep(run_time=0.4)
        with self.voiceover("Now the molasses does what everybody knows it does. It cools, and it thickens. <bookmark mark='a'/>From fifty degrees down to freezing, it becomes three times as stiff.") as vo:
            vo.wait_until("a")
            t = VGroup(T("50 °F → 32 °F", "10 °C → 0 °C", 46, BLUE, bold=True), T("3 × as stiff", "黏稠3倍", 60, bold=True)).arrange(DOWN, buff=0.22, aligned_edge=RIGHT).to_corner(UR, buff=0.7)
            self.play(FadeIn(shade(t, 0.6, 0.6)), run_time=0.5)
        self.wait(1.0)
        self.sweep(run_time=0.4)

        self.film(shots.digging, dissolve=0.9)
        with self.voiceover("Part of the firehouse had come down on the men inside. The others chopped and dug for them. <bookmark mark='a'/>It took nearly four hours to reach George Layhe, of the fireboat. He was dead.") as vo:
            vo.wait_until("a")
            n = shade(T("nearly 4 hours", "将近四个小时", 48, bold=True).to_corner(UL, buff=0.7), 0.5, 0.55)
            self.play(FadeIn(n), run_time=0.4)
        self.wait(1.5)
        self.sweep(run_time=0.4)
        self.film(shots.dusk, dissolve=1.0)
        with self.voiceover("Night falls, and the molasses begins to set. <bookmark mark='a'/>The horses that cannot be freed are shot.") as vo:
            pass
        self.wait(2.0)
        self.mark("mine:off")
        self.film(None, dissolve=1.2)
        self.wait(0.6)

        g = A.names(33).move_to([0, 0.0, 0])
        if g.width > 12.6:
            g.scale_to_fit_width(12.6)
        self.mark("hit:toll")
        with self.voiceover("Twenty-one people died. <bookmark mark='a'/>The last of them to be found was under a wharf, four months later.") as vo:
            self.play(LaggedStart(*[FadeIn(n) for c in g for n in c], lag_ratio=0.12), run_time=3.2)
        self.wait(3.2)
        self.sweep(run_time=1.0)

        self.film(shots.morning, dissolve=1.0)
        self.mark("hoses:on")
        self.wait(0.5)
        with self.voiceover("Hydrants could not shift it. Salt water could, pumped from the harbour by the fireboats. <bookmark mark='a'/>The harbour stayed brown until the summer.") as vo:
            pass
        self.wait(1.8)
        self.mark("hoses:off")
        self.film(None, dissolve=1.0)
        self.wait(0.6)
