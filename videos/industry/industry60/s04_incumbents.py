from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Incumbents(VoiceoverScene):
    def construct(self):
        card(self, 3, "Why incumbents see it and still fail", "If they can see it coming, why can't they stop it?",
             "Chapter three. Why incumbents see it and still fail. They are rarely surprised. The new product usually just "
             "earns less.", lit=("moat", "change"))
        self.digital()
        self.dimes()
        self.too_good()
        self.dilemma()
        self.organization()
        self.survivors()
        self.lesson_()

    def _split(self):
        N = R["newspapers"]
        sh = N["digital_share"]
        y0, y1 = min(sh), max(sh)
        d0, d1 = N["ads"][y0] * sh[y0] / 100, N["ads"][y1] * sh[y1] / 100
        return y0, y1, d0, d1, N["ads"][y0] - d0, N["ads"][y1] - d1, sh

    def digital(self):
        y0, y1, d0, d1, p0, p1, sh = self._split()
        items = [(f"print advertising, {y0}", p0, PAPER, bn(p0, 1)), (f"print advertising, {y1}", p1, DEAD, bn(p1, 1)),
                 (f"digital advertising, {y0}", d0, CORE, bn(d0, 1)), (f"digital advertising, {y1}", d1, CORE, bn(d1, 1))]
        rows = hbars(items, max_value=25, x0=0.4, top=1.6, row=0.85, length=5.4, size=18, bar_h=0.5)
        hd = tx("US newspapers' advertising revenue, print and digital", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source(f"Pew Research Center: advertising revenue and digital's share ({sh[y0]:.0f}% in {y0}, {sh[y1]:.0f}% in "
                     f"{y1}); this series' split", size=12)
        beat(self,
             "<bookmark mark='a'/> Newspapers saw the internet coming, and went online. Look at what it paid. Between "
             f"{y0} and {y1} their print advertising fell from about {p0:.0f} billion dollars a year to about {p1:.0f}. "
             "<bookmark mark='b'/> Their digital advertising, the replacement, hardly grew at all: about four and a half "
             "billion at the start and at the end. Digital's share of the total rose, but only because the total shrank "
             "around it. The new dollars never came close to replacing the old.",
             base=[rows.axis, hd, src], steps=[VGroup(rows[0], rows[1]), VGroup(rows[2], rows[3])])

    def dimes(self):
        lines = [("the old product: high margins, loyal customers, known costs", PAPER),
                 ("the new one: lower prices, more rivals, nobody's monopoly", CORE),
                 ("every dollar moved to the new one costs more than a dollar of the old", DEAD),
                 ("so the incumbent's own numbers argue for waiting", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> That is the incumbent's problem in one picture. The old product has high margins, "
                   "customers who have no alternative and costs everyone understands. <bookmark mark='b'/> The new one is "
                   "cheaper, has more rivals and belongs to nobody. <bookmark mark='c'/> Every customer moved to the new "
                   "product costs the old business more than it brings in. <bookmark mark='d'/> So, for years, the "
                   "incumbent's own spreadsheets argue for waiting.",
                   lines, "this series' reading")

    def too_good(self):
        F = R["film"]
        c = stat_cards([(bn(F["sales"][2000], 1), "Kodak's sales, 2000", NEW),
                        (bn(F["ops00"], 1), "its earnings from operations that year", LIVE),
                        (f"{100 * F['ops00'] / F['sales'][2000]:.0f}%", "of every sales dollar", LIVE)], y=0.6, size=36, span=12.4)
        src = source("Eastman Kodak, Form 10-K for 2001 (summary of operating data)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Or look at Kodak in 2000. It sold {F['sales'][2000]:.0f} billion dollars of goods, "
             "<bookmark mark='b'/> and earned more than two billion from its operations: <bookmark mark='c'/> about "
             f"{100 * F['ops00'] / F['sales'][2000]:.0f} cents of every dollar it took. Film was a business that good. It is "
             "very hard to abandon for one that is not yet a business at all.",
             base=[src], steps=list(c))

    def dilemma(self):
        lines = [("a disruptive product starts worse, and cheaper", CORE),
                 ("it sells first to customers the incumbent does not want", OLD),
                 ("the incumbent listens to its best customers, who want the old product improved", PAPER),
                 ("by the time the new product is good enough, the newcomers own it", DEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> Clayton Christensen gave the argument a name. A disruptive product starts out worse "
                   "than the incumbent's, and cheaper. <bookmark mark='b'/> It sells first to customers the incumbent does not "
                   "want. <bookmark mark='c'/> A well-run incumbent listens to its best customers, who want the old product "
                   "made better. <bookmark mark='d'/> By the time the new product is good enough for everyone, the newcomers "
                   "own it. Good management, not bad, is what fails.",
                   lines, "this series' summary, after Christensen, The Innovator's Dilemma (1997)")

    def organization(self):
        lines = [("sales forces paid on the old product", PAPER),
                 ("plants, unions and suppliers built for it", OLD),
                 ("pensions and debts sized to its cash flow", DEAD),
                 ("and leaders who rose by running it", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> And the organization is built for the old product. Its sales forces are paid on it. "
                   "<bookmark mark='b'/> Its plants, unions and suppliers are shaped around it. <bookmark mark='c'/> Its "
                   "pensions and debts were sized to its cash flow. <bookmark mark='d'/> Its leaders rose by running it. "
                   "Changing all that is slower than the market's change.",
                   lines, "this series' reading")

    def survivors(self):
        rows = [["company", "what it did", "the record"],
                ["Fujifilm", "moved into medicines, medical imaging and cell culture", "holding company 2006; Toyama Chemical 2008; SonoSite 2012"],
                ["The New York Times", "charged readers for digital subscriptions", f"{get('nyt60.subs'):.2f} million subscribers, end of 2025"],
                ["Altria", "earned more on a shrinking volume", "operating income up while shipments halved"]]
        t = ctable(rows, col_x=[-6.4, -3.6, 1.6], top=1.6, row_h=0.8, size=15, colors=[NEW, WHITE, GREY_A])
        src = source("Fujifilm's history page; The New York Times Company and Altria, Forms 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Some incumbents get through. Fujifilm, Kodak's rival in film, turned itself into a "
             "maker of medicines, medical imaging and materials for cell culture, buying Toyama Chemical in 2008 and "
             "SonoSite's ultrasound in 2012. <bookmark mark='b'/> The New York Times made readers pay for its journalism "
             f"online and ended 2025 with {get('nyt60.subs'):.2f} million subscribers, more than at any time in its history. "
             "<bookmark mark='c'/> And Altria did not fight its decline at all: it priced it.",
             base=[t[0], src], steps=[VGroup(t[1], t[2]), t[3]])

    def lesson_(self):
        lesson(self, "Why incumbents see it and still fail",
               [("the new product usually earns less per customer than the old", CORE),
                ("so the incumbent's own numbers argue for waiting", NEW),
                ("its organization is built for the old product", PAPER),
                ("the survivors moved, charged differently, or priced the decline", LIVE)],
               "Why incumbents fail, in four lines. <bookmark mark='a'/> The new product usually earns less per customer "
               "than the old one. "
               "<bookmark mark='b'/> The incumbent's own numbers argue for waiting. <bookmark mark='c'/> Its organization is "
               "built for the old product. <bookmark mark='d'/> The survivors moved into something else, found a new way to "
               "charge, or priced the decline.")
