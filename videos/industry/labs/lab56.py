"""Lab 56: solar's learning curve fitted; the Works' four technologies and what a budget buys down their curves; IRENA's
levelized costs and DOE's battery packs; the levelized cost of solar, gas and nuclear at each cost of capital; the solar
chain's prices and losses; GE Vernova's businesses; capacity by country; electric cars; America's power in 2025;
hydrogen's arithmetic and Vogtle's cost; the listed companies; and the EIA's solar outlooks scored, with this series'
call."""

from explainer.industry.works import transition
from videos.coursekit import labs
from videos.industry.industry56.compute import results, techs

TITLE = "The energy transition: learning curves and the cost of money"
GOAL = ("Fit a learning curve to fifty years of solar prices; spend a subsidy budget down four technologies' curves and see "
        "which reach parity; price a solar farm, a gas plant and a nuclear plant at different costs of capital; cost a "
        "kilogram of hydrogen; and score a decade of official solar forecasts.")
TASKS = [
    "With techs() and Tech.with_(rate=r), recompute each technology's buydown() at half and at one and a half times its "
    "assumed learning rate. Which technology's cost is most sensitive to the rate, and why does a slow learner become "
    "impossible rather than merely expensive?",
    "With transition.lcoe(capex, fixed_om, cf, years, rate, fuel), find the cost of capital at which the Works' solar farm "
    "(1,100 $/kW, 20 $/kW-yr, 24%, 30 years) costs the same as its gas plant (1,100 $/kW, 15 $/kW-yr, 55%, fuel 22.75 "
    "$/MWh). How does the answer change if gas costs 6 dollars per MMBtu instead of 3.5?",
    "With transition.hydrogen(power, kwh_per_kg, capex, utilization), map the cost of a kilogram for power from 10 to 60 "
    "$/MWh and utilization from 20% to 90%. Which combinations beat 1.5 dollars, and are they plausible from solar alone?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("solar modules: price 1975 / 2025 (US$ per W)", f"{H['p0']:.1f} / {H['p1']:.2f}")
    lab_.row("learning rate fitted; doublings; R^2", f"{H['lr']:.1f}%; {H['doublings']:.1f}; {H['r2']:.2f}")
    U = R["run"]
    for t in U["techs"]:
        lab_.row(f"the Works: {t['name']}", f"parity at {t['parity']:,.0f}; buydown ${t['buydown']:.1f}bn")
    for k, plan in U["plans"].items():
        lab_.row(f"plan '{k}'", "; ".join(o["name"] + (" parity" if o["parity"] else f" {100 * o['share']:.0f}%") for o in plan))
    lab_.row("solar's historic spending on modules; above today's price", f"${U['hist_spend']:,.0f}bn; ${U['hist_learn']:,.0f}bn")
    C = R["curves"]
    lab_.row("IRENA levelized cost 2010 -> latest: solar / onshore / offshore ($/MWh)",
             " / ".join(f"{v[2010]:.0f} -> {v[max(v)]:.0f}" for v in C["lcoe"].values()))
    lab_.row("DOE battery pack 2008 / 2023 ($/kWh, 2023 dollars); learning rate", f"{C['bat'][2008]:,.0f} / {C['bat'][2023]:,.0f}; {C['bat_lr']:.1f}%")
    lab_.row("Vogtle: Georgia Power's cost per kW", f"${C['vog_kw']:,.0f}")
    K = R["capital"]
    for r_, d in K["lc"].items():
        lab_.row(f"levelized cost at {100 * r_:.0f}%: solar / gas / nuclear ($/MWh)", " / ".join(f"{d[k]['total']:.0f}" for k in ("solar", "gas", "nuclear")))
    S = R["solar"]
    lab_.row("Daqo polysilicon price 2023 / 2025 ($/kg)", f"{S['asp'][2023]} / {S['asp'][2025]}")
    lab_.row("First Solar: GW sold; revenue per W; 45X credits; pre-tax", f"{S['fs_sold']}; ${S['fs_per_w']:.2f}; ${S['credits']:,.0f}m; ${1000 * S['fs_pre']:,.0f}m")
    W = R["wind"]
    lab_.row("GE Vernova wind EBITDA 2023 / 2025; grid revenue 2023 / 2025 ($m)", f"{W['windeb'][2023]} / {W['windeb'][2025]}; {W['grid23']} / {W['grid25']}")
    Cp = R["capacity"]
    lab_.row(f"China's share of world solar / wind capacity, {Cp['year']}", f"{Cp['china_share']:.0f}% / {Cp['china_wind']:.0f}%")
    B = R["batteries"]
    lab_.row(f"electric cars' share of new sales, {B['ev_year']}: world / China / Europe / US", f"{B['share_last']} / {B['share_cn']} / {B['share_eu']} / {B['share_us']}%")
    Sy = R["system"]
    lab_.row("US 2025: solar generation; share of all", f"{Sy['solar_total']:.0f} TWh; {Sy['solar_share']:.1f}%")
    Hd = R["hard"]
    lab_.row("hydrogen: base / cheap power / ideal; from gas ($/kg)", f"{Hd['h']['total']:.2f} / {Hd['h_cheap']['total']:.2f} / {Hd['h_ideal']['total']:.2f}; {Hd['grey']}")
    Cl = R["called"]
    for e, v in Cl["f25"].items():
        lab_.row(f"AEO {e}: US solar generation projected for 2025", f"{v:.0f} billion kWh (outcome {Cl['a25']:.0f}, {Cl['a25'] / v:.1f}x)")
    lab_.row("this series' call: US solar in 2026 above", f"{Cl['threshold']:.0f} TWh; probability {100 * Cl['prob']:.0f}%")
    assert 15 < H["lr"] < 35

    fig, (ax1, ax2) = labs.figure(2)
    ys = H["years"]
    ax1.loglog([H["cum"][y] for y in ys], [H["price"][y] for y in ys], color=labs.CYCLE[0], lw=1.8)
    ax1.set_title("Solar modules: price ($/W) against cumulative MW")
    for k, (e, v) in enumerate(Cl["aeo"].items()):
        xs = sorted(y for y in v if 2010 <= y <= 2030)
        ax2.plot(xs, [v[y] for y in xs], color="grey", lw=1, alpha=0.6)
    xa = sorted(Cl["actual"])
    ax2.plot(xa, [Cl["actual"][y] for y in xa], color=labs.CYCLE[1], lw=2.2, label="actual")
    ax2.set_title("EIA outlooks of US solar (bkWh) against the outcome")
    ax2.legend(fontsize=8)
    lab_.fig = fig
    lab_.note = ("Factory-made parts learn: solar a quarter cheaper for each doubling; so the cost of the transition is a "
                 "learning investment and the price of capital, the makers mostly lose money, the grid becomes the costly "
                 "part, and hydrogen and new nuclear are still far from parity.")
    _ = (transition, techs)
    return lab_
