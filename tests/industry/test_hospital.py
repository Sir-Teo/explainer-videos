"""The Works' hospital: public payers below cost, private payers above it, a service line that loses money, how each way of
paying changes the length of a stay, and five years of wages against public prices."""

from explainer.industry.works import hospital


def test_the_mix_carries_the_margin():
    h = hospital.Hospital()
    y = h.year()
    by = y["by_payer"]
    assert 0 < y["margin"] < 0.06
    assert by["Medicare"]["margin"] < 0 and by["Medicaid"]["margin"] < 0 and by["uninsured"]["margin"] < 0
    assert by["commercial"]["margin"] > -(by["Medicare"]["margin"] + by["Medicaid"]["margin"] + by["uninsured"]["margin"])
    assert abs(sum(v["revenue"] for v in by.values()) - y["revenue"]) < 1e-3
    # more privately insured patients, a higher margin
    richer = dict(h.mix)
    richer["commercial"] += 0.05
    richer["Medicaid"] -= 0.05
    assert h.year(mix=richer)["margin"] > y["margin"]


def test_closing_a_losing_line_raises_the_margin():
    h = hospital.Hospital()
    assert h.line()["loss"] < 0
    assert h.year(close_line=True)["margin"] > h.year()["margin"]


def test_each_way_of_paying_rewards_something_different():
    h = hospital.Hospital()
    assert h.incentive("per day", 6.0) > h.incentive("per day", 3.0)
    assert h.incentive("per case", 3.0) > h.incentive("per case", 6.0)
    assert h.incentive("per service", 6.0) > h.incentive("per service", 3.0)
    assert h.incentive("per head", 3.0) > h.incentive("per head", 6.0)


def test_wages_squeeze_and_the_levers():
    h = hospital.Hospital()
    nothing = h.budget(0.0)["path"]
    assert nothing[-1]["margin"] < 0 < nothing[0]["margin"]
    assert all(a["margin"] > b["margin"] for a, b in zip(nothing, nothing[1:]))
    best = max((r / 100 for r in range(0, 13)), key=lambda r: h.budget(r)["final"])
    assert 0.04 <= best <= 0.08
    # a raise above what insurers tolerate loses privately insured patients
    steep = h.budget(0.10)
    assert steep["path"][-1]["commercial_share"] < h.mix[2][1]
    assert steep["final"] < h.budget(best)["final"]
    cut = h.budget(0.03, staff_cut=0.05)["path"]
    plain = h.budget(0.03)["path"]
    assert cut[0]["margin"] > plain[0]["margin"] and cut[-1]["margin"] < cut[0]["margin"]
