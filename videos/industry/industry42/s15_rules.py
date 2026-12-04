from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Rules(VoiceoverScene):
    def construct(self):
        card(self, 13, "The rules: courts and four rulebooks", "Who sets the rules for AI, and do they agree?",
             "Chapter thirteen. The rules: a court case over books, and four governments writing rulebooks of their own.",
             lit=("change", "moat"))
        self.court()
        self.settle()
        self.america()
        self.europe()
        self.china()
        self.india()
        self.lesson()

    def court(self):
        shelf = draw.bookshelf(3.6, rows=3).move_to([-4.2, 0.4, 0])
        sc = draw.scales(1.8).move_to([-4.2, -2.2, 0])
        a = quote(["'the use of the books at issue to train Claude and its precursors was exceedingly transformative and was a "
                   "fair use'"], "Judge William Alsup, Bartz v. Anthropic, order of 23 June 2025", size=17, width=7.4).move_to([2.4, 1.3, 0])
        b = VGroup(tx("but copies taken from pirate libraries and kept", 18, LOSS, bold=True),
                   tx("were not excused: a trial was set", 18, LOSS, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([2.4, -1.2, 0])
        src = source("Bartz v. Anthropic PBC, No. 3:24-cv-05417-WHA (N.D. Cal.), order on fair use, docket 231", size=12)
        beat(self,
             "Chapter twelve showed text getting a price in the market. A court set one too. In 2024 a group of authors sued "
             "Anthropic, the maker of Claude, for training its models on their books. American law allows some copying "
             "without permission, which it calls fair use, when the copy makes something new. <bookmark mark='a'/> In June "
             "2025 the judge ruled that training on books was, in his words, exceedingly transformative, and a fair use. "
             "<bookmark mark='b'/> But Anthropic had also downloaded more than seven million pirated copies of books and "
             "kept them in a library of its own. That, he ruled, was not excused, and he set it for trial.",
             base=[shelf, sc, src], steps=[a, b])

    def settle(self):
        L = R["law"]
        c = stat_cards([(f"${L['settle'] / 1e9:.1f}bn", "at least, agreed by Anthropic to settle", LOSS),
                        (f"{L['works'] / 1e3:.0f}k", "books in the class, about", APP),
                        (f"${L['per_work']:,}", "for each book, about", STOCK)], y=0.9, size=40, span=11.5)
        bk = VGroup(*[draw.book(0.5, c_, title=False) for c_ in (LAB, CLOUD, APP, CHIP, POWER, MEM, RIVAL, STOCK)]).arrange(RIGHT, buff=0.05)
        bk.move_to([0, -1.6, 0])
        src = source("Bartz v. Anthropic PBC, motion for preliminary approval of the class settlement, docket 362, 5 September 2025", size=12)
        beat(self,
             "Rather than face a trial over the pirated copies, <bookmark mark='a'/> Anthropic agreed to pay at least one and a "
             "half billion dollars, <bookmark mark='b'/> for about half a million books, <bookmark mark='c'/> or about three "
             "thousand dollars a book. <bookmark mark='d'/> The lesson the industry drew was a narrow one: how a model learns "
             "may be lawful, but where its text comes from is not a detail.",
             base=[src], steps=[c[0], c[1], c[2], bk])

    def america(self):
        chips3 = VGroup(*[draw.chip_package(0.8) for _ in range(3)]).arrange(RIGHT, buff=0.1)
        spec = [("Oct 2022", RIVAL, draw.chip_package(1.4), ("licences to sell the", "best chips to China")),
                ("Oct 2023", RIVAL, chips3, ("widened to", "more chips")),
                ("Jan 2025", LOSS, draw.world_map(2.4, color="#4A5A78", stroke=LOSS), ("every country in a tier,", "each with its own", "licence rules")),
                ("Nov 2026", CLOUD, draw.data_hall(2.2, halls=2), ("tiers withdrawn; controls", "on data centres abroad", "serving Chinese firms"))]
        cards = VGroup()
        for date, col, pic, lines in spec:
            panel = RoundedRectangle(corner_radius=0.15, width=2.95, height=4.5, stroke_color=col, stroke_width=2.5,
                                     fill_color=PANEL, fill_opacity=1)
            d = tx(date, 20, col, bold=True).move_to(panel.get_top() + DOWN * 0.45)
            if pic.width > 2.3:
                pic.scale_to_fit_width(2.3)
            if pic.height > 1.6:
                pic.scale_to_fit_height(1.6)
            pic.move_to(panel.get_center() + UP * 0.4)
            cap = VGroup(*[tx(t, 15, GREY_A) for t in lines]).arrange(DOWN, buff=0.05).move_to(panel.get_center() + DOWN * 1.1)
            cards.add(VGroup(panel, d, pic, cap))
        cards.arrange(RIGHT, buff=0.25).move_to([0, -0.2, 0])
        hd = tx("America's rulebook: who may buy the chips", 22, WHITE, bold=True).to_edge(UP, buff=0.55)
        src = source("Bureau of Industry and Security, Federal Register: 87 FR 62186, 88 FR 73458, 90 FR 4544, 91 FR 74970", size=12)
        beat(self,
             "Now the governments, starting with America, whose rulebook is about hardware. <bookmark mark='a'/> In October "
             "2022 its Commerce Department required licences to sell the most powerful chips to China. <bookmark mark='b'/> A "
             "year later it widened the net. <bookmark mark='c'/> In January 2025 it went further, sorting every country of the "
             "world into tiers, each with its own licence rules. <bookmark mark='d'/> That rule was never enforced. The next administration dropped "
             "it in May 2025, and in November 2026 withdrew it formally, replacing it with controls on data centres abroad "
             "that rent computing to Chinese companies. America regulates AI chiefly through what it lets others buy.",
             base=[hd, src], steps=list(cards))

    def europe(self):
        L = R["law"]
        lg = lambda v: np.log10(v) - 21  # noqa: E731
        items = [("GPT-3 (2020)", lg(L["g3_flops"]), CLOUD, "below"),
                 ("the Act's threshold", lg(L["eu_flops"]), STOCK, "10 trillion trillion operations"),
                 ("Llama 3, largest (2024)", lg(L["l3_flops"]), LAB, "above")]
        rows = hbars(items, max_value=5.0, x0=0.6, top=1.6, row=1.0, length=5.0, size=16, bar_h=0.55)
        note = VGroup(tx("above it: 'systemic risk', with tests, incident reports and security duties", 16, GREY_A),
                      tx(f"fines up to {L['fine']:.0f}% of worldwide turnover for banned uses", 16, LOSS)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(DOWN, buff=0.9)
        hd = tx("Europe's rulebook: training computing, log scale", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Regulation (EU) 2024/1689, articles 51, 99 and 113; Brown and others (2020); Llama Team (2024)", size=12)
        beat(self,
             "Europe regulates the uses, and the models. Its AI Act sorts uses by risk, bans a few outright, from February "
             "2025, and since August 2025 has put duties on the makers of general-purpose models. <bookmark mark='a'/> It "
             "draws a line by computing. GPT-3 falls well below it. <bookmark mark='b'/> A model trained with more than ten "
             "to the power twenty-five operations is presumed to carry what the Act calls systemic risk, <bookmark mark='c'/> "
             "and Meta's largest Llama is above the line. <bookmark mark='d'/> Such a model's maker must test it, report "
             "serious incidents and secure it, and the heaviest fines reach seven per cent of a company's worldwide sales.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], rows[2], note])

    def china(self):
        L = R["law"]
        stack = VGroup(*[RoundedRectangle(corner_radius=0.05, width=1.8, height=0.28, stroke_color=RIVAL, stroke_width=1.5,
                                          fill_color=PANEL, fill_opacity=1) for _ in range(9)]).arrange(DOWN, buff=-0.08).move_to([-4.4, 0.4, 0])
        q = quote(["'adhere to the core socialist values'"], "Interim Measures for Generative AI Services, article 4, in force 15 August 2023",
                  size=18, width=7.0).move_to([2.2, 1.6, 0])
        a = tx("services able to sway opinion: a security assessment, and their algorithms filed", 17, GREY_A).move_to([2.2, 0.2, 0])
        c = stat_cards([(f"{L['cn']:,}", "generative AI services on the regulator's filed list, October 2026", RIVAL)], y=-1.6, size=40, span=6.0)
        c.shift(RIGHT * 2.2)
        src = source("Cyberspace Administration of China: order no. 15 of 2023; list of filed generative AI services, Sept-Oct 2026", size=12)
        beat(self,
             "China regulates what the models say. <bookmark mark='a'/> Its rules for generative AI, in force since August "
             "2023, require that what they produce adhere to the core socialist values. <bookmark mark='b'/> A service able "
             "to shape public opinion must pass a security assessment and file its algorithm with the internet "
             "regulator. <bookmark mark='c'/> The regulator's list of filed services ran past twelve hundred by "
             "October 2026. In China, a public model is treated less like a product than like a publication.",
             base=[stack, src], steps=[q, a, c[0]])

    def india(self):
        L = R["law"]
        Rg = R["regions"]
        racks = draw.rack_row(5, 1.4)
        racks.scale_to_fit_width(3.6).move_to([-4.4, 0.6, 0])
        c = stat_cards([(f"${Rg['india']:.1f}bn", f"the IndiaAI Mission, approved March 2024 (Rs {L['india']:,.0f} crore)", APP),
                        (f"{L['india_gpus'] / 1e3:.0f}k+", "accelerators on offer to Indian start-ups and universities, by March 2026", CHIP)],
                       y=0.6, size=38, span=8.4)
        c.shift(RIGHT * 2.2)
        note = tx("converted at the Federal Reserve's 2024 average rate", 14, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("Press Information Bureau, Government of India, releases of 7 March 2024 and 25 March 2026", size=12)
        beat(self,
             "And India is buying capacity rather than writing a rulebook first. <bookmark mark='a'/> In March 2024 its "
             "government approved the IndiaAI Mission, about one and a quarter billion dollars over five years. "
             "<bookmark mark='b'/> Its centrepiece is shared computing: by March 2026 more than thirty-eight thousand "
             "accelerators, built through partnerships with private firms, were on offer to Indian start-ups and "
             "universities at what the government calls an affordable rate. A country that exports software services wants a place in the layer that may replace some "
             "of them.",
             base=[racks, src, note], steps=[c[0], c[1]])

    def lesson(self):
        lines = [("America: rules on who may buy the chips", CLOUD),
                 ("Europe: rules on uses, and duties for the biggest models", STOCK),
                 ("China: rules on what models may say, and a filing for each", RIVAL),
                 ("India: public money for computing", APP),
                 ("and the courts are setting a price for training data", LOSS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, -0.1, 0])
        beat(self,
             "Four rulebooks, then, that hardly overlap. <bookmark mark='a'/> America controls the hardware. "
             "<bookmark mark='b'/> Europe controls the uses and the largest models. <bookmark mark='c'/> China controls what "
             "the models say. <bookmark mark='d'/> India spends to get a seat. <bookmark mark='e'/> And in the meantime the "
             "courts are deciding what the industry owes for what it learned from.",
             base=[head("The rules")], steps=list(g))
