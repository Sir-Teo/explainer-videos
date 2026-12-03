from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403


class Ai(VoiceoverScene):
    def construct(self):
        card(self, 8, "The AI build", "What changes when the computers are AI chips, and who is betting on them?",
             "Chapter eight. The AI build. The halls now being built are filled with a different kind of computer: dearer, "
             "hotter, and improving faster than anything the cloud has rented before.", lit=("change", "dollar"))
        self.hall()
        self.dollar()
        self.life()
        self.price()
        self.coreweave()
        self.customers()
        self.risks()

    def hall(self):
        A = R["ai"]
        rack = draw.server_rack(2.2, lit=0.7).move_to([-3.6, 0.3, 0])
        gpu = draw.gpu_board(2.6).move_to([2.8, 0.3, 0])
        l1 = VGroup(tx(f"${A['base']['cap']:.0f}m a MW", 26, SERVER, bold=True), tx("an ordinary cloud hall, built and filled", 14, GREY_A)
                    ).arrange(DOWN, buff=0.06).next_to(rack, DOWN, buff=0.4)
        l2 = VGroup(tx(f"${A['hall']['cap']:.0f}m a MW", 26, AI, bold=True), tx("an AI hall: accelerators and their network", 14, GREY_A)
                    ).arrange(DOWN, buff=0.06).next_to(gpu, DOWN, buff=0.4)
        tag = estimate_tag("the Works: this series' assumptions; the Register gives their ranges", size=12)
        beat(self,
             "An ordinary cloud hall is full of general-purpose servers. <bookmark mark='a'/> In the Works it costs about "
             f"{A['base']['cap']:.0f} million dollars a megawatt to build and fill. <bookmark mark='b'/> An AI hall is filled with "
             "accelerators: chips built to do the arithmetic of neural networks, packed with fast memory and wired tightly "
             f"together. In the Works, a megawatt of them and the hall around them costs about {A['hall']['cap']:.0f} million "
             f"dollars, and rents for about {A['hall']['rev'] / 1e6:.0f} million a year, against "
             f"{R['run']['region']['rev'] / 1e6:.0f} million for ordinary computing.",
             base=[tag], steps=[VGroup(rack, l1), VGroup(gpu, l2)])

    def dollar(self):
        D = R["ai"]["hall"]["dollar"]
        rev = D["revenue"]
        parts = [("accelerators, written off", D["servers"], AI), ("the building, written off", D["hall"], HALL),
                 ("electricity", D["energy"], POWER), ("staff, engineering, sales", D["opex"], OPEX), ("operating profit", D["profit"], PROFIT)]
        items = [(n, 100 * v / rev, c, f"{100 * v / rev:.0f}¢") for n, v, c in parts]
        rows = hbars(items, max_value=50, x0=0.4, top=1.8, row=0.86, length=5.6, size=17, bar_h=0.5)
        hd = tx("A dollar of the Works' AI hall, at three-quarters full", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: accelerators written off over six years", size=12)
        beat(self,
             f"Its dollar. <bookmark mark='a'/> {100 * D['servers'] / rev:.0f} cents go on writing off the accelerators, "
             f"<bookmark mark='b'/> {100 * D['hall'] / rev:.0f} on the building <bookmark mark='c'/> and "
             f"{100 * D['energy'] / rev:.0f} on power, <bookmark mark='d'/> {100 * D['opex'] / rev:.0f} on people, "
             f"<bookmark mark='e'/> and {100 * D['profit'] / rev:.0f} cents of profit, more than the ordinary hall's. On these "
             "assumptions the AI hall is the better business, if two things hold: that the chips stay worth renting for six "
             "years, and that their price holds up.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def life(self):
        L = R["ai"]["life"]
        items = [(f"accelerators useful for {k} years", 100 * v, AI if k != 3 else LOSS, f"{100 * v:.0f}%") for k, v in L.items()]
        rows = hbars(items, max_value=50, x0=0.8, top=1.5, row=0.95, length=5.0, size=17, bar_h=0.55)
        hd = tx("The Works' AI hall: operating margin by the chips' life", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works: the best buffer from chapter one", size=12)
        beat(self,
             "Test the first. <bookmark mark='a'/> If the accelerators only earn their keep for three years, the AI hall "
             f"makes {100 * L[3]:.0f} per cent: nothing. <bookmark mark='b'/> Four years, {100 * L[4]:.0f}. <bookmark mark='c'/> "
             f"Five, {100 * L[5]:.0f}. <bookmark mark='d'/> Six, {100 * L[6]:.0f}. With accelerators three times as costly per "
             "megawatt as ordinary servers, the question from chapter three, how long a chip stays useful, decides whether the "
             "whole build pays.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def price(self):
        C = R["ai"]["cut"]
        items = [("today's rent" if k == 0 else f"rent {100 * k:.0f}% lower", 100 * v, AI if k == 0 else LOSS, f"{100 * v:.0f}%")
                 for k, v in C.items()]
        rows = hbars(items, max_value=50, x0=0.8, top=1.5, row=0.95, length=5.0, size=17, bar_h=0.55)
        hd = tx("The Works' AI hall: operating margin by the rent it gets", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Then the second. <bookmark mark='a'/> At today's rent the margin is "
             f"{100 * C[0.0]:.0f} per cent. <bookmark mark='b'/> If rents fall a tenth, {100 * C[0.1]:.0f}. "
             f"<bookmark mark='c'/> A fifth, {100 * C[0.2]:.0f}. <bookmark mark='d'/> Three-tenths, {100 * C[0.3]:.0f}. Rents for "
             "older chips fall as newer ones arrive, so the two tests are really one: how fast the next generation makes this "
             "one cheap.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def coreweave(self):
        P = R["power"]
        items = [(str(y), v, AI, f"{v} MW") for y, v in P["cw"].items()] + [("contracted", 1e3 * P["cw_contract"], STOCK, f"{P['cw_contract']} GW")]
        bars = vbars(items, base_y=-2.4, height=4.0, width=1.4, gap=0.8, size=16, max_value=3300)
        hd = tx("CoreWeave: power in use at each year end, and contracted", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("CoreWeave, Form 10-K for 2025", size=12)
        beat(self,
             "Who is betting on it? Besides the three clouds, a new kind of company: clouds built only for AI. One of them, "
             f"now listed on the stock market, is CoreWeave. <bookmark mark='a'/> At the end of 2023 it had {P['cw'][2023]} megawatts of computers "
             f"running. <bookmark mark='b'/> A year later, {P['cw'][2024]}. <bookmark mark='c'/> At the end of 2025, more than "
             f"{P['cw'][2025]}. <bookmark mark='d'/> And it had contracted for about {P['cw_contract']} gigawatts in all: nearly "
             "four times what it was running.",
             base=[hd, src], steps=list(bars))

    def customers(self):
        P = R["power"]
        c = stat_cards([(bn(P["cw_rev"], 1), "revenue, 2025", AI), (bn(P["cw_ni"], 2), "net income, 2025", LOSS),
                        (bn(P["cw_capex"], 1), "capital spending, 2025", STOCK), (bn(P["cw_debt"], 1), "debt at the end of 2025", LOSS)],
                       y=1.0, size=34, span=12.6)
        note = tx(f"Microsoft: {P['cw_msft']}% of 2025 revenue; OpenAI has committed to pay up to about $11.9bn through October 2030",
                  17, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("CoreWeave, Form 10-K for 2025; SEC company facts", size=12)
        beat(self,
             f"<bookmark mark='a'/> CoreWeave took in {P['cw_rev']:.1f} billion dollars in 2025, <bookmark mark='b'/> and lost "
             f"{abs(P['cw_ni']):.1f} billion. <bookmark mark='c'/> It spent {P['cw_capex']:.0f} billion on equipment, twice its "
             f"revenue, <bookmark mark='d'/> and owed {P['cw_debt']:.0f} billion. <bookmark mark='e'/> Two-thirds of its revenue "
             "came from one customer, Microsoft, and its next big customer, OpenAI, has committed to pay it up to about twelve "
             "billion dollars by 2030. It is the Works' AI hall made real, borrowed against a handful of contracts.",
             base=[src], steps=[c[0], c[1], c[2], c[3], note])

    def risks(self):
        lines = [("the chips: how many years they stay worth renting", AI),
                 ("the price: how fast newer chips make older ones cheap", LOSS),
                 ("the customers: a few buyers, some of them each other's", STOCK),
                 ("the money: equipment bought with borrowed money, repaid from rent", POWER)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "In this series' reading, four things decide whether the AI build pays. <bookmark mark='a'/> How long the chips "
             "stay useful. <bookmark mark='b'/> How fast their rent falls. <bookmark mark='c'/> How concentrated the customers "
             "are: a few AI laboratories and the clouds themselves, some of them investors in one another. "
             "<bookmark mark='d'/> And the money: much of the equipment is bought with borrowing, to be repaid from rent that "
             "has not yet been earned.",
             base=[head("What the AI build depends on"), tag], steps=list(g))
