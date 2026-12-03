from __future__ import annotations

from videos.industry.industry30.common import *  # noqa: F403


class Net(VoiceoverScene):
    def construct(self):
        card(self, 3, "The network", "What does it take to carry a phone call, and what does it cost?",
             "Chapter three. The network. A phone reaches a tower over the air, the tower reaches the network over a cable, "
             "and the network reaches everything else. Every part of it costs money before it carries a byte.", lit=("make",))
        self.diagram()
        self.dollar()
        self.capex()
        self.people()
        self.giants()

    def diagram(self):
        ph = draw.phone(0.9, screen=WIRELESS).move_to([-5.6, -0.6, 0])
        tw = draw.cell_tower(2.4).move_to([-3.0, 0.0, 0])
        waves = VGroup(*[Arc(radius=r, start_angle=-0.5, angle=1.0, stroke_color=WIRELESS, stroke_width=3).move_arc_center_to(
            tw.get_top() + DOWN * 0.3) for r in (0.4, 0.7, 1.0)]).rotate(PI, about_point=tw.get_top() + DOWN * 0.3)
        fiber = Line([-2.5, -1.2, 0], [0.6, -1.2, 0], stroke_color=TOWER, stroke_width=6)
        fl = tx("backhaul: fibre to the network", 14, TOWER).next_to(fiber, DOWN, buff=0.12)
        core = draw.server_rack(1.6).move_to([1.6, -0.4, 0])
        cl = tx("the core: switching, billing", 14, GREY_A).next_to(core, UP, buff=0.12)
        net = VGroup(draw.server_rack(1.0), draw.server_rack(1.0), draw.server_rack(1.0)).arrange(RIGHT, buff=0.15).move_to([5.0, -0.4, 0])
        inet = tx("the internet: everyone else's servers", 14, OVER).next_to(net, DOWN, buff=0.12)
        link = Line([2.3, -0.4, 0], [4.0, -0.4, 0], stroke_color=OVER, stroke_width=5)
        tags = VGroup(tx("radio: spectrum", 14, WIRELESS).next_to(waves, LEFT, buff=0.15), tx("the tower: a rented site", 14, GREY_A).next_to(tw, RIGHT, buff=0.2).shift(UP * 0.8))
        tag = estimate_tag("a simplified picture of a mobile network", size=12)
        beat(self,
             "Here is the path of a phone call or a video. <bookmark mark='a'/> The phone talks to an antenna on a tower "
             "over a band of radio spectrum, the frequencies the carrier has a licence to use. <bookmark mark='b'/> The "
             "tower is joined to the rest of the network by a cable, usually fibre, glass threads that carry light; the "
             "industry calls this link the backhaul, because it hauls the traffic back from the edge. "
             "<bookmark mark='c'/> The core of the network, rooms of computers, works out where "
             "each call or packet of data should go, keeps track of who is allowed on and what they owe, and passes it "
             "on <bookmark mark='d'/> to the internet, where the services you actually want live. The phone company owns "
             "or rents everything up to that last step, and earns nothing from what happens after it.",
             base=[tag], steps=[VGroup(ph, tw, waves, tags), VGroup(fiber, fl), VGroup(core, cl), VGroup(link, net, inet)])

    def dollar(self):
        rev = R["net"]["vz_rev"]
        parts = [("services and network", get("vz30.costsvc") / rev, WIRELESS), ("phones", get("vz30.equipcost") / rev, CABLE),
                 ("selling and overheads", get("vz30.sga") / rev, ALL), ("wear on the network", get("vz30.da") / rev, BAD),
                 ("operating profit", 1 - (get("vz30.costsvc") + get("vz30.equipcost") + get("vz30.sga") + get("vz30.da")) / rev, GOOD)]
        bar = viz.bar_split(parts, 1.0, width=12.4, height=0.9).move_to([0, 0.9, 0])
        labs = VGroup(*[VGroup(tx(f"{100 * v:.0f}c", 21, c, bold=True), tx(n, 13, GREY_A)).arrange(DOWN, buff=0.06).next_to(bar[i], DOWN, buff=0.2)
                        for i, (n, v, c) in enumerate(parts)])
        hd = tx(f"Verizon, 2025: where a dollar of its ${rev:.0f}bn of revenue went", 20, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Verizon Communications, Form 10-K for 2025: consolidated operating expenses", size=12)
        beat(self,
             "Follow one dollar of what Verizon took in during 2025. <bookmark mark='a'/> About a fifth of it ran the "
             "services and the network: electricity, sites, backhaul, the rent on towers. <bookmark mark='b'/> Another "
             "fifth bought the phones it sold, for less than they had cost it. <bookmark mark='c'/> About a quarter went on "
             "selling, shops, advertising and head office. <bookmark mark='d'/> Then comes depreciation: the network "
             "wears out and goes out of date, so each year the accounts charge a slice of what it cost to build, "
             f"{100 * parts[3][1]:.0f} cents of the dollar. <bookmark mark='e'/> What was left, about "
             f"{100 * parts[4][1]:.0f} cents, was operating profit, and it still had to pay the interest on the debt "
             "that bought the airwaves, and the tax.",
             base=[hd, src], steps=[VGroup(bar[i], labs[i]) for i in range(5)])

    def capex(self):
        C = R["net"]["capex"]
        items = [(k, 100 * C[k][0] / C[k][1], WIRELESS if k in ("Verizon", "AT&T", "T-Mobile") else CABLE,
                  f"{100 * C[k][0] / C[k][1]:.0f}% (${C[k][0]:.1f}bn)") for k in ("Verizon", "AT&T", "T-Mobile", "Charter", "Comcast")]
        rows = hbars(items, max_value=25, x0=0.0, top=1.8, row=0.8, length=5.6, size=17, bar_h=0.42)
        lab = tx("capital spending per dollar of revenue, 2025", 17, GREY_A).to_edge(UP, buff=0.8)
        src = source("Forms 10-K for 2025 and SEC company facts (Verizon's capital expenditures include capitalized software)", size=12)
        v = C["Verizon"]
        beat(self,
             "Depreciation is the slow charge for the network already built. The cash for the next one is capital "
             "spending: money paid out now for things that will last years, towers, radios, fibre and buildings. "
             f"<bookmark mark='a'/> Verizon spent {v[0]:.0f} billion dollars of it in 2025, about "
             f"{100 * v[0] / v[1]:.0f} cents of each dollar it took in, and AT&T and T-Mobile spent similar slices. "
             "<bookmark mark='b'/> Charter, a cable company upgrading its network, spent about a "
             "fifth of its revenue. Mobile technology has moved to a new generation, the G in 4G and 5G, roughly once a "
             "decade, and each one means new radios on every tower. The spending never really stops.",
             base=[rows.axis, lab, src], steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def people(self):
        c = stat_cards([(f"{get('vz30.emp'):,.0f}", "Verizon's full-time equivalent staff, end of 2025", WIRELESS),
                        (f"{get('vz30.union'):.0f}%", "of them represented by two unions", ALL),
                        (f"{R['traffic']['jobs'][max(R['traffic']['jobs'])]:,.0f}k", "Americans in telecoms jobs, 2026", CABLE)],
                       y=0.6, size=38, span=12.4)
        vans = VGroup(*[draw.van(1.1, color="#E8EAED") for _ in range(5)]).arrange(RIGHT, buff=0.3).move_to([0, -1.7, 0])
        src = source("Verizon Communications, Form 10-K for 2025; BLS via FRED", size=12)
        beat(self,
             "And the people. <bookmark mark='a'/> Verizon employed about ninety thousand people at the end of 2025, "
             "counting part-timers as fractions, <bookmark mark='b'/> and about a quarter of them were represented by two "
             "unions. <bookmark mark='c'/> The whole American industry employs "
             "a little over half a million people, as the intermission will show, far fewer than a generation ago. A network "
             "built once and run by software needs fewer hands than one of copper wires and switchboards.",
             base=[vans, src], steps=[c[0], c[1], c[2]])

    def giants(self):
        N = R["net"]
        C = N["capex"]
        items = [("Verizon, AT&T and T-Mobile together", N["three"], WIRELESS, f"${N['three']:.1f}bn"),
                 ("Alphabet", C["Alphabet"][0], OVER, f"${C['Alphabet'][0]:.1f}bn"),
                 ("Meta", C["Meta"][0], OVER, f"${C['Meta'][0]:.1f}bn")]
        rows = hbars(items, max_value=100, x0=0.4, top=1.4, row=1.0, length=5.6, size=17, bar_h=0.5)
        lab = tx("capital spending, 2025", 17, GREY_A).to_edge(UP, buff=0.8)
        src = source("Forms 10-K for 2025 and SEC company facts", size=12)
        beat(self,
             "And here is a sign of where the money went. <bookmark mark='a'/> The three wireless carriers together spent "
             f"about {N['three']:.0f} billion dollars on their networks in 2025. <bookmark mark='b'/> Alphabet alone spent "
             f"nearly twice that, <bookmark mark='c'/> and Meta about one and a half times as much, on the computers and "
             "buildings that run their services. The companies whose "
             "services run over the pipes now out-build the companies that own them, and they build where the money is.",
             base=[rows.axis, lab, src], steps=[rows[0], rows[1], rows[2]])
