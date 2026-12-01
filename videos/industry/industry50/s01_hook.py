from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.baylor()
        self.plan()
        self.today()
        self.bedside()
        self.title()

    def baylor(self):
        H = R["hook"]
        hosp = draw.hospital(3.0).move_to([-3.8, 0.3, 0])
        lab = tx("Baylor University Hospital, Dallas", 16, HOSP, bold=True).next_to(hosp, DOWN, buff=0.2)
        def unpaid(a):
            b = draw.hospital_bill(2.4, lines=(("Ward, ten days", ""), ("Operating room", ""), ("Laboratory", "")), total="UNPAID")
            b.remove(b.paid)
            return b.scale(0.75).rotate(a)
        notes = VGroup(*[unpaid(a) for a in (0.12, -0.05, 0.08)]).arrange(RIGHT, buff=-0.6).move_to([2.6, 0.6, 0])
        nl = tx("unpaid bills, many of them teachers'", 17, OUT, bold=True).next_to(notes, DOWN, buff=0.3)
        src = source("Blue Cross and Blue Shield of Texas, its own account of the plan (2019)", size=12)
        get("bc50.1929")
        beat(self,
             f"<bookmark mark='a'/> December {H['year']}, weeks after the stock market crash. Justin Ford Kimball has just taken over "
             "the running of Baylor University Hospital in Dallas. <bookmark mark='b'/> Going through the books, he finds that many "
             "of the unpaid bills belong to the city's schoolteachers, who fall ill or have babies and cannot pay.",
             base=[src], steps=[VGroup(hosp, lab), VGroup(notes, nl)])

    def plan(self):
        H = R["hook"]
        c = stat_cards([(f"{H['cents']} cents", "a month, paid in advance", PAYER), (f"{H['days']} days", "of hospital care, if needed", HOSP),
                        (f"{H['enrolled']}%", "of Dallas teachers joined", IN)], y=0.5, size=44, span=12.4)
        note = tx("the patient no longer pays the hospital: a plan does", 22, STOCK, bold=True).move_to([0, -1.3, 0])
        src = source("Blue Cross and Blue Shield of Texas, its own account of the plan (2019)", size=12)
        beat(self,
             f"<bookmark mark='a'/> His answer: a teacher pays {H['cents']} cents a month, six dollars a year, in advance. "
             f"<bookmark mark='b'/> In return, up to {H['days']} days in the hospital, operating room and laboratory included. "
             f"<bookmark mark='c'/> About {H['enrolled']} per cent of the city's teachers join, and the plan grows into Blue Cross. "
             "<bookmark mark='d'/> From that day the person in the bed and the one who pays the bill are no longer the same.",
             base=[src], steps=list(c) + [note])

    def today(self):
        H = R["hook"]
        c = stat_cards([(tn(H["nhe"] / 1000, 2), "spent on health in America, 2024", PAYER), (f"${H['pc']:,}", "a person", PATIENT),
                        (f"{H['share']:.0f}%", "of GDP", STOCK)], y=0.5, size=44, span=12.4)
        src = source("CMS Office of the Actuary, National Health Expenditure Accounts (December 2025)", size=12)
        beat(self,
             f"Ninety-five years on, <bookmark mark='a'/> Americans spent {H['nhe'] / 1000:.2f} trillion dollars on health in 2024, "
             f"<bookmark mark='b'/> {H['pc']:,} dollars for every person, <bookmark mark='c'/> {H['share']:.0f} per cent of everything "
             "the country produced.",
             base=[src], steps=list(c))

    def bedside(self):
        H = R["hook"]
        items = [("1970: share of hospital bills paid by the patient", H["oop70"], OOP, f"{H['oop70']:.1f}%"),
                 ("2024", H["oop_share"], OOP, f"{H['oop_share']:.1f}%: {bn(H['oop'], 1)} of {tn(H['hosp'] / 1000, 2)}")]
        rows = hbars(items, max_value=10, x0=1.2, top=1.0, row=1.2, length=4.6, size=18, bar_h=0.62)
        bed = draw.bed(2.2).move_to([-4.9, 0.4, 0])
        hd = tx("Who pays at the hospital", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("CMS, National Health Expenditure Accounts: hospital care by source of funds", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 1970, patients paid {H['oop70']:.0f} per cent of America's hospital bills themselves. "
             f"<bookmark mark='b'/> In 2024, {H['oop_share']:.1f} per cent: {H['oop']:.0f} billion dollars out of "
             f"{H['hosp'] / 1000:.2f} trillion. Almost every hospital dollar is paid by someone other than the patient, at a price "
             "the patient never sees.",
             base=[rows.axis, hd, bed, src], steps=list(rows))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part fifty: hospitals and doctors. Why does nobody know what a hospital stay costs, "
                            "including the hospital?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
