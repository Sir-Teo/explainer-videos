from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs46.common import (BG, DATA, HEAD, KERN, LAM, NO, PART, YES, code_block, grid_table, load,
                                   module_box, mono, tag_box)


def tick(ok: bool, size=20):
    return label(r"\checkmark" if ok else r"$\times$", font_size=size, color=YES if ok else NO)


class Quality(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.evolution()
        self.contracts()
        self.tests()
        self.publish()

    def way_in(self):
        with self.voiceover(
            "In September 1999, NASA lost a spacecraft as it reached Mars. <bookmark mark='a'/> One program had "
            "written its numbers in pounds of force. <bookmark mark='b'/> The program that read them expected "
            "newtons, which are more than four times smaller. <bookmark mark='c'/> The file opened, and the "
            "numbers looked like numbers. <bookmark mark='d'/> Most of the data that quietly goes wrong goes "
            "wrong like that. What would have caught it?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("satellite > ?"), r"1999: lost at Mars"),
                B.Panel(B.row(B.note_(r'pounds', '#FFD166', 80), B.arrow(), B.pic('two_docs', 2.2), buff=0.7), r"written in one unit"),
                B.Panel(B.row(B.note_(r'pounds', '#FFD166', 80), B.say_(r'$\neq$', '#FF7A7A', 110), B.note_(r'newtons', '#5AC8FA', 80), buff=0.6), r"read in another"),
                B.Panel(picture("code_page"), r"no error, just numbers"),
                B.Panel(picture("shield_check > ?"), r"what would have caught it?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Data you can trust", r"How do you know the numbers on the dashboard are right?", lit=(2009, 2016), extra=((2009, r"Apache Avro"), (2016, r"dbt")), part=PART, said="Chapter twelve. Data you can trust.")

    def evolution(self):
        self.ask(r"Add an optional field with a default. \\ Last year's records...", [r"break readers",
                 r"read with the default"], 1,
                 say="An order record gains an optional field with a default. What happens to last year's records?",
                 reveal="They read with the default. Compatible changes only.")
        head = label(r"Schema evolution", font_size=36).to_edge(UP, buff=0.3)
        v1 = code_block(["record Order {", "  long   order_id;", "  long   amount;", "  string city;", "}"], size=16)
        v2 = code_block(["record Order {", "  long   order_id;", "  long   amount;", "  string city;",
                         '  string currency = "GBP";', "}"], size=16)
        v2[4].set_color(YES)
        t1 = label(r"version 1: \ last year's records", font_size=18, color=GREY_A)
        t2 = label(r"version 2: \ a field with a default", font_size=18, color=YES)
        g1 = VGroup(t1, v1).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        g2 = VGroup(t2, v2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        VGroup(g1, g2).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([-4.6, 0.45, 0]).align_to(
            [-6.6, 0, 0], LEFT)
        y, n = True, False
        rules = [(r"add a field with a default", y, y), (r"add a field without one", n, y),
                 (r"remove a field that had a default", y, y), (r"rename a field \ (no alias)", n, n),
                 (r"widen \texttt{int} to \texttt{long}", y, n)]
        rows = [[t, r"yes" if b else r"no", r"yes" if f else r"no"] for t, b, f in rules]
        colors = [[WHITE, YES if b else NO, YES if f else NO] for _, b, f in rules]
        tab = grid_table([r"change \ (Avro's rules)", r"new reads old", r"old reads new"], rows,
                         widths=[4.6, 2.0, 2.0], row_h=0.52, font_size=21, colors=colors, mono_cols=())
        tab.move_to([2.45, 1.2, 0])
        sub = VGroup(label(r"\textbf{backward}: \ new readers, \ old data", font_size=19, color=DATA),
                     label(r"\textbf{forward}: \ old readers, \ new data", font_size=19, color=LAM)).arrange(
            RIGHT, buff=0.6).next_to(tab, DOWN, buff=0.3).align_to(tab, LEFT)
        fill = label(r"an old record read as version 2: \ currency $=$ ``GBP''", font_size=19, color=YES).next_to(
            sub, DOWN, buff=0.22).align_to(tab, LEFT)
        lines = VGroup(
            wrapped_label(r"a \textbf{schema registry} checks each new version against the rule its topic chose, \ "
                          r"backward by default, \ before any producer may use it", 12.4, font_size=20, color=WHITE),
            wrapped_label(r"Iceberg tracks columns by numeric ID, \ not by name or position, \ so renaming and "
                          r"reordering are safe: \ Part 43's API evolution, \ for data", 12.4, font_size=20,
                          color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "The first threat is that the data changes shape. <bookmark mark='a'/> An order gains a currency "
            "field, and last year's orders don't have one. <bookmark mark='b'/> Can new programs read the old "
            "data? Yes, because the field has a default, and the reader fills it in. That's backward "
            "compatibility. Can old programs read the new data? Yes again. They skip what they don't know. That's "
            "forward compatibility. <bookmark mark='c'/> Avro has a rule for every change. A new field without a "
            "default breaks the first. Widening an integer breaks the second. A rename breaks both. <bookmark "
            "mark='d'/> A schema registry checks each new version before anyone uses it. Iceberg numbers its "
            "columns, so there a rename is safe."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g1))
            vo.wait_until("a")
            self.play(TransformFromCopy(v1, v2), FadeIn(t2))
            vo.wait_until("b")
            self.play(FadeIn(sub), FadeIn(VGroup(*tab.cells[0], tab.rule)), FadeIn(VGroup(*tab.cells[1])))
            self.play(FadeIn(fill))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[2:]], lag_ratio=0.3), run_time=2)
            vo.wait_until("d")
            self.play(FadeIn(lines[0]))
            self.play(FadeIn(lines[1]))
        self.wait(0.4)
        self.clear_scene()

    def contracts(self):
        head = label(r"Data contracts", font_size=36).to_edge(UP, buff=0.3)
        px = -5.3
        svc = module_box(r"orders service", KERN, w=2.4, h=0.55).move_to([px, 2.0, 0])
        db = module_box(r"its database", KERN, w=2.4, h=0.55).move_to([px, 0.9, 0])
        topic = module_box(r"outbox topic", KERN, w=2.4, h=0.55).move_to([px, -0.2, 0])
        down = VGroup(Arrow(svc.get_bottom(), db.get_top(), buff=0.05, stroke_width=2, color=GREY_B,
                            max_tip_length_to_length_ratio=0.25),
                      Arrow(db.get_bottom(), topic.get_top(), buff=0.05, stroke_width=2, color=GREY_B,
                            max_tip_length_to_length_ratio=0.25))
        terms = VGroup(*[VGroup(label(k, font_size=17, color=GREY_B), label(v, font_size=18, color=WHITE)).arrange(
            RIGHT, buff=0.2, aligned_edge=UP) for k, v in (
            (r"fields", r"\texttt{order\_id} long, \ \texttt{amount} long, \ \texttt{currency}"),
            (r"meaning", r"amount in pence, \ including VAT"),
            (r"freshness", r"within 15 minutes"),
            (r"owner", r"the payments team"),
            (r"changes", r"backward compatible only"))])
        for t in terms:
            t[1].next_to(t[0], RIGHT, buff=0.2)
        col = max(t[0].width for t in terms)
        for t in terms:
            t[1].shift(RIGHT * (col - t[0].width))
        terms.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        c_title = label(r"contract: \ \texttt{OrderPaid}, \ version 3", font_size=20, color=HEAD)
        c_body = VGroup(c_title, terms).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        c_box = SurroundingRectangle(c_body, color=HEAD, buff=0.22, corner_radius=0.1)
        contract = VGroup(c_box, c_body).move_to([-0.55, 0.9, 0])
        cons = VGroup(*[module_box(t, DATA, w=2.6, h=0.55) for t in (r"warehouse", r"fraud model",
                                                                     r"finance dashboard")]).arrange(
            DOWN, buff=0.4).move_to([5.0, 0.9, 0])
        feed = Arrow(topic.get_right(), contract.get_left() + DOWN * 0.6, buff=0.08, stroke_width=2, color=GREY_B,
                     max_tip_length_to_length_ratio=0.1)
        outs = VGroup(*[Arrow(contract.get_right(), c.get_left(), buff=0.08, stroke_width=2, color=DATA,
                              max_tip_length_to_length_ratio=0.12) for c in cons])
        pr = label(r"pull request: \ rename \texttt{amount} to \texttt{total}", font_size=18, color=HEAD)
        ci = label(r"contract check fails: \ blocked before deploy", font_size=18, color=NO)
        VGroup(pr, ci).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(topic, DOWN, buff=0.45).align_to(
            [-6.6, 0, 0], LEFT)
        illus = note(r"illustrative", font_size=16).next_to(contract, DOWN, buff=0.15).align_to(contract, RIGHT)
        lines = VGroup(
            wrapped_label(r"the interface between teams, \ made explicit and versioned like an API; \ consumers "
                          r"build on it, \ never on the service's internal tables \ (Chapter 3's designed events)",
                          12.4, font_size=20, color=WHITE),
            wrapped_label(r"checked where the change is made, \ by the team that makes it: \ a breaking change needs a "
                          r"new version, \ run beside the old until consumers move", 12.4, font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "Most pipelines begin in a database that another team owns. <bookmark mark='a'/> The orders service "
            "writes its tables, and publishes its changes to a topic. <bookmark mark='b'/> A data contract writes "
            "down what readers may rely on: the fields and their types, what they mean, such as amount in pence "
            "including tax, how fresh they are, who owns them, and which changes are allowed. <bookmark "
            "mark='c'/> Readers build on the contract, never on the private tables. <bookmark mark='d'/> Now a "
            "developer renames amount to total. The check runs on the developer's side, so the change fails "
            "there, before it's deployed, and not in a dashboard three days later. A breaking change needs a new "
            "version, run beside the old."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(svc), FadeIn(db), FadeIn(topic), Create(down))
            vo.wait_until("b")
            self.play(Create(c_box), FadeIn(c_title), GrowArrow(feed))
            self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.1) for t in terms], lag_ratio=0.3), FadeIn(illus),
                      run_time=2)
            vo.wait_until("c")
            self.play(LaggedStart(*[GrowArrow(o) for o in outs], lag_ratio=0.2), FadeIn(cons), FadeIn(lines[0]))
            vo.wait_until("d")
            self.play(FadeIn(pr))
            self.play(Indicate(terms[0], color=NO), FadeIn(ci))
            self.play(FadeIn(lines[1]))
        self.wait(0.4)
        self.clear_scene()

    def tests(self):
        j = load("job")
        r = j["results"]
        src = j["words"]
        over = (r["no dedup"]["total"] - src) / src * 100
        under = (src - r["watermark lag 5 s"]["total"]) / src * 100
        dups = [b + 1 for b in j["duplicated"]]          # books numbered from 1, as Chapter 13 shows them
        head = label(r"Tests on data", font_size=36).to_edge(UP, buff=0.3)
        yml = code_block(["- name: order_id", "  tests: [unique, not_null]", "- name: status", "  tests:",
                          "    - accepted_values:", "        values: [paid, refunded]", "- name: customer_id",
                          "  tests:", "    - relationships:", "        to: ref('customers')", "        field: id"],
                         size=16)
        y_t = label(r"declared beside the table \ (dbt)", font_size=18, color=GREY_A)
        VGroup(y_t, yml).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([-4.6, 0.9, 0]).align_to(
            [-6.6, 0, 0], LEFT)
        sql = code_block(["select order_id", "from orders", "group by order_id", "having count(*) > 1"], size=16,
                         color=HEAD)
        s_t = label(r"\texttt{unique} compiles to a query for the rows that break it; \ none returned: \ pass",
                    font_size=18, color=HEAD)
        g_s = VGroup(s_t, sql).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([2.6, 1.75, 0]).align_to(
            [-0.9, 0, 0], LEFT)
        res_t = label(r"the same tests on Chapter 13's stream of novels", font_size=20, color=GREY_A)
        checks = [(rf"unique book in the arrivals: \ books {dups[0]} and {dups[1]} arrive twice", False),
                  (rf"word total equals the source's: \ without deduplication, \ {over:+.1f}\%", False),
                  (rf"word total, \ with a 5 s watermark: \ $-${under:.1f}\% \ ({len(j['late'])} late books "
                   r"dropped)", False),
                  (r"word total, \ exactly once: \ equal", True)]
        res = VGroup(*[VGroup(tick(ok), label(t, font_size=18, color=WHITE)).arrange(RIGHT, buff=0.2)
                       for t, ok in checks]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        VGroup(res_t, res).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(g_s, DOWN, buff=0.5).align_to(
            g_s, LEFT)
        foot = wrapped_label(r"and checks no one writes by hand: \ today's row count against last week's, \ the "
                             r"newest timestamp against the clock", 12.4, font_size=20, color=WHITE).to_edge(
            DOWN, buff=0.35)
        with self.voiceover(
            
            "Contracts say what data should be. Tests check what it is. <bookmark mark='a'/> In a tool called "
            "dbt, tests sit beside each table: this key is unique and never empty, this status takes only these "
            "values, every customer exists in the customers table. <bookmark mark='b'/> Each test is a query for "
            "the rows that break the rule, and it passes when nothing comes back. <bookmark mark='c'/> Try that "
            "on the stream of novels we'll run in the next chapter. Uniqueness finds two books sent twice. "
            "Checking word totals against the source catches the pipeline without deduplication, nearly seven "
            "percent high, and the one that stopped waiting too early, ten percent low. <bookmark mark='d'/> "
            "Checks on volume and freshness catch the failures nobody wrote a rule for."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(y_t), LaggedStart(*[FadeIn(ln) for ln in yml], lag_ratio=0.1), run_time=2)
            vo.wait_until("b")
            self.play(Indicate(yml[1], color=HEAD), FadeIn(g_s))
            vo.wait_until("c")
            self.play(FadeIn(res_t))
            for row in res:
                self.play(FadeIn(row, shift=RIGHT * 0.1), run_time=0.7)
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()


    def publish(self):
        head = label(r"Write, \ audit, \ publish", font_size=36).to_edge(UP, buff=0.3)
        y = 1.2
        xs = [-5.2, -3.0, -0.4]
        strip = Line([-6.2, y, 0], [6.4, y, 0], color=GREY_D, stroke_width=2)
        dots = VGroup(Dot([xs[0], y, 0], radius=0.12, color=DATA), Dot([xs[1], y, 0], radius=0.12, color=DATA))
        names = VGroup(*[label(f"v{40 + k}", font_size=18, color=GREY_A).next_to(d, DOWN, buff=0.15)
                         for k, d in enumerate(dots)])
        staged = DashedVMobject(Circle(radius=0.17, color=HEAD, stroke_width=3), num_dashes=10).move_to([xs[2], y, 0])
        staged_l = label(r"v42, \ staged", font_size=18, color=HEAD).next_to(staged, DOWN, buff=0.15)
        cur = label(r"what readers see", font_size=18, color=YES)
        arr = Arrow(UP * 0.5, ORIGIN, buff=0, stroke_width=3, color=YES, max_tip_length_to_length_ratio=0.35)
        pointer = VGroup(cur, arr).arrange(DOWN, buff=0.05).next_to(dots[1], UP, buff=0.08)
        audit = VGroup(*[VGroup(tick(True, 18), label(t, font_size=18, color=WHITE)).arrange(RIGHT, buff=0.15)
                         for t in (r"unique", r"not null", r"totals reconcile")]).arrange(DOWN, aligned_edge=LEFT,
                                                                                       buff=0.12)
        audit.next_to(staged_l, DOWN, buff=0.3).align_to(staged_l, LEFT)
        v42 = Dot([xs[2], y, 0], radius=0.12, color=DATA)
        bad = DashedVMobject(Circle(radius=0.17, color=NO, stroke_width=3), num_dashes=10).move_to([2.4, y, 0])
        bad_l = label(r"v43, \ staged", font_size=18, color=NO).next_to(bad, DOWN, buff=0.15)
        bad_t = VGroup(tick(False, 18), label(r"audit fails: \ never published; \ readers keep v42", font_size=18,
                                              color=NO)).arrange(RIGHT, buff=0.15)
        bad_t.next_to(bad_l, DOWN, buff=0.3).align_to(bad_l, LEFT)
        lines = VGroup(
            wrapped_label(r"Chapter 10's atomic commit makes publishing one pointer swap; \ Iceberg supports the "
                          r"pattern with branches of a table", 12.4, font_size=20, color=WHITE),
            wrapped_label(r"trust is engineered: \ contracts where data is made, \ tests at every step, \ lineage to "
                          r"trace a failure, \ and nobody ever sees half of one", 12.4, font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "Tests help most before anyone reads the data. <bookmark mark='a'/> A job can write its new snapshot "
            "without publishing it, and readers still see version forty-one. <bookmark mark='b'/> The tests run "
            "on the hidden one. If they pass, one pointer is swapped, and every reader moves to forty-two at "
            "once. <bookmark mark='c'/> If they fail, it's never published, and readers keep the last good "
            "version. This is called write, audit, publish. <bookmark mark='d'/> So trust is something you build: "
            "contracts where data is made, tests at every step, a trail to trace failures, and publishing all at "
            "once."
        ) as vo:
            self.play(FadeIn(head), Create(strip), FadeIn(dots), FadeIn(names), FadeIn(pointer))
            vo.wait_until("a")
            self.play(Create(staged), FadeIn(staged_l))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(a, shift=RIGHT * 0.1) for a in audit], lag_ratio=0.3))
            self.play(FadeTransform(staged, v42), pointer.animate.next_to(v42, UP, buff=0.08),
                      Transform(staged_l, label(r"v42", font_size=18, color=GREY_A).move_to(staged_l)))
            self.play(FadeIn(lines[0]))
            vo.wait_until("c")
            self.play(Create(bad), FadeIn(bad_l))
            self.play(FadeIn(bad_t))
            vo.wait_until("d")
            self.play(FadeIn(lines[1]))
        self.wait(0.4)
        self.clear_scene()


_ = (BG, LAM, mono, tag_box)
