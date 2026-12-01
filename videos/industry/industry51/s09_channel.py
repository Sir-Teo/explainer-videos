from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Channel(VoiceoverScene):
    def construct(self):
        card(self, 7, "List against net, link by link", "Who gains from a high list price?",
             "Chapter seven. List against net: one pack of a brand-name drug, followed link by link.", lit=("dollar",))
        self.pack()
        self.ladder()
        self.who()
        self.generic()
        self.specialty()
        self.pocket()
        self.lesson()

    def pack(self):
        C = R["channel"]
        p = C["pack"]
        items = [("the patient pays at the counter", p["patient"], PATIENT, usd(p["patient"])),
                 ("the plan pays the pharmacy", p["plan_gross"], PLAN, usd(p["plan_gross"])),
                 ("the pharmacy keeps", p["pharmacy"], PHARM, usd(p["pharmacy"], 1)),
                 ("the wholesaler keeps", p["wholesaler"], WHOLESALE, usd(p["wholesaler"], 1)),
                 ("the maker pays back as a rebate", p["rebate"], OUT, usd(p["rebate"])),
                 ("the benefit manager keeps, with its fee", p["pbm"], PBM, usd(p["pbm"])),
                 ("the maker keeps, net", p["maker_net"], MAKER, usd(p["maker_net"]))]
        rows = hbars(items, max_value=320, x0=0.6, top=2.1, row=0.6, length=5.0, size=16, bar_h=0.36)
        hd = tx("One pack of a brand-name drug, list price $300", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        tag = estimate_tag(f"the Works (explainer/industry/works/rx.py): a 50% rebate; the benefit manager keeps {100 * C['keep']:.0f}% of it; "
                           f"{100 * C['coins']:.0f}% coinsurance", size=12)
        beat(self,
             "<bookmark mark='a'/> Follow one pack with a list price of 300 dollars. The patient's coinsurance is a quarter of the "
             f"pharmacy's price: {p['patient']:.0f} dollars. <bookmark mark='b'/> The plan pays the rest, {p['plan_gross']:.0f}. "
             f"<bookmark mark='c'/> The pharmacy keeps about {p['pharmacy']:.0f} dollars <bookmark mark='d'/> and the wholesaler about "
             f"{p['wholesaler']:.0f}. <bookmark mark='e'/> Then the maker pays a rebate of half the list price, {p['rebate']:.0f} "
             f"dollars, <bookmark mark='f'/> of which the benefit manager keeps {p['pbm']:.0f} with its fee, passing the rest to the "
             f"plan. <bookmark mark='g'/> The maker is left with {p['maker_net']:.0f} dollars: less than half the list price.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def ladder(self):
        C = R["channel"]
        rows = [["rebate, share of list", "list price", "patient pays", "benefit manager", "plan, net", "maker, net"]]
        cols = [None]
        for rb, d in C["ladder"].items():
            rows.append([f"{100 * rb:.0f}%", usd(d["list"]), usd(d["patient"]), usd(d["pbm"]), usd(d["plan_net"]), usd(d["maker_net"])])
            cols.append([STOCK, WHITE, PATIENT, PBM, PLAN, MAKER])
        t = table(rows, col_x=[-6.3, -3.3, -1.3, 0.8, 3.3, 5.3], top=1.6, row_h=0.7, size=16, colors=cols)
        hd = tx("The maker keeps $100 a pack; only the rebate changes", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        lo, hi = C["ladder"][0.0], C["ladder"][0.7]
        beat(self,
             "<bookmark mark='a'/> Now hold the maker's take fixed at 100 dollars a pack and change only the rebate. "
             f"<bookmark mark='b'/> With no rebate, the list price is {lo['list']:.0f} dollars. <bookmark mark='c'/> With a thirty per "
             "cent rebate, the maker must list higher to keep its hundred; <bookmark mark='d'/> with fifty per cent, higher again; "
             f"<bookmark mark='e'/> with seventy per cent, the list price is {hi['list']:.0f} dollars.",
             base=[t[0], hd, tag], steps=list(t[1:]))

    def who(self):
        C = R["channel"]
        lo, hi = C["ladder"][0.0], C["ladder"][0.7]
        items = [("the patient", lo["patient"], hi["patient"]), ("the benefit manager", lo["pbm"], hi["pbm"]),
                 ("the pharmacy", lo["pharmacy"], hi["pharmacy"]), ("the plan, after rebates", lo["plan_net"], hi["plan_net"])]
        d = recolor(dumbbell(items, x=(0, 100), center=(1.4, -0.3), width=7.2, height=3.8, xticks=[0, 25, 50, 75, 100],
                             xfmt=lambda v: f"${v:.0f}"), [OUT, PBM, PHARM, PLAN])
        hd = tx("From no rebate to a 70% rebate, at the same net price", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works; who gains is this series' reading", size=12)
        beat(self,
             f"<bookmark mark='a'/> Who gains from the high list price? Not the patient, whose coinsurance rose from "
             f"{lo['patient']:.0f} to {hi['patient']:.0f} dollars a pack, because it is a share of a list-based price. "
             f"<bookmark mark='b'/> The benefit manager's take rose from {lo['pbm']:.0f} to {hi['pbm']:.0f}, and the pharmacy's a little. "
             f"<bookmark mark='c'/> And the plan's net cost fell from {lo['plan_net']:.0f} to {hi['plan_net']:.0f}: the rebate lowers "
             "premiums for everyone, paid for by the patients who take the drug.",
             base=[d.frame, hd, tag], steps=[d.rows[0], d.rows[1:3], d.rows[3]])

    def generic(self):
        S = R["channel"]["spread"]
        boxes = VGroup(
            VGroup(draw.member_card(1.6, color="#C79A2B", plan="PLAN"), tx("pays $40", 16, PLAN, bold=True)).arrange(DOWN, buff=0.1),
            VGroup(draw.bank_building(1.3, color=PBM, sign="PBM"), tx(f"keeps the spread: ${S['spread']:.0f}", 16, PBM, bold=True)).arrange(DOWN, buff=0.1),
            VGroup(draw.pharmacy(1.5), tx(f"is paid $12, keeps ${S['pharmacy']:.0f}", 16, PHARM, bold=True)).arrange(DOWN, buff=0.1),
            VGroup(draw.pill_bottle(1.1), tx("the pills cost $8", 16, MAKER, bold=True)).arrange(DOWN, buff=0.1)).arrange(RIGHT, buff=0.8).move_to([0, 0.3, 0])
        arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.1, color=GREY_B, stroke_width=3) for a, b in zip(boxes[:-1], boxes[1:])])
        tag = estimate_tag("the Works: spread pricing on a generic; numbers illustrative", size=12)
        beat(self,
             "<bookmark mark='a'/> Generic drugs have a different trick. A plan may pay its benefit manager 40 dollars for a "
             "prescription <bookmark mark='b'/> while the benefit manager pays the pharmacy 12, <bookmark mark='c'/> for pills that "
             f"cost the pharmacy 8. <bookmark mark='d'/> The benefit manager keeps the {S['spread']:.0f} dollar spread. A plan can "
             "forbid it in its contract and pay the pharmacy's price straight through, which the trade calls pass-through pricing.",
             base=[tag], steps=[boxes[0], VGroup(boxes[1], arrows[0]), VGroup(boxes[2], boxes[3], arrows[1], arrows[2]), VGroup()])

    def specialty(self):
        C = R["channel"]
        items = [("what the Big 3's own pharmacies were paid", C["ftc_rev"], OUT, bn(C["ftc_rev"])),
                 ("the same drugs at pharmacies' average cost", C["ftc_nadac"], MAKER, bn(C["ftc_nadac"]))]
        rows = hbars(items, max_value=11, x0=1.4, top=0.9, row=1.1, length=4.6, size=17, bar_h=0.6)
        hd = tx("51 specialty generic drugs, 2017-2021", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"revenue in excess of cost: about {bn(C['ftc_excess'])}", 21, STOCK, bold=True).to_edge(DOWN, buff=1.3)
        src = source("FTC, second interim staff report on pharmacy benefit managers (January 2025)", size=12)
        beat(self,
             "<bookmark mark='a'/> The FTC looked at fifty-one specialty generic drugs, for cancer, HIV and other serious illness. "
             f"From 2017 to 2021 the pharmacies owned by the three big benefit managers were paid {C['ftc_rev']:.1f} billion dollars "
             f"for them, <bookmark mark='b'/> drugs that cost pharmacies, on the national average, about {C['ftc_nadac']:.1f} billion. "
             f"<bookmark mark='c'/> The difference, {C['ftc_excess']:.1f} billion dollars, stayed inside the groups.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], note])

    def pocket(self):
        C = R["channel"]
        s = {float(y): v for y, v in C["oop_share"].items()}
        ch = line_chart({"paid by patients at the counter": (s, OOP)}, x=(1970, 2024), y=(0, 90), xticks=[1970, 1980, 1990, 2000, 2010, 2020],
                        yticks=[0, 20, 40, 60, 80], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="share of retail prescription drug spending", width=8.0, height=4.0, center=(-1.4, -0.45))
        L, Lb = ch.lines, ch.labels
        d = C["drugs"]
        src = source("CMS, National Health Expenditure Accounts, Table 16; this series' ratio", size=12)
        beat(self,
             f"<bookmark mark='a'/> Over fifty years insurance took over the pharmacy counter. Patients paid {C['oop_share'][1970]:.0f} "
             f"per cent of America's retail drug bill in 1970 and {C['oop_share'][2024]:.0f} per cent in 2024: {d['oop']:.0f} billion "
             f"dollars of {d['total']:.0f} billion. The rest came through private insurance, {d['private']:.0f} billion, and Medicare, "
             f"{d['medicare']:.0f} billion. Which is why a rebate the patient never sees can still shape what the patient pays.",
             base=[ch.frame, src], steps=[VGroup(L["paid by patients at the counter"], Lb["paid by patients at the counter"])])

    def lesson(self):
        lines = [("rebates are paid as a share of the list price", OUT),
                 ("so the channel's takings rise with the list price", PBM),
                 ("patients who pay a share of list pay for the rebates", PATIENT),
                 ("and the plan's premiums fall for everyone else", PLAN)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "So: <bookmark mark='a'/> rebates are paid as a share of the list price, <bookmark mark='b'/> so the channel's takings "
             "rise with the list price. <bookmark mark='c'/> Patients who pay a share of list pay for the rebates, "
             "<bookmark mark='d'/> and the plan's premiums fall for everyone else.",
             base=[head("List against net, link by link"), tag], steps=list(g))
