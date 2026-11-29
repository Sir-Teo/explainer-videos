"""Lab 37: the Works' cloud region by buffer, server life and power price; a megawatt's dollar; pooling; the AI hall by
chip life and rent; a landlord's yield; the clouds' segments, backlogs and capital spending; data-centre construction;
electricity forecasts against estimates; and this series' call."""

from explainer.industry.works import cloud
from videos.coursekit import labs
from videos.industry.industry37.compute import results

TITLE = "Cloud and data centres: factories for computing, built a year ahead"
GOAL = ("Run a cloud region for eight years and find the buffer that earns the most; price a megawatt's dollar; change the "
        "servers' assumed life; pool customers' peaks; test an AI hall against its chips' life and rent; price a landlord's "
        "hall; read the clouds' segments, backlogs and capital spending; and score two official forecasts of data centres' "
        "electricity.")
TASKS = [
    "With cloud.Region(leave=l).sweep(), lower the share of turned-away customers who never return from 50% to 20% and "
    "raise it to 80%. How does the best buffer move, and why does a market where customers can easily switch reward "
    "building ahead?",
    "With cloud.pooling(n, cv=c), find how many independent customers a cloud needs to keep 90% of its capacity busy "
    "when each customer's demand varies by a quarter of its average, and by a whole average. What does that say about "
    "customers whose demand is very spiky, like AI training?",
    "With cloud.Region(servers_mw=90e6, revenue_mw=45e6, opex_mw=4e6, server_life=L).simulate(0.05), find the rent per "
    "megawatt at which an AI hall whose chips last four years earns the same margin as an ordinary hall written off over "
    "six. How much faster must the chips' rent fall before the AI hall is the worse business?",
]


def run(seed=0):
    lab = labs.Lab()
    R = results()

    H = R["hook"]
    lab.row("AWS: net sales 2013 / 2015 / 2025, $bn", f"{H['aws'][2013]:.2f} / {H['aws'][2015]:.2f} / {H['aws'][2025]:.1f}")
    lab.row("AWS's share of segment operating income 2015; of Amazon's operating income 2025",
            f"{100 * H['awsop'][2015] / H['seg15']:.0f}%; {100 * H['awsop'][2025] / H['op25']:.0f}%")
    U = R["run"]
    S = U["sweep"]
    for b in (-0.2, -0.15, 0.0, U["best"], 0.2, 0.4, 0.6):
        lab.row(f"the Works' region, buffer {100 * b:+.0f}%: profit over 8 years; capacity used; demand turned away",
                f"${S[b]['profit'] / 1e9:.2f}bn; {100 * S[b]['utilization']:.1f}%; {100 * S[b]['lost']:.1f}%")
    best = max(S, key=lambda k: S[k]["profit"])
    assert best == U["best"] and 0 <= best <= 0.15
    lab.row("operating margin with servers written off over 4 / 5 / 6 years", " / ".join(f"{100 * U['life'][k]['margin']:.0f}%" for k in (4, 5, 6)))
    D = R["hall"]["dollar"]
    lab.row("a megawatt's dollar at 75% use: servers, hall, power, staff, profit (cents)",
            ", ".join(f"{100 * D[k] / D['revenue']:.0f}" for k in ("servers", "hall", "energy", "opex", "profit")))
    P = R["pooling"]
    lab.row("utilization pooled across 1 / 10 / 100 / 1,000 / 10,000 customers", " / ".join(f"{100 * P[n]['util_pooled']:.0f}%" for n in (1, 10, 100, 1000, 10000)))
    A = R["ai"]
    lab.row("AI hall: margin with chips lasting 3 / 4 / 5 / 6 years", " / ".join(f"{100 * A['life'][k]:.0f}%" for k in (3, 4, 5, 6)))
    lab.row("AI hall: margin with rent 0 / 10 / 20 / 30% lower", " / ".join(f"{100 * v:.0f}%" for v in A["cut"].values()))
    L = R["landlords"]
    lab.row("Digital Realty: rent a sq ft, small leases; big leases", f"${1e3 * L['small'][1] / L['small'][0]:.0f}; ${1e3 * L['big'][1] / L['big'][0]:.0f}")
    lab.row("a landlord's yield on cost at $180 a kW a month: before and after depreciation",
            f"{100 * L['colo']['yield_']:.1f}%; {100 * L['colo']['after_dep']:.1f}%")
    C = R["clouds"]
    lab.row("third quarter of 2026: AWS growth; Google Cloud growth",
            f"{100 * (C['q3']['aws'] / C['q3']['aws_prev'] - 1):.0f}%; {100 * (C['q3']['gc'] / C['q3']['gc_prev'] - 1):.0f}%")
    lab.row("backlogs: Microsoft; Oracle; Google Cloud, $bn", f"{C['backlog']['microsoft']}; {C['backlog']['oracle']}; {C['backlog']['google']}")
    T = R["capex"]["total"]
    lab.row("capital spending of the five largest builders, 2015 / 2020 / latest, $bn", f"{T[2015]:.0f} / {T[2020]:.0f} / {T[2025]:.0f}")
    Tr = R["traffic"]
    lab.row("US data-centre construction, latest month, $bn a year", f"{Tr['dc'][max(Tr['dc'])]:.1f}")
    Pw = R["power"]
    lab.row("data centres' electricity: 2006 / 2014 / 2024 / 2030 forecast, TWh", f"{Pw['epa06']} / {Pw['lb14']} / {Pw['lb24']} / {Pw['lb30']}")
    Cl = R["called"]
    lab.row("EPA 2007: more than 100 TWh by 2011; LBNL 2016: 73 TWh in 2020", f"estimates: {Cl['lb14']} in 2014; about {Cl['lb17']} around 2017, {Cl['lb24']} in 2024")
    lab.row(f"this series' call: September 2027 data-centre construction at least ${Cl['target']:.0f}bn",
            f"{Cl['dc_last']:.1f}bn in {Cl['dc_month']}; needs {100 * (Cl['target'] / Cl['dc_last'] - 1):.0f}% more; probability {100 * Cl['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    xs = sorted(S)
    ax1.plot([100 * b for b in xs], [S[b]["profit"] / 1e9 for b in xs], color=labs.GREEN, lw=1.8)
    ax1.set_xlabel("buffer over the rule, %")
    ax1.set_title("The Works' region: profit over eight years, $bn")
    dc = Tr["dc"]
    ks = sorted(dc)
    ax2.plot(ks, [dc[k] for k in ks], color=labs.BLUE, lw=1.6)
    ax2.set_title("US data-centre construction, $bn a year")
    lab.fig = fig
    lab.note = ("A cloud orders its capacity a year ahead and runs partly empty on purpose; its largest cost is servers, whose "
                "assumed life moves its profit; pooling favours the biggest; and power, a small cost, is now the hard limit.")
    _ = cloud
    return lab
