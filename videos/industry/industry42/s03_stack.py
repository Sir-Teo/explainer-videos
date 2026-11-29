from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403

LAYERS = [("applications", APP, "assistants, coding tools, software with AI inside"),
          ("models (the labs)", LAB, "OpenAI, Anthropic, Google DeepMind, Meta, xAI, DeepSeek, Mistral"),
          ("clouds", CLOUD, "Microsoft, Amazon, Google, Oracle, CoreWeave"),
          ("chips and memory", CHIP, "Nvidia, AMD, Broadcom, TSMC, Micron, SK Hynix"),
          ("power and buildings", POWER, "utilities, data-centre builders, cooling")]


class Stack(VoiceoverScene):
    def construct(self):
        card(self, 2, "The stack: where a dollar of AI goes", "When a business pays for AI, who ends up with the money?",
             "Chapter two. The stack. A dollar spent on artificial intelligence passes down through five layers of companies.",
             lit=("dollar", "made"))
        self.layers()
        self.flow()
        self.margins()
        self.buyers()
        self.lesson()

    def _stack(self):
        g = VGroup()
        for i, (name, col, who) in enumerate(LAYERS):
            box = RoundedRectangle(corner_radius=0.08, width=9.6, height=0.85, stroke_color=col, stroke_width=2, fill_color=col,
                                   fill_opacity=0.15)
            lab = tx(name, 20, col, bold=True).move_to(box.get_left() + RIGHT * 1.7)
            w = tx(who, 14, GREY_A).move_to(box.get_center() + RIGHT * 1.5)
            g.add(VGroup(box, lab, w))
        g.arrange(DOWN, buff=0.15).move_to([0.6, -0.2, 0])
        return g

    def layers(self):
        g = self._stack()
        cust = draw.crowd(5, 0.32, APP, cols=5).next_to(g, UP, buff=0.2)
        tag = estimate_tag("this series' map; names only where this film has not measured them", size=12)
        beat(self,
             "From the top. <bookmark mark='a'/> A business or a person pays for an application: an assistant, a coding tool, "
             "software with AI inside. <bookmark mark='b'/> The application pays a lab for the model underneath, by the token. "
             "<bookmark mark='c'/> The lab pays a cloud to run the model and to train the next one. <bookmark mark='d'/> The "
             "cloud buys chips and memory. <bookmark mark='e'/> And all of it needs buildings, cooling and electricity, the "
             "subject of Parts 13 and 37.",
             base=[cust, tag], steps=list(g))

    def flow(self):
        g = self._stack()
        arrows = VGroup(*[Arrow(g[i].get_bottom() + LEFT * 4.2, g[i + 1].get_top() + LEFT * 4.2, buff=0.02, color=STOCK, stroke_width=4)
                          for i in range(len(g) - 1)])
        note = tx("money flows down; the profit stops where a company cannot be replaced", 18, STOCK, bold=True).to_edge(DOWN, buff=0.5)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Money flows down the stack. <bookmark mark='b'/> In this series' reading, the question of "
             "this film is where it stops: which layer keeps it as profit, rather than passing it on to the layer below. As in "
             "every part of this series, the answer is the layer that is hardest to replace.",
             base=[g, tag], steps=[arrows, note])

    def margins(self):
        D = R["deals"]["cloud"]
        Ch = R["chips"]
        items = [("Nvidia: operating income per dollar, quarter to October 2026", 100 * Ch["q3oi"] / R["hook"]["q3"], CHIP,
                  f"{100 * Ch['q3oi'] / R['hook']['q3']:.0f}%"),
                 ("Amazon Web Services, July to September 2026", 100 * D["a_oi"][1] / D["a"][1], CLOUD, f"{100 * D['a_oi'][1] / D['a'][1]:.0f}%"),
                 ("Google Cloud, July to September 2026", 100 * D["g_oi"][1] / D["g"][1], CLOUD, f"{100 * D['g_oi'][1] / D['g'][1]:.0f}%"),
                 ("the labs: OpenAI, Anthropic (private; not filed)", 0, LAB, "not disclosed")]
        rows = hbars(items, max_value=80, x0=1.2, top=1.3, row=1.0, length=4.6, size=15, bar_h=0.55)
        hd = tx("Operating income per dollar of revenue, by layer", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("NVIDIA, press release of 17 November 2026; Amazon and Alphabet, Forms 10-Q to 30 September 2026", size=12)
        beat(self,
             "Look at what each layer keeps. <bookmark mark='a'/> Nvidia kept "
             f"{100 * Ch['q3oi'] / R['hook']['q3']:.0f} cents of operating income from each dollar of sales last quarter, about "
             f"two-thirds of everything it sold. <bookmark mark='b'/> Amazon's cloud kept "
             f"{100 * D['a_oi'][1] / D['a'][1]:.0f} cents, <bookmark mark='c'/> Google's {100 * D['g_oi'][1] / D['g'][1]:.0f}. "
             "<bookmark mark='d'/> The two leading labs are private and do not publish accounts; this film shows only what "
             "their partners disclose.",
             base=[rows.axis, hd, src], steps=list(rows))

    def buyers(self):
        Ch = R["chips"]
        c = stat_cards([(f"{Ch['custA']}%", "of Nvidia's fiscal 2026 revenue from its largest direct customer", CHIP),
                        (f"{Ch['custB']}%", "from the second", CHIP),
                        (bn(Ch["q3hyper"], 1), "Q3 data-centre sales to the largest clouds ('Hyperscale')", CLOUD)], y=0.4, size=40, span=12)
        note = tx(f"and {bn(Ch['q3cloud'], 1)} to 'AI Clouds, Industrial, & Enterprise', three times a year before", 17, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("NVIDIA, Form 10-K for fiscal 2026; CFO commentary on Q3 fiscal 2027", size=12)
        beat(self,
             "And the buyers at the bottom are few. <bookmark mark='a'/> Nvidia's largest direct customer bought "
             f"{Ch['custA']} per cent of everything it sold last year, <bookmark mark='b'/> its second {Ch['custB']} per cent. "
             f"<bookmark mark='c'/> Last quarter it sold {Ch['q3hyper']:.0f} billion dollars of chips to the giant clouds, "
             f"<bookmark mark='d'/> and {Ch['q3cloud']:.0f} billion to newer clouds, other companies and governments, three "
             "times as much as a year before.",
             base=[src], steps=[c[0], c[1], c[2], note])

    def lesson(self):
        lines = [("five layers: power, chips, clouds, models, applications", STOCK),
                 ("today the chip layer keeps the most of each dollar", CHIP),
                 ("the clouds earn steadily; the labs do not publish", CLOUD),
                 ("and a few buyers carry the whole chain", LAB)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> five layers. <bookmark mark='b'/> Today the chip layer keeps the most of each dollar. "
             "<bookmark mark='c'/> The clouds earn steadily; the labs do not publish. <bookmark mark='d'/> And a handful of "
             "buyers carry the whole chain.",
             base=[head("The stack"), tag], steps=list(g))
