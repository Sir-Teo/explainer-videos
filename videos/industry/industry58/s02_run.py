from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: one pool of cash", "Who should get the money, and who should decide?",
             "Chapter one. Run it. The Works, the model companies earlier parts built in code and ran, lend us five "
             "businesses, now under one owner. Each earns cash; each has projects it could invest in. You decide who gets the "
             "money.", lit=("dollar",))
        self.businesses()
        self.mismatch()
        self.choose()
        self.alone()
        self.pick()
        self.rules()
        self.where()
        self.lesson_()

    def businesses(self):
        U = R["run"]["units"]
        rows = [["business", "capital", "cash a year", "first new dollar returns", "worth investing at 8%"]]
        for u in U:
            rows.append([u["name"], bn(u["capital"]), bn(u["cash"], 1), f"{100 * u['a']:.0f}%", bn(u["best"], 1)])
        t = ctable(rows, col_x=[-6.2, -3.6, -1.6, 0.6, 3.6], top=2.2, row_h=0.66, size=17,
                   colors=[WHITE, GREY_A, CASH, CORE, GAIN])
        for i, u in enumerate(U, start=1):
            t[i][0].set_color(UNIT_COLORS[u["name"]])
        tag = estimate_tag("the Works (works/group.py): every figure is this series' assumption, with ranges in the Register", size=12)
        beat(self,
             "<bookmark mark='a'/> Meet the five: soap brands, a cloud business, a steel mill, a drug laboratory and a hotel "
             "chain, each a model of a business earlier parts filmed. <bookmark mark='b'/> Each has capital, the money already "
             "sunk in it, and earns cash on it every year. <bookmark mark='c'/> Each has "
             "projects: the first dollar invested returns this much a year, and every further dollar a little less. "
             "<bookmark mark='d'/> The last column says how much each could usefully invest this year, if money cost eight "
             "per cent: projects up to that point return more than eight.",
             base=[t[0], tag], steps=[VGroup(*[r_[0] for r_ in t[1:]]), VGroup(*[VGroup(r_[1], r_[2]) for r_ in t[1:]]),
                                      VGroup(*[r_[3] for r_ in t[1:]]), VGroup(*[r_[4] for r_ in t[1:]])])

    def mismatch(self):
        U = {u["name"]: u for u in R["run"]["units"]}
        c = stat_cards([(bn(U["soap brands"]["cash"], 1), "cash the soap brands earn this year", UNIT_COLORS["soap brands"]),
                        (bn(U["soap brands"]["best"], 1), "what they can usefully invest", UNIT_COLORS["soap brands"]),
                        (bn(U["cloud"]["cash"], 1), "cash the cloud business earns", UNIT_COLORS["cloud"]),
                        (bn(U["cloud"]["best"], 1), "what it could usefully invest", UNIT_COLORS["cloud"])], y=0.6, size=36, span=12.4)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Look at the mismatch. The soap brands throw off about "
             f"{U['soap brands']['cash']:.0f} billion dollars a year <bookmark mark='b'/> and have good uses for only "
             f"{U['soap brands']['best']:.1f} billion. <bookmark mark='c'/> The cloud business is the other way round: it "
             "earns far less than it could use, <bookmark mark='d'/> with five times as much worth investing as it makes. "
             "Cash is where the old businesses are; projects are where the new ones are. That mismatch is the whole reason "
             "the question exists.",
             base=[tag], steps=list(c))

    def choose(self):
        names = [u["name"] for u in R["run"]["units"]]
        chart = draw.org_chart(n=len(names), w=8.6, labels=names).move_to([0, 1.9, 0])
        for b, n in zip(chart.boxes, names):
            b[0].set_stroke(UNIT_COLORS[n])
            b[1].set_color(UNIT_COLORS[n])
        opts = VGroup(*[tx(f"{i}. {RULE_NAMES[k]}", 19, RULE_COLORS[k], bold=True)
                        for i, k in enumerate(("alone", "pick", "empire", "socialist"), start=1)]
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, -1.25, 0])
        tag = estimate_tag("the Works: ten years; you choose the rule", size=12)
        beat(self,
             "<bookmark mark='a'/> You run the head office, and you must choose a rule for the cash. One: let each business "
             "stand alone, the soap brands paying their spare cash to their owners and the young businesses borrowing from "
             "outsiders. <bookmark mark='b'/> Two: pick winners, sending every dollar to wherever its next project returns "
             "most. <bookmark mark='c'/> Three: keep every dollar inside and spend it all, because the cash is there. "
             "<bookmark mark='d'/> Four: share it out by size, so no division feels slighted. Over ten years, which rule "
             "creates the most value, and which the least? Pause the film and rank the four; the next few minutes run them "
             "all.",
             base=[chart, tag], steps=list(opts))

    def alone(self):
        Rn = R["run"]
        c = stat_cards([(bn(Rn["paid"]["alone"]), "paid out to owners over ten years, mostly by the soap brands", CASH),
                        (bn(Rn["borrowed"]["alone"]), "raised outside at 13% by the cloud business and the drug lab", LOSS),
                        (bn(Rn["value"]["alone"], 1), "value created in ten years, standing alone", RULE_COLORS["alone"])],
                       y=0.6, size=36, span=12.4)
        tag = estimate_tag("the Works: ten years; money outside costs 8% plus a 5-point premium", size=12)
        beat(self,
             "<bookmark mark='a'/> First, let each business stand alone. The soap brands pay their spare cash out to their "
             f"owners: about {Rn['paid']['alone']:.0f} billion over ten years. <bookmark mark='b'/> The cloud business and the "
             "drug laboratory must raise money outside, and outsiders, who cannot see inside, charge a premium: thirteen per "
             f"cent instead of eight. So they raise {Rn['borrowed']['alone']:.0f} billion and stop short of their best "
             f"projects. <bookmark mark='c'/> Value created in ten years: about {Rn['value']['alone']:.0f} billion dollars.",
             base=[tag], steps=list(c))

    def pick(self):
        Rn = R["run"]
        names = [u["name"] for u in Rn["units"]]
        rows = [["business", "standing alone", "the group picks winners"]]
        for i, n in enumerate(names):
            rows.append([n, bn(Rn["invested"]["alone"][i], 1), bn(Rn["invested"]["pick"][i], 1)])
        t = ctable(rows, col_x=[-4.6, -0.8, 2.6], top=1.9, row_h=0.62, size=18, colors=[WHITE, RULE_COLORS["alone"], RULE_COLORS["pick"]])
        for i, n in enumerate(names, start=1):
            t[i][0].set_color(UNIT_COLORS[n])
        hd = tx("Invested over ten years", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        foot = tx(f"value created: {bn(Rn['value']['alone'], 1)} standing alone, {bn(Rn['value']['pick'], 1)} in the group",
                  19, RULE_COLORS["pick"], bold=True).move_to([0, -2.4, 0])
        fit(foot)
        tag = estimate_tag("the Works: the head office costs $0.2bn a year", size=12)
        beat(self,
             "<bookmark mark='a'/> Now put them in one group, and pick winners. The head office pools the cash and sends it "
             "where the next dollar returns most. <bookmark mark='b'/> The soap brands' cash goes to the cloud business and "
             "the drug laboratory, which invest half as much again as they could alone, or more, without paying outsiders' "
             f"premium. <bookmark mark='c'/> Value created: about {Rn['value']['pick']:.0f} billion, after paying for the head "
             "office. This is the case for the giant: an internal capital market, a market for money inside one company, "
             "run by an investor who can see inside every business.",
             base=[t[0], hd, tag], steps=[VGroup(*[r_[0] for r_ in t[1:]]), VGroup(*[VGroup(r_[1], r_[2]) for r_ in t[1:]]), foot])

    def rules(self):
        Rn = R["run"]
        items = [(RULE_NAMES[k], max(0.0, Rn["value"][k]), RULE_COLORS[k], bn(Rn["value"][k], 1))
                 for k in ("pick", "empire", "alone", "socialist")]
        rows = hbars(items, max_value=60, x0=0.6, top=1.5, row=0.95, length=5.0, size=18, bar_h=0.55)
        hd = tx("Value created in ten years, by how the money is allocated", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> But a group need not allocate well. <bookmark mark='b'/> Suppose the head office cannot "
             "bear to pay anything out, and spends all the cash, down to projects that return less than they cost: value "
             f"falls to {Rn['value']['empire']:.0f} billion. <bookmark mark='c'/> Standing alone made "
             f"{Rn['value']['alone']:.0f}. <bookmark mark='d'/> And suppose it shares the cash out by size, to keep every "
             "division happy: the steel mill and the soap brands pour money into poor projects, and the value created is "
             f"close to nothing, {Rn['value']['socialist']:.1f} billion.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def where(self):
        Rn = R["run"]
        names = [u["name"] for u in Rn["units"]]
        rows = [["business", "picks winners", "shares equally"]]
        for i, n in enumerate(names):
            rows.append([n, bn(Rn["by_unit"]["pick"][i], 1), bn(Rn["by_unit"]["socialist"][i], 1)])
        t = ctable(rows, col_x=[-4.6, -0.8, 2.6], top=1.9, row_h=0.62, size=18, colors=[WHITE, RULE_COLORS["pick"], RULE_COLORS["socialist"]])
        for i, n in enumerate(names, start=1):
            t[i][0].set_color(UNIT_COLORS[n])
            for j, k in ((1, "pick"), (2, "socialist")):
                t[i][j].set_color(GAIN if Rn["by_unit"][k][i - 1] >= 0 else LOSS)
        hd = tx("Value created by each business's investment, ten years", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works; 'socialism' after Scharfstein and Stein (2000)", size=12)
        beat(self,
             "<bookmark mark='a'/> Where does sharing lose it? <bookmark mark='b'/> Each business's investments, valued. Picking "
             "winners puts nearly all the value in the cloud business and the drug laboratory. Sharing by size gives the "
             f"soap brands and the steel mill billions they cannot use well, and they destroy "
             f"{-Rn['by_unit']['socialist'][0]:.0f} and {-Rn['by_unit']['socialist'][2]:.0f} billion. Economists call this "
             "corporate socialism: the strong divisions subsidize the weak.",
             base=[t[0], hd, tag], steps=[VGroup(*[r_[0] for r_ in t[1:]]), VGroup(*[VGroup(r_[1], r_[2]) for r_ in t[1:]])])

    def lesson_(self):
        lesson(self, "Run it: one pool of cash",
               [("old businesses have cash; new ones have projects", CASH),
                ("a head office that sees inside can move cash without outsiders' premium", GAIN),
                ("one that spends everything, or shares to keep the peace, destroys value", LOSS),
                ("the group is only as good as its allocation", HEAD)],
               "How did your ranking do? <bookmark mark='a'/> Old businesses have cash and new ones have projects. "
               "<bookmark mark='b'/> A head office that can see inside can move the cash without paying outsiders' premium, and create more value than the "
               "businesses would alone. <bookmark mark='c'/> One that spends everything, or shares it out to keep the peace, "
               "destroys value. <bookmark mark='d'/> A group is only as good as the way it allocates its money.")
