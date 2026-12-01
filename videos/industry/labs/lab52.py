"""Lab 52: the Works' college priced one way and with aid; tuition then and now; a university's accounts; list against net
price; why costs rise (Baumol, spending around teaching, Bowen); who pays (states and loans); seventy-six years of
enrolment; for-profit colleges; schools, apps and tutors; research, hospitals and scarcity; the listed companies and
education abroad; and NCES's 2014 enrolment projection scored, with this series' call."""

from explainer.industry.works import university
from videos.coursekit import labs
from videos.industry.industry52.compute import college, results

TITLE = "Education: why the price of a degree keeps rising"
GOAL = ("Price a class of a thousand from six thousand applicants, one price for all or a high list price with aid; read "
        "a university's accounts and see how little of them is teaching; follow state money and student loans; see why a "
        "service whose productivity does not grow gets dearer; and score an official forecast of enrolment.")
TASKS = [
    "With college().admit(70_000, need=1.0, merit=m), raise merit aid m from 0 to 12,000 dollars a standard deviation. Plot "
    "revenue, the class's average ability and the share from families under $60,000. At what m does the class stop getting "
    "abler, and what has it cost?",
    "With college().with_(efc_share=x), change how much of their income families are expected to pay (x from 0.2 to 0.6). "
    "How do revenue, the discount and the share who pay the list price move at a $70,000 list price with need aid?",
    "With university.baumol(years, productivity), find how many years it takes for teaching's relative price to double "
    "when goods' productivity grows 1%, 2% and 3% a year. Compare with the tuition index's rise against all prices since "
    "1978 in this lab's table: how much of it could Baumol explain?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("public tuition and fees 1963-64 / 2023-24 (current $); in 2023-24 $", f"${H['pub64']:,.0f} / ${H['pub24']:,.0f}; "
             f"${H['pub64_real']:,.0f} / ${H['pub24_real']:,.0f}")
    lab_.row("private non-profit tuition 2023-24; with room and board", f"${H['np24']:,.0f}; ${H['cost_np24']:,.0f}")
    lab_.row(f"tuition CPI / all-items CPI since {int(H['k0'])}", f"{H['tu_ratio']:.1f}x / {H['cpi_ratio']:.1f}x")
    U = R["run"]
    for k, v in U["schemes"].items():
        lab_.row(f"the Works: {k}", f"${v['revenue'] / 1e6:.1f}m; ability {v['ability']:.2f}; lower-income {100 * v['poor_share']:.0f}%; "
                 f"discount {100 * v['discount']:.0f}%; pay list {100 * v['paying_list']:.0f}%")
    lab_.row("the Works: best single price; 1,500 seats (ability, revenue)", f"${U['best']:,.0f}; {U['big']['ability']:.2f}, ${U['big']['revenue'] / 1e6:.1f}m")
    lab_.row("the Works: everyone pays $20,000 (ability; revenue; shortfall)", f"{U['cheap']['ability']:.2f}; ${U['cheap']['revenue'] / 1e6:.0f}m; "
             f"${-U['cheap']['surplus'] / 1e6:.0f}m")
    assert U["schemes"]["list and need-based aid"]["revenue"] > U["schemes"]["one price, $35,000"]["revenue"]
    A = R["accounts"]
    lab_.row("public colleges 2021-22: revenue; tuition; state; hospitals ($bn)", f"{A['pub_rev']['total']:.1f}; {A['pub_rev']['tuition']:.1f}; "
             f"{A['pub_rev']['state_approp']:.1f}; {A['pub_rev']['hospital']:.1f}")
    lab_.row("public colleges: instruction, share of spending", f"${A['pub_exp']['instruction']:.1f}bn, {100 * A['pub_exp']['instruction'] / A['pub_exp']['total']:.0f}%")
    lab_.row("private non-profits: revenue; net tuition; gifts and grants ($bn)", f"{A['pnp_rev']['total']:.1f}; {A['pnp_rev']['tuition']:.1f}; "
             f"{A['pnp_rev']['gifts_grants']:.1f}")
    L = R["listnet"]
    lab_.row("new students with an institutional grant: private / public / for-profit", f"{L['np_share']}% / {L['pub_share']}% / {L['fp_share']}%")
    lab_.row("average institutional grant: private / public", f"${L['np_avg']:,.0f} of ${L['np_tuition']:,.0f}; ${L['pub_avg']:,.0f} of ${L['pub_tuition']:,.0f}")
    C = R["costs"]
    lab_.row("Baumol (Works, 2% a year): teaching's relative price after 40 years", f"{C['baumol']['relative'][-1]:.2f}x")
    lab_.row("public colleges' spending growth 2009-10 to 2021-22: instruction / hospitals / total",
             " / ".join(f"{100 * (C['growth'][k][1] / C['growth'][k][0] - 1):.0f}%" for k in ("instruction", "hospital", "total")))
    W = R["whopays"]
    lab_.row("state appropriations per public student, 2021-22 $: 2007-08 / 2011-12 / 2021-22",
             f"${W['sa_real'][2008]:,.0f} / ${W['sa_real'][2012]:,.0f} / ${W['sa_real'][2022]:,.0f}")
    lab_.row("student loans outstanding (latest)", f"${W['loans'][max(W['loans'])]:.2f}tn")
    lab_.row("new full-time students borrowing: for-profit / private / all", f"{W['loan_fp']}% / {W['loan_np']}% / {W['loan_all']}%")
    T = R["traffic"]
    lab_.row("fall enrolment 1947 / 2010 / 2023 (m)", f"{T['total'][1947]:.2f} / {T['total'][2010]:.2f} / {T['total'][2023]:.2f}")
    F = R["forprofit"]
    lab_.row("for-profit enrolment peak / latest (m)", f"{F['peak_v']:.2f} ({F['peak']}) / {F['last']:.2f} ({F['last_y']})")
    S = R["schools"]
    lab_.row("public schools: spending; pupils; per pupil", f"${S['k12_total']:.0f}bn; {S['k12_enrol']:.1f}m; ${S['per_pupil']:,.0f}")
    lab_.row("New Oriental staff, May 2021 / May 2022", f"{S['emp21']:,} / {S['emp22']:,}")
    Ls = R["landscape"]
    lab_.row("listed companies' revenue, total ($bn)", f"{sum(c['revenue'] for c in Ls['companies'] if c['revenue']):.1f}")
    Cl = R["called"]
    lab_.row("NCES 2014 projection for fall 2022 vs actual (m)", f"{Cl['proj22']:.1f} vs {Cl['act22']:.1f}")
    lab_.row("this series' call: tuition CPI beats all items, 12 months to Dec 2027", f"won {Cl['wins']} of {Cl['years']}; probability {100 * Cl['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    fr = U["front"]
    ax1.plot([a for _, a, _ in fr], [r / 1e6 for _, _, r in fr], color=labs.CYCLE[0], lw=1.8, label="one price for all")
    for i, (k, v) in enumerate(U["schemes"].items()):
        if k.startswith("list"):
            ax1.plot([v["ability"]], [v["revenue"] / 1e6], "o", color=labs.CYCLE[i + 1], label=k)
    ax1.set_title("The Works' college: revenue ($m) against ability")
    ax1.legend(fontsize=7)
    yrs = sorted(Cl["actual"])
    ax2.plot(yrs, [Cl["actual"][y] for y in yrs], color=labs.CYCLE[0], lw=1.8, label="actual")
    ax2.plot([2011, 2017, 2022], [Cl["act11"], Cl["proj17"], Cl["proj22"]], color=labs.CYCLE[1], lw=1.8, marker="o", label="projected in 2014")
    ax2.set_title("Fall enrolment, millions")
    ax2.legend(fontsize=8)
    lab_.fig = fig
    lab_.note = ("A college sells places in a class, and the class is part of the product. A high list price with aid charges "
                 "each family closer to what it can pay; teaching's productivity barely grows, so its relative price rises with "
                 "wages; and when states pay less per student, tuition and borrowing make up the difference.")
    _ = (university, college)
    return lab_
