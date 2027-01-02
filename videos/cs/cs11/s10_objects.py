from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs11.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, grid_table, load)

KEEP = (".text", ".text.startup", ".data", ".bss", ".rodata.str1.1", ".data.rel.local", ".rela.text",
        ".rela.text.startup", ".symtab", ".strtab")


class Objects(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.sources()
        self.sections()
        self.symbols()
        self.rules()

    def way_in(self):
        with self.voiceover(
            "You open a flat-pack bookcase. Inside there are shelves, and a sheet of paper. <bookmark mark='a'/> "
            "The sheet has two lists. In the box: six shelves, twelve screws. Not included: one screwdriver. "
            "<bookmark mark='b'/> Somebody, somewhere, has to put the two halves together. <bookmark mark='c'/> "
            "When one file of a program is compiled, it comes out with a sheet just like that."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("parcel > bookshelf"), r"a bookcase in a box"),
                B.Panel(B.row(B.named(B.pic('clipboard', 2.3), r'in the box', '#4CD98A', 50), B.named(D.wrench(2.2), r'not included', '#FF7A7A', 50), buff=1.3), r"what it has, what it needs"),
                B.Panel(picture("puzzle"), r"somebody has to match them"),
                B.Panel(picture("code_page > clipboard"), r"every compiled file has one"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Object files", r"What does the assembler leave for the linker?", lit=(1988,), extra=((1988, r"System V: \ ELF"),), part=PART, said="Chapter nine. Object files.")

    def sources(self):
        e = load("elf")
        head = label(r"Two C files, \ compiled separately on this machine", font_size=32).to_edge(UP, buff=0.3)
        a = VGroup(label(r"main.c", font_size=20, color=DATA), code(e["sources"]["main.c"].splitlines()[1:], size=14,
                                                                    color=YES)).arrange(DOWN, aligned_edge=LEFT)
        b = VGroup(label(r"lib.c", font_size=20, color=CTRL), code(e["sources"]["lib.c"].splitlines(), size=14,
                                                                   color=YES)).arrange(DOWN, aligned_edge=LEFT)
        VGroup(a, b).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(head, DOWN, buff=0.3).to_edge(LEFT, buff=0.5)
        cmd = code(["gcc -O2 -c main.c     # -> main.o", "gcc -O2 -c lib.c      # -> lib.o",
                    "gcc main.o lib.o -o prog", f"./prog                # prints: {e['run']}"], size=16).to_edge(
            RIGHT, buff=0.5).to_edge(DOWN, buff=0.4)
        with self.voiceover("Now the same story on a real machine. <bookmark mark='a'/> Two C files. main uses a function, count, and a variable, total, that live in the other file, and it has data of its own: a pointer to a string, and a counter private to the file. <bookmark mark='b'/> lib defines count and total, and one weak variable we will come back to. <bookmark mark='c'/> Each file is compiled on its own into an object file, and then the two are linked into a program. We compiled them on this computer and read the object files with the standard tool, readelf.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(a), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(b))
            vo.wait_until('c')
            self.play(FadeIn(cmd))
        self.wait(0.3)
        self.clear_scene()

    def sections(self):
        e = load("elf")["objects"]
        head = label(r"Sections of \texttt{main.o}", font_size=34).to_edge(UP, buff=0.3)
        meaning = {".text.startup": r"main's machine code", ".text": r"machine code",
                   ".data.rel.local": r"\texttt{greeting}: \ a pointer, \ still to be fixed up",
                   ".data": r"initialised variables", ".bss": r"\texttt{calls}: \ zeroed, \ takes no space in the file",
                   ".rodata.str1.1": r"the string constants, \ read-only",
                   ".rela.text.startup": r"the holes in the code, \ and what fills them",
                   ".rela.data.rel.local": r"the hole in the pointer", ".symtab": r"the symbol table",
                   ".strtab": r"the names"}
        rows = [[s["name"], f"{s['size']}", meaning.get(s["name"], "")] for s in e["main"]["sections"]
                if s["name"] in meaning]
        t = grid_table([r"section", r"bytes", r"holds"], rows, [3.6, 1.2, 7.0], row_h=0.45, font_size=19,
                       colors=[[CODE, GREY_A, GREY_A]] * len(rows), mono_cols=(0,)).move_to(DOWN * 0.1)
        elf = note(r"the format: \ ELF, \ the Executable and Linkable Format \ (System V, \ 1988): \ Linux, \ BSD, \ "
                   r"consoles, \ Pebble's own is a toy of it", font_size=17).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "The object file is divided into sections. <bookmark mark='a'/> The code goes in one, and the strings "
            "in another that may only be read. The pointer called greeting gets its own, because nobody knows yet "
            "what address it will hold. The private counter starts at zero, so the file only notes how much room "
            "it needs. Then come the relocations, the list of holes, and the symbol table, the list of names. "
            "<bookmark mark='b'/> This format is called ELF. It dates from 1988, and Linux still uses it today. "
            "Pebble's object files are a toy version."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*t.cells[0])), FadeIn(t.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*t.cells[r])) for r in range(1, len(t.cells))], lag_ratio=0.3),
                      run_time=5)
            vo.wait_until("b")
            self.play(FadeIn(elf))
        self.wait(0.3)
        self.clear_scene()

    def symbols(self):
        self.ask(r"A \texttt{static} variable in a C file. \\ Can another file use it?", [r"yes", r"no"], 1,
                 say="A variable declared static in one C file. Can another file refer to it?",
                 reveal="No. It's a local symbol: the linker never offers it to anyone else.")
        e = load("elf")["objects"]
        head = label(r"Symbols and relocations", font_size=34).to_edge(UP, buff=0.3)
        syms = [s for s in e["main"]["symbols"] if s["type"] in ("FUNC", "OBJECT", "NOTYPE") and
                not s["name"].startswith(".")] + [s for s in e["lib"]["symbols"] if s["type"] in ("FUNC", "OBJECT")]
        rows = []
        for s in syms:
            where = "undefined" if s["ndx"] == "UND" else "defined"
            f = "main.o" if s in e["main"]["symbols"] else "lib.o"
            rows.append([f, s["name"], s["bind"].lower(), where])
        colors = [[GREY_B, CODE, YES if r[2] == "global" else (CTRL if r[2] == "weak" else GREY_B),
                   NO if r[3] == "undefined" else GREY_A] for r in rows]
        t = grid_table([r"file", r"symbol", r"binding", r""], rows, [1.6, 2.6, 1.6, 2.0], row_h=0.4, font_size=18,
                       colors=colors, mono_cols=(1,))
        t.next_to(head, DOWN, buff=0.45).to_edge(LEFT, buff=0.5)
        rel = [[r["type"].replace("R_X86_64_", ""), r["symbol"]] for r in e["main"]["relocs"]]
        t2 = grid_table([r"relocation", r"for"], rel, [2.0, 2.6], row_h=0.4, font_size=18,
                        colors=[[FUNC, CODE]] * len(rel), mono_cols=(1,))
        t2.to_edge(RIGHT, buff=0.5).align_to(t, UP)
        kinds = note(r"PC32: \ a 32-bit distance from here; \ PLT32: \ a call, \ maybe through the PLT \ (chapter 11); "
                     r"\ 64: \ a whole address", font_size=16).to_edge(DOWN, buff=0.3)
        aside = note(r"\texttt{lib.o} calls \texttt{strlen}: \ gcc recognised the counting loop", font_size=16).next_to(
            kinds, UP, buff=0.1)
        with self.voiceover("The symbol table says what each file offers and what it needs. <bookmark mark='a'/> main dot o defines main and greeting as global symbols, visible to other files, and the counter as local. It lists total, count and the C library's printf as undefined: used here, defined elsewhere. lib dot o defines count and total, globally, and verbose as weak. And it needs strlen: the optimizer recognised count's loop as a string length and replaced it with a call to the library. <bookmark mark='b'/> The relocations say exactly which bytes depend on which symbol, and how: here, a 32-bit distance from the instruction to the target, a call that may go through a table we meet in chapter eleven, or a whole 64-bit address for the pointer.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(VGroup(*t.cells[0])), FadeIn(t.rule), LaggedStart(*[FadeIn(VGroup(*t.cells[r])) for r in range(1, len(t.cells))], lag_ratio=0.2), FadeIn(aside), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(t2), FadeIn(kinds))
        self.wait(0.3)
        self.clear_scene()

    def rules(self):
        with self.voiceover(
            "What if two files both offer the same name? There are rules. <bookmark mark='a'/> A name you use "
            "must be defined somewhere, or the link fails. <bookmark mark='b'/> Defined twice, and it fails as "
            "well: the linker won't guess which one you meant. <bookmark mark='c'/> Unless one of them is marked "
            "as weak. That means: use me only if nobody offers better. An ordinary definition, called strong, "
            "always wins. <bookmark mark='d'/> And if there are only weak ones, the linker just picks one, so "
            "don't rely on which. <bookmark mark='e'/> So leave lib out, and you get undefined references. Put it "
            "in twice, and you get duplicates. Two of the most common messages a programmer ever sees.") as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(pix.box(r"uses $f$", GREY_A, 60), B.arrow(), pix.math("?", HEAD, 180), buff=0.8), r"which definition does the linker choose?", HEAD),
                B.Panel(B.row(pix.box(r"uses $f$", GREY_A, 60), B.arrow(), pix.box(r"defines $f$", YES, 60), pix.tick(1.0), buff=0.6), r"every strong use needs a definition", GREY_A),
                B.Panel(B.row(pix.box(r"strong $f$", NO, 60), pix.box(r"strong $f$", NO, 60), B.arrow(), pix.cross(1.2), buff=0.5), r"two strong ones: an error", NO),
                B.Panel(B.row(pix.box(r"strong $f$", YES, 64), pix.box(r"weak $f$", GREY_C, 52), pix.box(r"weak $f$", GREY_C, 52), pix.tick(1.0), buff=0.5), r"strong beats weak", YES),
                B.Panel(B.row(pix.box(r"weak $f$", CTRL, 60), pix.box(r"weak $f$", CTRL, 60), B.arrow(), pix.math(r"\text{one}\,?", CTRL, 110), buff=0.5), r"only weak ones: it picks, so do not rely on which", CTRL),
                B.Panel(B.row(B.named(B.crossed(pix.box(r"lib", GREY_B, 60)), r"undefined", NO, 52), B.named(B.row(pix.box(r"lib", FUNC, 60), pix.box(r"lib", FUNC, 60), buff=0.2), r"duplicate", NO, 52), buff=1.6), r"leave the library out, or put it in twice", NO),
            ])
        self.clear_scene()
