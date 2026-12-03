"""Lab 49: the Works' data feed and its yearly price rise; two exchanges competing for liquidity; CME's revenue, volume and
rate per contract; Nasdaq's rebates; netting through a clearing house and CME's default resources; market data; S&P's and
MSCI's index fees; a century of Moody's yields; the rating agencies' revenue and shares and rating shopping; FICO's scores;
custody fees; and the 2006-07 mortgage ratings scored, with this series' call."""

from explainer.industry.works import standard
from videos.coursekit import labs
from videos.industry.industry49.compute import feed, results

TITLE = "The toll collectors: a fee every time money moves"
GOAL = ("Raise the price of a standard that customers find costly to leave and find where they go; see why liquidity keeps "
        "trading on one exchange; net trades through a clearing house; read the accounts of exchanges, index makers, rating "
        "agencies, bureaus and custodians; simulate rating shopping; and score the ratings of 2006 and 2007.")
TASKS = [
    "With feed().with_(switch_median=m).best(), make leaving cheaper (m from 800 down to 400) and dearer (1,200). How do the best "
    "yearly raise and the year in which half the customers have gone (cliff) change? What does that say about a standard that "
    "regulation names?",
    "With standard.venues(fee_a=f, fee_b=0.0), find the smallest fee gap at which an entrant that charges nothing takes the "
    "market from an incumbent with 90% of trading. How does the answer change with depth=8 (liquidity matters more)?",
    "With standard.shopping(k, noise), tabulate the published grade's overstatement for k = 1 to 5 agencies and noise = 0.5, 1 "
    "and 2 notches. What rule would stop it: requiring every rating to be published, or assigning the agency at random?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("Moody's first manual; its price", f"April {H['year']}; about ${H['price']} (more than $350 today)")
    U = R["run"]
    lab_.row("the Works' feed: best yearly raise; value of 15 years at 8%", f"{100 * U['best']:.0f}%; ${U['sweep'][U['best']]:,.0f}m (no raise ${U['sweep'][0.0]:,.0f}m)")
    lab_.row("year half the customers have gone at the best, 15% and 25% raises", " / ".join(str(U["cliff"][r]) for r in (U["best"], 0.15, 0.25)))
    lab_.row("best raise if departures did not help the rest", f"{100 * U['no_spill_best']:.0f}%")
    assert U["sweep"][U["best"]] >= U["sweep"][0.0]
    E = R["exchanges"]
    lab_.row("CME 2025: revenue; clearing and transaction; market data; operating margin",
             f"${E['rev']:.2f}bn; ${E['clear']:.2f}bn; ${E['data']:.2f}bn; {E['margin']}%")
    lab_.row("CME: contracts a day x rate per contract x days", f"{E['adv']}m x ${E['rpc']} x {E['days']:.0f} = ${E['ffo']}bn")
    n = E["ndaq"]
    lab_.row("Nasdaq 2025: total revenue; rebates; net; share of net not from trading", f"${n['total']}bn; ${n['rebates']}bn; ${n['net']}bn; {n['non_trading']:.0f}%")
    lab_.row("two venues, entrant free: incumbent's final share at a 0.30 / 0.60 fee", f"{100 * E['venues']['small cut'][-1]:.0f}% / {100 * E['venues']['big cut'][-1]:.0f}%")
    C = R["clearing"]
    lab_.row("netting (simulated): gross / bilateral / through a CCP ($m)", f"{C['net']['gross']:,.0f} / {C['net']['bilateral']:,.0f} / {C['net']['ccp']:,.0f}")
    lab_.row("CME's margin: cash / securities; guaranty fund; assessments",
             f"${C['pb_cash']:.0f}bn / ${C['pb_non']:.0f}bn; ${C['gf']:.1f}bn; ${C['assess']:.1f}bn")
    D = R["data"]
    lab_.row("CME market data growth vs volume growth, 2025", f"+{D['cme_growth']:.0f}% vs +{D['adv_growth']:.0f}%")
    I_ = R["index"]
    lab_.row("S&P Indices: revenue; asset-linked fees; margin", f"${I_['sp']}bn; ${I_['sp_asset']}bn; {I_['sp_margin']:.0f}%")
    lab_.row("MSCI: ETF assets linked 2024 -> 2025; fee ceiling", f"${I_['etf24']:,.0f}bn -> ${I_['etf']:,.0f}bn; {I_['ceiling_bps']:.1f} bp")
    T = R["traffic"]
    lab_.row("Moody's Baa-Aaa gap: 1930s peak; 2008 peak; latest", f"{T['peak_v']:.2f} ({int(T['peak'])}); {T['peak08_v']:.2f} ({int(T['peak08'])}); {T['last_v']:.2f}")
    Rt = R["ratings"]
    lab_.row("ratings 2025: S&P (transaction / other); Moody's MIS; margins",
             f"${Rt['sp_trans']}bn / ${Rt['sp_non']:.2f}bn; ${Rt['mis']}bn; {Rt['sp_margin']}% / {Rt['mis_margin']}%")
    lab_.row("shares of ratings outstanding, end-2024: S&P / Moody's / Fitch; big three 2007 -> 2024",
             f"{Rt['shares']['S&P']}% / {Rt['shares']['Moody' + chr(39) + 's']}% / {Rt['shares']['Fitch']}%; {Rt['big3_07']}% -> {Rt['big3']}%")
    lab_.row("rating shopping (simulated): best of 3, simple / complex", f"{Rt['shop'][(3, 0.5)]:.2f} / {Rt['shop'][(3, 2.0)]:.2f} notches")
    B = R["bureaus"]
    lab_.row("FICO scores sold to lenders, fiscal 2024 -> 2026; segment margin", f"${B['b2b'][2024]}bn -> ${B['b2b'][2026]}bn; {B['seg_margin']:.0f}%")
    Cu = R["custody"]
    lab_.row("custody: BNY / State Street; State Street's fee per $1m", f"${Cu['bk']}tn / ${Cu['stt']}tn; ${Cu['per_million']:.0f}")
    Cl = R["called"]
    lab_.row("Moody's 2006 Aaa mortgage tranches downgraded; investment grade to junk 2006 / 2007",
             f"{Cl['down06']}%; {Cl['junk06']}% / {Cl['junk07']}%")
    lab_.row("this series' call: CME ADV in 2027 >= 32m", f"2025 {Cl['adv'][2025]}m; 2026 to September {Cl['adv26']}m; probability {100 * Cl['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    for r, col in ((0.0, 0), (U["best"], 1), (0.15, 2), (0.25, 3)):
        ax1.plot(range(len(U["paths"][r]["customers"])), U["paths"][r]["customers"], color=labs.CYCLE[col], lw=1.8, label=f"{100 * r:.0f}% a year")
    ax1.set_title("Customers who stay, by yearly price rise")
    ax1.legend(fontsize=8)
    ks = sorted(T["spread"])
    ax2.plot(ks, [T["spread"][k] for k in ks], color=labs.CYCLE[4], lw=1.0)
    ax2.set_title("Moody's Baa minus Aaa yield (points)")
    lab_.fig = fig
    lab_.note = ("A toll collector owns a standard: everyone uses it, it is costly to leave, and rules name it. Its price can rise "
                 "every year, up to the point where customers leave together; and when the standard fails, as the mortgage "
                 "ratings did, the toll has already been collected.")
    _ = (standard, feed)
    return lab_
