from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (BG, CODE, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, mono)


def tetromino(cells, color, s=0.28):
    return VGroup(*[Square(side_length=s, stroke_color=BG, stroke_width=1.5, fill_color=color, fill_opacity=0.9)
                    .move_to([x * s, -y * s, 0]) for x, y in cells])


class Everywhere(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.games()
        self.work()

    def way_in(self):
        with self.voiceover(
            "It's Saturday morning, and the boot won't shut. Everything comes out again. <bookmark mark='a'/> At "
            "a hospital, somebody has been moving nurses around a timetable since breakfast. <bookmark mark='b'/> "
            "On a building site, one crane is wanted in three places at once. <bookmark mark='c'/> Three people, "
            "three headaches. Could it really be the same headache?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("car + parcel + carton"), r"the boot won't shut"),
                B.Panel(picture("hospital + calendar"), r"nurses on a timetable"),
                B.Panel(picture("tower_crane > ?"), r"one crane, three jobs"),
                B.Panel(picture("person + person + person"), r"the same headache?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"NP-completeness everywhere", r"Where do NP-complete problems turn up?", lit=(1979, 2003), extra=((1979, r"Garey and Johnson"), (2003, r"Tetris")), part=PART, said="Chapter seven. NP-completeness everywhere.")

    def games(self):
        self.ask(r"Tetris, with the whole piece sequence known in advance. \\ Can you survive?", [r"easy to decide",
                 r"NP-complete"], 1,
                 say="Tetris, where you know every piece in advance. Is it hard to decide whether you can clear the board?",
                 reveal="NP-complete, even then.")
        head = label(r"Puzzles and games", font_size=34).to_edge(UP, buff=0.3)
        pics = [
            VGroup(tetromino([(0, 0), (1, 0), (2, 0), (1, 1)], LAM), tetromino([(0, 0), (0, 1), (1, 1), (1, 2)], NO)
                   .shift(RIGHT * 1.0), tetromino([(0, 0), (1, 0), (2, 0), (3, 0)], DATA).shift(DOWN * 0.7)),
            VGroup(*[VGroup(Square(side_length=0.34, stroke_color=GREY_B, stroke_width=1, fill_color=GREY_D
                                   if t == "#" else BG, fill_opacity=1).move_to([x * 0.34, -y * 0.34, 0]),
                            mono(t if t not in "#." else " ", 16, HEAD).move_to([x * 0.34, -y * 0.34, 0]))
                     for y, row in enumerate(["1##", "2#.", "1.."]) for x, t in enumerate(row)]),
            VGroup(*[Square(side_length=0.22, stroke_color=GREY_B, stroke_width=1 if (x % 3 and y % 3) else 2)
                     .move_to([x * 0.22, -y * 0.22, 0]) for x in range(9) for y in range(9)]),
            VGroup(*[Dot([np.cos(t) * 0.6, np.sin(t) * 0.45, 0], radius=0.07, color=HEAD if k % 2 else DATA)
                     for k, t in enumerate(np.linspace(0, 2 * PI, 9)[:-1])]),
        ]
        items = [
            (r"Tetris", 'known pieces: can you clear \\\\ at least $k$ rows? \\\\ Demaine, Hohenberger, \\\\ Liben-Nowell (2003)'),
            (r"Minesweeper", r"is this board consistent? \\ Kaye \ (2000)"),
            (r"Sudoku, $n^2 \times n^2$", r"can this grid be completed? \\ Yato and Seta \ (2003)"),
            (r"protein folding", r"lowest-energy fold, \\ HP model: \ Berger and \\ Leighton \ (1998)"),
        ]
        cards = VGroup()
        for pic, (t, d) in zip(pics, items):
            box_ = RoundedRectangle(width=3.0, height=3.4, corner_radius=0.12, stroke_color=GREY_D, fill_color=BG,
                                    fill_opacity=1)
            pic.move_to(box_.get_center() + UP * 0.75)
            if pic.height > 1.3:
                pic.height = 1.3
            tt = label(t, font_size=21, color=HEAD).move_to(box_.get_center() + DOWN * 0.25)
            dd = label(d, font_size=16, color=GREY_A).next_to(tt, DOWN, buff=0.12)
            cards.add(VGroup(box_, pic, tt, dd))
        cards.arrange(RIGHT, buff=0.25).next_to(head, DOWN, buff=0.4)
        notes = VGroup(
            label(r"each is in NP: \ a solution is easy to check", font_size=21, color=YES),
            label(r"each is NP-complete: \ a reduction builds gadgets out of pieces, \ mines or cells", font_size=21,
                  color=WHITE),
            label(r"games with two players and long play are harder still: \ chapter 10", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.18).next_to(cards, DOWN, buff=0.4)
        with self.voiceover(
            
            "The same hardness turns up in games. <bookmark mark='a'/> Take Tetris, with every piece known in "
            "advance. Can you clear a given number of rows? <bookmark mark='b'/> In Minesweeper, could any layout "
            "of mines match these numbers? <bookmark mark='c'/> Take Sudoku, on boards as large as you like. A "
            "single nine-by-nine puzzle is only one small case. <bookmark mark='d'/> Or a toy model of a folding "
            "protein: can it reach a given energy? Real proteins are another story. <bookmark mark='e'/> In each "
            "of these an answer is easy to check, and each one is NP-complete. <bookmark mark='f'/> Change the "
            "rules, though, and the verdict may change. Games for two players can be harder still."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
            for mk, n_ in zip("ef", [VGroup(notes[0], notes[1]), notes[2]]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def work(self):
        with self.voiceover(
            
            "At work these problems look quite ordinary. <bookmark mark='a'/> Who works which shift, and on which "
            "machine? <bookmark mark='b'/> Packing boxes into vans. Put the biggest first, wherever it fits. "
            "That's never much worse than eleven ninths of the best, plus a small constant. <bookmark mark='c'/> "
            "Installing software, where this package needs that one and can't stand a third. <bookmark mark='d'/> "
            "Package managers deal with it in different ways: some use a SAT solver, others learn from their "
            "clashes or simply back up. <bookmark mark='e'/> A compiler fits variables into a handful of "
            "registers. <bookmark mark='f'/> But NP-complete is about the worst case. Your own case may be easy. "
            "<bookmark mark='g'/> So look for special structure first. Then try an exact solver, or a method with "
            "a guaranteed margin."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.pair(B.pic("calendar"), D.gear(), h=2.6, w=3.6, buff=0.7), r"who works when?"),
                B.Panel(B.pair(D.pallet(2.4), B.say_(r"$\frac{11}{9}$", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"packing boxes: never far off"),
                B.Panel(B.pair(B.pic("links"), B.pic("code_page"), h=2.6, w=3.6, buff=0.7), r"installing packages"),
                B.Panel(B.pair(D.gear(), D.gear(), D.gear(), h=2.2, w=3.0, buff=0.6), r"and tools cope in different ways"),
                B.Panel(B.pic("puzzle"), r"fitting variables into registers"),
                B.Panel(B.pair(B.pic("light_bulb"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"worst case hard; yours may be easy"),
                B.Panel(B.pair(D.scales(), B.pic("key"), h=2.6, w=3.6, buff=0.7), r"match the tool to the job"),
            ])
        self.clear_scene()
