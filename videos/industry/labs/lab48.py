"""Lab 48: the Works' card network and the interchange fee; a hundred-dollar purchase; debit caps; American Express's
rewards; Visa's revenue and margins; credit and cash; processors and wallets; UPI and Pix; money sent abroad and buy now,
pay later; and the RBI's UPI forecast scored, with this series' call."""

from explainer.industry.works import cards
from videos.coursekit import labs
from videos.industry.industry48.compute import results

TITLE = "Payments: a slice of every purchase"
GOAL = ("Set an interchange fee for a two-sided network; follow a hundred-dollar purchase to five parties; measure what a cap "
        "does and who pays for rewards; read a network's, a closed loop's, a wallet's and a lender's accounts; compare cards "
        "with account-to-account payments; and score a central bank's forecast of UPI.")
TASKS = [
    "With cards.Network(m0=m).best(), make merchants less tolerant of fees (m0 from 2.5% down to 1.8%). How do the best "
    "interchange, the cardholders' rewards and the card share of spending change? What would you expect in a country where "
    "merchants push back hard?",
    "With cards.Network(issuer_cost=c), raise the issuer's costs from 0.6% to 1.0% of purchases, as if fraud doubled. What "
    "happens to the best interchange, to rewards and to the card share? Who ends up paying for the fraud?",
    "With Network().who_pays(i), tabulate the card user's and the cash payer's yearly cost from 0.5% to 2.5% interchange. "
    "Which interchange is best for each of them, and for the network (volume)? Why can no single fee please all three?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("Visa, fiscal 2026: net revenue; operating income; margin; staff", f"${H['rev']:.1f}bn; ${H['opinc']:.1f}bn; {H['margin']:.1f}%; {H['staff']:,}")
    U = R["run"]
    lab_.row("the Works: best interchange; acceptance, usage, card share there",
             f"{100 * U['best']:.2f}%; {100 * U['at_best']['acceptance']:.0f}%, {100 * U['at_best']['usage']:.0f}%, {100 * U['at_best']['volume']:.0f}%")
    lab_.row("card share at 0.5% and at 3.0% interchange", f"{100 * U['low']['volume']:.0f}% and {100 * U['high']['volume']:.0f}%")
    assert U["low"]["volume"] < U["at_best"]["volume"] > U["high"]["volume"]
    Pu = R["dollar"]["purchase"]
    lab_.row("a $100 purchase: merchant / rewards / issuer keeps / acquirer / network",
             f"${Pu['merchant']:.2f} / ${Pu['rewards']:.2f} / ${Pu['issuer_keeps']:.2f} / ${Pu['acquirer']:.2f} / ${Pu['network']:.2f}")
    D = R["dollar"]
    lab_.row("Visa per dollar of payments: before incentives / after; per transaction", f"{D['visa_gross']:.2f}% / {D['visa_take']:.2f}%; {R['network']['per_txn']:.1f} cents")
    lab_.row("PayPal: revenue / transaction expense, share of payment volume", f"{D['pp_take']:.2f}% / {D['pp_exp']:.2f}%")
    Cp = R["cap"]
    lab_.row("US debit interchange, 2024: exempt / covered (share of a purchase); covered share of transactions",
             f"{Cp['exempt_pct']}% / {Cp['covered_pct']}%; {Cp['covered_share']}%")
    W = R["rewards"]
    lab_.row("American Express 2025: discount revenue; rewards; services; share given back",
             f"${W['disc']:.1f}bn; ${W['rewards']:.1f}bn; ${W['services']:.1f}bn; {100 * (W['rewards'] + W['services']) / W['disc']:.0f}%")
    lab_.row("the Works, $10,000 a year: card user / cash payer; after a 0.5% cap",
             " / ".join(f"-${abs(W[k][u]):.0f}" for k, u in (("who", "card_user"), ("who", "cash_user"))) + "; "
             + " / ".join(f"-${abs(W['who_capped'][u]):.0f}" for u in ("card_user", "cash_user")))
    N_ = R["network"]
    lab_.row("Visa's revenue lines: service / data processing / international / other; incentives",
             " / ".join(f"${v:.1f}bn" for v in N_["lines"].values()) + f"; -${N_['incent']:.1f}bn")
    lab_.row("operating margin: Visa fiscal 2026 / Mastercard 2025", f"{N_['v_margin']:.1f}% / {N_['ma_margin']:.1f}%")
    T = R["traffic"]
    last = max(T["revolving"])
    lab_.row("revolving credit (latest); card interest rate; delinquency", f"${T['revolving'][last]:,.0f}bn; {T['apr'][max(T['apr'])]}%; {T['delinq'][max(T['delinq'])]}%")
    lab_.row("currency in circulation (latest); over GDP 1980 / 2021 / latest",
             f"${T['currency'][max(T['currency'])]:.2f}tn; {T['cur_gdp'][1980.0]:.1f}% / {T['cur_gdp'][2021.0]:.1f}% / {T['cur_gdp'][max(T['cur_gdp'])]:.1f}%")
    I = R["instant"]
    lab_.row("UPI, October 2026; Visa and Mastercard a month (2025)", f"{I['upi_oct']}bn; {I['visa_month']:.0f}bn and {I['ma_month']:.1f}bn")
    lab_.row("Pix between banks, December 2021 -> December 2025", f"{I['pix_dec21']}bn -> {I['pix_dec25']}bn ({I['pix_dec25'] / I['pix_dec21']:.1f}x)")
    E = R["edges"]
    lab_.row("Western Union: money sent; revenue over it", f"${E['wu_principal']}bn; {E['wu_rate']:.2f}%")
    lab_.row("Affirm: GMV FY2024 -> FY2026; revenue over GMV", f"${E['af_hist'][2024]}bn -> ${E['af_hist'][2026]}bn; {E['af_rate']:.1f}%")
    Cl = R["called"]
    lab_.row("RBI's forecast: 50% a year; UPI growth FY24 / FY25 / FY26; average FY23-25",
             " / ".join(f"{v:.0f}%" for v in Cl["growth"].values()) + f"; {Cl['avg_23_25']:.1f}%")
    lab_.row("this series' call: 30bn UPI payments in a month of 2027", f"October 2026 {Cl['oct26']}bn; probability {100 * Cl['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    S = U["sweep"]
    xs = sorted(S)
    ax1.plot([100 * x for x in xs], [S[x]["acceptance"] for x in xs], color=labs.CYCLE[0], lw=1.8, label="merchants accepting")
    ax1.plot([100 * x for x in xs], [S[x]["usage"] for x in xs], color=labs.CYCLE[1], lw=1.8, label="spending on cards where accepted")
    ax1.plot([100 * x for x in xs], [S[x]["volume"] for x in xs], color=labs.CYCLE[2], lw=1.8, label="card share of all spending")
    ax1.set_xlabel("interchange (%)")
    ax1.set_title("The two sides of a card network")
    ax1.legend(fontsize=8)
    fy = Cl["fy"]
    ax2.bar([str(y) for y in fy], list(fy.values()), color=labs.CYCLE[3])
    ax2.set_title("UPI payments a year (billions, fiscal years to March)")
    lab_.fig = fig
    lab_.note = ("The shop pays about two per cent; most of it is interchange, which pays the cardholder's rewards and the issuer's "
                 "costs; the network keeps a thin, very profitable slice; caps move money from rewards to merchants; and where "
                 "states build account-to-account rails and keep them free, they win the everyday payment.")
    _ = cards
    return lab_
