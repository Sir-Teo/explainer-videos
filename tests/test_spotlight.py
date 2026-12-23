"""Said large, then put away (explainer/spotlight.py and the director): the words can be read, nothing is covered, and
the scene ends as it was written."""

from __future__ import annotations

import pytest

pytest.importorskip("manim")
from manim import DOWN, LEFT, UP, Circle, FadeIn, VGroup, tempconfig  # noqa: E402

from explainer import director as d  # noqa: E402
from explainer import spotlight as sp  # noqa: E402
from explainer.analysis import label, wrapped_label  # noqa: E402
from tests.test_director import Line  # noqa: E402

SAY = r"the Chicago Plan, \ 1933: \ deposits backed one for one by reserves at the central bank, and nothing else, \ then or since"


def boxes_apart(a, b):
    return a[1] <= b[0] or a[0] >= b[1] or a[3] <= b[2] or a[2] >= b[3]


def test_it_reads_words_and_leaves_pictures_alone():
    line = wrapped_label(SAY, 12.0, 20)
    assert sp.read(line, d.box, d.is_text)[0][0] == SAY
    assert sp.read(VGroup(line, Circle(radius=0.08)), d.box, d.is_text)
    assert sp.read(VGroup(line, Circle(radius=1.0)), d.box, d.is_text) is None
    assert sp.says_something(sp.read(line, d.box, d.is_text))
    assert not sp.says_something(sp.read(label("the haircut", font_size=20), d.box, d.is_text))


def test_a_dot_on_a_chart_is_not_a_bullet():
    line = wrapped_label(SAY, 5.0, 20)
    assert not sp.points_at(VGroup(Circle(radius=0.08).next_to(line, LEFT), line), d.box, d.is_text)
    assert sp.points_at(VGroup(Circle(radius=0.08).next_to(line, LEFT, buff=3.0), line), d.box, d.is_text)


def test_rooms_are_empty():
    blocks = [(-6.5, 0.0, -3.0, 3.0), (1.0, 6.5, 2.0, 3.0)]
    rooms = sp.rooms(blocks)
    assert rooms and all(boxes_apart(r, b) for r in rooms for b in blocks)


@pytest.mark.parametrize("n", (3, 9))
def test_said_large_then_filed_in_its_place(n):
    """With room to spare, and with a frame already full of lines, which make way and come back."""

    class S(d.DirectedScene):
        def construct(self):
            self.lines = VGroup(*[wrapped_label(SAY, 13.2, 21) for _ in range(n)]).arrange(
                DOWN, aligned_edge=LEFT, buff=0.36).move_to(UP * 0.2)
            homes = [m.get_center().copy() for m in self.lines]
            self.seen = []
            self._vo = Line(self, 8.0 * n, {str(i): 8.0 * i for i in range(n)})
            for i, m in enumerate(self.lines):
                self.wait(max(0.0, 8.0 * i - self.renderer.time) + 0.05)
                self.play(FadeIn(m))
                if self._big:
                    big = self._big[0]
                    self.seen.append(big.words[0].font_size)
                    b = d.box(big)
                    others = [d.box(x) for x in self.mobjects if x is not big and x is not self._frame()]
                    assert all(boxes_apart(b, o) for o in others if o)
                    assert abs(b[0]) < 7.1 and abs(b[1]) < 7.1 and abs(b[2]) < 4 and abs(b[3]) < 4
            self.wait(4)
            assert self._big is None
            assert all(m in self.mobjects for m in self.lines)
            assert all(abs(m.get_center() - h).max() < 1e-6 for m, h in zip(self.lines, homes))

    with tempconfig({"dry_run": True, "quality": "low_quality", "disable_caching": True, "frame_rate": 10}):
        s = S()
        s.render()
    assert len(s.seen) >= n - 2 and min(s.seen) >= sp.READ - 0.1


def test_a_row_of_a_table_is_not_a_sentence():
    row = [(t, None, 20.0, (x, x + 1.0, 0.0, 0.3)) for x, t in enumerate(["autoscaled", "71 percent", "4.2", "1.9"])]
    assert not sp.says_something(row)
    assert sp.size(row) == 20.0 and sp.size(row[2:]) == 20.0
    assert sp.says_something([("the bank fails if enough people run", None, 20.0, (0.0, 4.0, 0.0, 0.3))])


def test_steps_of_a_drawing_stay_with_their_arrows():
    steps = [("one", (0, 1, 0, 1)), ("two", (2, 3, 0, 1))]
    label, line = ("name", (-1.3, -0.3, 0, 1)), ("a line said", (0, 5, -3, -2.5))
    from explainer import spotlight
    free, held = spotlight.loose([*steps, label, line], [(1.08, 1.92, 0.4, 0.6)])
    assert [m for m, _ in free] == ["a line said"] and len(held) == 3
    assert spotlight.loose([*steps, line], [])[1] == []


def test_the_lines_of_a_quotation_are_one_paragraph():
    from explainer.spotlight import quoted

    lines = [("``if it were", "c", 21, 0), ("half as fast.''", "c", 21, 0), ("--- John Backus", "g", 18, 0)]
    assert [t for t, *_ in quoted(lines)] == ["``if it were half as fast.''", "--- John Backus"]
    assert quoted(lines[:1] + lines[2:]) == lines[:1] + lines[2:]       # never closed: left as it was


def test_an_axis_may_leave_a_tick_unnamed():
    from explainer.ai.viz import readable_axes

    readable_axes([0, 1], [0, 1], x_length=4, y_length=3, xticks=[0, 1], yticks=[0, 0.5, 1],
                  yfmt=lambda v: "" if v == 1 else f"{v}")


def test_a_wrapped_line_may_start_with_a_bracket():
    """"clipped to [0, 1]" broken before the bracket: LaTeX would take "[0, 1]" for the length of the line break."""
    from explainer.analysis import wrapped_label

    t = wrapped_label(r"magnitudes; the display is clipped to [0,1] and [2,3] or [4,5] here", 2.0, font_size=30)
    assert t.height > 1 and "tabular" in t.tex_string
