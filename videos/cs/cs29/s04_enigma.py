from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs29.common import (DATA, HEAD, LAM, NO, PART, YES, flow_box, load, mono)


class Enigma(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.machine()
        self.rejewski()
        self.cribs()

    def way_in(self):
        with self.voiceover(
            "You press the letter A, and a lamp lights up under Q. Press A again, and this time it's T. The "
            "machine has rewired itself in between. <bookmark mark='a'/> Its makers were proud of one thing. "
            "Whatever you press, you never get the same letter back. <bookmark mark='b'/> It sounds like good "
            "sense. Why would you want a code that leaves a letter as it was? <bookmark mark='c'/> In fact it was "
            "a gift to the people trying to break it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.cells(("A",),color="#5AC8FA",side=1.5,size=80),B.arrow(),pix.cells(("Q",),color="#FFD166",side=1.5,size=80),B.say_("then","#9CA3AF",70),pix.cells(("T",),color="#FFD166",side=1.5,size=80),buff=0.5), r"it changes every time"),
                B.Panel(B.row(pix.cells(("A",),color="#5AC8FA",side=1.5,size=80),B.arrow(),B.crossed(pix.cells(("A",),color="#FFD166",side=1.5,size=80)),buff=0.6), r"never the same letter"),
                B.Panel(picture("gear + lock"), r"it sounds like good sense"),
                B.Panel(picture("gift > magnifier"), r"a present for the codebreakers"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Enigma", r"How do you break a machine with $10^{20}$ keys?", lit=(1932, 1940), extra=((1918, r"Scherbius's patent"), (1932, r"Rejewski"),
                                                     (1940, r"Turing's Bombe")), part=PART, said="Chapter three. Enigma.")

    def machine(self):
        e = load("enigma")
        head = label(r"A substitution that changes with every key", font_size=34).to_edge(UP, buff=0.3)
        names = [(r"keys \\ and lamps", GREY_B), (r"plugboard", HEAD), (r"rotor 3", DATA), (r"rotor 2", DATA),
                 (r"rotor 1", DATA), (r"reflector", LAM)]
        boxes = VGroup(*[flow_box(t, c, w=1.45, h=1.6, font=19) for t, c in names]).arrange(RIGHT, buff=0.4)
        boxes.next_to(head, DOWN, buff=0.6)
        y_out, y_back = boxes.get_y() + 0.45, boxes.get_y() - 0.45
        go = VGroup(*[Arrow([a.get_right()[0], y_out, 0], [b.get_left()[0], y_out, 0], buff=0.02, stroke_width=3,
                            color=YES, max_tip_length_to_length_ratio=0.3) for a, b in zip(boxes, boxes[1:])])
        back = VGroup(*[Arrow([b.get_left()[0], y_back, 0], [a.get_right()[0], y_back, 0], buff=0.02, stroke_width=3,
                              color=NO, max_tip_length_to_length_ratio=0.3) for a, b in zip(boxes, boxes[1:])])
        pos = [mono(c, 22, WHITE).next_to(boxes[2 + i], DOWN, buff=0.15) for i, c in enumerate("ALB")]
        posg = VGroup(*pos)
        step = mono("B", 22, YES).move_to(pos[0])
        msg = mono(e["msg"], 20, WHITE)
        cip = mono(e["cipher"], 20, DATA)
        pair = VGroup(msg, cip).arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(boxes, DOWN, buff=0.6)
        lines = VGroup(
            label(r"each rotor is a fixed wiring: \ a permutation of 26 letters; \ the rightmost steps on every key",
                  font_size=21, color=DATA),
            label(r"the reflector sends the current back: \ so encrypting twice decrypts, \ and \textbf{no letter "
                  r"ever becomes itself}", font_size=21, color=LAM),
            label(r"plugboard: \ 10 cables swap 20 letters: \ 150{,}738{,}274{,}937{,}250 ways", font_size=21,
                  color=HEAD),
            label(r"60 rotor orders $\times$ $26^3$ positions $\times$ plugboards: \ $1.59 \times 10^{20}$ daily "
                  r"keys", font_size=21, color=WHITE),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "Arthur Scherbius patented this machine in 1918, and every branch of the German military came to use "
            "it. <bookmark mark='a'/> Press a key, and a current runs through a plugboard and three rotors. Each "
            "rotor is a jumble of twenty-six wires. <bookmark mark='b'/> At the end a reflector sends it back by "
            "another way, and a lamp lights up. Before each letter the right-hand rotor turns, and now and then "
            "the others do. <bookmark mark='c'/> Our version passes the standard test, and here it's hiding a "
            "weather report. Put the result through again, and you get the message back. Now look down the "
            "columns. You'll never find the same letter twice. <bookmark mark='d'/> The plugboard has ten cables, "
            "and there are a hundred and fifty million million ways to place them. <bookmark mark='e'/> Count the "
            "rotors too, and each day's setting was one of a hundred and fifty-nine billion billion."
        ) as vo:
            self.play(FadeIn(head), FadeIn(boxes), FadeIn(posg))
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowArrow(a) for a in go], lag_ratio=0.3), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[GrowArrow(a) for a in back[::-1]], lag_ratio=0.3))
            self.play(Transform(pos[0], step))
            vo.wait_until("c")
            self.play(FadeIn(pair), FadeIn(lines[1]))
            vo.wait_until("d")
            self.play(FadeIn(lines[2]))
            vo.wait_until("e")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def rejewski(self):
        e = load("enigma")
        head = label(r"Rejewski's theorem \ (1932)", font_size=34).to_edge(UP, buff=0.3)
        lines_top = VGroup(
            label(r"each message began with its 3-letter key, \ enciphered \textbf{twice}: \ letters 1 and 4 hide "
                  r"the same letter", font_size=21, color=WHITE),
            label(r"so from a day's messages, \ the product $A_1 A_4$ of two of the day's permutations is known",
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.15).next_to(head, DOWN, buff=0.35)

        def cyc_row(cs, color):
            g = VGroup(*[VGroup(mono(c, 20, color), label(rf"length {len(c)}", font_size=15, color=GREY_B))
                         .arrange(DOWN, buff=0.06) for c in cs]).arrange(RIGHT, buff=0.6)
            return g
        r1 = cyc_row(e["cycles_noplug"], DATA)
        r2 = cyc_row(e["cycles_plug"], HEAD)
        t1 = label(r"no plugboard", font_size=18, color=DATA)
        t2 = label(r"10 cables", font_size=18, color=HEAD)
        grid = VGroup(VGroup(t1, r1).arrange(RIGHT, buff=0.4), VGroup(t2, r2).arrange(RIGHT, buff=0.4)).arrange(
            DOWN, buff=0.35, aligned_edge=RIGHT).next_to(lines_top, DOWN, buff=0.4)
        ch = e["char_noplug"]
        cs = r"; \ ".join("(" + ", ".join(str(x) for x in c) + ")" for c in ch)
        oth = r"; \ ".join("(" + ", ".join(str(x) for x in c) + ")" for c in e["char_other"])
        lines = VGroup(
            label(r"the letters change, \ the cycle lengths do not: \ $A_i = S R_i S$, \ so $A_1 A_4 = S \,(R_1 R_4)"
                  r"\, S$ \ and conjugating keeps every cycle's length", font_size=21, color=YES),
            label(rf"the day's \textbf{{characteristic}} \ (from $A_1A_4$, $A_2A_5$, $A_3A_6$): \ {cs}", font_size=21,
                  color=WHITE),
            label(rf"another rotor setting: \ {oth}", font_size=21, color=GREY_A),
            label(r"so the Poles catalogued all 105{,}456 rotor settings \ (6 orders $\times$ 17{,}576 positions) "
                  r"once, \ and looked each day up", font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "The first break came from a young Polish mathematician, Marian Rejewski, in 1932. <bookmark "
            "mark='a'/> Operators chose three letters for each message, and typed them twice to be safe. So the "
            "first and the fourth letter hid the same thing. With a day's messages, Rejewski could tell where the "
            "two steps together send every letter of the alphabet. <bookmark mark='b'/> Follow the arrows: A goes "
            "to I, I goes to D, and in the end you're back where you started. Here there are two loops of "
            "thirteen. Now plug in ten cables. The letters in the loops all change. The lengths of the loops "
            "don't. <bookmark mark='c'/> There's a theorem behind that. The plugboard acts on the way in and "
            "again on the way out, so all it does is rename the letters. <bookmark mark='d'/> So the loop lengths "
            "depend only on the rotors, and other rotor settings give other lengths. <bookmark mark='e'/> The "
            "Poles made a catalogue of all hundred thousand or so, and looked up each day's setting. The hundred "
            "and fifty million million ways to plug the cables didn't matter at all."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines_top[0]))
            vo.wait_until("a")
            self.play(FadeIn(lines_top[1]))
            vo.wait_until("b")
            self.play(FadeIn(grid[0]))
            self.play(FadeIn(grid[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[0]))
            vo.wait_until("d")
            self.play(FadeIn(lines[1]), FadeIn(lines[2]))
            vo.wait_until("e")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def cribs(self):
        self.ask(r"Slide a guessed word along an Enigma message. \\ Which positions are ruled out at once?",
                 [r"none", r"any where a letter meets itself"], 1,
                 say="Slide a guessed word along an Enigma message. Which positions can you rule out without any machine?",
                 reveal="Any position where a letter would encipher as itself. Enigma never does that.")
        e = load("enigma")
        head = label(r"Cribs, \ and a machine to test them", font_size=34).to_edge(UP, buff=0.3)
        ct, crib = e["cipher"], "WETTERBERICHT"
        dx = 0.42
        crow = VGroup(*[mono(c, 22, DATA).move_to([dx * i, 0, 0]) for i, c in enumerate(ct)]).center()
        crow.next_to(head, DOWN, buff=0.8)
        ok = []
        rows = VGroup()
        for o in range(len(ct) - len(crib) + 1):
            bad = [i for i, c in enumerate(crib) if ct[o + i] == c]
            if not bad:
                ok.append(o)
            r = VGroup(*[mono(c, 22, NO if i in bad else WHITE).move_to(crow[o + i].get_center() + DOWN * 0.55)
                         for i, c in enumerate(crib)])
            rows.add(r)
        tag = label(r"cipher", font_size=18, color=DATA).next_to(crow, LEFT, buff=0.3)
        ctag = label(r"crib", font_size=18, color=WHITE).next_to(rows[0], LEFT, buff=0.3).align_to(tag, RIGHT)
        bad_count = len(rows) - len(ok)
        lines = VGroup(
            label(r"a \textbf{crib}: \ words the message probably contains: \ \texttt{WETTERBERICHT}, \ weather "
                  r"report", font_size=21, color=WHITE),
            label(r"slide it along: \ wherever a letter would encipher to \textbf{itself}, \ that position is "
                  r"impossible \ (red)", font_size=21, color=NO),
            label(rf"{bad_count} of {len(rows)} positions ruled out \ (possible: \ "
                  + ", ".join(str(o) for o in ok) + ")", font_size=21, color=HEAD),
            label(r"Turing's \textbf{Bombe} \ (1940): \ test a crib against every rotor setting, \ discarding "
                  r"contradictions electrically", font_size=21, color=YES),
            label(r"by 1945: \ over 200 Bombes; \ Colossus, \ electronic and programmable, \ broke the Lorenz "
                  r"cipher", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "In 1939, weeks before the war, the Poles gave everything they had to the British and the French. "
            "<bookmark mark='a'/> At Bletchley Park they used cribs: words a message probably contained. Weather "
            "stations sent a report every day, always laid out the same way. <bookmark mark='b'/> Now that proud "
            "feature pays off. Slide your guess along the message. Wherever a letter meets itself, the guess "
            "can't belong there. <bookmark mark='c'/> In our message, nine of the fifteen places are ruled out at "
            "once. <bookmark mark='d'/> Alan Turing, with Gordon Welchman, designed a machine called the Bombe. "
            "It took a crib and ran through the rotor settings, throwing out every one that contradicted itself. "
            "<bookmark mark='e'/> By the end of the war there were more than two hundred of them. Another "
            "machine, Colossus, was electronic and programmable, and it was breaking a different German cipher."
        ) as vo:
            self.play(FadeIn(head), FadeIn(crow), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            cur = rows[0].copy()
            self.play(FadeIn(cur), FadeIn(ctag), FadeIn(lines[1]))
            for r in rows[1:]:
                self.play(Transform(cur, r), run_time=0.45)
            vo.wait_until("c")
            okm = VGroup(*[SurroundingRectangle(crow[o], color=YES, buff=0.05) for o in ok])
            self.play(FadeIn(lines[2]), Create(okm))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
            vo.wait_until("e")
            self.play(FadeIn(lines[4]))
        self.wait(0.3)
        self.clear_scene()
