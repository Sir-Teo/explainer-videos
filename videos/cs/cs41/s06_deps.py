from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs41.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load, module_box)


class Deps(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.diamond()
        self.semver()
        self.reduction()
        self.gadget()
        self.trace_steps()
        self.solvers()
        self.ecosystems()
        self.supply()

    def way_in(self):
        with self.voiceover(
            "You're planning a dinner. Ana will come only if there's fish. Ben can't be in the same room as fish. "
            "<bookmark mark='a'/> Cleo comes only if Ben does, and Dan only if Ana or Cleo is there. <bookmark "
            "mark='b'/> With four friends, you can work that out on the back of an envelope. <bookmark mark='c'/> "
            "With four thousand, could any computer do it? Your programs are full of guests like these."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('fish', 2.4), B.say_(r'yes', '#4CD98A', 110), B.say_(r'or', '#9AA4B2', 80), B.say_(r'no', '#FF7A7A', 110), buff=0.6), r"one wants fish, one can't"),
                B.Panel(picture("links"), r"each has a condition"),
                B.Panel(picture("p4 > envelope"), r"four friends: easy"),
                B.Panel(picture("crowd_dots > ?"), r"and four thousand?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Dependencies", r"Which versions of everything can be installed together?", lit=(2006, 2018), extra=((2006, r"Di Cosmo et al.: \ EDOS, \ NP-complete"),
                                                     (2018, r"Weizenbaum: \ PubGrub")), part=PART, said="Chapter five. Dependencies.")

    def diamond(self):
        d = load("deps")["diamond"]["chosen"]
        head = label(r"A diamond", font_size=36).to_edge(UP, buff=0.3)
        app = module_box(r"app", HEAD, w=1.6).move_to([-3.0, 2.0, 0])
        a = module_box(r"A 1.x", DATA, w=1.6).move_to([-4.6, 0.5, 0])
        b10 = module_box(r"B 1.0", LAM, w=1.6).move_to([-2.2, 0.5, 0])
        b11 = module_box(r"B 1.1", YES, w=1.6).move_to([-0.4, 0.5, 0])
        cs = VGroup(*[module_box(rf"C {v}", YES if v == d["C"] else GREY_B, w=1.3) for v in (1, 2, 3)]).arrange(
            RIGHT, buff=0.4).move_to([-2.6, -1.2, 0])

        def arr(x, y, txt, col=GREY_B):
            ar = Arrow(x.get_bottom(), y.get_top(), buff=0.05, stroke_width=2, color=col,
                       max_tip_length_to_length_ratio=0.12)
            return VGroup(ar, label(txt, font_size=14, color=col).move_to(ar.get_center() + RIGHT * 0.35))
        e = VGroup(arr(app, a, r"any"), arr(app, b10, r"1.0 or 1.1"), arr(a, cs[1], r"C $\ge 2$"),
                   arr(b10, cs[0], r"C $< 2$", NO), arr(b11, cs[1], r"C $\le 2$", YES))
        notes = VGroup(
            wrapped_label(r"\textbf{semantic versioning}: \ \texttt{MAJOR.MINOR.PATCH}; \ a constraint like "
                          r"\texttt{>=2,<3} says which releases a package believes it works with", 5.0, font_size=19,
                          color=WHITE),
            wrapped_label(r"A needs C 2 or later; \ B 1.0 needs C before 2: \ no C satisfies both", 5.0,
                          font_size=19, color=NO),
            wrapped_label(rf"the solver backtracks to B 1.1, \ which allows C 2: \ \texttt{{A {d['A']}, B "
                          rf"{d['B'] // 10}.{d['B'] % 10}, C {d['C']}}}", 5.0, font_size=19, color=YES),
            wrapped_label(r"a \textbf{lockfile} records the answer, \ so every machine installs exactly the same "
                          r"versions until someone asks to update", 5.0, font_size=19, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([4.2, 0.2, 0])
        with self.voiceover(
            "Programs depend on packages, and packages on other packages, each published in many versions. "
            "<bookmark mark='a'/> Semantic versioning numbers releases major, minor, patch, and constraints say which "
            "releases a package expects to work with. <bookmark mark='b'/> Here an application needs A and B. A "
            "needs C version two or later; B version one point zero needs C before two. No single C satisfies both, "
            "and only one version of each package can be installed: the diamond. <bookmark mark='c'/> A resolver "
            "backtracks: B one point one allows C two, and everything fits. <bookmark mark='d'/> A lockfile records "
            "the answer, so every machine and every build installs exactly the same versions until someone asks "
            "to update."
        ) as vo:
            self.play(FadeIn(head), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(FadeIn(app), FadeIn(a), FadeIn(b10), FadeIn(b11), FadeIn(cs))
            vo.wait_until("b")
            self.play(FadeIn(e[:4]), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(e[4]), FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.4)
        self.clear_scene()

    def reduction(self):
        self.ask(r"Can this set of version constraints be installed? \\ In general, deciding is...", [r"easy",
                 r"NP-complete"], 1,
                 say="Packages with version constraints on each other. Is deciding whether they can be installed together easy?",
                 reveal="No: it is NP-complete. Any SAT formula can be written as packages.")
        d = load("deps")
        g = d["gadget"]
        head = label(r"Choosing versions is NP-complete", font_size=36).to_edge(UP, buff=0.3)
        f = d["formula"]

        def lit(x):
            return (r"\lnot " if x < 0 else "") + f"x_{{{abs(x)}}}"
        formula = MathTex(r" \land ".join("(" + r" \lor ".join(lit(x) for x in c) + ")" for c in f), font_size=26,
                          color=HEAD).next_to(head, DOWN, buff=0.45)
        rows = [[r"for each variable $x_i$", r"a package \texttt{xi} \ with versions 0 and 1"],
                [r"for each clause $c_j$", r"a package \texttt{cj} \ with one version per literal"],
                [r"version $k$ of \texttt{cj}", r"requires \texttt{xi} at the value making literal $k$ true"],
                [r"the root", r"requires every \texttt{cj}, \ any version"]]
        tab = grid_table([r"in the formula", r"in the package universe"], rows, widths=[3.8, 7.6], row_h=0.48,
                         font_size=20, mono_cols=())
        tab.next_to(formula, DOWN, buff=0.4).set_x(0)
        ch = g["chosen"]
        xs = ", ".join(f"x{i}={ch[f'x{i}']}" for i in range(1, 5) if f"x{i}" in ch)
        lines = VGroup(
            wrapped_label(r"installable \ $\iff$ \ satisfiable: \ a solution picks, \ in each clause, \ a literal "
                          r"made true \ (Di Cosmo et al., 2006)", 12.4, font_size=21, color=YES),
            wrapped_label(rf"our solver on these {g['packages']} packages \ ({g['clauses']} clauses): \ "
                          rf"\texttt{{{xs}}}, \ which satisfies the formula", 12.4, font_size=20, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "How hard is this in general? As hard as anything in the class called NP. Here's why. <bookmark "
            "mark='a'/> Take a logic puzzle: a list of clauses, each with three conditions, and at least one of "
            "the three has to be true. <bookmark mark='b'/> Turn it into packages. Every variable becomes a "
            "package with two versions, zero and one. Every clause becomes a package with one version for each of "
            "its conditions, and each version requires the variable to have the value that makes its condition "
            "true. The root requires every clause. <bookmark mark='c'/> If you can install it all, every clause "
            "has found a condition that's true, so you've solved the puzzle. And any solution to the puzzle gives "
            "an installation. So deciding whether a set of packages can be installed is NP-complete, as Roberto "
            "Di Cosmo and his colleagues showed in 2006. We gave our resolver the packages for this puzzle, and "
            "it came back with a solution."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(formula))
            vo.wait_until("b")
            self.play(FadeIn(tab))
            vo.wait_until("c")
            self.play(FadeIn(lines))
        self.wait(0.4)
        self.clear_scene()

    def solvers(self):
        d = load("deps")
        head = label(r"Solving it anyway", font_size=36).to_edge(UP, buff=0.3)
        rows = [[f"{r['vars']}", f"{r['packages']}", f"{r['median_conflicts']:,}", f"{r['satisfiable'] * 100:.0f}\\%"]
                for r in d["hardness"]]
        tab = grid_table([r"variables", r"packages", r"solver conflicts \ (median)", r"installable"], rows,
                         widths=[2.0, 2.0, 3.6, 2.2], row_h=0.44, font_size=20, mono_cols=())
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        for i in range(1, len(rows) + 1):
            tab.cells[i][2].set_color(NO)
        lines = VGroup(
            wrapped_label(r"random formulas at the hard ratio \ (4.26 clauses per variable, \ Part 26), \ written as "
                          r"packages and given to our CDCL solver: \ the work grows fast", 12.4, font_size=20,
                          color=GREY_A),
            wrapped_label(r"real resolvers survive because real universes are easy: \ few conflicts, \ prefer the "
                          r"newest version, \ backtrack rarely; \ \textbf{PubGrub} \ (Dart, \ 2018; \ now also Python's "
                          r"uv) \ learns from conflicts like CDCL \ and explains failures in words", 12.4,
                          font_size=21, color=YES),
            wrapped_label(r"or avoid the problem: \ Go's \textbf{minimal version selection} \ takes the oldest "
                          r"version every constraint allows \ --- \ polynomial, \ because constraints can only say "
                          r"``at least''", 12.4, font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "But that's about the worst case. <bookmark mark='a'/> We wrote random puzzles of the hardest kind as "
            "packages, and our solver's work climbs steeply. With twenty variables it runs into six conflicts, "
            "and with eighty, over four hundred. <bookmark mark='b'/> Real packages are much kinder. Most "
            "conditions are loose, the newest version usually works, and conflicts are rare. Natalie Weizenbaum's "
            "PubGrub, written for Dart and now used by Python's uv as well, learns from each conflict it meets. "
            "And when there's no solution, it can tell you why in plain words. <bookmark mark='c'/> Go took the "
            "problem away. There you may only ask for this version or later, and you get the oldest one that "
            "suits everybody. That can always be worked out quickly."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
        self.wait(0.4)
        self.clear_scene()

    def supply(self):
        with self.voiceover(
            "Every dependency is code written by strangers that runs with your program's privileges. "
            "<bookmark mark='a'/> In 2018 a new maintainer of the popular event-stream package added code that "
            "tried to steal cryptocurrency wallets. In 2020 attackers who had compromised SolarWinds' build system "
            "shipped a backdoor inside a signed update. In 2024 came xz. <bookmark mark='b'/> The defences are "
            "signatures on releases and commits, software bills of materials that list everything inside a build, "
            "and the SLSA levels, which grade how trustworthy the process that produced a build was. "
            "<bookmark mark='c'/> Reproducible builds let independent parties check a binary against its source, "
            "and Part 61 returns to the deeper question of trusting software at all. <bookmark mark='d'/> Vendoring, "
            "copying dependencies into your own repository, trades easy updates for control."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.laptop(2.4), B.arrow().flip(), *[D.parcel(0.9) for _ in range(5)], buff=0.35), r"code from strangers, running as you", HEAD),
                B.Panel(B.row(*[B.named(m, t, NO, 40) for m, t in ((D.parcel(1.6), r"event-stream, 2018"), (D.server_rack(2.0), r"SolarWinds, 2020"), (B.pic("trojan", 2.0), r"xz, 2024"))], buff=1.0), r"three attacks through a dependency", NO),
                B.Panel(B.row(B.named(B.pic("seal", 2.0), r"signatures", YES, 44), B.named(B.pic("clipboard", 2.0), r"SBOM: what's inside", YES, 44), B.named(B.pic("shield_check", 2.0), r"SLSA: how it was built", YES, 44), buff=1.0), r"the defences", YES),
                B.Panel(B.row(B.pic("code_page", 2.4), B.arrow(), pix.bits("1011"), label("=", font_size=100, color=HEAD), pix.bits("1011"), buff=0.5), r"rebuild it, and compare", HEAD),
                B.Panel(B.row(D.parcel(1.4), B.arrow(), D.folder(2.6, LAM), buff=0.8), r"vendoring: keep your own copy", LAM),
            ])
        self.clear_scene()

    def ecosystems(self):
        DIA = {"a": (2, 1.5), "b": (0.6, 0.1), "c": (3.4, 0.1), "d": (2, -1.3)}
        with self.voiceover(
            "Ecosystems answer the diamond differently. <bookmark mark='a'/> JavaScript's npm lets several versions "
            "of the same package coexist, each nested under the packages that need it. The diamond disappears, and "
            "an ordinary application installs thousands of packages. <bookmark mark='b'/> Python's pip and most "
            "operating-system package managers allow one version of each package, which keeps installs small and "
            "brings back the resolution problem we just saw. <bookmark mark='c'/> Small packages make long chains. "
            "In March 2016 an eleven-line npm package called left-pad was withdrawn by its author, and builds across "
            "the industry that depended on it, often without knowing, failed within hours. "
            "<bookmark mark='d'/> Today lockfiles record a hash of every package's contents, Chapter 1's idea again, "
            "so that a name and version can never silently become different code."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(pix.graph(DIA, ["ab", "ac", "bd", "cd"], directed=True, names={"a": "app", "b": "B", "c": "C", "d": "?"}, colors={"d": HEAD}, r=0.5, size=34), r"the diamond: which version?", HEAD),
                B.Panel(pix.graph({"a": (2, 1.5), "b": (0.6, 0.2), "c": (3.4, 0.2), "d": (0.6, -1.2), "e": (3.4, -1.2)}, ["ab", "ac", "bd", "ce"], directed=True, names={"a": "app", "b": "B", "c": "C", "d": "1", "e": "2"}, colors={"d": YES, "e": YES}, r=0.5, size=34), r"npm: keep both, side by side", DATA),
                B.Panel(pix.graph(DIA, ["ab", "ac", "bd", "cd"], directed=True, names={"a": "app", "b": "B", "c": "C", "d": "1"}, colors={"d": HEAD}, hot=["bd", "cd"], r=0.5, size=34), r"pip: one version must suit everyone", HEAD),
                B.Panel(B.row(B.pic("blocks_tower", 2.8), B.named(B.say_("11", NO, 150), r"lines of code", GREY_A, 48), buff=1.3), r"left-pad, 2016: withdrawn, and builds failed", NO),
                B.Panel(B.row(D.parcel(1.6), B.arrow(), B.pic("hash", 2.0), B.pic("lock", 2.2), buff=0.7), r"lockfiles: a hash for every package", YES),
            ])
        self.clear_scene()

    def trace_steps(self):
        def pick(p, v, color=DATA):
            return VGroup(pix.box(p, color, 56, w=1.7, h=1.2), label(v, font_size=66, color=color)).arrange(DOWN, buff=0.3)
        with self.voiceover(
            "Here is what a simple resolver does on the diamond, step by step. <bookmark mark='a'/> It takes the "
            "requirements in order and tries the newest allowed version of each: the application, A version one, "
            "B version one point one, and then C version three, the newest. <bookmark mark='b'/> But B one point "
            "one allows C only up to two: a conflict. The resolver undoes its choice of C and tries the next "
            "version, two, which satisfies everyone. <bookmark mark='c'/> This depth-first search, newest first, is "
            "exponential in the worst case, as the reduction promises, and quick when constraints are loose. CDCL "
            "and PubGrub add learning: once a combination has failed, it is never tried again."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[pick(k, v) for k, v in (("A", "?"), ("B", "?"), ("C", "?"))], buff=0.9), r"a resolver at work", HEAD),
                B.Panel(B.row(pick("A", "1"), pick("B", "1.1"), pick("C", "3"), buff=0.9), r"try the newest allowed of each", WHITE),
                B.Panel(B.row(pick("A", "1"), pick("B", "1.1", HEAD), B.crossed(pick("C", "3", NO)), B.arrow(), pick("C", "2", YES), buff=0.6), r"conflict: B 1.1 allows C only up to 2; undo, try 2", YES),
                B.Panel(pix.tree(("A", ("B", "3", "2"), ("B", "3", "2")), dx=1.7, dy=1.4, lit=(0, 1, 3)), r"depth first; and never the same failure twice", LAM),
            ])
        self.clear_scene()

    def semver(self):
        with self.voiceover(
            "Semantic versioning is a promise, and promises can be checked. <bookmark mark='a'/> The promise is that "
            "upgrading within a major version never breaks you. <bookmark mark='b'/> When Steven Raemaekers and "
            "colleagues compared successive releases in Java's Maven repository, about a third of releases contained "
            "at least one breaking change, minor and patch releases included. <bookmark mark='c'/> And Hyrum's law "
            "from Part 40 means that even a genuine bug fix breaks someone who relied on the bug. "
            "<bookmark mark='d'/> So lockfiles pin exact versions, upgrades are tested, and some ecosystems check "
            "the promise mechanically: Elm refuses to publish a release whose version number understates its API "
            "changes, and Rust has tools that do the same comparison."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(pix.math((("2", NO), (".", GREY_B), ("7", HEAD), (".", GREY_B), ("1", YES)), size=220), r"a version number is a promise", HEAD),
                B.Panel(B.row(pix.mono("2.7.1", DATA, 84), B.arrow(), pix.mono("2.8.0", DATA, 84), pix.tick(1.2), buff=0.6), r"same major number: nothing breaks", WHITE),
                B.Panel(B.row(B.many(lambda k: D.parcel(0.8, NO if k % 3 == 0 else "#5B6678"), 12, 6, 0.3), label(r"about $\frac13$", font_size=110, color=NO), buff=1.0), r"Maven, 2014: a third of releases broke something", NO),
                B.Panel(B.row(D.wrench(2.0), B.arrow(), B.crossed(D.laptop(2.4)), buff=0.9), r"Hyrum's law: even a bug fix breaks someone", HEAD),
                B.Panel(B.row(B.named(B.pic("lock", 2.0), r"pin", YES, 48), B.named(D.flask(2.0, YES), r"test", YES, 48), B.named(D.magnifier(0.8), r"compare the API", YES, 48), buff=1.4), r"so check the promise by machine", YES),
            ])
        self.clear_scene()

    def gadget(self):
        d = load("deps")
        f = d["formula"]
        ch = d["gadget"]["chosen"]
        head = label(r"The formula, \ as packages", font_size=36).to_edge(UP, buff=0.3)
        xs = VGroup()
        for i in range(1, 5):
            vs = VGroup(*[module_box(rf"\texttt{{x{i}={v}}}", YES if ch.get(f"x{i}") == v else GREY_C, w=1.2, h=0.45,
                                     font=14) for v in (0, 1)]).arrange(DOWN, buff=0.12)
            xs.add(vs)
        xs.arrange(RIGHT, buff=1.0).move_to([0, -1.9, 0])
        cs = VGroup()
        for j, c in enumerate(f, 1):
            vs = VGroup(*[module_box(rf"\texttt{{c{j}.{k}}}", YES if ch.get(f"c{j}") == k else GREY_C, w=1.0, h=0.42,
                                     font=13) for k in range(1, len(c) + 1)]).arrange(RIGHT, buff=0.06)
            cs.add(vs)
        cs.arrange(RIGHT, buff=0.35).move_to([0, 0.9, 0])
        root = module_box(r"root", HEAD, w=1.2).move_to([0, 2.4, 0])
        arrows = VGroup()
        for j, c in enumerate(f):
            arrows.add(Line(root[0].get_bottom(), cs[j].get_top(), color=GREY_C, stroke_width=1.2))
            for k, l in enumerate(c):
                v = 1 if l > 0 else 0
                tgt = xs[abs(l) - 1][1 - v]
                chosen = ch.get(f"c{j + 1}") == k + 1
                arrows.add(Line(cs[j][k][0].get_bottom(), tgt[0].get_top(), color=YES if chosen else GREY_D,
                                stroke_width=2.2 if chosen else 0.8))
        note = wrapped_label(r"each clause package's chosen version points at a variable version it requires; \ "
                             r"the green choices are one consistent installation \ --- \ and a satisfying "
                             r"assignment", 12.4, font_size=19, color=WHITE).to_edge(DOWN, buff=0.2)
        with self.voiceover(
            "Drawn out, the reduction looks like any package graph. <bookmark mark='a'/> At the top, the root "
            "requires every clause package. Each clause package offers one version per literal, and each of those "
            "versions requires one version of one variable package. <bookmark mark='b'/> A resolver's answer picks "
            "one version of every package, here in green. Following the chosen arrows down, every variable gets "
            "exactly one value, and every clause has a literal that value makes true. Installing these packages and "
            "satisfying the formula are the same problem, written in two notations."
        ) as vo:
            self.play(FadeIn(head), FadeIn(root), FadeIn(cs), FadeIn(xs))
            vo.wait_until("a")
            self.play(Create(arrows), run_time=2)
            vo.wait_until("b")
            self.play(FadeIn(note))
        self.wait(0.4)
        self.clear_scene()
        self.checkpoint(
            [(r"Make versus hash-based builds?", r"Timestamps guess; hashes know"),
             (r"What makes a build hermetic?", r"Tasks see only declared inputs")],
            narration="Checkpoint. How does a hash-based build differ from Make? And what makes a build hermetic?",
            answers_narration="Make guesses from timestamps; a hash-based build knows from content. And each task runs in a "
                              "sandbox that sees only its declared inputs.")


_ = (KERN,)
