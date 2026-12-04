from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Others(VoiceoverScene):
    def construct(self):
        card(self, 9, "Others in infancy, and the state at birth", "Which other industries are being born, and what does the state do?",
             "Chapter nine. Others in infancy, and the state at birth. Not every new industry starts with a crowd of small "
             "firms.", lit=("change", "moat"))
        self.medicine()
        self.share()
        self.scale()
        self.quantum()
        self.taxis()
        self.state()
        self.lesson_()

    def medicine(self):
        O = R["others"]
        items = [("Mounjaro, 2024", O["mounjaro"][2024], CORE, bn(O["mounjaro"][2024], 1)),
                 ("Mounjaro, 2025", O["mounjaro"][2025], CORE, bn(O["mounjaro"][2025], 1)),
                 ("Zepbound, 2024", O["zepbound"][2024], NEW, bn(O["zepbound"][2024], 1)),
                 ("Zepbound, 2025", O["zepbound"][2025], NEW, bn(O["zepbound"][2025], 1))]
        rows = hbars(items, max_value=25, x0=0.4, top=1.5, row=0.9, length=5.4, size=18, bar_h=0.5)
        hd = tx("Eli Lilly's revenue from tirzepatide, by brand", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Eli Lilly and Company, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> A new category of medicine was born inside an old company. Eli Lilly's tirzepatide, sold as "
             f"Mounjaro for diabetes, earned {O['mounjaro'][2024]:.1f} billion dollars in 2024 <bookmark mark='b'/> and "
             f"{times(O['mounjaro'][2025] / O['mounjaro'][2024])} that the next year. <bookmark mark='c'/> As Zepbound, for "
             "obesity, it grew "
             + ("faster still, " if O['zepbound'][2025] / O['zepbound'][2024] > O['mounjaro'][2025] / O['mounjaro'][2024] else "too, ")
             + f"<bookmark mark='d'/> to {O['zepbound'][2025]:.1f} billion that year.",
             base=[rows.axis, hd, src], steps=list(rows))

    def share(self):
        O = R["others"]
        c = stat_cards([(f"{O['share']:.0f}%", "of Lilly's 2025 revenue from Mounjaro and Zepbound", NEW),
                        (bn(O["total"], 1), "Lilly's total revenue, 2025", CORE)], y=0.6, size=44, span=10.0)
        src = source("Eli Lilly and Company, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> By 2025 the two brands were {O['share']:.0f} per cent of Lilly's revenue. "
             "<bookmark mark='b'/> No crowd of start-ups, no shakeout: in medicines, Part 20 showed, patents and the cost of "
             "trials let the inventors keep a new category to themselves for years. Births differ by industry.",
             base=[src], steps=list(c))

    def scale(self):
        O = R["others"]
        M = R["money"]
        rev7 = sum(M[t]["revenue"] for t in ("JOBY", "ACHR", "SPCE", "QS", "IONQ", "RKLB", "PONY"))
        c = stat_cards([(bn(O["mounjaro"][2025] + O["zepbound"][2025], 1), "tirzepatide's revenue, 2025 alone", NEW),
                        (bn(rev7, 1), "seven listed newborns' revenue, 2020-2025 together", DEAD)], y=0.6, size=44, span=10.0)
        src = source("Eli Lilly, Form 10-K for 2025; SEC company facts", size=12)
        beat(self,
             "<bookmark mark='a'/> The contrast with chapter six is stark. One medicine, born inside an incumbent, earned "
             f"{O['mounjaro'][2025] + O['zepbound'][2025]:.1f} billion dollars in 2025 alone. <bookmark mark='b'/> The seven "
             f"listed newborns of chapter six earned {rev7:.1f} billion between them in six years. When an established firm "
             "can carry a new product through regulators and into a market it already serves, birth can be fast and enormous.",
             base=[src], steps=list(c))

    def quantum(self):
        M = R["money"]["IONQ"]
        lines = [("quantum computers: small revenue, losses several times larger", BET),
                 (f"IonQ, 2025: revenue {bn(M['rev25'], 2)}, operating loss {bn(-M['op25'], 2)}", BET),
                 ("several designs still compete: no dominant design yet", NEW),
                 ("in chapter three's terms, birth, before the crowd and the shakeout", CORE)]
        lines_beat(self,
                   "<bookmark mark='a'/> Quantum computers are earlier still. The listed makers' revenue is small and their "
                   "losses several times larger: <bookmark mark='b'/> IonQ, the largest, lost about "
                   f"{-M['op25'] / M['rev25']:.0f} dollars from operations for every dollar of revenue in 2025. "
                   "<bookmark mark='c'/> Machines built on trapped ions, superconducting circuits and other ideas still "
                   "compete; there is no dominant design. <bookmark mark='d'/> In chapter three's terms, this is birth: before "
                   "the crowd, and long before the shakeout.",
                   lines, "SEC company facts; this series' reading")

    def taxis(self):
        lines = [("air taxis: certification first, revenue after", NEW),
                 (f"Joby: a signed stage 4 certification basis from the FAA in {int(get('joby59.stage4'))}", CORE),
                 ("Joby and Archer: almost no revenue from 2020 to 2025", DEAD),
                 ("a safety regulator, not a market, sets the date of birth", LIVE)]
        lines_beat(self,
                   "<bookmark mark='a'/> Electric air taxis show a third kind of birth: certification first, revenue after. "
                   f"<bookmark mark='b'/> Joby began working with America's aviation regulator in 2017 and agreed a "
                   f"certification basis in {int(get('joby59.stage4'))}. <bookmark mark='c'/> Joby and Archer had almost no "
                   "revenue in the six years chapter six counted. <bookmark mark='d'/> Here the date of birth is set by a safety regulator, not by "
                   "a market.",
                   lines, "Joby Aviation, Forms 10-K and 10-Q; SEC company facts")

    def state(self):
        lines = [("first customer: governments buy launches, satellites and research", NEW),
                 (f"funder: Space Force money for Neutron ({int(get('rklb59.ssc'))}); ESA, a €{get('esa59.elc.eur'):.0f}m "
                  f"target each for {get('esa59.elc.n'):.0f} young launchers (2025)", CORE),
                 ("rule-maker: safety certification for aircraft, drugs and cars", LIVE),
                 ("standard-setter: a common design lets a market form", BET)]
        lines_beat(self,
                   "<bookmark mark='a'/> And at every birth there is the state. As first customer: governments buy launches, "
                   "satellites and research before anyone else will. <bookmark mark='b'/> As funder: Rocket Lab's filings record "
                   "Space Force money to develop Neutron's upper stage, and a CHIPS Act agreement. Europe does it too: in 2025 "
                   "the European Space Agency preselected five young launch companies, Germany's Isar Aerospace among them, with "
                   f"a target of {get('esa59.elc.eur'):.0f} million euros each, partly to buy their launches, funder and first "
                   "customer at once. <bookmark mark='c'/> As rule-maker: no air taxi, drug or driverless car can sell without "
                   "approval. <bookmark mark='d'/> And as standard-setter, settling the common designs a market can form around.",
                   lines, "Rocket Lab's Forms 10-K for 2021 and 2025; ESA press release, 7 July 2025; this series' reading")

    def lesson_(self):
        O = R["others"]
        lesson(self, "Others in infancy, and the state at birth",
               [(f"a new medicine category: ${O['zepbound'][2025] + O['mounjaro'][2025]:.1f}bn in 2025, inside one firm", NEW),
                ("quantum computers: birth, before the crowd", BET),
                ("air taxis: a regulator sets the date of birth", CORE),
                ("the state as customer, funder, rule-maker and standard-setter", LIVE)],
               "Beyond rockets and robotaxis: <bookmark mark='a'/> a new category of medicine earned "
               f"{O['zepbound'][2025] + O['mounjaro'][2025]:.1f} billion dollars in 2025 inside one company, with no crowd at "
               "all. <bookmark mark='b'/> Quantum computers are at birth, before the crowd. <bookmark mark='c'/> Air taxis wait "
               "for a regulator. <bookmark mark='d'/> And the state is at every birth: customer, funder, rule-maker and "
               "standard-setter.")
