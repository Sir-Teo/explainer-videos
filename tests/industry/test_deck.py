"""The Works' price deck (explainer/industry/works/world.py): later model companies buy at earlier ones' prices."""

import pytest

from explainer.industry.works import airline, freight, ship, world


def test_base_deck_returns_each_models_own_default():
    p = world.deck_prices()
    assert p["diesel"][0] == pytest.approx(freight.Truck().diesel, abs=0.01)
    assert p["ship fuel"][0] == pytest.approx(600.0)
    assert p["seat-mile"][0] == pytest.approx(airline.Flight().casm)
    assert p["ship's best speed"][0] == pytest.approx(ship.best_speed())


def test_oil_shock_passes_down_the_chain():
    rows = {r["item"]: r for r in world.pass_through(crude=100.0)}
    assert rows["jet fuel"]["change"] > 25 and rows["diesel"]["change"] > 15
    assert 0 < rows["seat-mile"]["change"] < rows["jet fuel"]["change"]      # fuel is a fraction of an airline's cost
    assert 0 < rows["truck mile"]["change"] < rows["diesel"]["change"]
    assert rows["ship's best speed"]["after"] < rows["ship's best speed"]["before"]   # dearer fuel: slow steaming
    assert rows["electricity"]["change"] == 0 and rows["wafer"]["change"] == 0       # oil does not set power here


def test_gas_shock_reaches_power_steel_and_chips():
    rows = {r["item"]: r for r in world.pass_through(gas=7.0)}
    assert rows["electricity"]["change"] > 20
    assert rows["steel (minimill)"]["change"] > 0 and rows["wafer"]["change"] > 0
    assert rows["ethylene (ethane cracker)"]["change"] > 0     # ethane is priced as gas
    assert rows["seat-mile"]["change"] == 0


def test_rates_reach_the_airliners_rent():
    rows = {r["item"]: r for r in world.pass_through(policy=0.06)}
    assert rows["loan rate"]["after"] == pytest.approx(0.08)
    assert rows["airliner rent"]["change"] > 10


def test_power_price_rises_with_load():
    assert world.power_price(3.5, 1.05) > world.power_price(3.5, 1.0) > world.power_price(3.5, 0.8)
