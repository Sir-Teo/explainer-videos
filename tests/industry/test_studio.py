"""The Works' studio: the slate, the windows, amortization and the bundle."""

from explainer.industry.works import studio


def test_judgment_beats_chance_and_hits_carry_the_slate():
    s = studio.Slate()
    rnd, jud, per = s.run("random"), s.run("judgment"), s.run("perfect")
    assert rnd["ret"] < jud["ret"] < per["ret"]
    assert rnd["p_loss"] > jud["p_loss"] > per["p_loss"]
    assert jud["losers"] > 0.4                     # even a good studio's median film loses money
    assert 0.2 < jud["top_share"] < 0.4            # the year's biggest title is a large share of revenue
    assert s.median_multiple() < 1 < s.mean_multiple() * 1.05


def test_better_judgment_earns_more():
    r = [studio.Slate(noise=n).run("judgment")["profit"] for n in (0.5, 1.0, 2.0, 3.0)]
    assert r == sorted(r, reverse=True)


def test_windows_and_amortization_add_up():
    w = studio.windows(100.0)
    assert abs(sum(x for _, _, x in w) - 100.0) < 1e-9
    a = studio.amortize(80.0, [50, 20, 20, 10])
    assert abs(sum(x[1] for x in a) - 80.0) < 1e-9 and a[0][1] == 40.0


def test_bundling_gains_grow_with_channels():
    b2, b20, b60 = studio.bundle(2), studio.bundle(20), studio.bundle(60)
    g = [b["bundle"] / b["separate"] for b in (b2, b20, b60)]
    assert g[0] < 1.05 < g[1] < g[2]
    assert b60["served"] > b20["served"]


def test_streamer_arithmetic():
    assert studio.steady(2e6, 0.02) == 100e6
    assert abs(studio.lifetime(15.0, 0.025) - 600.0) < 1e-9
