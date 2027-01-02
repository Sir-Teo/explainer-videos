from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs57.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load


def tile(title, body, col, w=4.2, h=3.0):
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.15, stroke_color=col, stroke_width=2, fill_color=BG,
                             fill_opacity=1)
    t = label(title, font_size=22, color=col)
    b = wrapped_label(body, w - 0.4, font_size=18, color=GREY_A)
    VGroup(t, b).arrange(DOWN, buff=0.3).move_to(frame)
    return VGroup(frame, t, b)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.compression()
        self.incontext()
        self.open()

    def way_in(self):
        with self.voiceover(
            "Chat means cat. Chien means dog. Oiseau means bird. What does poisson mean? <bookmark mark='a'/> If "
            "you guessed fish, you learned from three examples what was being asked. <bookmark mark='b'/> A "
            "language model can do that too. Nobody retrains it, and not one number inside it changes. <bookmark "
            "mark='c'/> It learned something while reading your question. Nobody can yet say exactly when that "
            "works, or when it will fail."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'poisson', '#FFD166', 120), B.arrow(), B.say_(r'?', '#FFD166', 150), buff=0.7), r"chat: cat, chien: dog, oiseau: bird"),
                B.Panel(picture("fish > light_bulb"), r"three examples were enough"),
                B.Panel(picture("speech > robot_head"), r"nothing inside it changes"),
                B.Panel(picture("robot_head > ?"), r"when does it work?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Frontier: \ compression schemes and in-context learning", r"Is learning exactly compression?", lit=(1986, 2016), extra=((1986, r"Littlestone and Warmuth: \ sample compression"),
                                   (2016, r"Moran and Yehudayoff: \ every VC class compresses")), part=PART, said="Chapter ten, the frontier. Is learning exactly compression?")

    def compression(self):
        c = load("compress")
        head = label(r"Keep four points, \ recover the rectangle", font_size=36).to_edge(UP, buff=0.3)
        plane = Square(side_length=4.6, stroke_color=GREY_C, stroke_width=1.5).next_to(head, DOWN, buff=0.45).shift(
            LEFT * 3.0)
        o = plane.get_corner(DL)

        def at(x, y):
            return o + np.array([x * 4.6, y * 4.6, 0])
        dots = VGroup(*[Dot(at(*p), radius=0.035, color=YES if lab else GREY_B)
                        for p, lab in zip(c["points"], c["labels"])])
        kept = VGroup(*[Circle(radius=0.13, color=HEAD, stroke_width=3).move_to(at(*c["points"][i])) for i in c["kept"]])
        x0, x1, y0, y1 = c["box"]
        box = Polygon(at(x0, y0), at(x1, y0), at(x1, y1), at(x0, y1), color=HEAD, stroke_width=2.5)
        side = VGroup(
            wrapped_label(rf"{c['m']} labelled points; \ keep only the leftmost, \ rightmost, \ lowest and highest "
                          r"positives; \ the tightest box through them labels all the rest correctly", 6.0,
                          font_size=19, color=WHITE),
            wrapped_label(r"a \textbf{compression scheme of size $k$}: \ any sample shrinks to $k$ points from "
                          r"which a consistent hypothesis can be rebuilt; \ it implies a PAC bound \ (Littlestone and "
                          r"Warmuth 1986)", 6.0, font_size=19, color=GREY_A),
            wrapped_label(r"the compression conjecture \ (Littlestone and Warmuth, \ 1986; \ Warmuth, \ 2003): \ every class of VC dimension $d$ has a scheme of size "
                          r"$O(d)$; \ Moran and Yehudayoff \ (2016): \ size $2^{O(d)}$ always exists", 6.0,
                          font_size=19, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(plane, RIGHT, buff=0.6)
        ok = "correctly" if c["consistent"] else "incorrectly"
        with self.voiceover(
            "A learner that generalizes must, in some sense, have compressed its data. <bookmark mark='a'/> Here are "
            f"{c['m']} points labelled by a hidden rectangle. <bookmark mark='b'/> Keep just four of them: the "
            "leftmost, rightmost, lowest and highest positive points. <bookmark mark='c'/> The tightest box through "
            f"those four labels every one of the {c['m']} points {ok}. Nick Littlestone and Manfred Warmuth called "
            "this a sample compression scheme, and showed in 1986 that a scheme of size k gives a learning bound "
            "much like VC dimension k. <bookmark mark='d'/> Warmuth conjectured that every class of VC dimension d "
            "has a scheme of size proportional to d. In 2016 Shay Moran and Amir Yehudayoff proved that a scheme of "
            "size exponential in d always exists. Whether linear size is always possible is still open."
        ) as vo:
            self.play(FadeIn(head), Create(plane))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(d_) for d_ in dots], lag_ratio=0.005), run_time=1.5)
            vo.wait_until("b")
            self.play(LaggedStart(*[Create(k) for k in kept], lag_ratio=0.2), FadeIn(side[0]))
            vo.wait_until("c")
            self.play(Create(box), FadeIn(side[1]))
            vo.wait_until("d")
            self.play(FadeIn(side[2]))
        self.wait(0.4)
        self.clear_scene()

    def incontext(self):
        self.ask(r"A transformer prompted with examples of a linear function \\ predicts like...", [r"nearest neighbour",
                 r"least squares"], 1,
                 say="A transformer trained on prompts of linear-function examples. A new prompt arrives. Whose predictions does it match?",
                 reveal="Least squares, closely, though nobody programmed it.")
        head = label(r"Learning without updating any weights", font_size=36).to_edge(UP, buff=0.3)
        tiles = VGroup(
            tile(r"in-context learning", r"a trained language model, \ shown a few examples in its prompt, \ "
                 r"predicts the next one: \ learning happens inside one forward pass \ (\textit{AI, Built} 13)", DATA),
            tile(r"what it might be", r"Garg et al. \ (2022): \ transformers trained on linear-regression prompts "
                 r"match least squares; \ constructions show attention can implement gradient steps", HEAD),
            tile(r"what theory lacks", r"bounds that explain when it works, \ how many examples a prompt needs, \ "
                 r"and why scale changes the answer", NO),
        ).arrange(RIGHT, buff=0.3).next_to(head, DOWN, buff=0.6)
        foot = wrapped_label(r"and double descent's second dip, \ benign overfitting \ (Bartlett et al. \ 2020), \ "
                             r"is understood for linear models; \ for deep networks, \ only partly", 12.4,
                             font_size=21, color=WHITE).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "The newest puzzle comes from language models. <bookmark mark='a'/> Shown a few input-output examples in "
            "its prompt, a trained model can predict the answer for a new input, without any change to its weights. "
            "<bookmark mark='b'/> In 2022 Shivam Garg and colleagues trained transformers on prompts of linear "
            "regression problems and found they matched least squares, and constructions show that attention can "
            "carry out steps of gradient descent. <bookmark mark='c'/> What theory still lacks is a bound that says "
            "when this works and how many examples a prompt needs. <bookmark mark='d'/> Double descent's second dip, "
            "benign overfitting, is now well understood for linear models like ours; for deep networks, only "
            "partly."
        ) as vo:
            self.play(FadeIn(head))
            for mk, t in zip("abc", tiles):
                vo.wait_until(mk)
                self.play(FadeIn(t, shift=UP * 0.15))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()

    def open(self):
        with self.voiceover(
            "Open problems. <bookmark mark='a'/> A bound on the generalization of deep networks that is not vacuous "
            "at the sizes people actually use. <bookmark mark='b'/> A theory of what prompts can teach. "
            "<bookmark mark='c'/> Whether parity can be learned efficiently when some labels are flipped, which much "
            "of modern cryptography assumes is impossible. <bookmark mark='d'/> And matching upper and lower bounds "
            "for bandits with structure. <bookmark mark='e'/> This part's research problem is Warmuth's: does every "
            "class of VC dimension d have a compression scheme of size proportional to d?"
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"open problems", HEAD),
                B.Panel(B.row(B.pic("neuron", 2.4), pix.math(r"\text{error} \le\, ?", WHITE, 120), buff=0.9), r"a bound that says something about real networks", WHITE),
                B.Panel(B.row(B.pic("speech", 2.0), B.arrow(), B.pic("robot_head", 2.2), pix.math("?", HEAD, 180), buff=0.6), r"what can a prompt teach?", YES),
                B.Panel(B.row(pix.math(r"x_1 \oplus x_3 \oplus x_4", HEAD, 120), pix.math("+", GREY_B, 110), B.pic("stream", 1.9), pix.math("?", HEAD, 180), buff=0.5), r"learn a parity when some labels lie", HEAD),
                B.Panel(B.row(*[pix.box(str(k), KERN, 70, w=1.3, h=1.9) for k in (1, 2, 3)], B.pic("dice", 1.9), pix.math("?", HEAD, 170), buff=0.5), r"slot machines with structure: the best possible?", KERN),
                B.Panel(B.row(pix.cells([""] * 10, color=LAM, side=0.7), B.arrow(), pix.cells([""] * 3, color=LAM, lit=(0, 1, 2), hue=LAM, side=0.7), pix.math(r"O(d)\,?", LAM, 120), buff=0.6), r"the research problem: can a few examples stand for all?", LAM),
            ])
        self.clear_scene()


_ = (DATA, KERN, LAM, NO, YES, grid_table)
