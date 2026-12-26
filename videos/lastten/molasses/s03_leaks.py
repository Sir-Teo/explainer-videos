from videos.lastten.molasses.common import *


class Leaks(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("2", "It leaks", "它在漏", shots.seams, start=0.0)
        self.mark("music:seams")
        self.mark("hit:drop")
        self.wait(0.4)
        with self.voiceover("It leaked from the beginning. At the joints between the plates, dark lines ran down to the ground. "
                            "<bookmark mark='a'/>Children from the streets round about came with pails, and took it home.") as vo:
            vo.wait_until("a")
            self.mark("hit:drop")
        self.wait(1.4)

        self.film(shots.far_tank, dissolve=0.9)
        with self.voiceover("When it was being filled, it groaned. <bookmark mark='a'/>A man who worked there kept telling the company that something was wrong.") as vo:
            self.mark("hit:groan")
            vo.wait_until("a")
        self.wait(0.6)
        with self.voiceover("A freight agent had his office a few steps away. “Three years ago I prophesied,” he said, “that the molasses tank would burst someday.”") as vo:
            till(self, vo, when(vo, "Three years ago", "三年前") - 0.2)
            q = VGroup(lines(("“Three years ago I prophesied", "“三年前我就预言过，"), ("that the molasses tank", "这个糖蜜罐，"), ("would burst someday.”", "总有一天要爆。”"), size=46, buff=0.16),
                       T("H. M. Dorley, freight agent", "H. M. 多利，货运代理", 27, "#D5D9E0")).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
            q = shade(q.to_corner(UL, buff=0.75), 0.6, 0.6)
            self.play(FadeIn(q), run_time=0.6)
        self.wait(1.5)
        self.sweep(run_time=0.5)

        self.film(shots.painted, dissolve=0.9)
        self.wait(0.4)
        with self.voiceover("In the summer of nineteen eighteen, the company did something about the leaks. <bookmark mark='a'/>It painted the tank brown.") as vo:
            till(self, vo, 1.0)
            y = shade(T("July 1918", "1918年7月", 44, AMBER, bold=True).to_corner(UL, buff=0.7), 0.5, 0.5)
            self.play(FadeIn(y), run_time=0.4)
            vo.wait_until("a")
        self.wait(max(1.5, 11.5 - self.film_time()))
        with self.voiceover("Now they were harder to see.") as vo:
            pass
        self.wait(1.8)
        self.mark("music:none")
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.6)
