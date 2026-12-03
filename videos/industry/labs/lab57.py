"""Lab 57: the Works' supply web with each chokepoint stopped for 30, 60, 90 and 180 days; the resin plant with more and
less stock and a smaller share; private against social resilience; the chokepoint table from the USGS, the IEA, ASML and
the FDA; the chip shortage in American assemblies, dealers' stocks and used-car prices; the Suez Canal, the Red Sea, the
Cape and the Panama Canal in PortWatch's transits; Europe's gas price; America's imports from China, Mexico and Vietnam;
factory construction and chip output; Intel's Ohio promise scored, with this series' call on the Suez Canal."""

from explainer.industry.works import world
from videos.coursekit import labs
from videos.industry.industry57.compute import results, web

TITLE = "Chokepoints: pulling links out of the supply web"
GOAL = ("Stop each chokepoint of the Works' web in turn and rank them by the final goods lost; see how stocks, shares and "
        "time change the answer; compare a firm's reason to buy a second source with society's; and read the real shocks "
        "in shipping, chip and trade data.")
TASKS = [
    "With web(**{name: share}) and world.simulate(w, {name: days}), find for the PA12 plant the smallest share of the "
    "resin market at which a 90-day outage costs nothing, and the smallest stock (world.with_slot(..., stock=s)) that "
    "does the same at its present share. Which is cheaper to provide, and who would pay for each?",
    "Rank the eight chokepoints by the loss from a 30-, 90- and 180-day outage (world.rank(w, days=d)). Which ones move "
    "up the ranking as the outage lengthens, and what in their slots (stock, switch, flex) explains it?",
    "With world.resilience(p, days, own, others, cost), find the yearly outage probability at which the fuel-line maker "
    "would buy a second source, and the probability at which society would. How does the gap change if the car makers' "
    "loss is 10% rather than 40% of a day's sales?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    U = R["run"]
    for r in U["r90"]:
        lab_.row(f"the Works: {r['node']} stopped 90 days", f"${r['loss']:,.1f}bn of final goods lost")
    for d, v in U["by_days"].items():
        lab_.row(f"worst three for {d} days", "; ".join(f"{r['node']} ${r['loss']:,.0f}bn" for r in v[:3]))
    lab_.row("PA12 plant, 90 days: 5 / 10 / 40 days of stock", f"${U['lean']:.0f}bn / ${U['pa_loss']:.0f}bn / ${U['full']:.0f}bn")
    lab_.row("PA12 plant at a 20% share", f"${U['dual']:.0f}bn")
    F = R["firms"]
    lab_.row("a second source: cost / private saving / social saving ($bn a year)",
             f"{F['cost']:.1f} / {F['res']['private']:.1f} / {F['res']['social']:.1f}")
    lab_.row("break-even outage chance: the firm / everyone", f"{F['p_firm']:.1f}% / {F['p_all']:.2f}%")
    T = R["table"]
    lab_.row("China's share: gallium / graphite / rare-earth mining; Congo's cobalt",
             f"{T['ga']:.0f}% / {T['gr']:.0f}% / {T['ree']:.0f}%; {T['co']:.0f}%")
    lab_.row("active-ingredient plants for the US: in the US / in China (2019)", f"{T['api_us']:.0f}% / {T['api_cn']:.0f}%")
    S = R["shortage"]
    lab_.row("US vehicle assemblies 2019 / 2021 / low (million a year)", f"{S['asm19']:.2f} / {S['asm21']:.2f} / {S['asm_low'][0]:.2f}")
    lab_.row("dealers' months of stock 2019 / low / latest", f"{S['inv19']:.2f} / {S['inv_low'][0]:.2f} / {S['inv_last']:.2f}")
    lab_.row("used-car CPI, January 2021 to the peak", f"+{100 * (S['used_peak'][0] / S['used_jan21'] - 1):.0f}%")
    Sh = R["shocks"]
    lab_.row("Suez, 25 March 2021 (transits)", f"{Sh['daily']['2021-03-25']:.0f}")
    lab_.row("Suez / Bab el-Mandeb / Cape, 2023 -> 2025 (a day)",
             f"{Sh['suez23']:.0f} -> {Sh['suez25']:.0f} / {Sh['bab23']:.0f} -> {Sh['bab25']:.0f} / {Sh['cape23']:.0f} -> {Sh['cape25']:.0f}")
    lab_.row("Panama 2022 / low / December 2024 (a day)", f"{Sh['pan22']:.0f} / {Sh['pan_low'][0]:.0f} / {Sh['pan24']:.0f}")
    lab_.row("Europe's gas 2019 / 2022 peak ($/MMBtu)", f"{Sh['gas19']:.1f} / {Sh['gas_peak'][0]:.0f}")
    I = R["imports"]
    lab_.row(f"US imports' share 2017 -> {I['last']}: China / Mexico / Vietnam",
             f"{I['cn17']:.1f} -> {I['cn_last']:.1f} / {I['mx17']:.1f} -> {I['mx_last']:.1f} / {I['vn17']:.1f} -> {I['vn_last']:.1f}%")
    St = R["states"]
    lab_.row("US factory construction 2019 / peak / latest ($bn a year)", f"{St['mc19']:.0f} / {St['mc_peak'][0] / 1000:.0f} / {St['mc_last']:.0f}")
    lab_.row("US chip output index 2019 / 2022 / 2025", " / ".join(f"{St['chips_y'][y]:.0f}" for y in (2019, 2022, 2025)))
    Cl = R["called"]
    lab_.row("Intel Ohio: production promised / construction slowed", f"end of {Cl['promised']} / {Cl['slowed']}")
    lab_.row("this series' call: Suez, H2 2027, below", f"{Cl['threshold']:.0f} a day; probability {100 * Cl['prob']:.0f}%")
    assert U["r90"][0]["loss"] > U["r90"][-1]["loss"] >= 0

    fig, (ax1, ax2) = labs.figure(2)
    w = web()
    for k, d in enumerate((30, 60, 90, 180)):
        r = world.rank(w, days=d, horizon=400)
        names = [x["node"] for x in sorted(r, key=lambda x: x["node"])]
        loss = {x["node"]: x["loss"] for x in r}
        ax1.plot(range(len(names)), [loss[n] for n in names], marker="o", color=labs.CYCLE[k % len(labs.CYCLE)], lw=1.4,
                 label=f"{d} days")
    ax1.set_xticks(range(len(names)))
    ax1.set_xticklabels(names, rotation=60, ha="right", fontsize=7)
    ax1.set_title("Final goods lost ($bn) by chokepoint and outage")
    ax1.legend(fontsize=8)
    for k, c in enumerate(("Suez Canal", "Bab el-Mandeb Strait", "Cape of Good Hope", "Panama Canal")):
        m = Sh["monthly"][c]
        xs = sorted(x for x in m if x >= 2021)
        ax2.plot(xs, [m[x] for x in xs], color=labs.CYCLE[k % len(labs.CYCLE)], lw=1.6, label=c)
    ax2.set_title("Transit calls a day (IMF PortWatch)")
    ax2.legend(fontsize=8)
    lab_.fig = fig
    lab_.note = ("A chokepoint's damage depends less on its size than on the stock behind it, how long it lasts and whether "
                 "anyone else can make the thing; markets buy fewer spares than society would, because the buyer bears the "
                 "cost and others most of the benefit.")
    return lab_
