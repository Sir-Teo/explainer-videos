from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs45.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, load


class Hook(WatchScene):
    def construct(self):
        self.photos()
        self.zoom_in()
        self.price()
        self.title(PART)

    def photos(self):
        with self.voiceover(
            "Your photos are in the cloud. So where are they? <bookmark mark='a'/> They are in a building. It is "
            "as big as several football fields, it has hardly any windows, and it uses as much electricity as a "
            "town. <bookmark mark='b'/> They are in one of its thousands of metal cabinets, in one machine, on "
            "one disk, with copies somewhere else in case that disk dies tonight. <bookmark mark='c'/> The "
            "building belongs to someone else, and you are renting a sliver of it. <bookmark mark='d'/> How do "
            "you share out a building like that among millions of strangers, so that each of them feels alone?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("phone > cloud > ?"), r"where are your photos?"),
                B.Panel(picture("warehouse"), r"in a building, somewhere"),
                B.Panel(picture("server_rack*6"), r"in one cabinet of thousands"),
                B.Panel(picture("house_key > server_rack"), r"and you're renting it"),
                B.Panel(picture("p10 > server_rack"), r"millions of strangers, one machine"),
            ])
        self.clear_scene()

    def zoom_in(self):
        head = label(r"Under the abstraction", font_size=36).to_edge(UP, buff=0.3)
        levels = [(r"a region", r"several buildings, \ tens of kilometres apart", GREY_A, 6.4, 3.2),
                  (r"a building", r"tens of megawatts, \ tens of thousands of servers", DATA, 5.2, 2.6),
                  (r"a rack", r"about forty servers, \ a switch, \ shared power", YES, 4.0, 2.0),
                  (r"a server", r"tens to hundreds of cores", HEAD, 2.9, 1.45),
                  (r"a virtual machine", r"a slice of the server", LAM, 1.9, 0.95),
                  (r"a container", r"a process with walls", KERN, 1.0, 0.5)]
        boxes = VGroup()
        for name, _, col, w, h in levels:
            boxes.add(Rectangle(width=w, height=h, stroke_color=col, stroke_width=2))
        boxes.move_to([-3.0, -0.4, 0])
        for b in boxes[1:]:
            b.move_to(boxes[0])
        legend = VGroup(*[VGroup(label(n, font_size=21, color=c), label(d, font_size=18, color=GREY_B)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06) for n, d, c, _, _ in levels]).arrange(DOWN, aligned_edge=LEFT,
                                                                                     buff=0.22)
        legend.to_edge(RIGHT, buff=0.6).shift(DOWN * 0.3)
        note_ = note(r"orders of magnitude, \ not a particular provider's numbers", font_size=16).to_edge(DOWN,
                                                                                                    buff=0.2)
        with self.voiceover(
            "Under the word cloud is a physical hierarchy. <bookmark mark='a'/> A region is a few buildings some "
            "distance apart. A building draws tens of megawatts and holds tens of thousands of servers. A rack "
            "holds a few dozen of them, sharing a switch and a power feed. <bookmark mark='b'/> A server is sliced "
            "into virtual machines, and a virtual machine runs containers, which are processes with walls around "
            "them. <bookmark mark='c'/> Every layer is a scheduling problem and a failure domain, and this part goes "
            "down through all of them."
        ) as vo:
            self.play(FadeIn(head), FadeIn(note_))
            vo.wait_until("a")
            for k in range(3):
                self.play(Create(boxes[k]), FadeIn(legend[k]), run_time=0.8)
            vo.wait_until("b")
            for k in range(3, 6):
                self.play(Create(boxes[k]), FadeIn(legend[k]), run_time=0.8)
            vo.wait_until("c")
            self.play(Indicate(boxes, color=WHITE, scale_factor=1.02))
        self.wait(0.4)
        self.clear_scene()

    def price(self):
        j = load("job")
        b = j["bill"]
        head = label(r"The Job gets a price", font_size=36).to_edge(UP, buff=0.3)
        rows = [(r"one on-demand server, \ billed per second \ (one-minute minimum)", b["ec2"], DATA),
                (r"the same server at a spot discount", b["spot"], YES),
                (r"sixteen functions, \ billed per gigabyte-second", b["lambda"], HEAD)]
        tiles = VGroup()
        for t, v, c in rows:
            frame = RoundedRectangle(width=4.1, height=2.2, corner_radius=0.15, stroke_color=c, stroke_width=2,
                                     fill_color=BG, fill_opacity=1)
            val = label(rf"\${v:.5f}", font_size=40, color=c)
            d = wrapped_label(t, 3.7, font_size=18, color=GREY_A)
            VGroup(val, d).arrange(DOWN, buff=0.25).move_to(frame)
            tiles.add(VGroup(frame, val, d))
        tiles.arrange(RIGHT, buff=0.3).next_to(head, DOWN, buff=0.8)
        top = label(rf"counting {j['bytes'] / 1e6:.1f} MB of novels: \ {j['seconds']:.2f} s on one core of this "
                    r"machine", font_size=22, color=WHITE).next_to(head, DOWN, buff=0.3)
        foot = wrapped_label(rf"{j['prices']['date']}; \ the spot discount is a typical value, \ not a quote; \ "
                             r"cold starts and reading the text from storage not included", 12.4, font_size=17,
                             color=GREY_B).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "And the Job gets a price. <bookmark mark='a'/> Counting the words of our thirty novels takes "
            f"{j['seconds']:.1f} seconds on one core of the machine that renders this video. <bookmark mark='b'/> "
            "Rented as a server at Amazon's list price, billed by the second with a one-minute minimum, that costs "
            f"about {100 * b['ec2']:.2f} cents. At a typical spot discount, about a third of that. Split across "
            "sixteen functions billed by the gigabyte-second, it costs about three thousandths of a cent. "
            "<bookmark mark='c'/> The prices are list prices for one region, dated, and they leave things out. But "
            "the shape is the point: in the cloud, every design decision in this series has a bill attached."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(top))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tiles], lag_ratio=0.5), run_time=3)
            vo.wait_until("c")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()



_ = (KERN, LAM, NO, YES)
