"""The Works' report: the template (checklist and Board), and the model funeral home of Part 64."""

import math
from dataclasses import replace

from explainer.industry.works import report as R


def test_a_blank_report_is_all_gaps():
    r = R.blank("anything")
    assert len(r.checklist) == 15 and len(r.board) == 10
    assert R.coverage(r) == 0
    g = R.gaps(r)
    assert g["checklist"] == R.CHECKLIST and g["board"] == R.BOARD
    assert all(f == "gap" for _, f, _ in R.board_rows(r))


def test_filling_rows_closes_gaps():
    r = R.blank("anything")
    r.checklist["demand"] = "chapter 3"
    r.board["revenue pool"] = ("$1bn", "a source")
    assert math.isclose(R.coverage(r), 1 / 15)
    assert "demand" not in R.gaps(r)["checklist"] and "revenue pool" not in R.gaps(r)["board"]
    r.sources = [R.Source("a", "x", "filing"), R.Source("b", "y", "official"), R.Source("c", "z", "filing")]
    assert R.sources_by_kind(r) == {"filing": 2, "official": 1}


def test_the_home_adds_up():
    h = R.Home()
    y = R.home(h)
    assert math.isclose(y["burials"] + y["cremations"], h.calls)
    assert math.isclose(y["revenue"] - y["costs"], y["profit"])
    assert math.isclose(y["costs"], y["merchandise"] + y["labour"] + y["fixed"])
    # at the break-even volume the home makes nothing
    assert abs(R.home(replace(h, calls=y["break_even"]))["profit"]) < 1e-9


def test_cremation_lowers_revenue_per_funeral_and_volume_offsets_it():
    h = R.Home()
    d = R.mix(h, 0.01)
    assert math.isclose(d, -0.01 * (h.price_burial - h.price_cremation))
    v = R.volume_needed(h, 0.01)
    after = replace(h, cremation=h.cremation + 0.01, calls=h.calls * (1 + v))
    assert math.isclose(R.home(after)["revenue"], R.home(h)["revenue"])


def test_fixed_costs_make_profit_swing_more_than_volume():
    h = R.Home()
    base = R.home(h)["profit"]
    down = R.home(replace(h, calls=h.calls * 0.9))["profit"]
    assert (base - down) / base > 0.1 * 2      # a tenth fewer funerals cuts profit by more than a fifth
