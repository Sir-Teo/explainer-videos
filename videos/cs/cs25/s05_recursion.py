from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono, words)


class Recursion(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.quines()
        self.theorem()

    def way_in(self):
        with self.voiceover(
            "You want a robot that can build a copy of itself. So you give it a plan of the robot. <bookmark "
            "mark='a'/> But the copy has to carry the plan too. So the plan has to show the plan. <bookmark "
            "mark='b'/> And that one must show an even smaller plan, and so on, for ever. <bookmark mark='c'/> "
            "Yet every living cell manages it. What is the trick?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("robot_head > robot_head"), r"a robot that builds itself"),
                B.Panel(B.row(B.pic('robot_head', 2.2), D.blueprint(2.4), buff=0.6), r"the plan must be in the plan"),
                B.Panel(B.row(D.blueprint(2.8), D.blueprint(1.8), D.blueprint(1.1), D.blueprint(0.6), B.say_('...'), buff=0.35), r"and so on, for ever?"),
                B.Panel(picture("leaf > leaf"), r"but living cells do it"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"Programs that know their own code", r"Can a program print itself?", lit=(1938,), extra=((1938, r"Kleene's recursion theorem"),), part=PART, said="Chapter four. Programs that know their own code.")

    def quines(self):
        self.ask(r"Can a program print exactly its own source code?", [r"no", r"yes"], 1,
                 say="Can a program print exactly its own source code, without reading its file?",
                 reveal="Yes. It's called a quine, and the recursion theorem says every language has them.")
        q = load("quines")
        head = label(r"Quines", font_size=34).to_edge(UP, buff=0.3)
        py = VGroup(*[mono(ln, 20, LAM) for ln in q["python"].strip().splitlines()]).arrange(DOWN, aligned_edge=LEFT,
                                                                                             buff=0.08)
        pyl = label(r"Python: \ the string is the program's template; \\ \%r prints it quoted", font_size=19,
                    color=LAM).next_to(py, DOWN, buff=0.15)
        g1 = VGroup(py, pyl).to_edge(UP, buff=1.1).to_edge(LEFT, buff=0.7)
        lines = q["pebble_head"][-4:] + q["pebble_data"] + ["    ..."] + q["pebble_tail"][:8]
        pb = VGroup(*[mono(ln if ln else " ", 14, DATA) for ln in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.04)
        if pb.width > 6.0:
            pb.width = 6.0
        pb.to_edge(RIGHT, buff=0.5).shift(UP * 0.3)
        pbl = label(rf"the Pebble language: \ {q['pebble_lines']} lines, \ {words(q['pebble_len'])} characters; \\ "
                    rf"{q['data_lines']} assignments store the rest of the program as numbers", font_size=19,
                    color=DATA).next_to(pb, DOWN, buff=0.15)
        notes = VGroup(
            label(r"the recipe: \ \textbf{A} = data describing \textbf{B}; \ \textbf{B} = print A's data as code, \ "
                  r"then print it as text", font_size=21, color=WHITE),
            label(rf"run on the emulator: \ {words(q['pebble_steps'])} instructions, \ and the output equals the source, "
                  r"\ byte for byte", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Can a program print its own source? The obvious attempt fails: a print statement must contain its own "
            "text, which contains the print statement, forever. <bookmark mark='a'/> The trick is to split the "
            "program in two. Here in Python, the string s is a template of the whole program, with a hole. The "
            "print statement fills the hole with the string itself, quoted. <bookmark mark='b'/> Our Pebble "
            "language has no string formatting, so its quine is longer: seven hundred and fifty-nine lines. Most of "
            "them store the rest of the program as numbers, one character each. <bookmark mark='c'/> The tail then "
            "prints the head from that data, then prints each assignment statement, then prints the tail. Part A "
            "describes part B; part B prints A twice, once as code and once as the text it encodes. <bookmark "
            "mark='d'/> We ran it on the emulator: ninety-nine thousand instructions, and the output is the source, "
            "byte for byte."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(g1))
            vo.wait_until("b")
            self.play(FadeIn(pb), FadeIn(pbl))
            vo.wait_until("c")
            self.play(FadeIn(notes[0]))
            vo.wait_until("d")
            self.play(FadeIn(notes[1]))
        self.wait(0.3)
        self.clear_scene()

    def theorem(self):
        head = label(r"Kleene's recursion theorem", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label('acceptable effective numbering: every TOTAL computable index transformer $t$ has $\\varphi_e=\\varphi_{t(e)}$',
                  font_size=22, color=HEAD),
            label('construct a program with an embedded self-description; no general source-introspection facility', font_size=22,
                  color=WHITE),
            label(r"the quine is the case $t$ = ``print this text''", font_size=22, color=LAM),
            label(r"\textbf{halting, again}: \ suppose $H$ decides halting. \ Write $R$: \ get my own code; \ ask $H$ "
                  r"whether I halt; \ do the opposite", font_size=22, color=NO),
            label(r"no diagonal table needed: \ self-reference is a \textbf{programming technique}", font_size=22,
                  color=YES),
            label(r"the same trick: \ Thompson's trojan compiler \ (Part 55), \ self-replicating viruses, \ "
                  r"G\"odel's sentence \ (chapter 8)", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            
            "Stephen Kleene showed in 1938 that this trick always works. <bookmark mark='a'/> Take any recipe "
            "that turns programs into other programs. There is some program that behaves exactly like its own "
            "changed version. <bookmark mark='b'/> So a program can always start by holding its own source. "
            "<bookmark mark='c'/> If all it does is print that source, it's a quine. <bookmark mark='d'/> Now use "
            "it as a weapon. Suppose a machine H could tell whether programs stop. Write a program that asks H "
            "about itself, and does the opposite. H is wrong. <bookmark mark='e'/> That's the old diagonal "
            "argument, and now it's a few lines of code. <bookmark mark='f'/> The same trick is behind Gödel's "
            "famous sentence."
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does Rice's theorem forbid?", r"Deciding any nontrivial property of a program's behaviour"),
             (r"How do you prove $B$ undecidable?", r"Reduce a known undecidable problem to it")],
            narration="Checkpoint. What does Rice's theorem forbid? And how do you prove a new problem undecidable?",
            answers_narration="Deciding any nontrivial property of what programs compute. And by reducing a known "
                              "undecidable problem to it.")
