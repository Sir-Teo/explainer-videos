"""The Works' fund family: the fee war, the investor's arithmetic, Sharpe's identity, luck and hedge fund fees."""

from explainer.industry.works import fund


def test_keeping_the_fee_earns_more_while_cutting_grows_assets():
    f = fund.Family()
    keep, trim, cut = (f.outcome(x, 20) for x in (0.0060, 0.0045, 0.0030))
    assert keep["profit"] > trim["profit"] > cut["profit"]
    assert cut["aum"] > trim["aum"] > keep["aum"] > f.aum0
    assert keep["flow_rate"] < 0 and abs(cut["flow_rate"]) < 1e-12


def test_a_crash_hurts_the_low_fee_firm_most():
    f = fund.Family()
    crash = [0.06, 0.06, -0.30] + [0.06] * 7
    assert f.outcome(0.0030, 10, crash)["profit"] < 0 < f.outcome(0.0060, 10, crash)["profit"]
    assert abs(f.lowest_fee() - 0.0035) < 1e-12


def test_investor_and_sharpe_arithmetic():
    assert fund.grow(10_000, 0.0, 30) > fund.grow(10_000, 0.0005, 30) > fund.grow(10_000, 0.006, 30)
    s = fund.sharpe(0.06, 0.0005, 0.0064)
    assert abs(s["gap"] - 0.0059) < 1e-12 and s["index"] > s["active"]


def test_luck_matches_coin_tosses():
    lk = fund.luck(1000, 10)
    assert lk["streak"][1] > lk["streak"][5] > lk["streak"][9] >= 0
    assert lk["expected"][5] == 1000 / 32 and sum(lk["hist"]) == 1000


def test_hedge_fund_fees_and_layers():
    assert abs(fund.two_and_twenty(0.08) - 0.048) < 1e-12
    assert fund.fund_of_funds(0.08) < fund.two_and_twenty(0.08)
    assert fund.two_and_twenty(0.01) < 0
    assert abs(fund.compound([10, -10]) - (-1.0)) < 1e-9


def test_operating_leverage():
    lv = fund.leverage(100, 60, 0.8, 0.2)
    assert lv["profit"] < lv["profit0"] * 0.8 and lv["margin"] < lv["margin0"]
