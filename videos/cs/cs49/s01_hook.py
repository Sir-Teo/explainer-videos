from __future__ import annotations

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs49.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES
from explainer.industry import draw as D
from explainer import storyboard as B


def tile(title, idea, part, col, w=3.1, h=1.55):
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.15, stroke_color=col, stroke_width=2, fill_color=BG,
                             fill_opacity=1)
    t = label(title, font_size=21, color=col)
    i = wrapped_label(idea, w - 0.3, font_size=16, color=GREY_A)
    p = label(part, font_size=15, color=GREY_B)
    VGroup(t, i, p).arrange(DOWN, buff=0.1).move_to(frame)
    return VGroup(frame, t, i, p)


class Hook(WatchScene):
    def construct(self):
        self.photo()
        self.method()
        self.title(PART)

    def photo(self):
        with self.voiceover(
            "Someone with a hundred million followers posts one photo. <bookmark mark='a'/> You could copy it "
            "into a hundred million feeds straight away. That's a lot of work for one photo. <bookmark mark='b'/> "
            "Or you could do nothing, and go and look for it each time somebody opens the app. Then every one of "
            "them waits. <bookmark mark='c'/> So which would you choose? Questions like this one are behind the "
            "apps you use every day: the short link, the taxi, the video, the message that must not be lost. "
            "<bookmark mark='d'/> Each of them looks simple, and each has one part that is really hard. This film "
            "finds that part, eight times."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("photo > world"), r"one photo, a hundred million followers"),
                B.Panel(picture("photo > phone*9"), r"copy it to everyone now?"),
                B.Panel(picture("phone > hourglass"), r"or make everyone wait?"),
                B.Panel(picture("car + browser + envelope"), r"simple, until millions use it"),
                B.Panel(picture("magnifier > ?"), r"find the hard part"),
            ])
        self.clear_scene()

    def method(self):
        head = label(r"The method, \ from Part 48", font_size=36).to_edge(UP, buff=0.3)
        steps = [(r"requirements", r"what it must do, \ and how well \ (SLOs, \ Part 50)", WHITE),
                 (r"the napkin", r"peak QPS, \ storage, \ bandwidth", HEAD),
                 (r"API and data model", r"the calls, \ the keys, \ the access patterns", DATA),
                 (r"high-level design", r"the blocks, \ and a request's path through them", YES),
                 (r"the hard part", r"one deep dive, \ with numbers", NO),
                 (r"trade-offs", r"consistency, \ latency, \ cost, \ complexity, \ operability", LAM)]
        boxes = VGroup()
        for t, d, c in steps:
            r = RoundedRectangle(width=3.6, height=1.3, corner_radius=0.12, stroke_color=c, stroke_width=2,
                                 fill_color=BG, fill_opacity=1)
            g = VGroup(label(t, font_size=21, color=c), wrapped_label(d, 3.3, font_size=16, color=GREY_A)).arrange(
                DOWN, buff=0.1).move_to(r)
            boxes.add(VGroup(r, g))
        boxes.arrange_in_grid(rows=2, cols=3, buff=(0.45, 0.45)).next_to(head, DOWN, buff=0.6)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.06, color=GREY_C,
                                stroke_width=2) for i in (0, 1, 3, 4)],
                        Arrow(boxes[2].get_bottom(), boxes[5].get_top(), buff=0.06, color=GREY_C, stroke_width=2))
        with self.voiceover(
            "Every case follows the method of Part 48. <bookmark mark='a'/> Requirements first: what the system must "
            "do, and how well, in numbers. <bookmark mark='b'/> Then the napkin: peak queries per second, storage "
            "and bandwidth. Then the interface and the data model, the calls and the keys. "
            "<bookmark mark='c'/> Then a high-level design built from the blocks, with one request traced through "
            "it. <bookmark mark='d'/> Then the hard part, the one place where the design could fail, examined with "
            "numbers. And last, the trade-offs it forced, because there is never a design without them."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(boxes[0]))
            vo.wait_until("b")
            self.play(FadeIn(boxes[1]), GrowArrow(arrows[0]), FadeIn(boxes[2]), GrowArrow(arrows[1]))
            vo.wait_until("c")
            self.play(GrowArrow(arrows[4]), FadeIn(boxes[5]))
            self.play(FadeIn(boxes[3]))
            vo.wait_until("d")
            self.play(GrowArrow(arrows[2]), FadeIn(boxes[4]), GrowArrow(arrows[3]))
        self.wait(0.4)
        self.clear_scene()



_ = (KERN, LAM, NO, YES)
