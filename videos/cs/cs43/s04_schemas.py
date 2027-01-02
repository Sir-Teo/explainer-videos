from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs43.common import (BG, DATA, HEAD, KERN, LAM, NO, PART, YES, code_block, grid_table, load, mono,
                                   module_box, tag_box)

FIELD_COLORS = (DATA, YES, HEAD, LAM, KERN, GREY_A)


def hexpairs(h: str) -> list[str]:
    return [h[i:i + 2] for i in range(0, len(h), 2)]


def split_fields(buf: bytes) -> list[bytes]:
    """Cut an encoded message into its fields, for display: a tag, then a varint or a length and that many bytes."""
    out, i = [], 0

    def varint_end(j):
        while buf[j] & 0x80:
            j += 1
        return j + 1
    while i < len(buf):
        start = i
        wt = buf[i] & 7
        i = varint_end(i)
        if wt == 0:
            i = varint_end(i)
        elif wt == 2:
            n, j, shift = 0, i, 0
            i = varint_end(i)
            while j < i:
                n |= (buf[j] & 0x7F) << shift
                shift += 7
                j += 1
            i += n
        out.append(buf[start:i])
    return out


def field_row(text, color, w, size=17):
    """One field of a schema, drawn as a box of monospace text, left-aligned."""
    t = mono(text, size=size, color=color)
    box = RoundedRectangle(width=w, height=0.5, corner_radius=0.08, stroke_color=color, stroke_width=1.6,
                           fill_color=BG, fill_opacity=1)
    t.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.18)
    return VGroup(box, t)


