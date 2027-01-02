from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs39.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load, mono)


class Crdt(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.lattice()
        self.gcounter()
        self.measured()
        self.sets()
        self.editing()
        self.cost()

    def way_in(self):
        with self.voiceover(
            "Two flatmates each carry a copy of the shopping list, with no signal. <bookmark mark='a'/> One adds "
            "milk. The other adds bread. That's easy: keep both. <bookmark mark='b'/> Next week, one crosses off "
            "the eggs. The other, in another shop, writes eggs again. <bookmark mark='c'/> Should there be eggs "
            "on the list? You want a rule that gives both phones the same answer, whoever asks first."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("phone + phone"), r"two copies of one list"),
                B.Panel(B.row(B.say_(r'milk', '#5AC8FA', 130), B.say_(r'+', '#9AA4B2', 110), B.say_(r'bread', '#FFD166', 130), buff=0.6), r"keep both"),
                B.Panel(B.row(B.crossed(B.say_(r'eggs', '#FF7A7A', 140)), B.say_(r'or', '#9AA4B2', 80), B.say_(r'eggs', '#4CD98A', 140), buff=0.9), r"crossed off, and added again"),
                B.Panel(picture("phone = phone"), r"both must end up the same"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"CRDTs", r"Can replicas accept every write and still agree?", lit=(2011, 2011), extra=((2011, r"Shapiro, Pregui\c{c}a, \\ Baquero and Zawirski"),), part=PART, said="Chapter three. Conflict-free replicated data types.")

    def lattice(self):
        with self.voiceover(
            
            "So copies have to be merged. In 2011 Marc Shapiro and his colleagues found a way to make every merge "
            "safe: design the data so that merging obeys three laws. <bookmark mark='a'/> The order doesn't "
            "matter, so messages may overtake each other. The grouping doesn't matter. And doing it twice changes "
            "nothing, so a repeated message is harmless. <bookmark mark='b'/> You can picture the states as a "
            "kind of ladder. An update only ever climbs, and a merge goes to the lowest point above both. In "
            "mathematics that's a join-semilattice. <bookmark mark='c'/> Then agreement is a theorem. If every "
            "update reaches every replica in the end, in any order and any number of times, all of them end in "
            "the same state. <bookmark mark='d'/> The proof is short. A replica's state is just the merge of all "
            "the updates it has seen, and the three laws let us reorder them, regroup them, and drop the repeats."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.cells(("a", "b"), color=DATA, side=1.2, size=64), pix.math(r"\sqcup", HEAD, 150), pix.cells(("b", "c"), color=LAM, side=1.2, size=64), B.arrow(), pix.cells(("a", "b", "c"), color=YES, side=1.2, size=64), buff=0.4), r"make every merge safe", HEAD),
                B.Panel(B.row(*[B.named(B.pic(n, 1.9), t, c, 48) for n, t, c in (("shuffle", r"any order", DATA), ("blocks_tower", r"any grouping", LAM), ("repeat", r"any repeats", KERN))], buff=1.3), r"three laws, and messages cannot hurt", GREY_A),
                B.Panel(pix.graph({"o": (0, -1.7), "a": (-1.8, -0.3), "b": (0, -0.3), "c": (1.8, -0.3), "x": (-1.0, 1.0), "y": (1.0, 1.0)}, ["oa", "ob", "oc", "ax", "bx", "by", "cy"], directed=True, names={"o": r"\o", "a": "a", "b": "b", "c": "c", "x": "ab", "y": "bc"}, lit=("x",), hue=YES, r=0.45, size=44), r"updates only climb; merge goes to the join", KERN),
                B.Panel(B.row(D.server_rack(2.8), pix.math("=", YES, 150), D.server_rack(2.8), pix.math("=", YES, 150), D.server_rack(2.8), buff=0.6), r"the same updates, so the same state", YES),
                B.Panel(pix.math(r"a \sqcup b \sqcup a \sqcup c \;=\; a \sqcup b \sqcup c", GREY_A, 120), r"reorder, regroup, drop the repeats", GREY_A),
            ])
        self.clear_scene()

    def gcounter(self):
        self.ask(r"A replicated counter merges by adding the other's count. \\ Merge the same pair twice:",
                 [r"still right", r"counted twice"], 1,
                 say="A replicated counter merges by adding the other replica's count. What happens if the same merge happens twice?",
                 reveal="It double-counts. A merge must be idempotent: taking the maximum per replica is.")
        c = load("crdt")
        head = label(r"A counter that cannot lose increments", font_size=36).to_edge(UP, buff=0.3)
        rows = [[s[0], mono(str(tuple(s[1])), 18, DATA), mono(str(tuple(s[2])), 18, LAM), mono(str(tuple(s[3])), 18,
                                                                                               KERN)]
                for s in c["gcounter"]]
        tab = VGroup()
        hdr = VGroup(*[label(t, font_size=20, color=GREY_B) for t in (r"step", r"replica A", r"replica B",
                                                                     r"replica C")])
        xs = [-4.2, -0.6, 1.9, 4.4]
        for t, x in zip(hdr, xs):
            t.move_to([x, 1.8, 0])
        tab.add(hdr)
        for i, row in enumerate(rows):
            y = 1.2 - i * 0.6
            items = [label(row[0], font_size=20, color=WHITE)] + row[1:]
            for t, x in zip(items, xs):
                t.move_to([x, y, 0])
            tab.add(VGroup(*items))
        notes = VGroup(
            wrapped_label(r"\textbf{G-counter}: \ one slot per replica; \ a replica increments only its own; \ merge "
                          r"takes the maximum of each slot; \ the value is the sum", 12.4, font_size=21, color=WHITE),
            wrapped_label(rf"after gossip, \ every replica holds (2, 1, 0): \ value {c['value']}, \ though no message "
                          r"was ordered and some were merged twice", 12.4, font_size=21, color=YES),
            wrapped_label(r"\textbf{PN-counter}: \ two G-counters, \ increments minus decrements; \ "
                          r"\textbf{LWW register}: \ keep the value with the highest (timestamp, replica)", 12.4,
                          font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "The simplest example is a counter. A naive replicated counter, add the other replica's count when you "
            "merge, double-counts the moment a merge is repeated. <bookmark mark='a'/> A grow-only counter keeps "
            "one slot per replica. Each replica increments only its own slot, merging takes the maximum of each "
            "slot, and the value is the sum. Here replica A adds two and B adds one; C merges A; A merges B; then "
            "they gossip in no particular order. <bookmark mark='b'/> Every replica ends with two, one, zero: a "
            "value of three, though messages crossed and some states were merged twice. "
            "<bookmark mark='c'/> Two of them make a counter that can go down, and a last-writer-wins register "
            "keeps whichever value has the highest timestamp, which is a join too, though it silently discards the "
            "losing write."
        ) as vo:
            self.play(FadeIn(head), FadeIn(hdr))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            self.play(LaggedStart(*[FadeIn(r) for r in tab[1:]], lag_ratio=0.5), run_time=3)
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.4)
        self.clear_scene()

    def measured(self):
        c = load("crdt")
        head = label(r"Tested: \ random gossip, \ random orders", font_size=36).to_edge(UP, buff=0.3)
        names = {"gcounter": r"G-counter", "pncounter": r"PN-counter", "orset": r"observed-remove set",
                 "lww": r"last-writer-wins register", "naive-set": r"naive set \ (replay the other's log)"}
        rows = [[names[r["kind"]], f"{r['converged']} of {r['trials']}"] for r in c["rows"]]
        tab = grid_table([r"data type", r"runs in which all replicas agree"], rows, widths=[5.6, 4.2], row_h=0.5,
                         font_size=22, mono_cols=())
        tab.next_to(head, DOWN, buff=0.6).set_x(0)
        for k, r in enumerate(c["rows"], start=1):
            tab.cells[k][1].set_color(YES if r["converged"] == r["trials"] else NO)
        foot = wrapped_label(r"four replicas, \ 40 random operations each run, \ merges in random directions and "
                             r"orders, \ then anti-entropy until every pair has merged. \ The naive set applies the "
                             r"other replica's adds and removes in its own order: \ add-then-remove on one side and "
                             r"remove-then-add on the other disagree for ever.", 12.4, font_size=20,
                             color=GREY_A).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "We tested four CRDTs against a naive alternative, a thousand runs each: four replicas, forty random "
            "operations, merges between random pairs in random directions, and finally gossip until every pair has "
            "merged. <bookmark mark='a'/> Every CRDT converged in every run. The naive set, which merges by replaying "
            "the other replica's log of adds and removes, ended with every replica agreeing in only fifteen runs of "
            "a thousand, because adding and removing the same element do not commute."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab), FadeIn(foot))
        self.wait(0.5)
        self.clear_scene()

    def sets(self):
        with self.voiceover(
            "The same idea scales to richer types. <bookmark mark='a'/> An observed-remove set tags every addition "
            "uniquely, and a removal deletes only the tags it has seen, so an addition concurrent with a removal "
            "survives. <bookmark mark='b'/> Sequence CRDTs give every character an identifier that sorts between its "
            "neighbours', so two people typing at the same spot see their characters interleaved the same way on "
            "every replica: the basis of collaborative editors that work offline. <bookmark mark='c'/> Google Docs "
            "took the other road, operational transformation, rewriting concurrent edits against each other through "
            "a central server. <bookmark mark='d'/> The catch: a CRDT guarantees that replicas agree, not that they "
            "agree on what users intended, and an invariant spanning replicas, like a balance that must not go "
            "negative, still needs coordination."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("two_docs", 2.6), B.people(2, DATA, h=2.0), buff=1.0), r"sets, sequences, shared documents", HEAD),
                B.Panel(B.row(B.named(pix.box(r"milk $\#7$", GREY_B, 60), r"removed", NO, 50), B.named(pix.box(r"milk $\#9$", YES, 60), r"added meanwhile", YES, 50), buff=1.2), r"a set that tags each add: the new one stays", YES),
                B.Panel(B.row(pix.cells(tuple("cat"), color=LAM, names=("$1$", "$2$", "$3$"), side=1.2, size=64), B.arrow(), pix.cells(tuple("chat"), colors=[LAM, HEAD, LAM, LAM], names=("$1$", "$1.5$", "$2$", "$3$"), side=1.2, size=64), buff=0.7), r"text: every letter has its place between two others", LAM),
                B.Panel(B.row(D.laptop(2.2), B.arrow(), D.server_rack(2.8), B.arrow().rotate(PI), D.laptop(2.2), buff=0.5), r"Google Docs: one server rewrites the edits", HEAD),
                B.Panel(B.row(D.coin_stack(4, 0.6), pix.math(r"\ge 0\,?", NO, 150), buff=1.0), r"they agree, but not on what you meant", NO),
            ])
        self.clear_scene()

    def editing(self):
        r = load("rga")
        d = r["demo"]
        head = label(r"Two people, \ one sentence", font_size=36).to_edge(UP, buff=0.3)

        def line(who, txt, col):
            return VGroup(label(who, font_size=20, color=GREY_A), mono(txt, size=24, color=col)).arrange(
                RIGHT, buff=0.3)
        start = line(r"both start with", "the cat sat", WHITE)
        local = VGroup(line(r"Alice types ``fat ''", d["rga"]["a_local"], HEAD),
                       line(r"Bob changes ``sat'' to ``ran''", d["rga"]["b_local"], LAM)).arrange(DOWN, buff=0.2,
                                                                                                  aligned_edge=LEFT)
        naive = VGroup(label(r"replaying positions: \ ``insert at 4'', \ ``delete at 8''", font_size=20, color=NO),
                       line(r"Alice now has", d["naive"]["a"], NO), line(r"Bob now has", d["naive"]["b"], NO)).arrange(
            DOWN, buff=0.16, aligned_edge=LEFT)
        rga = VGroup(label(r"RGA: \ ``insert after the character with id (4, A)''", font_size=20, color=YES),
                     line(r"Alice now has", d["rga"]["a"], YES), line(r"Bob now has", d["rga"]["b"], YES)).arrange(
            DOWN, buff=0.16, aligned_edge=LEFT)
        col = VGroup(start, local).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(head, DOWN, buff=0.45).to_edge(
            LEFT, buff=0.8)
        VGroup(naive, rga).arrange(RIGHT, buff=0.8, aligned_edge=UP).next_to(col, DOWN, buff=0.45).set_x(0)
        foot = wrapped_label(rf"random sessions, \ {r['users']} editors, \ {r['ops']} edits, \ any delivery order: \ "
                             rf"RGA converged in {r['sessions']['rga']} of {r['trials']}, \ positional replay in "
                             rf"{r['sessions']['naive']}", 12.4, font_size=21, color=WHITE).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "Text is the hardest case, because edits name positions, and positions shift. <bookmark mark='a'/> "
            "Alice and Bob share the sentence the cat sat. At the same moment Alice types fat in front of cat, and "
            "Bob changes sat to ran. <bookmark mark='b'/> If each replica simply replays the other's edits by "
            "position, insert at four, delete at eight, Bob ends up right by luck, and Alice's copy deletes the "
            "wrong word: the fat ran sat. The replicas disagree for ever. <bookmark mark='c'/> A sequence CRDT such "
            "as RGA, the replicated growable array, never uses positions. Every character gets a unique identifier, "
            "a counter and the replica's name, and an insertion says which character it follows. Deletions leave "
            "an invisible tombstone, and characters inserted after the same one are ordered by identifier. Both "
            "replicas now read the fat cat ran. <bookmark mark='d'/> In five hundred random sessions of three "
            "editors, RGA converged every time, and positional replay never did. Editors like Automerge and Yjs "
            "are built this way."
        ) as vo:
            self.play(FadeIn(head), FadeIn(start))
            vo.wait_until("a")
            self.play(FadeIn(local))
            vo.wait_until("b")
            self.play(FadeIn(naive))
            vo.wait_until("c")
            self.play(FadeIn(rga))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()

    def cost(self):
        o = load("overhead")
        rows_d = o["rows"]
        head = label(r"What convergence costs", font_size=36).to_edge(UP, buff=0.3)
        top = max(r["visible"] + r["tombstones"] for r in rows_d)
        bars = VGroup()
        x0, w, hmax, y0 = -5.8, 0.9, 3.6, -2.2
        for i, r in enumerate(rows_d):
            x = x0 + i * 1.5
            hv = hmax * r["visible"] / top
            ht = hmax * r["tombstones"] / top
            bv = Rectangle(width=w, height=hv, stroke_width=0, fill_color=YES, fill_opacity=0.85).move_to(
                [x, y0 + hv / 2, 0])
            bt = Rectangle(width=w, height=ht, stroke_width=0, fill_color=GREY_C, fill_opacity=0.7).move_to(
                [x, y0 + hv + ht / 2, 0])
            lb = label(f"{r['edits']:,}", font_size=16, color=GREY_B).move_to([x, y0 - 0.25, 0])
            bars.add(VGroup(bv, bt, lb))
        xl = label(r"edits so far", font_size=17, color=GREY_A).move_to([x0 + 2.25, y0 - 0.65, 0])
        key = VGroup(label(r"visible characters", font_size=17, color=YES),
                     label(r"tombstones", font_size=17, color=GREY_B)).arrange(RIGHT, buff=0.5).move_to(
            [x0 + 2.25, 1.9, 0])
        last = rows_d[-1]
        notes = VGroup(
            wrapped_label(rf"one RGA document, \ {o['p_delete'] * 100:.0f}\% of edits deletions: \ after "
                          rf"{last['edits']:,} edits, \ {last['visible']:,} characters visible and "
                          rf"{last['tombstones']:,} tombstones kept", 5.8, font_size=19, color=WHITE),
            wrapped_label(rf"each element carries its own id and its neighbour's \ ({o['id_bytes']} bytes each): \ "
                          rf"{last['bytes_per_char']:.0f} bytes per visible character, \ against 1 for plain text",
                          5.8, font_size=19, color=NO),
            wrapped_label(r"a tombstone may be discarded only once every replica has seen the delete \ "
                          r"(\textit{causal stability}): \ knowing that is itself coordination", 5.8, font_size=19,
                          color=HEAD),
            wrapped_label(r"compact encodings \ (runs of consecutive ids, \ column compression) \ in Automerge and "
                          r"Yjs cut the overhead by orders of magnitude", 5.8, font_size=19, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.4, -0.2, 0])
        with self.voiceover(
            "Convergence is not free. <bookmark mark='a'/> We edited one RGA document twenty thousand times, three "
            "edits in ten being deletions. Deleted characters cannot simply vanish, because a late insertion might "
            "still refer to them, so they stay as tombstones: after twenty thousand edits, eight thousand visible "
            "characters and almost six thousand tombstones. <bookmark mark='b'/> Every element carries its own "
            "identifier and its neighbour's, so the document costs forty-two bytes for each character you can see, "
            "against one for plain text. <bookmark mark='c'/> A tombstone can be thrown away only when every replica "
            "has seen the deletion, and knowing that requires the replicas to coordinate, the very thing CRDTs "
            "avoid. <bookmark mark='d'/> Practical libraries such as Automerge and Yjs store runs of consecutive "
            "identifiers and compress by column, and cut the overhead by orders of magnitude. Making that "
            "efficient was one of the research problems of the last decade."
        ) as vo:
            self.play(FadeIn(head), FadeIn(key), FadeIn(xl))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bars], lag_ratio=0.3), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.4)
        self.clear_scene()
        self.checkpoint(
            [(r"When do quorums read the latest write?", r"When $R + W > N$"),
             (r"Why do CRDT replicas converge?", r"Merges are commutative, associative, idempotent")],
            narration="Checkpoint. When does a quorum read always see the latest write? And why do CRDT replicas always converge?",
            answers_narration="When R plus W exceeds N. And because their merge is commutative, associative and idempotent, "
                              "so order and repeats don't matter.")


_ = (DATA,)
