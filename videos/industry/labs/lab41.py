"""Lab 41: the Works' streaming pool under pro rata and user-centric rules; a loop farm; a subscription's split; Spotify's
margin; Warner Music's revenue by kind; the Copyright Royalty Board's rates; a record deal's recoupment; a catalogue's value
by discount rate; Live Nation's segments; a ticket's split; books and the long tail; Spotify's forecasts and this series'
call."""

from explainer.industry.works import catalogue
from videos.coursekit import labs
from videos.industry.industry41.compute import results

TITLE = "Music, books and creators: paid by the play"
GOAL = ("Share a month's streaming money among artists under two rules; split a subscription; follow a record deal to "
        "recoupment; value a catalogue at different interest rates; split a concert ticket; count the long tail of creators; "
        "read Spotify's, Warner Music's, Live Nation's and the book publishers' filings; and state a dated call.")
TASKS = [
    "With catalogue.Pool(groups=...), give the heavy listeners 8,000 plays a month instead of 4,000. What happens to the value "
    "of a play, and to the jazz trio's money under each rule? Why do light listeners lose under pro rata?",
    "With catalogue.Deal(royalty=r).path(), find the lowest royalty at which the Works' album recoups within eight years. "
    "How does the label's eight-year net change between that royalty and 20%?",
    "With catalogue.Catalogue(growth=g).multiple(rate), set streaming growth to 0% and to 6% a year. How much of a catalogue's "
    "value at a 7% discount rate depends on the market still growing?",
]


def run(seed=0):
    lab = labs.Lab()
    R = results()

    U = R["run"]
    lab.row("the month: accounts; price; share to rights holders; the pot", f"{U['accounts'] / 1e6:.0f}m; ${U['price']:.0f}; "
            f"{100 * U['rights']:.0f}%; ${U['money'] / 1e6:.2f}m")
    lab.row("a play is worth (pro rata)", f"{100 * U['per_stream']:.3f} cents")
    for k, v in U["rules"].items():
        lab.row(f"{k.replace('_', ' ')}: pop / jazz / sleep / loop farm, $m", " / ".join(f"{x / 1e6:.2f}" for x in v.values()))
    assert U["rules"]["user_centric"]["jazz"] > U["rules"]["pro_rata"]["jazz"]
    lab.row("loop farm at 0 / 0.2 / 1 / 2% of accounts: pro rata, $m", " / ".join(f"{U['loops'][s]['pro']['farm'] / 1e6:.2f}" for s in (0.0, 0.002, 0.01, 0.02)))
    D = R["dollar"]
    lab.row(f"${D['price']:.0f} a month: service / label / artist / publisher / writers", " / ".join(f"${x:.2f}" for _, x in D["split"]))
    lab.row("Spotify's gross margin 2016 / 2020 / 2025", " / ".join(f"{100 * D['gm'][y]:.1f}%" for y in (2016, 2020, 2025)))
    Rr = R["rights"]
    lab.row("Warner Music fiscal 2026: recordings; songs; recorded digital; physical", f"${Rr['rec']:.2f}bn; ${Rr['pub']:.2f}bn; "
            f"${Rr['digital']:.2f}bn; ${Rr['physical']:.2f}bn")
    lab.row("Copyright Royalty Board's headline rate, 2023 to 2027", " / ".join(f"{v}%" for v in Rr["crb"].values()))
    L = R["label"]
    d = L["deal"]
    lab.row("artist and repertoire costs; share of revenue", f"${L['ar']:.2f}bn; {100 * L['ar'] / L['rev']:.0f}%")
    lab.row("the Works' deal: still owed after 8 years; label's 8-year net", f"${d['owed'][-1] / 1e3:,.0f}k; ${d['label_total'] / 1e3:,.0f}k")
    lab.row("the same album at a 50% royalty: recouped; paid to the artist", f"{L['deal_hi']['recouped']}; ${L['deal_hi']['artist_total'] / 1e3:,.0f}k")
    S = R["streamer"]
    lab.row("Spotify: users 2016 -> 2025; subscribers", f"{S['mau'][2016]}m -> {S['mau'][2025]}m; {S['subs'][2016]}m -> {S['subs'][2025]}m")
    lab.row("Spotify operating income 2023 / 2024 / 2025, EUR bn", " / ".join(f"{S['spot'][y]['oi']:.2f}" for y in (2023, 2024, 2025)))
    Ca = R["catalogue"]
    lab.row("a catalogue's multiple at 5 / 7 / 9 / 11%", " / ".join(f"{Ca['multiples'][r_]:.1f}x" for r_ in (0.05, 0.07, 0.09, 0.11)))
    Lv = R["live"]
    lab.row("Live Nation 2025: revenue and margin by segment", "; ".join(f"{k} ${v[0]:.1f}bn at {100 * v[1] / v[0]:.0f}%" for k, v in Lv["seg"].items()))
    lab.row("a $120 ticket: fees on top; venue; costs; promoter; artist", " / ".join(f"${x:.0f}" for _, x in Lv["ticket"]))
    B = R["books"]
    lab.row("HarperCollins: revenue; EBITDA; digital share", f"${B['hc']:.2f}bn; ${B['ebitda']:.3f}bn; {B['digital']}%")
    lab.row("book publishers' revenue 2002 -> latest", f"${B['books02']:.1f}bn -> ${B['books_last']:.1f}bn ({B['books_y']})")
    T = B["tail"]
    lab.row("200,000 artists, $1bn: over $1m / $100k / $10k; top 1% share; median", f"{T['over_1000000']} / {T['over_100000']:,} / "
            f"{T['over_10000']:,}; {100 * T['top1']:.0f}%; ${T['median']:,.0f}")
    C = R["called"]
    lab.row(f"this series' call: Spotify's 2027 gross margin at least {C['target']}%", f"2026 near {C['gm26']:.1f}%; probability {100 * C['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    arts = list(U["rules"]["pro_rata"])
    x = range(len(arts))
    ax1.bar([k - 0.2 for k in x], [U["rules"]["pro_rata"][a] / 1e6 for a in arts], width=0.4, color=labs.CYCLE[0], label="pro rata")
    ax1.bar([k + 0.2 for k in x], [U["rules"]["user_centric"][a] / 1e6 for a in arts], width=0.4, color=labs.CYCLE[1], label="user-centric")
    ax1.set_xticks(list(x))
    ax1.set_xticklabels(arts)
    ax1.legend(fontsize=8)
    ax1.set_title("The month's payouts, $m")
    mu = Ca["multiples"]
    ax2.plot([100 * r_ for r_ in mu], list(mu.values()), color=labs.BLUE, lw=1.8)
    ax2.set_title("A catalogue's value / a year's revenue, by discount rate (%)")
    lab.fig = fig
    lab.note = ("A play is a share of a pot and the rule decides who gets it; the service keeps about a third; labels lend "
                "against hits and are repaid first; catalogues are bonds priced by interest rates; and the money of music "
                "has moved to the concert, which cannot be copied.")
    _ = catalogue
    return lab
