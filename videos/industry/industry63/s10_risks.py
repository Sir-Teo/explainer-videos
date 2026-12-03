from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Risks(VoiceoverScene):
    def construct(self):
        card(self, 8, "Risks", "What single thing could break this company?",
             "Chapter eight. Risks. What single thing could break this company?", lit=("change", "moat"))
        self.four()
        self.supplier()
        self.regulator()
        self.person()
        self.lesson_()

    def four(self):
        C = R["checks"]["concentration"]
        rows = [("one customer", f"pays {C['top']:.0f}% of revenue; renewal in {C['ends']}; piloting its own system", FOUND),
                ("one supplier", "the claims clearinghouse its software sends dental claims through", CASH),
                ("one regulator", "health-privacy law: a breach of patient records is costly and public", CHECK),
                ("one person", "the founder holds the large customer's relationship and the product roadmap", NEW)]
        g = VGroup()
        for name, what, col in rows:
            box = RoundedRectangle(corner_radius=0.1, width=12.2, height=0.95, stroke_color=col, stroke_width=2.5,
                                   fill_color="#1A2130", fill_opacity=1)
            t = VGroup(tx(name, 20, col, bold=True), tx(what, 16, WHITE)).arrange(RIGHT, buff=0.5)
            fit(t, 11.6)
            t.move_to(box.get_left() + RIGHT * 0.35, aligned_edge=LEFT)
            g.add(VGroup(box, t))
        g.arrange(DOWN, buff=0.3).move_to([0, -0.1, 0])
        tag = estimate_tag("the Works: the invented company's single points of failure", size=12)
        beat(self,
             "<bookmark mark='a'/> Diligence ends with the single points of failure: one customer, one supplier, one "
             "regulator, one person. One customer we have met. <bookmark mark='b'/> One supplier: dental software sends "
             "insurance claims through a clearinghouse, and if it stops, offices stop being paid. <bookmark mark='c'/> One "
             "regulator: the software holds patients' records, so health-privacy law applies, and a breach is costly and "
             "public. <bookmark mark='d'/> One person: in this invented company, the founder holds the large customer's "
             "relationship and the plans for the product.",
             base=[tag], steps=list(g))

    def supplier(self):
        q = quote(["'in February 2024, Change Healthcare, a subsidiary of UnitedHealth Group",
                   "and the largest clearinghouse for medical claims in the U.S., was the subject",
                   "of a cyberattack that required it to take offline its computer systems'"],
                  "Patterson Companies, Form 10-K for fiscal 2024", size=20)
        q.move_to([0, 0.6, 0])
        note = tx("many dental practices could not process insurance claims; the outage 'has generated litigation'", 17, CASH).move_to([0, -1.6, 0])
        src = source("Patterson Companies, Form 10-K for fiscal 2024 (risk factors and legal proceedings)", size=12)
        beat(self,
             "<bookmark mark='a'/> The supplier risk is not hypothetical. In February 2024 a cyberattack took Change "
             "Healthcare, America's largest clearinghouse for medical claims, offline. Patterson, which sells the Eaglesoft "
             "dental system, told its investors that the outage hurt its business. <bookmark mark='b'/> Many of its "
             "practice software products sent claims through Change, so many dental practices could not process their "
             "insurance claims; Patterson stopped charging for the link while it was down, and the outage, it said, "
             "has generated litigation. A diligence team asks: which outside systems does the product depend on, and "
             "what happens to the customers when one stops?",
             base=[src], steps=[q, note])

    def regulator(self):
        lines = [("which patient data the product holds, and where", CHECK),
                 ("the security reviews and any past breaches", FOUND),
                 ("the insurance that covers a breach", OLD),
                 ("the contracts' promises on uptime and data", CASH)]
        lines_beat(self,
                   "<bookmark mark='a'/> For the regulator, the checks are concrete. Which patient data the product "
                   "holds, and where. <bookmark mark='b'/> The security reviews, and every past breach, however small. "
                   "<bookmark mark='c'/> The insurance that would pay for one. <bookmark mark='d'/> And what the contracts "
                   "promise customers about uptime and their data, because those promises become liabilities when "
                   "something goes wrong.",
                   lines, "the film's summary of a technology and privacy review")

    def person(self):
        lines = [("who holds the key customer relationships?", NEW),
                 ("who knows how the product is built?", NEW),
                 ("what keeps them after the sale: equity, contracts, a role?", CASH),
                 ("and what happens if they leave in year one?", FOUND)]
        lines_beat(self,
                   "<bookmark mark='a'/> And the person. Who holds the key customer relationships? <bookmark mark='b'/> Who "
                   "knows how the product is built? <bookmark mark='c'/> What keeps them after the sale, when they have "
                   "just been paid: shares in the new company, a contract, a role worth staying for? "
                   "<bookmark mark='d'/> And what happens to the large customer if the founder leaves in the first year?",
                   lines, "the film's summary")

    def lesson_(self):
        lesson(self, "Risks",
               [("list the single points of failure: customer, supplier, regulator, person", NEW),
                ("the supplier risk is real: Change Healthcare, 2024", CASH),
                ("check data, security, insurance and promises", CHECK),
                ("tie the key people to the deal", FOUND)],
               "To sum up the risks. <bookmark mark='a'/> List the single points of failure: one customer, one supplier, one regulator, one "
               "person. <bookmark mark='b'/> The supplier risk is real, as the Change Healthcare attack showed in 2024. "
               "<bookmark mark='c'/> Check the data, the security, the insurance and the promises. <bookmark mark='d'/> "
               "And tie the key people to the deal.")
