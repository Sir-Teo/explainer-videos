from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.launch()
        self.fifty()
        self.giant()
        self.puzzle()
        self.title()

    def launch(self):
        H = R["hook"]
        cert = draw.certificate(3.2, color=INDEX, title="FIRST INDEX INVESTMENT TRUST").move_to([-3.4, 0.5, 0])
        date = tx("31 August 1976", 20, INDEX, bold=True).next_to(cert, DOWN, buff=0.3)
        bars = vbars([("the target", H["target"], "#4A5262", f"${H['target']:.0f}m"), ("raised", H["raised"], FEE, f"${H['raised']:.1f}m")],
                     base_y=-2.0, height=3.8, width=1.4, gap=1.0, size=19, max_value=150).move_to([2.6, -0.2, 0])
        target, raised = bars[0], bars[1]
        l1 = tx("raised at launch", 16, FEE, bold=True).next_to(raised[1], UP, buff=0.15)
        l2 = VGroup()
        src = source("Vanguard, news release of 31 August 2026", size=12)
        get("vg46.launch")
        beat(self,
             "<bookmark mark='a'/> On the last day of August 1976, a young fund company outside Philadelphia launched a fund "
             "that promised something no fund had promised before: it would not try to beat the stock market. It would simply "
             "buy the five hundred companies of the S&P 500 index and keep its costs as low as it could. "
             f"<bookmark mark='b'/> Its founder, John Bogle, hoped to raise {H['target']:.0f} million dollars. "
             f"<bookmark mark='c'/> The underwriters raised {H['raised']:.1f} million.",
             base=[src], steps=[VGroup(cert, date), target, VGroup(raised, l1, l2)])

    def fifty(self):
        H = R["hook"]
        q = quote(["'When Vanguard Founder John C. Bogle launched the fund,", "the indexing concept was met with considerable skepticism.'"],
                  "Vanguard, 31 August 2026", size=21).move_to([0, 1.6, 0])
        c = stat_cards([("$10,000", "put in at the end of 1976", GREY_A), (f"${H['grew'] / 1e6:.2f} million", "by July 2026", INDEX),
                        (f"{H['er0']:.2f}% to {H['er']:.2f}%", "its yearly fee, then and now", FEE)], y=-0.9, size=34, span=12)
        src = source("Vanguard, news release of 31 August 2026; Vanguard, 50 years, 50 facts: indexing since 1976", size=12)
        beat(self,
             "<bookmark mark='a'/> Fifty years later, the company, Vanguard, put it politely: the idea was met with "
             "considerable scepticism. <bookmark mark='b'/> Ten thousand dollars put in that fund at the end of 1976 had become "
             f"about {H['grew'] / 1e6:.1f} million dollars by July 2026. <bookmark mark='c'/> <bookmark mark='d'/> And the fee "
             f"fell from {H['er0']:.2f} per cent of the money a year to {H['er']:.2f} per cent for its cheapest shares: three "
             "dollars a year on every ten thousand.",
             base=[src], steps=[q] + list(c))

    def giant(self):
        H = R["hook"]
        items = [("end of 2025", H["aum25"], ETF, tn(H["aum25"], 1)), ("September 2026", H["aum26"], ETF, tn(H["aum26"], 1))]
        bars = vbars(items, base_y=-2.2, height=3.6, width=1.7, gap=1.2, size=20, max_value=17)
        bars.move_to([-3.0, -0.5, 0])
        hd = tx("BlackRock: assets under management", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = VGroup(tx("a publicly traded investment manager", 17, ETF, bold=True),
                      tx("most of it in index funds and ETFs", 17, INDEX, bold=True),
                      tx(f"about {H['staff']:,} employees at the end of 2025", 16, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([3.2, 0.2, 0])
        src = source("BlackRock, Form 10-K for 2025 and Form 10-Q to September 2026", size=12)
        beat(self,
             "Today a money manager in New York does mostly what that first fund did, on a scale Bogle never imagined. "
             "<bookmark mark='a'/> BlackRock "
             f"managed {H['aum25']:.1f} trillion dollars at the end of 2025 and {H['aum26']:.1f} trillion by the end of "
             "September 2026. "
             "<bookmark mark='b'/> Most of it sits in index funds and exchange-traded funds that charge a few hundredths of "
             "a per cent.",
             base=[hd, src], steps=[bars, note])

    def puzzle(self):
        H = R["hook"]
        c = stat_cards([(bn(H["rev"], 1), "BlackRock's revenue, 2025", FEE), (f"{H['margin']:.1f}%", "operating margin (GAAP)", INDEX),
                        (f"{H['margin_adj']:.1f}%", "as adjusted, its own measure", ETF)], y=0.6, size=40, span=12)
        note = tx("a product that costs almost nothing, a business with the margins of a software company", 19, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("BlackRock, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Yet BlackRock took in {H['rev']:.1f} billion dollars of revenue in 2025. "
             f"<bookmark mark='b'/> It kept {H['margin']:.0f} cents of each dollar as operating profit; <bookmark mark='c'/> "
             f"{H['margin_adj']:.0f} cents by the company's own adjusted measure, which leaves out the costs of its "
             "acquisitions. <bookmark mark='d'/> A product that can be had for almost nothing, and a business with the margins "
             "of a software company. This film is about how both can be true.",
             base=[src], steps=list(c) + [note])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part forty-six: asset management. Why does a business whose product can be had for "
                            "almost nothing still earn margins of thirty per cent?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
