from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry45.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who are the insurers, and which earn the most on their capital?",
             "Chapter nine. The landscape, as of November 2026: car and home insurers, commercial insurers, reinsurers, life "
             "insurers, the brokers, two newcomers, and the giants outside America.", lit=("moat", "change"))
        self.premiums()
        self.returns()
        self.brokers()
        board_beat(self, PART)
        self.world()

    def premiums(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["premiums"] and c["group"] in ("pc", "re", "life")], key=lambda c: -c["premiums"])[:12]
        items = [(c["name"], c["premiums"], GROUP_COL[c["group"]], bn(c["premiums"], 1)) for c in C]
        rows = hbars(items, max_value=90, x0=0.4, top=2.4, row=0.42, length=5.8, size=14, bar_h=0.28)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in ("pc", "re", "life")]).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.9)
        hd = tx("Premiums earned, 2025 (Berkshire Hathaway reports its insurers separately)", 20, WHITE, bold=True).to_edge(UP, buff=0.45)
        src = source("Forms 10-K via SEC company facts (premiums earned, net)", size=12)
        beat(self,
             f"<bookmark mark='a'/> By premiums, Progressive is the largest here, at {C[0]['premiums']:.0f} billion dollars, "
             f"then {C[1]['name']}, {C[2]['name']} and {C[3]['name']}. Berkshire reports its insurers separately; GEICO alone "
             f"earned {R['float']['geico']['prem']:.0f} billion. <bookmark mark='b'/> Below them come the commercial insurers, "
             "the reinsurers and the life insurers, whose premiums are only part of their business.",
             base=[rows.axis, hd, key, src], steps=[rows[:4], rows[4:]])

    def returns(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["group"] in ("pc", "re", "life", "new")], key=lambda c: -c["roe"])
        items = [(c["name"], max(100 * c["roe"], -40), GROUP_COL[c["group"]], f"{100 * c['roe']:.0f}%") for c in C]
        rows = hbars(items, max_value=40, x0=0.6, top=2.5, row=0.3, length=4.6, size=12, bar_h=0.2)
        hd = tx("Profit over shareholders' equity, median of the last five years", 20, WHITE, bold=True).to_edge(UP, buff=0.45)
        src = source("Forms 10-K via SEC company facts (net income over year-end shareholders' equity, median of 2021-2025)", size=12)
        g = {c["name"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> On the owners' money, the best of them earn about twenty per cent over five years: Aflac, "
             f"Progressive at {100 * g['Progressive']['roe']:.0f}, the specialty insurers W. R. Berkley and Arch. Most earn "
             f"between ten and fifteen. <bookmark mark='b'/> The two newcomers, Lemonade and Root, which sell renters' and car "
             "insurance through apps, have lost money in most of those years: an app is cheap to build; a well-priced book of "
             "risks is not.",
             base=[rows.axis, hd, src], steps=[rows[:len(rows) - 2], rows[len(rows) - 2:]])

    def brokers(self):
        Lm = R["landscape"]["mmc"]
        B = [c for c in R["landscape"]["companies"] if c["group"] == "broker"]
        items = [(c["name"], c["revenue"], GROUP_COL["broker"], bn(c["revenue"], 1)) for c in sorted(B, key=lambda c: -c["revenue"])]
        rows = hbars(items, max_value=30, x0=0.4, top=1.6, row=0.8, length=5.4, size=17, bar_h=0.45)
        hd = tx("The brokers: revenue, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"Marsh McLennan: {bn(Lm['op'], 1)} of operating income, with more than {Lm['staff']:,} people", 16, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("Forms 10-K via SEC company facts; Marsh McLennan, Form 10-K for 2025", size=12)
        beat(self,
             "Between the customer and the insurer stand the brokers, who place large companies' risks with insurers and are paid "
             f"commissions and fees, with no claims to pay. <bookmark mark='a'/> The largest, Marsh McLennan, took in "
             f"{Lm['rev']:.0f} billion dollars in 2025 and kept {100 * Lm['op'] / Lm['rev']:.0f} per cent as operating "
             "income. <bookmark mark='b'/> Aon, Gallagher and WTW follow. A broker takes a toll on every policy it places and "
             "carries none of the risk: the kind of business Part 49 finds again in exchanges, raters and data.",
             base=[rows.axis, hd, src, note], steps=[rows[:1], rows[1:]])

    def world(self):
        L = R["landscape"]
        W = sorted(L["world"], key=lambda w: -w["usd"])
        col = {"China": LIFE, "Germany": RE, "India": STOCK, "Japan": PREM}
        items = [(w["name"], w["usd"], col[w["country"]], bn(w["usd"], 0)) for w in W]
        rows = hbars(items, max_value=90, x0=-0.9, top=1.35, row=0.92, length=6.0, size=18, bar_h=0.36)
        whats = [tx(f"{w['country']}: {w['what']}, {w['year']}", 12, GREY_B).next_to(r[0], DOWN, buff=0.07).align_to(r[0], RIGHT)
                 for w, r in zip(W, rows)]
        notes = [tx(w["note"], 13, GREY_A).next_to(r[1], DOWN, buff=0.08).align_to(r[1], LEFT) for w, r in zip(W, rows)]
        lloyd = VGroup(tx("Lloyd's of London", 19, CAT, bold=True),
                       tx("a market of syndicates, backed by capital from around the world", 15, GREY_A)).arrange(RIGHT, buff=0.3)
        lloyd.move_to([0, 2.45, 0])
        hd = tx("Outside America, in dollars", 22, WHITE, bold=True).to_edge(UP, buff=0.45)
        caveat = tx("Insurance revenue is close to premiums earned; ordinary income adds investment income", 13, GREY_B).move_to([0, -2.45, 0])
        tag = estimate_tag("at the Fed's average exchange rate over each year", size=12)
        src = source("Munich Re and Japan Post annual reports; Ping An's results (HKEX); IRDAI Annual Report 2024-25; FRED", size=12)
        g = {w["name"]: w for w in W}
        pa, mr = g["Ping An"], g["Munich Re"]
        prog = max(c["premiums"] or 0 for c in L["companies"])
        assert [w["name"] for w in W] == ["Ping An", "Munich Re", "LIC", "Japan Post Insurance"]
        assert abs(pa["usd"] / prog - 1) < 0.1 and 0.6 < L["lic_policies"] / 100 < 0.7 and 0.35 < L["jp_gov"] / 100 < 0.4
        beat(self,
             "<bookmark mark='a'/> Outside America, the map changes. Lloyd's of London, which began in a coffee house, is now a "
             "market of syndicates backed by capital from around the world. <bookmark mark='b'/> China's Ping An took in about "
             f"{pa['usd']:.0f} billion dollars of insurance revenue in 2025, close to Progressive's premiums, and its property and "
             f"casualty arm ran at a combined ratio of {L['pa_pc_cr']:.0f}. <bookmark mark='c'/> Munich Re, the German reinsurer, took in "
             f"about {mr['usd']:.0f} billion; on the property and casualty risks it reinsures, its combined ratio was "
             f"{L['mr_cr']:.0f}. <bookmark mark='d'/> In India the state still writes most life insurance: LIC, the public "
             f"insurer, took {100 * L['lic_share']:.0f} per cent of the country's life premiums in the year to March 2025, and "
             "sold about two of every three new policies. <bookmark mark='e'/> And Japan Post Insurance, the post office's life "
             f"insurer, is half owned by Japan Post Holdings, in which the government holds about {L['jp_gov']:.0f} per cent.",
             base=[hd, rows.axis, caveat, tag, src], steps=[lloyd] + [[r, w_, n] for r, w_, n in zip(rows, whats, notes)])
