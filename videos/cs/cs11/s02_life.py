from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.pebble.isa import Instr, encode
from videos.cs.cs11.common import (BG, CODE, CTRL, DATA, FILE_COLORS, FUNC, HEAD, NO, PART, YES, code, load,
                                   memory_strip, region)


class Life(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tower()
        self.journey()

    def way_in(self):
        with self.voiceover(
            "A play begins as a page of words. <bookmark mark='a'/> Somebody has to cast it, build the scenery "
            "and hang the lights. Somebody has to unlock the theatre. <bookmark mark='b'/> Only when the curtain "
            "goes up is there anything to watch. <bookmark mark='c'/> A program begins as a page of words as "
            "well. Quite a lot happens backstage between typing it and seeing it run."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('quill', 2.5), B.arrow(), B.pic('exam', 2.2), buff=0.7), r"a page of words"),
                B.Panel(picture("p4 + light_bulb + key"), r"the work backstage"),
                B.Panel(picture("stage"), r"the curtain goes up"),
                B.Panel(picture("code_page > rocket"), r"from typed to running"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"A program's life", r"What happens between writing a program and running it?", part=PART, said="Chapter one. A program's life.")

    def tower(self):
        head = label(r"Five steps from text to process", font_size=34).to_edge(UP, buff=0.3)
        steps = [(r"source code", r"text a person wrote", YES, r"main.c"),
                 (r"compiler", r"translates it to assembly \ (Part 13)", DATA, r"main.s"),
                 (r"assembler", r"assembly to machine words, \ with holes for unknown addresses \ (Part 6)", CTRL,
                  r"main.o"),
                 (r"linker", r"joins object files, \ fills the holes", FUNC, r"job"),
                 (r"loader", "maps segments, initializes memory and stack, transfers control", HEAD,
                  r"a process")]
        rows = VGroup()
        for name, what, c, art in steps:
            rows.add(VGroup(region(2.4, 0.62, name, c, font_size=22), label(what, font_size=19, color=GREY_A),
                            label(rf"$\to$ \ \texttt{{{art}}}" if art != r"a process" else r"$\to$ \ a process",
                                  font_size=19, color=c)))
        for r in rows:
            r[1].next_to(r[0], RIGHT, buff=0.35)
            r[2].next_to(r[1], RIGHT, buff=0.3)
        rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(DOWN * 0.15 + LEFT * 0.3)
        with self.voiceover(
            (
            
            "Four tools turn your text into something that runs. <bookmark mark='a'/> You start with source code, "
            "in a language people can read. <bookmark mark='b'/> The compiler turns it into assembly, which is "
            "one line for each instruction. We'll build one soon. <bookmark mark='c'/> The assembler turns those "
            "lines into the numbers a machine understands. Where it doesn't know an address yet, it leaves a hole "
            "and a note. Those notes are called relocations. <bookmark mark='d'/> The linker joins the pieces, "
            "decides where each one goes, and fills the holes. A few can be left until later. <bookmark "
            "mark='e'/> The loader puts the result into memory, sets up an empty stack, and jumps to the first "
            "instruction. Now it isn't a file any more. It's running, and we call it a process."
        )
        ) as vo:
            self.play(FadeIn(head))
            for mk, r in zip("abcde", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=RIGHT * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def journey(self):
        self.ask(r"\texttt{main.c} calls a function defined in \texttt{lookup.c}. \\ Who fills in its address?",
                 [r"the compiler", r"the assembler", r"the linker"], 2,
                 say="A call in one file goes to a function in another. Who finally fills in its address?",
                 reveal="The linker, once it knows where every file's code will sit.")
        pl = load("pebblelink")
        p = next(x for x in pl["patches"] if x["file"] == "main.o" and x["symbol"] == "lookup")
        at, target = p["at"], p["target"]
        before = encode(Instr("jal", rd=1, imm=0))
        after = encode(Instr("jal", rd=1, imm=(target - at) // 4))
        head = label(r"One call's journey", font_size=34).to_edge(UP, buff=0.3)
        stages = VGroup(
            VGroup(label(r"source", font_size=20, color=YES), Text("lookup(word, length);", font="DejaVu Sans Mono",
                                                                   font_size=20, color=CODE)),
            VGroup(label(r"assembly", font_size=20, color=DATA), Text("call lookup", font="DejaVu Sans Mono",
                                                                      font_size=20, color=CODE)),
            VGroup(label(r"main.o: \ a hole", font_size=20, color=CTRL),
                   Text(f"{before:08x}   jal ra, ?", font="DejaVu Sans Mono", font_size=20, color=CODE)),
            VGroup(label(r"its note", font_size=20, color=CTRL),
                   Text(f"at {at}: pc22 lookup", font="DejaVu Sans Mono", font_size=20, color=GREY_A)),
            VGroup(label(r"linked", font_size=20, color=FUNC),
                   Text(f"{after:08x}   jal ra, +{(target - at) // 4}   # lookup is at {target}",
                        font="DejaVu Sans Mono", font_size=20, color=CODE)),
        )
        for s in stages:
            s[0].move_to([-4.6, 0, 0], aligned_edge=RIGHT)
            s[1].next_to(s[0], RIGHT, buff=0.5)
        stages.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(DOWN * 0.1)
        for s in stages:
            s[0].align_to([-4.4, 0, 0], RIGHT)
            s[1].align_to([-4.1, 0, 0], LEFT)
        mem = memory_strip([(r"main.o text", 0.17, FILE_COLORS[0]), (r"table.o text", 0.6, FILE_COLORS[1]),
                            (r"alloc.o, io.o", 0.23, FILE_COLORS[2])], w=2.0, total_h=3.6).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            "Follow one call through. <bookmark mark='a'/> In the source it is a call to lookup, with the word and "
            "its length. <bookmark mark='b'/> In assembly it becomes call lookup. <bookmark mark='c'/> But lookup "
            "is in another file, so the assembler cannot know how far away it is. It emits a jump-and-link with an "
            "offset of zero, <bookmark mark='d'/> and a note, a relocation: at byte eighty-eight of my code, put the "
            "distance to lookup, in the 22-bit form a jump uses. <bookmark mark='e'/> The linker places main's code "
            f"at address zero and the table's code after it, so lookup lands at {target}. It writes the distance, "
            f"{(target - at) // 4} instructions, into the hole. Nothing else about the word changes."
        ) as vo:
            self.play(FadeIn(head), FadeIn(mem))
            for mk, s in zip("abcde", stages):
                vo.wait_until(mk)
                self.play(FadeIn(s, shift=RIGHT * 0.1))
        self.wait(0.3)
        self.clear_scene()
