from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Hierarchy(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.time()
        self.zoo()
        self.savitch()

    def way_in(self):
        with self.voiceover(
            "One pupil gets an hour for the exam, and her friend gets the whole day. Surely the friend can answer "
            "more. <bookmark mark='a'/> But perhaps a cleverer pupil could always manage it in the hour. "
            "<bookmark mark='b'/> To be certain, you'd have to set a question that no genius could finish in an "
            "hour, and that anyone can finish in a day. <bookmark mark='c'/> Can such a question be written?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.named(D.person(2.3),r"an hour",size=48),B.named(D.person(2.3),r"a whole day",size=48),buff=1.6), r"who can answer more?"),
                B.Panel(picture("person > bulb > clock"), r"or just be cleverer?"),
                B.Panel(picture("exam + hourglass"), r"too long for any genius"),
                B.Panel(picture("exam > ?"), r"can you write it?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"More time, more problems", r"Does extra time always buy extra power?", lit=(1965, 1970), extra=((1965, r"Hartmanis--Stearns"), (1970, r"Savitch")), part=PART, said="Chapter two. More time, more problems.")

    def time(self):
        self.ask(r"Does more time let a machine \\ solve strictly more problems?", [r"no", r"yes"], 1,
                 say="Give a machine more time. Can it then solve problems it provably couldn't before?",
                 reveal="Yes: the time hierarchy theorem, by diagonalization.")
        head = label(r"The time hierarchy theorem", font_size=34).to_edge(UP, buff=0.35)
        thm = MathTex('f\\log f=o(g)\\ \\Longrightarrow\\ \\mathrm{TIME}(f)\\subsetneq\\mathrm{TIME}(g)', font_size=40,
                      color=HEAD).next_to(head, DOWN, buff=0.35)
        code_lines = ['def D(x):  # padded machine description', '    M = decode_prefix(x)', '    simulate M(x) with a chosen clock', '    reject if M accepted; else accept']
        prog = VGroup(*[mono(ln, 22, LAM) for ln in code_lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        prog.next_to(thm, DOWN, buff=0.45).to_edge(LEFT, buff=0.7)
        frame = SurroundingRectangle(prog, color=LAM, buff=0.2, corner_radius=0.08)
        lines = VGroup(
            flush('constructible $f,g\\ge n$; \\\\ deterministic multitape model; \\\\ clock fits $g$ after overhead', font_size=21, color=WHITE),
            flush('suppose a decider uses $O(f(n))$ time \\\\ choose an arbitrarily long padded description', font_size=21, color=DATA),
            flush('past its constants and finite exceptions, \\\\ the simulation completes and reverses the answer', font_size=21, color=NO),
            flush('contradiction: the diagonal language \\\\ lies in TIME$(g)$ and outside TIME$(f)$', font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(frame, RIGHT, buff=0.6)
        if lines.get_right()[0] > 6.9:
            lines.width = 6.9 - lines.get_left()[0]
            lines.next_to(frame, RIGHT, buff=0.6)
        lines.align_to(frame, UP)
        cons = label('$\\mathrm{P}\\subsetneq\\mathrm{EXP}$: some EXP languages are outside P; no P/NP separation follows',
                     font_size=24, color=HEAD).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            
            "Does more time really let you solve more? <bookmark mark='a'/> Yes, and it's a theorem. Give a "
            "machine clearly more time, a bit more than a logarithm's worth, and it can solve problems that were "
            "out of reach. <bookmark mark='b'/> The proof builds a contrary machine. It reads another machine's "
            "description, runs it on the same input, and gives the opposite answer. <bookmark mark='c'/> A clock "
            "stops it, but it has enough time to imitate any machine with the smaller budget. <bookmark "
            "mark='d'/> Now suppose one of those faster machines solved the same problem. <bookmark mark='e'/> "
            "Feed the contrary machine its description, padded out to be long enough. The imitation finishes, and "
            "the answer is reversed. <bookmark mark='f'/> So they disagree, and no faster machine can do the job. "
            "<bookmark mark='g'/> One result is that exponential time beats polynomial time. About P and NP, it "
            "says nothing."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(thm))
            vo.wait_until("b")
            self.play(Create(frame), FadeIn(prog))
            for mk, ln in zip("cdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
            vo.wait_until("g")
            self.play(FadeIn(cons))
        self.wait(0.3)
        self.clear_scene()

    def zoo(self):
        head = label(r"The classes, \ nested", font_size=34).to_edge(UP, buff=0.3)
        names = [("L", YES), ("NL", YES), ("P", DATA), ("NP", HEAD), ("PSPACE", LAM), ("EXP", CTRL),
                 ("EXPSPACE", NO)]
        rings = VGroup()
        for i, (nm, col) in enumerate(names):
            w, h = 1.0 + 0.95 * i, 0.6 + 0.6 * i
            e = Ellipse(width=w, height=h, color=col, stroke_width=2.2).move_to([0, h / 2, 0])
            t = label(nm, font_size=20, color=col).move_to(e.get_top() + DOWN * 0.2)
            rings.add(VGroup(e, t))
        rings.move_to(LEFT * 3.4 + DOWN * 0.4)
        notes = VGroup(
            label(r"$\mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{P} \subseteq \mathrm{NP} \subseteq "
                  r"\mathrm{PSPACE} \subseteq \mathrm{EXP}$", font_size=24, color=WHITE),
            label(r"known to be \textbf{different}: \ P $\ne$ EXP, \ NL $\ne$ PSPACE, \ PSPACE $\ne$ EXPSPACE",
                  font_size=21, color=YES),
            flush(r"so at least one $\subseteq$ in each pair is strict, \\ but nobody knows \textbf{which}",
                  font_size=21, color=NO),
            flush('with read-only input and $s\\ge\\log n$: \\\\ space $s$ gives $2^{O(s)}$ configurations', font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if notes.width > 6.3:
            notes.width = 6.3
            notes.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "Here's a map of the territory. <bookmark mark='a'/> From the inside out: very little memory, called "
            "L, and the same with guessing, NL. Then P, then NP, then polynomial memory, exponential time and "
            "exponential memory. Each one sits inside the next. <bookmark mark='b'/> Some of them are known to be "
            "different. P isn't exponential time, and very little memory isn't polynomial memory. <bookmark "
            "mark='c'/> So somewhere between P and exponential time there's a real step. Nobody knows where. "
            "<bookmark mark='d'/> Memory isn't like time, because you can use it again. A machine with s cells "
            "can only be in so many situations, at most exponentially many. After that it's going round in "
            "circles."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r) for r in rings], lag_ratio=0.2), FadeIn(notes[0]), run_time=2.5)
            for mk, n_ in zip("bcd", notes[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def savitch(self):
        s = load("savitch")
        head = label('Savitch (1970): $\\mathrm{NSPACE}(s)\\subseteq\\mathrm{SPACE}(s^2)$, $s\\ge\\log n$', font_size=32).to_edge(
            UP, buff=0.35)
        code_lines = ['def can_yield(a, b, t):', '    if t == 0: return a == b', '    if t == 1: return a == b or step(a, b)', '    h = (t + 1) // 2', '    for m in all_configurations():', '        if can_yield(a,m,h) and can_yield(m,b,t-h):', '            return True', '    return False']
        prog = VGroup(*[mono(ln, 16, LAM) for ln in code_lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        prog.next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=0.7)
        frame = SurroundingRectangle(prog, color=LAM, buff=0.18, corner_radius=0.08)
        rows = [[str(r["n"]), words(r["calls"]), str(r["depth"])] for r in s["rows"]]
        tab = grid_table([r"path of $n$ nodes", r"calls", r"recursion depth"], rows, widths=[2.6, 2.0, 2.6],
                         row_h=0.42, font_size=20, mono_cols=(), colors=[[WHITE, NO, YES]] * len(rows))
        tab.next_to(frame, DOWN, buff=0.4).to_edge(LEFT, buff=0.9)
        notes = VGroup(
            label(r"\textbf{depth}: \ $t$ halves each level, \ so $\log_2 t$ levels", font_size=21, color=YES),
            flush('each theoretical frame: $O(s)$ bits; \\\\ displayed three-slot count excludes graph/Python storage', font_size=21, color=DATA),
            flush(r"a nondeterministic machine in space $s$ has $2^{O(s)}$ configurations: \\ $t = 2^{O(s)}$, \ so "
                  r"space $O(s) \cdot O(s) = O(s^2)$", font_size=21, color=HEAD),
            flush(rf"the time explodes \ ({words(s['rows'][-1]['calls'])} calls for {s['rows'][-1]['n']} nodes); \\ space "
                  r"is what we saved", font_size=21,
                  color=NO),
            flush(r"so $\mathrm{PSPACE} = \mathrm{NPSPACE}$: \\ for space, \ guessing is free", font_size=23,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, RIGHT, buff=0.7).align_to(tab, UP)
        if notes.get_right()[0] > 6.9:
            notes.width = 6.9 - notes.get_left()[0]
            notes.next_to(tab, RIGHT, buff=0.7).align_to(tab, UP)
        with self.voiceover(
            
            
            "If memory is what you're short of, how much does lucky guessing help? Hardly at all. <bookmark "
            "mark='a'/> Ask whether you can get from here to there in t steps. Try every possible halfway point, "
            "and ask the same question twice, with half the steps each time. This is Savitch's theorem: guessing "
            "with s cells can be replaced by plain work with about s squared. <bookmark mark='b'/> These are the "
            "calls and depths we measured on paths. <bookmark mark='c'/> At each depth you only remember a start, "
            "an end, a midpoint and a count. <bookmark mark='d'/> The steps halve each time, so there are about s "
            "depths, each holding about s cells. That's s squared. <bookmark mark='e'/> It can take ages. "
            "<bookmark mark='f'/> So for polynomial memory, guessing adds nothing. For polynomial time, nobody "
            "knows."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Create(frame), FadeIn(prog))
            vo.wait_until("b")
            self.play(FadeIn(tab), FadeIn(notes[0]))
            for mk, n_ in zip("cdef", notes[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()
