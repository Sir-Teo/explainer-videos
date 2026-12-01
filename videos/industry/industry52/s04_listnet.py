from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Listnet(VoiceoverScene):
    def construct(self):
        card(self, 3, "List price, net price", "Who actually pays the sticker price?",
             "Chapter three. List price and net price: the sticker on the degree, and what families pay.", lit=("dollar",))
        self.grants()
        self.size()
        self.works()
        self.trend()
        self.lesson()

    def grants(self):
        L = R["listnet"]
        items = [("private non-profit colleges", L["np_share"], FAMILY, f"{L['np_share']:.0f}%"),
                 ("public colleges", L["pub_share"], COLLEGE, f"{L['pub_share']:.0f}%"),
                 ("for-profit colleges", L["fp_share"], MARKET, f"{L['fp_share']:.0f}%")]
        rows = hbars(items, max_value=100, x0=0.4, top=1.2, row=1.0, length=5.0, size=18, bar_h=0.55)
        hd = tx("First-time, full-time students who got a grant from their own college, 2022-23", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("NCES, Digest of Education Statistics 2024, Table 331.20", size=12)
        beat(self,
             f"<bookmark mark='a'/> At private non-profit colleges, {L['np_share']:.0f} per cent of new full-time students received a "
             f"grant from the college itself in 2022-23: a discount off the list price. <bookmark mark='b'/> At public colleges, "
             f"{L['pub_share']:.0f} per cent. <bookmark mark='c'/> At for-profit colleges, {L['fp_share']:.0f} per cent.",
             base=[rows.axis, hd, src], steps=list(rows))

    def size(self):
        L = R["listnet"]
        items = [("private non-profit: list tuition", L["np_tuition"], FAMILY, usd(L["np_tuition"])),
                 ("its average grant, to those who got one", L["np_avg"], AID, usd(L["np_avg"])),
                 ("public: list tuition", L["pub_tuition"], COLLEGE, usd(L["pub_tuition"])),
                 ("its average grant, to those who got one", L["pub_avg"], AID, usd(L["pub_avg"]))]
        rows = hbars(items, max_value=42000, x0=1.4, top=1.6, row=0.85, length=4.8, size=17, bar_h=0.48)
        note = tx(f"a typical private grant: about {100 * L['np_avg'] / L['np_tuition']:.0f}% of the list price", 20, STOCK, bold=True
                  ).to_edge(DOWN, buff=1.2)
        src = source("NCES, Digest of Education Statistics 2024, Tables 330.10 and 331.20 (2022-23); this series' ratio", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the grants are large. Average private non-profit tuition was {L['np_tuition']:,.0f} dollars; "
             f"<bookmark mark='b'/> the average grant from the college, {L['np_avg']:,.0f}. <bookmark mark='c'/> At public colleges, "
             f"tuition of {L['pub_tuition']:,.0f} <bookmark mark='d'/> and grants of {L['pub_avg']:,.0f}, on top of state and federal "
             f"aid. The sticker price is a starting point; at private colleges a typical grant is about "
             f"{100 * L['np_avg'] / L['np_tuition']:.0f} per cent of it.",
             base=[rows.axis, src], steps=[rows[0], rows[1], rows[2], VGroup(rows[3], note)])

    def works(self):
        S = R["run"]["schemes"]
        a, f = S["list and need-based aid"], S["one price, $52,500"]
        c = stat_cards([(f"{100 * a['discount']:.0f}%", "average discount off the $70,000 list", AID),
                        (f"{100 * a['paying_list']:.0f}%", "of the class pays the full list price", FAMILY),
                        (f"{100 * a['poor_share']:.0f}%", "of the class from families under $60,000", STUDENT)], y=0.9, size=40, span=12.4)
        cmp_ = tx(f"one price of $52,500 for all: {100 * f['poor_share']:.0f}% from families under $60,000", 19, GREY_A).move_to([0, -1.2, 0])
        tag = estimate_tag("the Works' college (Run it): this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> Run it's college shows how this works. With a list price of seventy thousand dollars and grants "
             f"that bring each family down to what it can pay, the average student gets {100 * a['discount']:.0f} per cent off. "
             f"<bookmark mark='b'/> Only {100 * a['paying_list']:.0f} per cent pay the list price: the families who can. "
             f"<bookmark mark='c'/> And {100 * a['poor_share']:.0f} per cent of the class come from families earning under sixty "
             f"thousand dollars. <bookmark mark='d'/> Charge everyone the same fifty-two and a half thousand instead, and "
             f"{100 * f['poor_share']:.0f} per cent do. The high sticker price is what pays for the grants.",
             base=[tag], steps=list(c) + [cmp_])

    def trend(self):
        L = R["listnet"]
        ser = {"all colleges": ({float(y): v for y, v in L["all_share_path"].items()}, COLLEGE),
               "private non-profit": ({float(y): v for y, v in L["np_share_path"].items()}, FAMILY)}
        ch = line_chart(ser, x=(2001, 2023), y=(0, 100), xticks=[2001, 2007, 2013, 2019, 2023], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="new full-time students with an institutional grant",
                        width=8.0, height=3.8, center=(-1.4, -0.5))
        L_, Lb = ch.lines, ch.labels
        a, n = L["all_share_path"], L["np_share_path"]
        src = source("NCES, Digest of Education Statistics 2024, Table 331.20 (academic years ending in spring)", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the discount has spread. In 2000-01, {a[2001]:.0f} per cent of new full-time students at all "
             f"colleges got a grant from their college; in 2022-23, {a[2023]:.0f} per cent. <bookmark mark='b'/> At private non-profits, "
             f"from {n[2001]:.0f} to {n[2023]:.0f} per cent. List prices rose, and so did the share of students who do not pay them.",
             base=[ch.frame, src], steps=[VGroup(L_["all colleges"], Lb["all colleges"]), VGroup(L_["private non-profit"], Lb["private non-profit"])])

    def lesson(self):
        lines = [("most private students pay well below the list price", FAMILY),
                 ("the list price sorts families: those who can pay it, do", COLLEGE),
                 ("the discount grows as the list price grows", AID),
                 ("so the sticker overstates what most families pay", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> most private students pay well below the list price. <bookmark mark='b'/> The list price sorts "
             "families: those who can pay it, do. <bookmark mark='c'/> The discount grows as the list price grows, <bookmark mark='d'/> "
             "so the sticker overstates what most families pay; in the Works, only those who can afford it pay it in full.",
             base=[head("List price, net price"), tag], steps=list(g))
