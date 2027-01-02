from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs39.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, gantt, load)


class Hook(WatchScene):
    def construct(self):
        self.photo()
        self.job()
        self.title(PART)

    def photo(self):
        with self.voiceover(
            "You change your profile picture. A friend on the other side of the world opens your page, and sees "
            "the old one. You look again, and see the new one. <bookmark mark='a'/> Which of you is looking at "
            "the real page? <bookmark mark='b'/> Both of you are. There are many copies, in many countries, and "
            "the news takes time to travel between them. <bookmark mark='c'/> You could make everybody wait until "
            "every copy agrees. But cut one cable, and then nobody sees anything at all. <bookmark mark='d'/> "
            "Everything you use online has had to choose between those two."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("photo > world > face"), r"you see the new one, a friend the old one"),
                B.Panel(picture("phone or phone"), r"which page is the real one?"),
                B.Panel(picture("server_rack > world > server_rack"), r"many copies, and news that travels"),
                B.Panel(picture("cable_cut > hourglass"), r"wait for everyone, and one cut stops you"),
                B.Panel(picture("scales"), r"everything online has to choose"),
            ])
        self.clear_scene()

    def job(self):
        j = load("job")
        r = j["runs"]["crash"]
        head = label(r"The Job on sixteen Pebbles", font_size=36).to_edge(UP, buff=0.3)
        g = gantt(r, y0=2.1, lane=0.24)
        T = g.t_max
        ax = Line([g.x0, g.y0 - 16 * g.lane, 0], [g.x0 + g.width, g.y0 - 16 * g.lane, 0], color=GREY_D)
        ticks = VGroup(*[label(f"{t:.1f} s", font_size=14, color=GREY_B).move_to(
            [g.x0 + t / T * g.width, g.y0 - 16 * g.lane - 0.2, 0]) for t in (0, 0.1, 0.2, 0.3, 0.4, 0.5)])
        cx = g.x0 + r["crash"][1] / T * g.width
        crash = DashedLine([cx, g.y0 + 0.2, 0], [cx, g.y0 - 16 * g.lane, 0], color=NO, dash_length=0.06)
        cl = label(r"Pebble 4 crashes", font_size=16, color=NO).next_to(crash, UP, buff=0.05)
        leg = VGroup(label(r"map", font_size=17, color=DATA), label(r"reduce", font_size=17, color=LAM),
                     label(r"lost with the crash", font_size=17, color=NO),
                     label(r"backup copy", font_size=17, color=GREY_C)).arrange(RIGHT, buff=0.5).to_edge(DOWN,
                                                                                                   buff=0.85)
        led = j["ledger"]
        row34 = next(x for x in led if x["part"] == 34)
        foot = label(rf"{r['time']:.2f} s, \ against {row34['seconds']:.2f} s on one Pebble; \ "
                     rf"{r['reexecuted']} finished map tasks run again; \ the answer identical to the one-machine "
                     r"Job", font_size=20, color=YES).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "The thirty novels, cut into forty-eight pieces and spread across sixteen Pebbles. Each Pebble counts "
            "the words in its pieces, the counts are shuffled so that every word goes to one place, and sixteen "
            "merges produce the answer: MapReduce, the way Google counted the web in 2004. <bookmark mark='a'/> "
            "Here is every task, on every machine, over time: maps in blue, then reduces in purple. "
            "<bookmark mark='b'/> At four tenths of a second, Pebble four dies. The task it was running is lost, "
            "and so are the outputs of the maps it had already finished, because they lived on its own disk. The "
            "master hands all of that work to the others. <bookmark mark='c'/> Near the end, idle machines run "
            "backup copies of the last slow tasks, and whichever copy finishes first wins. "
            "<bookmark mark='d'/> Six tenths of a second, against two point seven on one Pebble, with a machine lost "
            "along the way, and the twenty words and their counts identical to the one-machine Job's."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g.names), Create(ax), FadeIn(ticks), FadeIn(leg))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in g.bars], lag_ratio=0.01), run_time=4)
            vo.wait_until("b")
            self.play(Create(crash), FadeIn(cl))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.5)
        self.clear_scene()



_ = (HEAD, KERN)
