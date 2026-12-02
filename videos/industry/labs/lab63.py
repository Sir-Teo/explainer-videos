"""Lab 63: due diligence on an invented company whose truth is known: the seller's deck generated from it, the market
sized from the Census Bureau's counts, revenue by customer and cohort, unit economics, the quality-of-earnings bridge,
three cases with debt and a covenant, the highest price for a hurdle and the safe amount of debt; and the record of
acquisitions that failed."""

from dataclasses import replace

from explainer.industry.works import diligence as D
from videos.coursekit import labs
from videos.industry.industry63.compute import cases, deal_kw, results, truth

TITLE = "Due diligence: what must be true for the price"
GOAL = ("Take an invented software company's deck apart against its ledger: size its market from the Census Bureau's count "
        "of dental offices, rank revenue by customer, follow cohorts, rebuild the economics of a customer and the cash "
        "behind the adjusted EBITDA, run three cases with debt, and find the price and the leverage the downside allows.")
TASKS = [
    "Renew the large customer: run D.lbo(truth(), cases()['downside'], price, **deal_kw()) with the downside's dso_after "
    "set to 20 (dataclasses.replace) at the asking price and at the memo's bid. How much of the downside's damage was that "
    "one customer?",
    "Clean up the accounts: set the truth's one_offs to zero and rd_capitalized to 0.3, rebuild the deck with "
    "D.deck(t, 678288), and recompute the asking price at 16 times. How much does the seller's adjusted EBITDA fall, and "
    "with it the price?",
    "Find the hurdle that justifies the ask: for hurdles from 5% to 25%, compute D.max_price(truth(), cases()['base'], h, "
    "**deal_kw()). At what hurdle does the base case support the asking price? Would any fund accept it?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()
    d = R["deck"]
    lab_.row("the deck: revenue, growth, adjusted EBITDA (margin), NRR, churn, market",
             f"${d['revenue']:.1f}m, {d['growth']:.0f}%, ${d['adjusted_ebitda']:.1f}m ({d['adjusted_margin']:.0f}%), "
             f"{d['nrr']:.0f}%, {d['churn']:.0f}%, ${d['market']:.1f}bn")
    M = R["market"]
    lab_.row("dental offices (2022) and the market at the assumed spend; the company's share",
             f"{M['dental']['estab']:,}; ${M['bottom_up']:.2f}bn; {M['share']:.0f}% (on the deck's market {M['deck_share']:.1f}%)")
    lab_.row("dental firms of 500+ employees: firms, offices, share of dentists' revenue",
             f"{M['dso']['firms']}, {M['dso']['estab']:,}, {M['dso_share']:.0f}%")
    C = R["checks"]
    lab_.row("largest customer's share of revenue, 2021 and 2025; contract ends",
             f"{C['concentration']['top_then']:.0f}%, {C['concentration']['top']:.0f}%; {C['concentration']['ends']}")
    lab_.row("first-year churn: newest cohort against the deck's pooled churn", f"{C['new_churn']:.0f}% against {d['churn']:.0f}%")
    lab_.row("lifetime margin / cost to win: at pooled churn, at the newest cohort's",
             f"{C['unit_deck']['ratio']:.1f}x, {C['unit_new']['ratio']:.1f}x")
    Q = C["qoe"]
    lab_.row("bridge: adjusted, less one-offs, reported, less capitalized development, cash EBITDA",
             f"${Q['adjusted']:.1f}m - {Q['one_offs']:.1f} = ${Q['reported']:.1f}m - {Q['capitalized']:.1f} = ${Q['cash']:.1f}m")
    Dd = R["deal"]
    lab_.row("asking price; EBITDA growth it needs; past growth", f"${Dd['ask']:.0f}m; {Dd['implied']:.0f}% a year; {Dd['past']:.0f}%")
    for k, r in Dd["runs"].items():
        lab_.row(f"at the ask, {k}: equity IRR, worst debt / EBITDA, covenant broken; highest price for the hurdle",
                 f"{100 * r['irr']:+.1f}%, {r['worst']:.1f}x, {'yes' if r['breach'] else 'no'}; ${Dd['max_price'][k]:.0f}m")
    Mm = R["memo"]
    lab_.row("the memo: bid, multiples of adjusted and cash EBITDA, the most debt the downside carries",
             f"${Mm['bid']}m, {Mm['multiple']:.1f}x, {Mm['cash_multiple']:.1f}x, {Mm['safe_lev']:.1f}x")
    H = R["called"]["hp"]
    lab_.row("HP and Autonomy: paid, written down, hardware resold, damages",
             f"${H['consideration']:.1f}bn, ${H['impairment']:.1f}bn, ${H['hardware']:.0f}m ({H['share']:.0f}% of revenue), "
             f"£{H['quantum']:.0f}m")

    # the large customer, renewed, in the downside
    kw = deal_kw()
    renewed = replace(cases()["downside"], dso_after=20.0)
    r_ren = D.lbo(truth(), renewed, Dd["ask"], **kw)
    lab_.row("downside with the large customer renewed, at the ask: IRR, covenant", f"{100 * r_ren['irr']:+.1f}%, "
             f"{'broken' if r_ren['breach'] else 'held'}")
    assert Dd["runs"]["downside"]["breach"] and not Mm["at_safe"]["downside"]["breach"]

    fig, (ax1, ax2) = labs.figure(2)
    b = R["target"]["book"]
    for k, (name, r) in enumerate(Dd["runs"].items()):
        ax1.plot([2025] + [x["year"] for x in r["rows"]], [b["adjusted"][-1]] + [x["adjusted"] for x in r["rows"]],
                 color=labs.CYCLE[k % len(labs.CYCLE)], lw=1.8, label=name)
    ax1.plot(b["years"], b["adjusted"], color="black", lw=1.6, label="history")
    ax1.set_title("Adjusted EBITDA, $m: history and three cases")
    ax1.legend(fontsize=7)
    for k, (name, r) in enumerate(Dd["runs"].items()):
        ax2.plot([x["year"] for x in r["rows"]], [x["leverage"] for x in r["rows"]], color=labs.CYCLE[k % len(labs.CYCLE)],
                 lw=1.8, label=name)
    ax2.axhline(kw["covenant"], color="black", lw=1, ls="--")
    ax2.set_title("Debt / adjusted EBITDA at the asking price, against the covenant")
    ax2.legend(fontsize=7)
    lab_.fig = fig
    lab_.note = ("Every figure in a seller's deck can be true and still mislead: pooled churn hides the new cohorts, "
                 "retention hides one large customer, adjusted EBITDA hides recurring costs and capitalized spending. Size "
                 "the market yourself, price on cash, and let the downside size the debt.")
    return lab_
