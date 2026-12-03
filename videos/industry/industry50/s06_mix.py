from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Mix(VoiceoverScene):
    def construct(self):
        card(self, 5, "Payer mix as the business model", "Who subsidizes whom inside a hospital?",
             "Chapter five. Payer mix as the business model: who subsidizes whom.", lit=("dollar", "moat"))
        self.hca()
        self.medpac()
        self.works()
        self.dialysis()
        self.er()
        self.lesson()

    def hca(self):
        M = R["mix"]["hca"]
        cols = {"Medicare": MEDICARE, "managed Medicare": MEDICARE, "Medicaid": MEDICAID, "managed Medicaid": MEDICAID,
                "private insurers": PRIVATE, "international insurers": PRIVATE, "other, including the uninsured": OOP}
        tot = sum(M.values())
        items = [(k, v, cols[k], f"{bn(v, 1)} ({100 * v / tot:.0f}%)") for k, v in M.items()]
        rows = hbars(items, max_value=40, x0=-0.2, top=1.9, row=0.62, length=5.2, size=16, bar_h=0.38)
        hd = tx(f"HCA's revenue by payer, 2025: {bn(tot, 1)}", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("HCA Healthcare, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Look at where HCA's money came from in 2025. Traditional Medicare, {M['Medicare']:.1f} billion "
             f"dollars; <bookmark mark='b'/> Medicare plans run by private insurers, {M['managed Medicare']:.1f} billion. "
             f"<bookmark mark='c'/> Medicaid <bookmark mark='d'/> and its managed plans, {M['Medicaid'] + M['managed Medicaid']:.1f} "
             f"billion together. <bookmark mark='e'/> And private insurers, {M['private insurers']:.1f} billion: almost half. "
             "<bookmark mark='f'/> Insurers abroad <bookmark mark='g'/> and everything else, the uninsured among them, are small.",
             base=[rows.axis, hd, src], steps=list(rows))

    def medpac(self):
        Mx = R["mix"]
        items = [("all payers together", Mx["allpayer"], IN, f"+{Mx['allpayer']:.1f}%"),
                 ("traditional Medicare", Mx["ffs"], OUT, f"{Mx['ffs']:.1f}%"),
                 ("Medicare, efficient hospitals (median)", Mx["efficient"], STOCK, f"{Mx['efficient']:.0f}%")]
        rows = hbars(items, max_value=14, x0=0.8, top=1.2, row=1.0, length=4.4, size=17, bar_h=0.55)
        hd = tx("American hospitals' margins, fiscal 2024", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("the gap is made up by other payers, private insurers above all", 18, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        src = source("MedPAC, Report to the Congress, March 2026, chapter 3", size=12)
        beat(self,
             f"<bookmark mark='a'/> Across America's general hospitals, Congress's own Medicare advisers found an operating margin of "
             f"{Mx['allpayer']:.1f} per cent in 2024 on all patients together. <bookmark mark='b'/> On traditional Medicare patients, "
             f"{Mx['ffs']:.1f} per cent: a loss of about twelve cents on every Medicare dollar. <bookmark mark='c'/> The median "
             f"hospital that keeps its costs low came close to breaking even on Medicare, at {Mx['efficient']:.0f} per cent. "
             "<bookmark mark='d'/> By simple arithmetic, the difference is made up by the other payers, private insurers above all.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def works(self):
        W = R["mix"]["works_dollars"]
        items = [(k if k != "commercial" else "private insurers", v, PAYER_COL[k], mn(v, 1)) for k, v in W.items()]
        rows = hbars(items, max_value=60, x0=0.0, top=1.5, row=0.9, length=4.6, size=17, bar_h=0.5)
        hd = tx("The Works' hospital: profit or loss by payer, a year", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: each payer's cases bear their share of all costs", size=12)
        b = R["run"]["base"]
        beat(self,
             "<bookmark mark='a'/> The Works' hospital shows the same pattern. Medicare patients lose it "
             f"{abs(W['Medicare']):.0f} million dollars a year, <bookmark mark='b'/> Medicaid patients {abs(W['Medicaid']):.0f} "
             f"million, <bookmark mark='c'/> private insurers' patients earn it {W['commercial']:.0f} million, "
             f"<bookmark mark='d'/> and the uninsured lose {abs(W['uninsured']):.0f}. The whole hospital keeps "
             f"{100 * b['margin']:.1f} per cent. Its business model is its payer mix.",
             base=[hd, tag], steps=list(rows))

    def dialysis(self):
        Mx = R["mix"]
        o = R["outside"]
        c = stat_cards([(f"{Mx['dv_pat']:.0f}%", "of DaVita's American dialysis patients have commercial insurance", PRIVATE),
                        (f"{Mx['dv_rev']:.0f}%", "of its dialysis revenue comes from them", STOCK),
                        (f"{Mx['dv_ratio']:.1f}x", "what each brings in, against other patients", OUT)], y=0.5, size=42, span=12.6)
        note = tx(f"average revenue per treatment: ${o['dv_per']:.0f}, across {o['dv_tx']:.1f} million treatments", 17, GREY_A).to_edge(DOWN, buff=1.2)
        src = source("DaVita, Form 10-K for 2025; the ratio is this series' arithmetic", size=12)
        beat(self,
             f"<bookmark mark='a'/> The same holds outside hospitals. Only {Mx['dv_pat']:.0f} per cent of the patients at DaVita's "
             f"American dialysis clinics have commercial insurance; <bookmark mark='b'/> they bring in {Mx['dv_rev']:.0f} per cent of "
             f"its dialysis revenue. <bookmark mark='c'/> Each brings in about {Mx['dv_ratio']:.1f} times as much as a patient on "
             "Medicare or Medicaid. Lose a few of those patients and the clinic's arithmetic changes.",
             base=[src], steps=list(c) + [note])

    def er(self):
        C = R["costs"]
        amb = draw.ambulance(3.0).move_to([-3.8, 0.0, 0])
        lines = VGroup(tx(f"HCA's emergency rooms: {C['er']:.1f} million visits in 2025", 18, OUT, bold=True),
                       tx("emergency rooms must examine and stabilize anyone who arrives", 18, STOCK, bold=True),
                       tx("whether or not they can pay", 18, OOP, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([2.4, 0.2, 0])
        tag = estimate_tag("HCA Healthcare, Form 10-K for 2025; the duty to treat is this series' summary of federal law (EMTALA, 1986)", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the emergency room. HCA's took {C['er']:.1f} million visits in 2025. <bookmark mark='b'/> By "
             "federal law, an emergency room must examine and stabilize anyone who comes in, <bookmark mark='c'/> whether or not they "
             "can pay. It is the hospital's front door, its most expensive one, and the place where the uninsured are treated.",
             base=[amb, tag], steps=list(lines))

    def lesson(self):
        lines = [("public payers pay less than the average cost", MEDICARE),
                 ("private insurers pay more, and make up the difference", PRIVATE),
                 ("a hospital's profit is set by its mix of payers", STOCK),
                 ("lose the privately insured, and the model breaks", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> public payers pay less than the average cost. <bookmark mark='b'/> Private insurers pay more and "
             "make up the difference. <bookmark mark='c'/> A hospital's profit is set by its mix of payers, <bookmark mark='d'/> and if "
             "it loses its privately insured patients, the model breaks. By this series' reading, that is why hospitals are built "
             "where the insured live.",
             base=[head("Payer mix as the business model"), tag], steps=list(g))
