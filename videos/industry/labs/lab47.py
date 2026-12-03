"""Lab 47: the Works' leveraged buyout with and without a recession; where a buyout's gain comes from; RJR Nabisco's interest
bill; a fund's drawdowns, fees, carry and J-curve; KKR's and Blackstone's fund records; Form PF; a manager's revenue; the
venture power law, dilution and preferences; private credit; and KKR's 2015 marks scored, with this series' call."""

from explainer.industry.works import buyout
from videos.coursekit import labs
from videos.industry.industry47.compute import results

TITLE = "Private equity and venture capital: other people's money, borrowed"
GOAL = ("Structure a buyout and survive a recession; split a buyout's gain into growth, the multiple and debt repaid; follow "
        "a fund's cash through fees and carry; read fund records, Form PF and a manager's revenue; simulate a venture "
        "portfolio; and score a fund's valuations as forecasts.")
TASKS = [
    "With buyout.Deal(covenant=c).sweep(), loosen the covenant from 1.5x to 1.2x interest. Where does the cliff move, and does "
    "the best amount of debt at a 30% chance of recession rise or fall? Who gains from a looser covenant, and who loses?",
    "With buyout.Fund(gross_moic=m).run(), find the gross multiple at which the investors' net IRR first reaches the 8% "
    "hurdle, and the share of the deals' profit that fees and carry take at 1.5x, 2.0x and 3.0x.",
    "With buyout.venture(alpha=a), make the winners' tail thinner (alpha 1.15 to 2.0). How do the median fund, the mean fund "
    "and the share of funds that lose money change? What would that do to how venture firms pick companies?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("KKR's 1976 Fund: put in -> paid back; multiple; net IRR", f"${H['f76']['commit']}m -> ${H['f76']['value']}m; {H['f76']['moic']}x; {H['f76']['net']}%")
    U = R["run"]
    for lv in U["levs"]:
        c, s = U["runs"][lv]["calm"], U["runs"][lv]["storm"]
        lab_.row(f"the Works: {lv:.0f}x debt, equity; calm multiple (IRR); with a recession",
                 f"${c['equity']:.0f}m; {c['moic']:.2f}x ({100 * c['irr']:.1f}%); " + ("lost to the lenders" if s["default"] else f"{s['moic']:.2f}x"))
    lab_.row("best debt at a 30% chance of recession; the cliff", f"{U['best_exp']:.1f}x; {U['cliff']:.1f}x")
    assert U["sweep"][U["best_exp"]]["expected"] >= U["sweep"][0.0]["expected"]
    b = R["arith"]["bridge"]
    lab_.row("4x deal's gain: growth / multiple / debt repaid / fees ($m)", f"{b['growth']:.0f} / {b['multiple']:.0f} / {b['paydown']:.0f} / {b['fees']:.0f}")
    Dt = R["debt"]
    lab_.row("RJR Nabisco: interest 1991 (derived) / 1992 / 1993; debt 1993", f"${Dt['int91']:.2f}bn / ${Dt['int92']}bn / ${Dt['int93']}bn; ${Dt['debt93']}bn")
    Fr = R["fund"]["run"]
    lab_.row("the Works' fund: gross IRR / net IRR; net multiple; fees; carry",
             f"{100 * Fr['gross_irr']:.1f}% / {100 * Fr['net_irr']:.1f}%; {Fr['tvpi']:.2f}x; ${Fr['fee_total']:.0f}m; ${Fr['carry_total']:.0f}m")
    lab_.row("J-curve: the bottom; the year", f"${Fr['trough']:.0f}m; year {Fr['trough_year']}")
    K = R["returns"]["kkr"]
    lab_.row("KKR: 1986 Fund vs 1987 Fund (size; multiple; net IRR)",
             f"${K['1986 Fund']['commit']}m, {K['1986 Fund']['moic']}x, {K['1986 Fund']['net']}% vs ${K['1987 Fund']['commit']}m, {K['1987 Fund']['moic']}x, {K['1987 Fund']['net']}%")
    B = R["returns"]["bcp"]
    lab_.row("Blackstone BCP IV vs BCP V: net IRR", f"{B['BCP IV (2002)']['net']}% vs {B['BCP V (2005)']['net']}%")
    T = R["traffic"]
    lab_.row("Form PF, 2025 Q3: PE funds / VC funds; their net assets", f"{T['pe_n']:,} / {T['vc_n']:,}; ${T['pe_nav']:,}bn / ${T['vc_nav']}bn")
    Fm = R["firms"]
    lab_.row("Blackstone 2025: management fees / realized carry / revenue; FRE; DE",
             f"${Fm['mix']['management fees']:.2f}bn / ${Fm['mix']['carry realized']:.2f}bn / ${Fm['rev']:.2f}bn; ${Fm['fre']:.2f}bn; ${Fm['de']:.2f}bn")
    V = R["venture"]
    lab_.row("venture (simulated): median / mean fund; below 1x; best company's share",
             f"{V['median']:.2f}x / {V['mean']:.2f}x; {100 * V['below_1']:.0f}%; {100 * V['best_share']:.0f}%")
    lab_.row("founders after seed, A, B and C", f"{100 * V['dilution'][-1][1]:.0f}%")
    C = R["credit"]
    lab_.row("credit: Blackstone C&I / Ares Credit Group / KKR credit; Athene; Global Atlantic",
             f"${C['bx_credit']:.0f}bn / ${get_ar():.0f}bn / ${C['kkr_credit']:.0f}bn; ${C['athene']}bn; ${C['ga']}bn")
    Cl = R["called"]
    lab_.row("KKR's 2015 marks: final value against them", "; ".join(f"{k} {v:+.0f}%" for k, v in Cl["diff"].items()))
    lab_.row("this series' call: Blackstone AUM at end-2027 >= $1.5tn", f"end-2025 ${Cl['bx']:.1f}bn; Sept 2026 ${Cl['bx26']:.1f}bn; probability {100 * Cl['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    S = U["sweep"]
    xs = list(S)
    ax1.plot(xs, [S[x]["calm"] for x in xs], color=labs.CYCLE[0], lw=1.8, label="calm")
    ax1.plot(xs, [S[x]["storm"] for x in xs], color=labs.CYCLE[1], lw=1.8, label="recession")
    ax1.plot(xs, [S[x]["expected"] for x in xs], color=labs.CYCLE[2], lw=1.8, label="expected (30%)")
    ax1.set_title("Multiple of money by turns of debt")
    ax1.legend(fontsize=8)
    ax2.plot(range(len(Fr["cum"])), Fr["cum"], color=labs.CYCLE[3], lw=1.8)
    ax2.axhline(0, color="grey", lw=0.8)
    ax2.set_title("The J-curve: investors' cumulative cash ($m)")
    lab_.fig = fig
    lab_.note = ("A buyout borrows most of the price in the company's name; debt multiplies the good years and a recession can take "
                 "everything; funds charge fees every year and a fifth of the profit; vintage and size drive returns; venture "
                 "returns follow a power law; and the firms now lend, funded by insurers.")
    _ = buyout
    return lab_


def get_ar():
    from explainer.industry.register import get
    return get("ar47.credit")
