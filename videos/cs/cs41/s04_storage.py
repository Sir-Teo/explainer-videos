from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs41.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, axes, grid_table, load, trace)


class Storage(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.packs()
        self.sizes()
        self.window()
        self.monorepo()
        self.patches()

    def way_in(self):
        with self.voiceover(
            "Your grandmother's soup recipe has changed forty times, and you'd like to keep every version. "
            "<bookmark mark='a'/> You could copy it all out each time. That fills a notebook. <bookmark "
            "mark='b'/> Or you could write: same as last time, but with two onions. <bookmark mark='c'/> But to "
            "read version forty, must you now start at version one and follow every note? Git has to strike that "
            "balance for millions of files."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(D.book(2.4), r"forty versions of one soup"),
                B.Panel(picture("two_docs*6"), r"copy it all out, every time"),
                B.Panel(B.row(B.say_(r'$+1$ onion', '#4CD98A', 150), buff=0), r"or write only the change"),
                B.Panel(B.row(pix.graph({k: (1.5 * k, 0) for k in range(5)}, [(k + 1, k) for k in range(4)], directed=True, names={k: '' for k in range(5)}), B.say_(r'?', '#FFD166', 150), buff=0.7), r"then how do you read the last?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Storing history", r"How can every version of everything fit?", lit=(2005, 2016), extra=((2005, r"packfiles"), (2016, r"Potvin and Levenberg: \ Google's monorepo")), part=PART, said="Chapter three. Storing history.")

    def packs(self):
        self.ask(r"The syllabus, committed 46 times. \\ Packed with deltas, history takes...",
                 [r"forty-six copies' worth", r"little more than one copy"], 1,
                 say="The syllabus has been committed forty-six times. Packed by git, how much space does its whole history take?",
                 reveal="Not much more than one copy: each version is stored as a small delta against a similar one.")
        d = load("delta")
        rows = d["rows"]
        head = label(r"Deltas", font_size=36).to_edge(UP, buff=0.3)
        n = len(rows)
        top = max(r["loose"] for r in rows) / 1024
        g = axes([0, n + 1, 10], [0, top * 1.1, 40], x_length=7.4, y_length=3.6, x_label=r"version of "
                 r"\texttt{videos/cs/SYLLABUS.md}, \ oldest first", y_label=r"KB stored", xticks=(1, 10, 20, 30, 40),
                 yticks=range(40, int(top * 1.1), 40)).move_to([-2.4, -0.4, 0])
        ax = g.ax
        loose = trace(ax, [(i + 1, r["loose"] / 1024) for i, r in enumerate(rows)], NO, width=3)
        delta = trace(ax, [(i + 1, r["delta"] / 1024) for i, r in enumerate(rows)], YES, width=3)
        notes = VGroup(
            label(rf"{d['versions']} committed versions of this series' syllabus", font_size=19, color=GREY_A),
            label(rf"each stored whole, \ compressed: \ {d['loose_total'] / 2 ** 20:.1f} MB", font_size=20,
                  color=NO),
            label(rf"each as a delta from the last: \ {d['delta_total'] / 1024:.0f} KB", font_size=20, color=YES),
            wrapped_label(r"loose objects are whole files; \ \texttt{git gc} packs them, \ storing most as "
                          r"deltas against a similar object \ (often a later version, \ so the newest is fast), \ "
                          r"in chains of bounded depth", 5.0, font_size=18, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([4.2, 0.0, 0])
        with self.voiceover(
            "If every version of every file is a whole object, history should be enormous. <bookmark mark='a'/> "
            "This repository's syllabus had been committed forty-six times when we wrote this part, growing to three "
            "hundred kilobytes. Stored whole, even compressed, those versions take almost five megabytes. "
            "<bookmark mark='b'/> Stored as the difference from the version before, a hundred and seventy "
            "kilobytes: nearly thirty times less. "
            "<bookmark mark='c'/> Git does this when it packs objects: it finds similar objects, often versions of "
            "the same path, and stores all but one as deltas, copy instructions and new bytes, the same idea as "
            "Part 21's diff, in chains of bounded depth so that reading any version stays fast. The object names do "
            "not change when objects are packed: content addressing describes what an object is, and packing is "
            "only a decision about how to store it, made again whenever git finds a better one."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(Create(loose), FadeIn(notes[1]), run_time=2)
            vo.wait_until("b")
            self.play(Create(delta), FadeIn(notes[2]), run_time=2)
            vo.wait_until("c")
            self.play(FadeIn(notes[3]))
        self.wait(0.4)
        self.clear_scene()

    def monorepo(self):
        def chain(n):
            return pix.graph({k: (1.5 * k, 0) for k in range(n)}, [(k + 1, k) for k in range(n - 1)], directed=True, names={k: "" for k in range(n)}, colors={n - 1: LAM, 0: GREY_D}, r=0.4)
        with self.voiceover(
            "How much code can one history hold? <bookmark mark='a'/> In 2016 Rachel Potvin and Josh Levenberg "
            "described Google's monorepo: most of the company's code in a single repository, about two billion lines "
            "and eighty-six terabytes, changed by some twenty-five thousand engineers, on a custom system called "
            "Piper. <bookmark mark='b'/> One repository means one version of everything and atomic changes across "
            "projects; it requires tooling that git alone does not provide, and builds that only redo what changed. "
            "<bookmark mark='c'/> The alternative, many repositories, gives each project its own history and "
            "releases, at the price of the version management of this part's dependency chapter. "
            "<bookmark mark='d'/> Git itself has grown tools for size: shallow clones fetch recent history only, "
            "partial clones fetch file contents on demand, sparse checkouts materialize only some directories."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.folder(2.6, HEAD), label("?", font_size=150, color=HEAD), D.folder(1.2, DATA), D.folder(1.2, YES), D.folder(1.2, LAM), buff=0.6), r"how much code can one history hold?", HEAD),
                B.Panel(B.row(B.named(B.say_(r"2 billion", HEAD, 110), r"lines, 86 TB", GREY_A, 50), B.named(B.say_(r"25,000", YES, 110), r"engineers", GREY_A, 50), buff=1.4), r"Google, 2016: one repository", HEAD),
                B.Panel(B.row(D.folder(2.4, HEAD), B.arrow(), *[pix.box(t, YES, 44) for t in (r"app", r"library", r"tests")], buff=0.5), r"one version, and one change across them all", YES),
                B.Panel(B.row(*[B.named(D.folder(1.7, c), t, c, 44) for t, c in ((r"v1.4", DATA), (r"v3.0", YES), (r"v2.2", LAM))], buff=1.2), r"many repositories: versions to manage in between", DATA),
                B.Panel(B.row(B.named(chain(3), r"shallow: recent history", LAM, 42), B.named(B.row(D.folder(1.2, GREY_D), D.folder(1.2, LAM), D.folder(1.2, GREY_D), buff=0.2), r"sparse: some folders", LAM, 42), buff=1.4), r"git for size: fetch less", LAM),
            ])
        self.clear_scene()

    def patches(self):
        def snap():
            return VGroup(*[pix.box(f"\\texttt{{{t}}}", DATA, 34, w=1.7) for t in ("a.c", "b.c")]).arrange(DOWN, buff=0.12)
        def patch():
            return pix.code("- old line", "+ new line", size=44, hot=(1,), hue="#5BC98C", color="#F25F5C")
        with self.voiceover(
            "Git's model is not the only possible one. <bookmark mark='a'/> Git stores snapshots and computes "
            "differences when you ask for them. <bookmark mark='b'/> Patch-based systems, Darcs from 2003 and now "
            "Pijul, store the changes themselves, and reason about when two patches commute, meaning they can be "
            "applied in either order with the same result. Then cherry-picking is exact, and the result of a merge "
            "never depends on the order in which branches were combined. <bookmark mark='c'/> Pijul represents a "
            "file as a graph of lines in which a conflict is a perfectly valid state, recorded and resolved later by "
            "another patch. <bookmark mark='d'/> And for data whose merges can be made conflict-free, Part 39's "
            "CRDTs offer version control in which merging never needs a person at all."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(pix.versus(snap(), patch()), r"is a history snapshots, or changes?", HEAD),
                B.Panel(B.row(snap(), snap(), snap(), buff=0.9), r"git: snapshots; differences on request", DATA),
                B.Panel(B.row(B.note_("A", YES, 80, 1.6), B.note_("B", HEAD, 80, 1.6), label("=", font_size=110), B.note_("B", HEAD, 80, 1.6), B.note_("A", YES, 80, 1.6), buff=0.5), r"patches that commute: any order, same result", YES),
                B.Panel(pix.graph({"a": (0, 0), "b": (2.4, 0.9), "c": (2.4, -0.9), "d": (4.8, 0)}, ["ab", "ac", "bd", "cd"], directed=True, colors={"b": YES, "c": NO}, names={k: "" for k in "abcd"}, r=0.45), r"Pijul: a conflict is a state, not a failure", HEAD),
                B.Panel(B.row(D.laptop(2.4), pix.tick(1.6), D.laptop(2.4), buff=1.0), r"CRDTs: merges that cannot conflict", LAM),
            ])
        self.clear_scene()

    def sizes(self):
        z = load("sizes")
        head = label(r"How big is a history?", font_size=36).to_edge(UP, buff=0.3)
        rows = [[r"commits", f"{z['commits']:,}"], [r"objects \ (blobs, \ trees, \ commits)",
                f"{z['kinds'].get('blob', 0):,}, \\ {z['kinds'].get('tree', 0):,}, \\ {z['kinds'].get('commit', 0):,}"],
                [r"files in the current commit", f"{z['head_files']:,}"],
                [r"their size", f"{z['head_bytes'] / 2 ** 20:,.0f} MB"],
                [r"every object ever, \ uncompressed", f"{z['uncompressed_bytes'] / 2 ** 20:,.0f} MB"],
                [r"on disk, \ compressed and packed", f"{z['on_disk_bytes'] / 2 ** 20:,.0f} MB"]]
        tab = grid_table([r"this repository", r""], rows, widths=[6.0, 4.0], row_h=0.48, font_size=21, mono_cols=())
        tab.next_to(head, DOWN, buff=0.55).set_x(0)
        lines = VGroup(
            wrapped_label(r"every version of everything, \ packed, \ is half the size of one plain copy of the latest files", 12.4,
                          font_size=28, color=YES),
            wrapped_label(r"a \textbf{shallow clone} \ (\texttt{--depth 1}) \ would fetch only the last commit's "
                          r"objects; \ a \textbf{partial clone} \ (\texttt{--filter=blob:none}) \ fetches file contents "
                          r"only when they are needed", 12.4, font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            "How much does history cost in practice? We asked this repository. <bookmark mark='a'/> After its "
            "first month: thirteen hundred commits, eighteen thousand objects. The latest files take about sixty "
            "megabytes. Every version of every file ever committed, nine times that. And packed on disk, the "
            "whole history takes thirty megabytes. <bookmark mark='b'/> Half the size of one plain copy: the "
            "files that change constantly, like the syllabus and the translation tables, were nearly all "
            "repetition, and deltas store repetition once. <bookmark mark='c'/> For repositories whose history is far larger than any snapshot, a shallow "
            "clone fetches only the latest commit, and a partial clone defers each file's contents until something "
            "actually reads it."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(lines[0]))
            vo.wait_until("c")
            self.play(FadeIn(lines[1]))
        self.wait(0.4)
        self.clear_scene()

    def window(self):
        with self.voiceover(
            
            "Same as last time, but: which last time? <bookmark mark='a'/> Any object could be described as a "
            "change from any other, so finding the best choice is a huge search. Git takes a shortcut. <bookmark "
            "mark='b'/> It sorts the objects so that versions of the same file sit together, largest first. Then "
            "it compares each one with the ten before it, and keeps the smallest change. <bookmark mark='c'/> And "
            "it never lets the chain grow longer than fifty by default, so reading any object means following at "
            "most fifty changes. Longer chains would save space, and be slower to read. <bookmark mark='d'/> The "
            "same packs travel over the network. When you fetch, git sends only the objects you don't have."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.box(r"version 7", DATA, 48), label("=", font_size=90), pix.box(r"version ?", HEAD, 48), label("+", font_size=90), pix.box(r"delta", YES, 48), buff=0.4), r"a delta against which object?", HEAD),
                B.Panel(pix.ring(9, 1.7, chords=[(0, 3), (0, 5), (2, 6), (4, 7), (1, 5), (3, 8)], lit=(0,), color=DATA), r"any could be the base: a search problem", DATA),
                B.Panel(pix.over(pix.cells([""] * 13, colors=[GREY_D] * 2 + [YES] * 10 + [HEAD], side=0.8), label(r"sorted by type, name, size", font_size=50, color=GREY_A)), r"git tries the ten before it, keeps the smallest", YES),
                B.Panel(B.row(pix.graph({k: (1.6 * k, 0) for k in range(5)}, [(k + 1, k) for k in range(4)], directed=True, names={k: "" for k in range(5)}, colors={0: HEAD}, r=0.38), label(r"$\le 50$", font_size=100, color=HEAD), buff=0.9), r"a bounded chain, so reading stays fast", HEAD),
                B.Panel(B.row(D.server_rack(2.6), B.arrow(), pix.box(r"only what you lack", LAM, 50), B.arrow(), D.laptop(2.4), buff=0.5), r"the same packs cross the network", LAM),
            ])
        self.clear_scene()


_ = (KERN,)
