from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs11.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, SECTION_COLOR, YES, code, grid_table,
                                   load, region)


class Loading(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.maps()
        self.aslr()
        self.argv()

    def way_in(self):
        with self.voiceover(
            "Somebody moves house every single day. The bed goes by the window, the table by the door, always the "
            "same. <bookmark mark='a'/> Only the address is different. <bookmark mark='b'/> Why would anybody "
            "live like that? Because somebody unfriendly is looking for them. <bookmark mark='c'/> Your computer "
            "does this with the programs it runs."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bed + house"), r"the same rooms every time"),
                B.Panel(B.row(B.pic('pin', 2.2), B.arrow(), B.pic('map_dots', 2.6), buff=0.7), r"a new address every day"),
                B.Panel(picture("eye > ?"), r"somebody is looking"),
                B.Panel(picture("laptop > shuffle"), r"programs move house too"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Loading \ and the address space", r"What does a running process look like?", lit=(2001,), extra=((2001, r"PaX: \ address-space randomization"),), part=PART, said="Chapter twelve. Loading and the address space.")

    def maps(self):
        mp = load("maps")["rows"]

        def kind(r):
            n = r["name"]
            if n == "[stack]":
                return "stack"
            if n == "[heap]":
                return "heap"
            if "libc" in n or "ld-linux" in n:
                return "libs"
            if n.startswith("["):
                return None
            if n and "x" in r["perms"]:
                return ".text"
            if n and "w" in r["perms"]:
                return ".data"
            if n:
                return "ro"
            return None

        groups = []
        for r in mp:
            k = kind(r)
            if k is None:
                continue
            if groups and groups[-1][0] == k:
                groups[-1][2] = r["hi"]
            else:
                groups.append([k, r["lo"], r["hi"]])
        names = {".text": r"the program's code \ (r-x)", ".data": r"its data \ (rw-)", "ro": r"its constants \ (r--)",
                 "heap": r"the heap \ (grows up)", "libs": r"libc and the dynamic linker", "stack": r"the stack \ "
                                                                                               r"(grows down)"}
        colors = {".text": DATA, ".data": CTRL, "ro": GREY_B, "heap": YES, "libs": FUNC, "stack": NO}
        head = label(r"A process's address space, \ read from \texttt{/proc/self/maps}", font_size=30).to_edge(UP,
                                                                                                         buff=0.3)
        strip = VGroup()
        for k, lo, hi in groups:
            strip.add(VGroup(region(4.6, 0.42, names[k], colors[k], font_size=16),
                             Text(f"{lo:#014x}", font="DejaVu Sans Mono", font_size=13, color=GREY_B)))
        for g in strip:
            g[1].next_to(g[0], LEFT, buff=0.2)
        strip = VGroup(*reversed(list(strip)))
        strip.arrange(DOWN, buff=0.12).move_to(LEFT * 1.3 + DOWN * 0.2)
        gaps = note(r"not to scale: \ the gaps are terabytes of unmapped addresses", font_size=17).next_to(
            strip, DOWN, buff=0.2)
        side = VGroup(
            label(r"each region has its own permissions:", font_size=19, color=GREY_A),
            label(r"code can run but not be written", font_size=19, color=DATA),
            flush(r"data and stack can be written \\ but not run \ (chapter 14)", font_size=19, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            "Where does everything live while a program runs? Linux will tell you: this map is drawn "
            "from a real program. <bookmark mark='a'/> At one end, the code. Then the heap, the "
            "libraries, and the stack. We picked out the main pieces, and the sizes aren't to scale. "
            "Very big blocks may live somewhere else. And an address on this map doesn't mean that "
            "memory is being used for it. <bookmark mark='b'/> Every piece has its own rules. You "
            "can run the code, but you can't change it. You can change the data and the stack, but "
            "you can't run them. Each library is really several pieces with different rules, and "
            "we've drawn them as one. How these addresses become real memory is the story of Part 32.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(g, shift=UP * 0.1) for g in reversed(list(strip))], lag_ratio=0.3), FadeIn(gaps), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(side))
        self.wait(0.3)
        self.clear_scene()

    def aslr(self):
        self.ask(r"Run the same program three times. \\ Is its stack at the same address each time?", [r"yes", r"no"], 1,
                 say="Run the same program three times. Does its stack start at the same address?",
                 reveal="No. Address space layout randomization moves it, to frustrate attacks.")
        a = load("aslr")
        head = label(r"Run it three times", font_size=34).to_edge(UP, buff=0.3)
        rows = [[n] + [r[k] for r in a["runs"]] for k, n in enumerate(a["names"])]
        t = grid_table([r"address of", r"run 1", r"run 2", r"run 3"], rows, [1.8, 3.0, 3.0, 3.0], row_h=0.5,
                       font_size=19, colors=[[GREY_A, CODE, CODE, CODE]] * len(rows), mono_cols=(1, 2, 3)).move_to(
            UP * 0.6)
        pts = VGroup(
            label(r"the system deals out new addresses at every start",
                  font_size=21, color=HEAD),
            label("less predictable addresses; leaks and repeated guesses can weaken protection", font_size=21,
                  color=YES),
        ).arrange(DOWN, buff=0.15).next_to(t, DOWN, buff=0.4)
        fixed = None
        if a["fixed"]:
            fixed = note(rf"with randomization switched off \ (\texttt{{setarch -R}}): \ the stack at "
                         rf"\texttt{{{a['fixed'][0][3]}}} every time", font_size=18).to_edge(DOWN, buff=0.35)
        else:
            fixed = note(r"setarch -R was rejected here; fixed-address comparison unavailable", font_size=18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "We ran one small program three times, and printed where things were. <bookmark mark='a'/> The code, "
            "the data, the heap, the stack, even the library: every one moved. <bookmark mark='b'/> The idea is "
            "called address-space layout randomization. A project called PaX made it well known in 2001. An "
            "attacker who needs to know an address now has to guess. It isn't perfect. If the program leaks one "
            "address, or the attacker can guess again and again, the protection wears thin. <bookmark mark='c'/> "
            "You can ask for it to be switched off, and the note shows what happened when we did. Remember that "
            "it doesn't stop anybody writing past the end of a buffer. It only makes that harder to use."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*t.cells[0])), FadeIn(t.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*t.cells[r])) for r in range(1, len(t.cells))], lag_ratio=0.3),
                      run_time=3)
            vo.wait_until("b")
            self.play(FadeIn(pts))
            vo.wait_until("c")
            if fixed is not None:
                self.play(FadeIn(fixed))
        self.wait(0.3)
        self.clear_scene()

    def argv(self):
        head = label(r"How \texttt{main} gets its arguments", font_size=34).to_edge(UP, buff=0.3)
        cmd = code(["$ job pride.txt"], size=20).next_to(head, DOWN, buff=0.3)
        cells = [(r'\texttt{"pride.txt"}', YES), (r'\texttt{"job"}', YES), (r"\texttt{NULL}", GREY_B),
                 (r"\texttt{argv[1]} \ $\to$", DATA), (r"\texttt{argv[0]} \ $\to$", DATA), (r"\texttt{argc} = 2", CTRL)]
        stack = VGroup(*[region(3.2, 0.5, t, c, font_size=18) for t, c in cells]).arrange(DOWN, buff=0.04)
        stack.move_to(LEFT * 2.8 + DOWN * 0.5)
        sp = VGroup(Arrow(LEFT * 0.7, ORIGIN, color=HEAD, buff=0, stroke_width=3),
                    label(r"sp", font_size=19, color=HEAD)).arrange(LEFT, buff=0.1).next_to(stack[-1], LEFT, buff=0.1)
        top = label(r"the top of memory", font_size=16, color=GREY_B).next_to(stack, UP, buff=0.1)
        arrows = VGroup(CurvedArrow(stack[3].get_right(), stack[0].get_right(), angle=0.8, color=DATA),
                        CurvedArrow(stack[4].get_right(), stack[1].get_right(), angle=0.8, color=DATA))
        pts = VGroup(
            flush("simplified argument-only initial stack; \\\\ Linux also has environment pointers and an auxiliary vector", font_size=20, color=GREY_A),
            flush(r"\texttt{\_start} \ (not \texttt{main}) \ runs first: \\ it finds them and calls "
                  r"\texttt{main(argc, argv)}", font_size=20, color=FUNC),
            flush("Pebble implements this argument-only layout: \\\\ \\texttt{a0} = argc, \\texttt{a1} = argv", font_size=20,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            "You type a command with a file name after it. How does the program get to see that name? <bookmark "
            "mark='a'/> Before it starts, the system puts your words at the top of the stack. Below them goes a "
            "list of pointers, one to each word, and then the number of words. Real Linux adds a few more things. "
            "<bookmark mark='b'/> And main isn't the first thing to run. A little start-up code goes first. It "
            "picks up the list and the number, and then it calls main. <bookmark mark='c'/> Pebble's loader does "
            "the same in a simpler way, and hands main the two of them in a0 and a1."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cmd))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in stack], lag_ratio=0.3), FadeIn(top),
                      run_time=3)
            self.play(Create(arrows), FadeIn(sp), FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does a relocation tell the linker?", r"Where a hole is, and which symbol's address fills it"),
             (r"Static or dynamic: which lets you swap a library without relinking?", r"Dynamic")],
            narration="Checkpoint. What does a relocation tell the linker? And which kind of linking lets you swap a library "
                      "without relinking?",
            answers_narration="Where a hole is in the code, and which symbol's address fills it. And dynamic linking.")
