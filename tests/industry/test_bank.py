"""The Works' bank: a loan book grown through a boom, the spread as rates move, a bond's price and a run."""

from explainer.industry.works import bank


def test_fast_growth_flatters_the_boom_and_breaks_the_bank():
    b = bank.Bank()
    slow, fast = b.run(0.05), b.run(0.30)
    assert fast["boom_roe"] > slow["boom_roe"]
    assert slow["failed_at"] is None and fast["failed_at"] is not None
    assert fast["cum_profit"] < slow["cum_profit"]


def test_moderate_growth_is_best_and_losses_rise_with_growth():
    b = bank.Bank()
    best = max((0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30), key=lambda g: b.run(g)["cum_profit"])
    assert 0.05 <= best <= 0.15
    assert b.vintage_loss(0.04) < b.vintage_loss(0.10) < b.vintage_loss(0.30)


def test_loyal_deposits_widen_the_margin_as_rates_rise():
    assert bank.margin(0.05, beta=0.4) > bank.margin(0.05, beta=0.7)
    assert bank.margin(0.05, beta=0.4) > bank.margin(0.0, beta=0.4)


def test_bonds_fall_as_rates_rise_and_longer_bonds_fall_more():
    assert abs(bank.bond_value(0.015, 10, 0.015) - 100) < 1e-9
    assert bank.bond_value(0.015, 30, 0.045) < bank.bond_value(0.015, 10, 0.045) < bank.bond_value(0.015, 2, 0.045) < 100


def test_a_run_pays_the_first_in_line_and_insurance_pays_everyone():
    q = bank.run_queue(cash=10, other=95, fire_sale=0.2)
    assert q[0] == 1.0 and q[-1] == 0.0 and sum(1 for x in q if x == 1.0) == 17
    assert all(x == 1.0 for x in bank.run_queue(cash=10, other=95, fire_sale=0.2, insured=1.0))
    assert all(x == 1.0 for x in bank.run_queue(cash=10, other=95, fire_sale=0.0))
