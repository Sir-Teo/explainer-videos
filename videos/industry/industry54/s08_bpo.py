from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Bpo(VoiceoverScene):
    def construct(self):
        card(self, 6, "Call centres and back offices", "Who answers when you call your bank?",
             "Chapter six. Business process outsourcing: call centres, claims processing and back offices, sold by the seat.",
             lit=("unit", "make"))
        self.what()
        self.us_jobs()
        self.firms()
        self.phl()
        self.margins()
        self.reps()
        self.lesson_()

    def what(self):
        hs = draw.headset(1.8).move_to([-4.8, 0.4, 0])
        lines = VGroup(tx("customer service by phone, chat and email", 19, BPO, bold=True),
                       tx("claims, payments, invoices and payroll processed for others", 19, OFFSHORE, bold=True),
                       tx("content moderation and the labelling of data for AI", 19, PLATFORM, bold=True),
                       tx("sold by the seat, the hour or the transaction", 19, CLIENT, bold=True)).arrange(DOWN, aligned_edge=LEFT,
                                                                                                         buff=0.38).move_to([1.2, 0.1, 0])
        tag = estimate_tag("this series' summary of what the companies' 10-Ks describe", size=12)
        beat(self,
             "<bookmark mark='a'/> The other half of outsourcing is processes, not code. Answering customers by phone, chat and "
             "email; <bookmark mark='b'/> processing claims, payments and payroll; <bookmark mark='c'/> moderating what people "
             "post, and labelling data to train artificial intelligence. <bookmark mark='d'/> It is sold by the seat, the hour or "
             "the transaction, and the seat can be anywhere a good line and the right language are.",
             base=[hs, tag], steps=list(lines))

    def us_jobs(self):
        B = R["bpo"]
        ser = {"business support services": (B["support"], BPO)}
        ch = line_chart(ser, x=(2000, 2027), y=(0, 1.0), xticks=[2000, 2006, 2012, 2018, 2026], yticks=[0, 0.25, 0.5, 0.75, 1.0],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.2f}m", ylabel="Americans employed, including call centres",
                        width=7.8, height=4.0, center=(-1.6, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("BLS Current Employment Statistics via FRED (CES6056140001)", size=12)
        beat(self,
             f"<bookmark mark='a'/> In America, the industry that includes call centres employed about {B['s00']:.2f} million "
             f"people in 2000 and about {B['s_last']:.2f} million in 2026, while the country's total employment grew by about a "
             "fifth. In this series' reading, some of that work moved abroad and some moved to software.",
             base=[ch.frame, src], steps=[VGroup(L["business support services"], Lb["business support services"])])

    def firms(self):
        F = R["bpo"]["firms"]
        names = {"CNXC": "Concentrix", "G": "Genpact", "TTEC": "TTEC", "EXLS": "EXL", "TASK": "TaskUs"}
        items = [(names[k], v[max(v)], BPO, f"{bn(v[max(v)], 2)} (2021: {bn(v[2021], 2)})") for k, v in
                 sorted(F.items(), key=lambda kv: -kv[1][max(kv[1])])]
        rows = hbars(items, max_value=12, x0=-0.4, top=1.8, row=0.8, length=5.0, size=17, bar_h=0.48)
        hd = tx("Listed business-process outsourcers: revenue, latest fiscal year", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("SEC company facts (Forms 10-K); TaskUs, Form 10-K for 2025", size=12)
        c = F["CNXC"]
        beat(self,
             f"<bookmark mark='a'/> The listed firms: Concentrix, {c[max(c)]:.1f} billion dollars, up from {c[2021]:.1f} billion in "
             f"2021, and Genpact, {F['G'][max(F['G'])]:.1f} billion; <bookmark mark='b'/> then EXL, TTEC and TaskUs, for which, "
             "by its own account, content moderation is a large and growing part of the business.",
             base=[rows.axis, hd, src], steps=[rows[:2], rows[2:]])

    def phl(self):
        B = R["bpo"]
        c = stat_cards([(f"${B['phl'][2005]:.1f}bn", "the Philippines' computer-services exports, 2005", BPO),
                        (f"${B['phl'][2025]:.1f}bn", "in 2025", BPO)], y=0.6, size=44, span=9)
        note = tx("call-centre work is counted mostly as other business services, so this understates it", 16, GREY_A).move_to([0, -1.2, 0])
        src = source("IMF balance-of-payments statistics via the World Bank; the note is this series' reading", size=12)
        beat(self,
             f"<bookmark mark='a'/> The Philippines, where English is an official language, sold {B['phl'][2005]:.1f} billion "
             f"dollars of computer services in 2005 <bookmark mark='b'/> and {B['phl'][2025]:.1f} billion in 2025. "
             "<bookmark mark='c'/> Its call centres are counted mostly elsewhere in the statistics, as business services, so the "
             "real export is larger.",
             base=[src], steps=list(c) + [note])

    def margins(self):
        g = {c["ticker"]: c for c in R["landscape"]["companies"]}
        items = [(g[k]["name"], g[k]["margin"], BPO, f"{g[k]['margin']:.1f}%") for k in ("EXLS", "G", "TASK", "CNXC", "TTEC")]
        rows = hbars(items, max_value=16, x0=0.4, top=1.8, row=0.8, length=5.0, size=17, bar_h=0.48)
        hd = tx("Pre-tax income over revenue, median of the last five years", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("SEC company facts (Forms 10-K); this series' medians", size=12)
        beat(self,
             f"<bookmark mark='a'/> Their margins split in two. EXL and Genpact, which sell analytics and finance processes, "
             f"keep about {g['EXLS']['margin']:.0f} cents on the dollar. <bookmark mark='b'/> The call-centre firms keep far less: "
             f"Concentrix {g['CNXC']['margin']:.0f}, TTEC {g['TTEC']['margin']:.0f}. A voice on a phone is easier to replace than "
             "a judgement about a claim.",
             base=[rows.axis, hd, src], steps=[rows[:3], rows[3:]])

    def reps(self):
        E = R["extra"]
        c = stat_cards([(f"{E['cust04'] / 1e6:.2f}m", "American customer service representatives, 2004", BPO),
                        (f"{E['cust25'] / 1e6:.2f}m", "in 2025", BPO),
                        (f"{100 * (E['cust25'] / E['cust04'] - 1):+.0f}%", "the change, as all jobs grew 21%", STOCK)], y=0.6, size=40,
                       span=12.4)
        src = source("BLS, Occupational Employment and Wage Statistics, May 2004 and May 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Yet the number of Americans answering customers grew: about "
             f"{E['cust04'] / 1e6:.1f} million in 2004, <bookmark mark='b'/> {E['cust25'] / 1e6:.1f} million in 2025, "
             f"<bookmark mark='c'/> up {100 * (E['cust25'] / E['cust04'] - 1):.0f} per cent. Much of what moved offshore was new "
             "work; much of what stayed needed an American voice.",
             base=[src], steps=list(c))

    def lesson_(self):
        lesson(self, "Call centres and back offices",
               [("processes travel as well as code", BPO),
                ("sold by the seat, the hour or the transaction", CLIENT),
                ("American call-centre jobs fell while total jobs grew", COST),
                ("the same work is the first to meet automated answers", PLATFORM)],
               "So: <bookmark mark='a'/> processes travel as well as code. <bookmark mark='b'/> They are sold by the seat, the hour "
               "or the transaction. <bookmark mark='c'/> American jobs in the industry fell while total jobs grew. "
               "<bookmark mark='d'/> And in this series' reading, routine conversations are the first work to meet automated "
               "answers.")
