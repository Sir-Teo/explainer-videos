from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Film(VoiceoverScene):
    def construct(self):
        card(self, 5, "Film and cameras", "Two film makers met the same cliff. Why did one survive it?",
             "Chapter five. Film and cameras. Kodak and Fujifilm faced the same cliff at the same time.", lit=("change", "make"))
        self.sales()
        self.bankrupt()
        self.today()
        self.fuji()
        self.why()
        self.lesson_()

    def sales(self):
        F = R["film"]["sales"]
        items = [(str(y), v, NEW if y <= 2005 else DEAD, bn(v, 1)) for y, v in F.items()]
        rows = hbars(items, max_value=16, x0=-0.4, top=1.9, row=0.66, length=5.6, size=18, bar_h=0.4)
        hd = tx("Eastman Kodak's sales, $bn, as each year's 10-K reported them", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        roll = draw.film_roll(1.0).move_to([-5.0, -1.9, 0])
        src = source("Eastman Kodak, Forms 10-K for 2001, 2005, 2008, 2011, 2017 and 2025; the company also sold businesses", size=12)
        beat(self,
             f"<bookmark mark='a'/> Kodak's sales were {F[2000]:.0f} billion dollars in 2000, and still as much in 2005: for "
             "five years the cliff did not show. <bookmark mark='b'/> Then the bars shrink, and keep "
             f"shrinking: by 2025, about {F[2025]:.0f} billion, less than a tenth of the peak. Part of the fall came from "
             "businesses Kodak sold along the way, and the rest from a world buying less and less of what it made.",
             base=[rows.axis, hd, src, roll], steps=[VGroup(*rows[:2]), VGroup(*rows[2:])])

    def bankrupt(self):
        c = stat_cards([(f"{R['film']['ch11']}", "Kodak files for chapter 11, 19 January", DEAD),
                        (bn(R["film"]["sales"][2017], 2), "its sales after reorganizing, 2017", OLD)], y=0.6, size=40, span=9.0)
        src = source("Eastman Kodak, Form 8-K of 19 January 2012 and Form 10-K for 2017", size=12)
        beat(self,
             f"<bookmark mark='a'/> On 19 January {R['film']['ch11']} Eastman Kodak filed for bankruptcy. <bookmark mark='b'/> "
             "It came out of it a much smaller company, selling about one-and-a-half billion dollars of goods a year. A "
             "decline that took a decade to show in the accounts took one court filing to finish.",
             base=[src], steps=list(c))

    def today(self):
        K = {y: d for y, d in _kodak().items() if y >= 2014}
        ser = {"revenue": ({float(y): d["revenue"] for y, d in K.items() if d["revenue"]}, NEW),
               "operating income": ({float(y): d["opinc"] for y, d in K.items() if d["opinc"] is not None}, LIVE)}
        ch = line_chart(ser, x=(2014, 2025), y=(-0.5, 2.5), xticks=[2014, 2016, 2018, 2020, 2022, 2025], yticks=[-0.5, 0, 0.5, 1.0, 1.5, 2.0, 2.5],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{'-' if v < 0 else ''}${abs(v):.1f}bn", ylabel="Eastman Kodak, $bn a year",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        src = source("SEC company facts (Eastman Kodak's Forms 10-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> Since then the smaller Kodak's revenue has kept drifting down, "
             "<bookmark mark='b'/> and its operating income has hovered around nothing, some years a little above, some a "
             "little below. Kodak survived its own decline; it did not win it.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["revenue"], ch.labels["revenue"]),
                                          VGroup(ch.lines["operating income"], ch.labels["operating income"])])

    def fuji(self):
        steps_ = [("2006", "a holding company over film, copiers and everything else"), ("2008", "Toyama Chemical: medicines"),
                  ("2011", "Diosynth and MSD Biologics: making biologic drugs for others"), ("2012", "SonoSite: ultrasound"),
                  ("2015", "Cellular Dynamics: stem cells for drug discovery"), ("2018", "Irvine Scientific: cell culture media")]
        g = VGroup()
        for k, (y, t) in enumerate(steps_):
            row = VGroup(tx(y, 20, NEW, bold=True), tx(t, 18, WHITE)).arrange(RIGHT, buff=0.4)
            g.add(row)
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.0, 0])
        for m in g:
            fit(m)
        hd = tx("Fujifilm's moves, in its own history", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("FUJIFILM Holdings, 'History of Fujifilm Group' (the company's own account)", size=12)
        beat(self,
             "<bookmark mark='a'/> Fujifilm met the same cliff. In 2006 it became a holding company over its film, copier "
             "and other businesses. <bookmark mark='b'/> In 2008 it bought a drug maker, Toyama Chemical. "
             "<bookmark mark='c'/> In 2011, plants that make biologic medicines for other companies. <bookmark mark='d'/> "
             "In 2012 an ultrasound maker, <bookmark mark='e'/> in 2015 a stem-cell company, <bookmark mark='f'/> and in "
             "2018 a maker of the media cells are grown in.",
             base=[hd, src], steps=list(g))

    def why(self):
        lines = [("film is chemistry: thin coatings, pure chemicals, clean factories", TOB),
                 ("those skills transfer to medicines, cell culture and materials", LIVE),
                 ("Fujifilm took the skills elsewhere; Kodak, for longer, defended the product", NEW),
                 ("a firm can leave a dying market without leaving what it is good at", CORE)]
        lines_beat(self,
                   "<bookmark mark='a'/> Why the difference? Our answer, and it is a judgement rather than a measurement: film "
                   "is chemistry, made of thin coatings, pure chemicals and very clean factories. <bookmark mark='b'/> Those "
                   "skills carry over to medicines, cell culture "
                   "and materials. <bookmark mark='c'/> Fujifilm took the skills to new markets; Kodak, for longer, defended "
                   "the old product. <bookmark mark='d'/> A firm can leave a dying market without leaving what it is good at.",
                   lines, "this series' reading")

    def lesson_(self):
        F = R["film"]["sales"]
        lesson(self, "Film and cameras",
               [(f"Kodak: {bn(F[2005], 1)} of sales in 2005, bankrupt in 2012", DEAD),
                ("the cliff took film in a few years", NEW),
                ("Fujifilm moved its chemistry into medicine and materials", LIVE),
                ("leave the product, keep the skills", CORE)],
               f"Two firms, one cliff. <bookmark mark='a'/> Kodak went from {F[2005]:.0f} billion dollars of sales in 2005 to bankruptcy in 2012. "
               "<bookmark mark='b'/> The cliff took film in a few years. <bookmark mark='c'/> Fujifilm moved what it knew into "
               "medicine and materials. <bookmark mark='d'/> Leave the product; keep the skills.")


def _kodak():
    from explainer.industry.data.fetch import read
    out = {}
    for r in read("sec_decline"):
        if r["ticker"] == "KODK" and str(r["year_end"])[5:10] == "12-31":
            out[int(str(r["year_end"])[:4])] = {"revenue": float(r["revenue"]) if r["revenue"] not in ("", None) else None,
                                                "opinc": float(r["opinc"]) if r["opinc"] not in ("", None) else None}
    return out