class Schemas(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.rolling()
        self.subtyping()
        self.cases()
        self.trap()

    def way_in(self):
        with self.voiceover(
            "A school prints a new form, with an extra box for a phone number. <bookmark mark='a'/> But old forms "
            "lie in every drawer, and they keep coming in with no box at all. <bookmark mark='b'/> And one office "
            "still has the old instructions, so nobody there knows what the new box is for. <bookmark mark='c'/> "
            "Old and new are mixed up for years. Which changes can you make without anybody getting stuck?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('clipboard', 2.3), B.say_('+ phone', '#4CD98A', 90), buff=0.6), r"the form gets a new box"),
                B.Panel(picture("folder > clipboard*4"), r"old forms keep coming"),
                B.Panel(picture("clipboard > person > ?"), r"an old reader, a new box"),
                B.Panel(picture("two_docs + p2"), r"old and new, all mixed up"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Schemas that evolve", r"How can a format change while old code still reads it?", lit=(2009, 2016), extra=((2009, r"Avro"), (2016, r"proto3: \ no required fields")), part=PART, said="Chapter three. Schemas that evolve.")

    def rolling(self):
        head = label(r"Two versions at once", font_size=36).to_edge(UP, buff=0.3)
        servers = VGroup(*[module_box(r"v1", DATA, w=1.4, h=0.6, font=20) for _ in range(6)]).arrange(
            RIGHT, buff=0.45).move_to([0, 1.85, 0])
        upgraded = [module_box(r"v2", LAM, w=1.4, h=0.6, font=20).move_to(s) for s in servers]
        sc = label(r"servers, \ part-way through a rolling deploy", font_size=19, color=GREY_B).next_to(
            servers, UP, buff=0.2)
        log = VGroup(*[tag_box(v, color=DATA if v == "v1" else LAM, size=17, w=1.0) for v in
                       ["v1"] * 6 + ["v2"] * 3]).arrange(RIGHT, buff=0.12).move_to([0, 0.2, 0])
        lc = label(r"a log or a database: \ bytes written years ago, \ still read today", font_size=19,
                   color=GREY_B).next_to(log, DOWN, buff=0.2)

        def rule(reader, rc, data, dc, name, nc, text):
            a = module_box(reader, rc, w=1.8, h=0.55, font=18)
            b = tag_box(data, color=dc, size=17, w=1.6)
            arr = Arrow(RIGHT, LEFT, color=GREY_B, stroke_width=2, buff=0).scale(0.45)
            g = VGroup(a, arr, b).arrange(RIGHT, buff=0.15)
            t = VGroup(label(name, font_size=22, color=nc), label(text, font_size=20, color=WHITE)).arrange(
                RIGHT, buff=0.3)
            return VGroup(g, t).arrange(RIGHT, buff=0.5)
        rules = VGroup(
            rule(r"v2 code", LAM, r"v1 data", DATA, r"backward compatible:", YES, r"new code reads old data"),
            rule(r"v1 code", DATA, r"v2 data", LAM, r"forward compatible:", HEAD, r"old code reads new data"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(DOWN, buff=0.55)
        with self.voiceover(
            
            "You can't change a schema everywhere at once. <bookmark mark='a'/> Servers are upgraded a few at a "
            "time, in a rolling deploy, so for a while old code and new code send each other messages. <bookmark "
            "mark='b'/> And data outlives code: a database may hold bytes written years ago. <bookmark mark='c'/> "
            "So new code must be able to read old data. That's backward compatible. <bookmark mark='d'/> And old "
            "code, not upgraded yet, should usually be able to read what new code writes. That's forward "
            "compatible."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(servers), FadeIn(sc))
            self.play(LaggedStart(*[ReplacementTransform(servers[i], upgraded[i]) for i in range(3)],
                                  lag_ratio=0.5), run_time=2.4)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(c) for c in log], lag_ratio=0.15), FadeIn(lc), run_time=1.6)
            vo.wait_until("c")
            self.play(FadeIn(rules[0]))
            vo.wait_until("d")
            self.play(FadeIn(rules[1]))
        self.wait(0.4)
        self.clear_scene()

    def subtyping(self):
        head = label(r"Compatibility is subtyping", font_size=36).to_edge(UP, buff=0.3)
        wf = VGroup(*[field_row(t, c, 3.3) for t, c in (("1 word:  string", DATA), ("2 count: int64", DATA),
                                                         ("3 novel: string", LAM))]).arrange(DOWN, buff=0.3)
        rf = VGroup(*[field_row(t, c, 3.9) for t, c in (("1 word:  string  required", GREY_A),
                                                         ("2 count: int64   optional", GREY_A))]).arrange(DOWN,
                                                                                                    buff=0.3)
        wf.move_to([-4.6, 1.0, 0])
        rf.move_to([-0.2, 0, 0]).align_to(wf, UP)
        wt = label(r"the writer \ (new code)", font_size=19, color=LAM).next_to(wf, UP, buff=0.18)
        rt = label(r"the reader \ (old code)", font_size=19, color=DATA).next_to(rf, UP, buff=0.18)
        links = VGroup(*[Line(wf[i].get_right(), rf[i].get_left(), color=YES, stroke_width=3) for i in range(2)])
        skip_t = label(r"unknown: \ skipped", font_size=19, color=GREY_B).move_to([rf.get_x(), wf[2].get_y(), 0])
        skip = DashedLine(wf[2].get_right(), skip_t.get_left() + LEFT * 0.1, color=GREY_B, stroke_width=2)
        sub = MathTex(r"\{\text{word},\ \text{count},\ \text{novel}\}\ <:\ \{\text{word},\ \text{count}\}",
                      font_size=34, color=WHITE).move_to([-2.4, -1.55, 0])
        subl = label(r"width subtyping \ (Part 14): \ a record with more fields goes wherever fewer are expected",
                     font_size=19, color=GREY_A).next_to(sub, DOWN, buff=0.2).set_x(0)
        side = VGroup(
            wrapped_label(r"fields are matched by number, \ and their types must agree", 4.2, font_size=19,
                          color=YES),
            wrapped_label(r"a field the reader does not know is skipped; \ protobuf keeps its bytes, \ so they "
                          r"survive being passed on", 4.2, font_size=19, color=GREY_A),
            wrapped_label(r"the rule: \ the reader accepts the writer's record if every field it \textbf{requires} "
                          r"is there, \ with a compatible type", 4.2, font_size=19, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([4.5, 1.0, 0])
        bad = wrapped_label(r"the other way round: \ a reader that requires \texttt{novel} rejects every old record",
                            12.4, font_size=20, color=NO).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Part 14 has the answer. <bookmark mark='a'/> New code writes a record with three fields; old code "
            "expects two. <bookmark mark='b'/> The reader matches fields by number: word and count are there, "
            "with the types it expects. <bookmark mark='c'/> Novel is unknown, so it is skipped, though protobuf"
            " keeps its bytes to pass on. <bookmark mark='d'/> This is width subtyping: a record with more "
            "fields can go wherever fewer are expected. A reader accepts a writer's record when every field it "
            "requires is present, with a compatible type. <bookmark mark='e'/> Turn it round, and a reader that "
            "requires novel rejects every old record."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(wf), FadeIn(wt), FadeIn(rf), FadeIn(rt))
            vo.wait_until("b")
            self.play(Create(links), FadeIn(side[0]))
            vo.wait_until("c")
            self.play(Create(skip), FadeIn(skip_t), wf[2].animate.set_opacity(0.5), FadeIn(side[1]))
            vo.wait_until("d")
            self.play(Write(sub), FadeIn(subl), FadeIn(side[2]))
            vo.wait_until("e")
            self.play(FadeIn(bad))
        self.wait(0.4)
        self.clear_scene()

    def cases(self):
        ev = load("evolution")["cases"]
        head = label(r"Seven changes, \ checked", font_size=36).to_edge(UP, buff=0.3)
        v1 = label(r"version 1: \ \texttt{word} \ (field 1, \ string, \ required) \ and \texttt{count} \ (field 2, "
                   r"\ int64, \ optional)", font_size=19, color=GREY_A).next_to(head, DOWN, buff=0.25)

        def mark(ok):
            return r"$\checkmark$" if ok else r"$\times$"

        def prob(ps):
            if not ps:
                return r"none"
            return ps[0] + (r"; \ and the reverse" if len(ps) > 1 else "")
        rows = [[c["change"], mark(c["backward"]), mark(c["forward"]), prob(c["problems"])] for c in ev]
        tab = grid_table([r"change", r"backward", r"forward", r"problem our checker found"], rows,
                         widths=[3.6, 1.6, 1.6, 5.8], row_h=0.5, font_size=20, mono_cols=())
        tab.next_to(v1, DOWN, buff=0.3)
        for r, c in enumerate(ev, start=1):
            tab.cells[r][1].set_color(YES if c["backward"] else NO)
            tab.cells[r][2].set_color(YES if c["forward"] else NO)
            tab.cells[r][3].set_color(GREY_B if not c["problems"] else NO)
        idx = {c["change"]: r for r, c in enumerate(ev, start=1)}

        def row_box(name, color):
            r = idx[name]
            g = VGroup(*tab.cells[r])
            return SurroundingRectangle(g, buff=0.06, color=color, stroke_width=2.5).stretch_to_fit_width(
                tab.width + 0.15).set_x(tab.get_x())
        trap = row_box("renumber a field", HEAD)
        widen = row_box("widen int32 to int64", KERN)
        notes = VGroup(
            wrapped_label(r"our checker treats int32, \ int64, \ uint32, \ uint64 and bool as one varint family; \ "
                          r"protobuf agrees, \ but an old int32 reader truncates a value that no longer fits", 12.4,
                          font_size=19, color=KERN),
            wrapped_label(r"renumbering passes both ways: \ the checker's verdict, \ and a trap", 12.4, font_size=20,
                          color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(tab, DOWN, buff=0.45).set_x(0)
        groups = [VGroup(*line) for line in tab.cells]
        with self.voiceover(
            
            "Our checker tries that rule both ways on seven changes to a small schema. It has a required word, "
            "field one, and an optional count, field two. <bookmark mark='a'/> Add or remove an optional field, "
            "and everybody's fine. <bookmark mark='b'/> Add a required field, and new code can't read old data, "
            "which never had it. Remove one, and old readers still demand it. <bookmark mark='c'/> Change a type, "
            "and it breaks both ways. <bookmark mark='d'/> Widening a 32-bit integer to 64 bits passes, since "
            "both are varints, though an old reader will cut off a value that's too big. <bookmark mark='e'/> And "
            "renumbering a field passes, both ways. That verdict is wrong."
        ) as vo:
            self.play(FadeIn(head), FadeIn(v1), FadeIn(groups[0]), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(FadeIn(groups[idx["add an optional field"]]), FadeIn(groups[idx["remove an optional field"]]))
            vo.wait_until("b")
            self.play(FadeIn(groups[idx["add a required field"]]), FadeIn(groups[idx["remove a required field"]]))
            vo.wait_until("c")
            self.play(FadeIn(groups[idx["change a field's type"]]))
            vo.wait_until("d")
            self.play(FadeIn(groups[idx["widen int32 to int64"]]), Create(widen), FadeIn(notes[0]))
            vo.wait_until("e")
            self.play(FadeIn(groups[idx["renumber a field"]]), Create(trap), FadeIn(notes[1]))
        self.wait(0.4)
        self.clear_scene()
        self.checkpoint(
            [(r"Why can't a remote call look local?", r"Latency, memory, partial failure"),
             (r"Which schema changes are safe?", r"Adding or removing optional fields")],
            narration="Checkpoint. Why can a remote call never look exactly like a local one? And which schema changes are safe?",
            answers_narration="Latency, separate memory, and partial failure. And adding or removing optional fields, never "
                              "reusing a number.")

    def trap(self):
        self.ask(r"Delete field 2, then reuse number 2 for a string. \\ Old stored data is...",
                 [r"ignored safely", r"misread"], 1,
                 say="A schema deletes field two, and later reuses number two for a string. What happens to data written before?",
                 reveal="It is misread: the old count's bytes are decoded as the new field.")
        c = load("compare")
        fields = split_fields(bytes.fromhex(c["proto_hex"]))
        names = list(c["record"])
        cnt = fields[names.index("count")]
        count = c["record"]["count"]
        tag = format(2 << 3 | 0, "02x")                  # count as field 2, a varint
        hx = [tag] + hexpairs(cnt[1:].hex())
        head = label(r"The trap: \ renumbering", font_size=36).to_edge(UP, buff=0.3)
        x = -3.6
        w1 = VGroup(label(r"old writer", font_size=19, color=DATA),
                    mono("int64 count = 2;", size=19, color=DATA)).arrange(RIGHT, buff=0.3).move_to([x, 2.3, 0])
        bs = VGroup(*[tag_box(h, color=HEAD if i == 0 else DATA, size=19) for i, h in enumerate(hx)]).arrange(
            RIGHT, buff=0.12).move_to([x, 1.35, 0])
        bl = VGroup(label(r"field 2, \ varint", font_size=17, color=HEAD).next_to(bs[0], DOWN, buff=0.12),
                    label(rf"{count}", font_size=17, color=DATA).next_to(VGroup(*bs[1:]), DOWN, buff=0.12))
        bl[0].shift(LEFT * 0.4)
        r1 = VGroup(label(r"new reader", font_size=19, color=LAM),
                    mono("int64 count = 5;", size=19, color=LAM)).arrange(RIGHT, buff=0.3).move_to([x, -0.05, 0])
        a1 = Arrow([x, 0.75, 0], [x, 0.25, 0], buff=0, color=GREY_B, stroke_width=2)
        out = VGroup(
            label(r"field 2: \ unknown, \ skipped", font_size=20, color=GREY_B),
            label(r"field 5: \ absent, \ so count $= 0$", font_size=22, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(r1, DOWN, buff=0.4)
        lost = label(rf"{count} lost, \ and nothing failed", font_size=21, color=NO).next_to(out, DOWN, buff=0.3)
        fix = code_block(["message Counts {", "  reserved 2;", '  reserved "count";', "  string word = 1;", "}"],
                         size=17)
        ff = SurroundingRectangle(fix, buff=0.18, color=GREY_C, stroke_width=1.5, corner_radius=0.08)
        side = VGroup(
            wrapped_label(r"both fields are optional, \ so a structural checker sees nothing to object to", 5.2,
                          font_size=19, color=HEAD),
            wrapped_label(r"a field's number \textbf{is} its identity: \ never change one, \ never reuse one; \ a "
                          r"deleted field's number and name are \texttt{reserved}", 5.2, font_size=19, color=YES),
            VGroup(ff, fix),
            wrapped_label(r"proto3 \ (2016) \ has no required fields: \ as the table showed, \ one can never be "
                          r"added or removed safely", 5.2, font_size=19, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([3.7, 0.1, 0])
        with self.voiceover(
            "Here is why. <bookmark mark='a'/> Old code writes the count, one thousand two hundred and twenty-"
            "six, as field two: the tag one zero, then a varint. <bookmark mark='b'/> New code expects the count"
            " in field five. <bookmark mark='c'/> To it, field two is unknown and is skipped, and field five is "
            "absent, so the count reads as zero. Nothing fails; every count is silently lost. <bookmark "
            "mark='d'/> The real rule: a field's number is its identity. Never change it, never reuse it, and "
            "reserve the number and name of a deleted field. <bookmark mark='e'/> And because a required field "
            "can never be safely added or removed, proto3 dropped required fields altogether."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(w1))
            self.play(LaggedStart(*[FadeIn(b) for b in bs], lag_ratio=0.3), FadeIn(bl))
            vo.wait_until("b")
            self.play(GrowArrow(a1), FadeIn(r1))
            vo.wait_until("c")
            self.play(FadeIn(out[0]), bs[0].animate.set_opacity(0.4))
            self.play(FadeIn(out[1]), FadeIn(side[0]))
            self.play(FadeIn(lost))
            vo.wait_until("d")
            self.play(FadeIn(side[1]), FadeIn(side[2]))
            vo.wait_until("e")
            self.play(FadeIn(side[3]))
        self.wait(0.4)
        self.clear_scene()




_ = (BG,)
