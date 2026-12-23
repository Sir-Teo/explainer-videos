from __future__ import annotations

from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs45.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, load


class Hook(WatchScene):
    def construct(self):
        self.utility()
        self.zoom_in()
        self.price()
        self.title(PART)

    def utility(self):
        """Telephone wires, then computers sold the same way: a room, a building, an hour, a second."""
        year = label(r"1961", font_size=48).to_edge(UP, buff=0.35)
        poles = VGroup(*[VGroup(Line(DOWN * 1.9, UP * 1.5, stroke_color="#9C7A4B", stroke_width=14),
                                *[Line(LEFT * 0.85, RIGHT * 0.85, stroke_color="#9C7A4B", stroke_width=9).shift(UP * y) for y in (0.95, 0.45)])
                         .shift(RIGHT * x + UP * 0.7) for x in (-5.0, 0.0, 5.0)])
        wires = VGroup(*[ArcBetweenPoints(np.array([a, 0.7 + dy, 0]), np.array([a + 5.0, 0.7 + dy, 0]), angle=0.35, stroke_color=HEAD,
                                          stroke_width=4) for a in (-5.0, 0.0) for dy in (0.95, 0.45)])
        main = VGroup(*[D.server_rack(2.2) for _ in range(3)]).arrange(RIGHT, buff=0.05).move_to(UP * 0.7)
        spots = [np.array([5.0 * np.cos(x), 2.1 * np.sin(x) + 0.7, 0]) for x in np.linspace(0, TAU, 8, endpoint=False) + 0.39]
        terms = VGroup(*[D.laptop(1.05, screen=YES).move_to(p) for p in spots])
        cords = VGroup(*[Line(main.get_center(), p, stroke_color=YES, stroke_width=3, stroke_opacity=0.7) for p in spots])
        own = VGroup(D.warehouse(4.4), VGroup(*[D.server_rack(1.7) for _ in range(5)]).arrange(RIGHT, buff=0.12)).arrange(RIGHT, buff=0.7)
        own.move_to(UP * 0.7)
        s3 = VGroup(VGroup(*[RoundedRectangle(corner_radius=0.2, width=2.5, height=0.62, stroke_width=0, fill_color=YES, fill_opacity=o)
                          for o in (0.95, 0.75, 0.55)]).arrange(DOWN, buff=0.12), label(r"storage, by the gigabyte", font_size=34, color=YES)).arrange(DOWN, buff=0.35)
        ec2 = VGroup(VGroup(D.server_rack(2.2), D.billing_clock(1.7, accent=HEAD, fraction=0.98)).arrange(RIGHT, buff=0.4),
                     label(r"a computer, by the hour", font_size=34, color=HEAD)).arrange(DOWN, buff=0.35)
        rent = VGroup(s3, ec2).arrange(RIGHT, buff=1.4, aligned_edge=DOWN).move_to(UP * 0.55)
        hour = Rectangle(width=11.4, height=0.9, stroke_width=0, fill_color=HEAD, fill_opacity=0.9).move_to(UP * 1.5)
        lh = label(r"one hour", font_size=34, color=HEAD).next_to(hour, UP, buff=0.2).align_to(hour, LEFT)
        secs = VGroup(*[Rectangle(width=0.06, height=0.9, stroke_width=0, fill_color=KERN, fill_opacity=1) for _ in range(76)])
        secs.arrange(RIGHT, buff=0.09).scale_to_fit_width(11.4).move_to(DOWN * 0.6)
        ls = label(r"seconds, or single requests", font_size=34, color=KERN).next_to(secs, UP, buff=0.2).align_to(secs, LEFT)
        with self.voiceover(
            "In 1961, at a celebration of MIT's centennial, John McCarthy predicted that computing might one day be "
            "organized as a public utility, like the telephone system. <bookmark mark='a'/> Time-sharing came "
            "first, many terminals on one mainframe. Then decades in which a company bought its servers, or rented "
            "space for them in someone else's building. <bookmark mark='b'/> In 2006 Amazon began selling storage "
            "by the gigabyte-month, with S3, and computers by the hour, with EC2. <bookmark mark='c'/> Today a "
            "computer can be rented by the second, and a function can be billed per request."
        ) as vo, self.wide():
            self.play(FadeIn(year), LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in poles], lag_ratio=0.2), run_time=1.4)
            self.play(LaggedStart(*[Create(w) for w in wires], lag_ratio=0.15, run_time=1.8),
                      *self.phrase(label(r"computing, like the telephone", font_size=46, color=HEAD)))
            vo.wait_until("a")
            self.play(FadeOut(VGroup(poles, wires)), FadeOut(year), FadeIn(main), LaggedStart(*[Create(c) for c in cords], lag_ratio=0.08),
                      LaggedStart(*[FadeIn(t) for t in terms], lag_ratio=0.08),
                      *self.phrase(label(r"one mainframe, many terminals", font_size=46, color=YES)), run_time=1.6)
            half = (vo.mark_time("b") - vo.elapsed()) * 0.42
            self.wait(max(0.1, half))
            self.play(FadeOut(VGroup(main, cords, terms)), FadeIn(own), *self.phrase(label(r"then: buy your own", font_size=46, color=DATA)))
            vo.wait_until("b")
            self.play(FadeOut(own), FadeIn(s3, shift=UP * 0.2), *self.phrase(label(r"2006: rent it", font_size=46, color=HEAD)))
            self.wait(1.6)
            self.play(FadeIn(ec2, shift=UP * 0.2))
            vo.wait_until("c")
            self.play(FadeOut(rent), GrowFromEdge(hour, LEFT), FadeIn(lh))
            self.play(LaggedStart(*[FadeIn(s) for s in secs], lag_ratio=0.03, run_time=2.4), FadeIn(ls),
                      *self.phrase(label(r"today: pay only while it runs", font_size=46, color=KERN)))
        self.wait(0.4)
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
