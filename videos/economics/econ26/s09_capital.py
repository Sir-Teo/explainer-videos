from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ26.common import *  # noqa: F403


class Capital(VoiceoverScene):
    def construct(self):
        card(self, 8, r"Capital", r"How big should the buffer be, \ and what counts as risky?", "Chapter eight. "
             "Capital.", lit={1988: r"Basel I", 2013: r"Admati and Hellwig"}, scale=("firm",), horizon=("years",))
        self.buffer()
        self.rates_shock()
        self.debate()

    def buffer(self):
        c = load("capital")
        ax = plane([1988, 2021], [5, 12.5], center=LEFT * 1.8 + DOWN * 0.3, x_length=8.4, y_length=4.8,
                   xticks=[1990, 2000, 2010, 2020], yticks=[6, 8, 10, 12], ylabel=r"US banks' equity, \ \% of total "
                   r"assets", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", font_size=16)
        line_ = path(ax, c["t"], c["v"], color=EQUITY, width=3, smooth=False)
        side = VGroup(
            label(rf"{c['first_date'][:4]}: \ {c['first']:.1f}\%", font_size=21, color=EQUITY),
            label(rf"{c['last_date'][:4]}: \ {c['last']:.1f}\%", font_size=21, color=EQUITY),
            flush(r"equity absorbs losses \\ before depositors \\ or the insurer", font_size=20, color=GREY_A),
            flush(r"so about one dollar in ten \\ of a bank's assets \\ is its owners' money", font_size=20,
                  color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).to_edge(RIGHT, buff=0.35)
        tag = data_tag(r"FFIEC: \ equity capital to total assets, \ all US banks, \ via FRED", corner=DR,
                       font_size=12)
        with self.voiceover(
            "The other answer to moral hazard is capital: make the owners put in money of their own, which is lost "
            "first. <bookmark mark='a'/> In 1988, American banks' equity was about "
            f"{c['first']:.0f} percent of their assets. <bookmark mark='b'/> By 2020 it was about {c['last']:.0f}. "
            "<bookmark mark='c'/> Equity absorbs losses before depositors or the insurer lose anything. "
            "<bookmark mark='d'/> Even so, about nine dollars in ten of what a bank owns is financed by borrowing."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(line_), run_time=2)
            for mk, r_ in zip("abcd", side):
                vo.wait_until(mk)
                self.play(FadeIn(r_))
        self.clear_scene()

    def rates_shock(self):
        S = load("sheet")
        s = load("svb")
        tag = published_tag(r"the Island; \ Silicon Valley Bank's year-end 2022 accounts, \ as reported", corner=DR,
                            font_size=16)
        with self.voiceover(
            "Capital rules count risk. <bookmark mark='a'/> Each asset gets a weight, and capital is measured "
            "against the weighted total. <bookmark mark='b'/> Government bonds have no credit risk, so they get a "
            f"weight of zero, and the Island's bank looks well capitalized: {100 * S['risk_based']:.0f} percent of "
            "risk-weighted assets. <bookmark mark='c'/> But government bonds have interest-rate risk. If rates rise "
            f"three points, its ten-year bonds lose {-100 * S['change']:.0f} percent of their value. "
            f"<bookmark mark='d'/> That is a loss of {S['loss']:.1f}, leaving equity of {S['equity'] - S['loss']:.1f}: "
            f"{100 * S['after_loss']:.0f} percent of its assets. <bookmark mark='e'/> Silicon Valley Bank ended 2022 "
            f"with {s['htm_book'] / 1e9:.0f} billion dollars of bonds it planned to hold to maturity, worth about "
            f"{s['htm_gap'] / 1e9:.0f} billion less than their book value, while its reported capital ratio was "
            f"{100 * s['cet1']:.0f} percent. The loss was real only if it had to sell. A run makes you sell."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(D.scales(3.8), r"capital rules count risk", E.ACCENT),
                B.Panel(B.row(B.named(D.house(2.2, color=LOAN), r"loans: count in full", LOAN, 38), B.named(D.certificate(2.6, title="BOND"), r"government bonds: count zero", BOND, 38), buff=2.2), r"each asset gets a weight", GREY_A),
                B.Panel(B.donut(S["risk_based"], EQUITY), r"on paper, a well capitalized bank", EQUITY),
                B.Panel(B.bars([(100, r"100", rf"yield {100 * S['y0']:.1f}\%", BOND), (100 * (1 + S["change"]), f"{100 * (1 + S['change']):.0f}", rf"yield {100 * S['y1']:.1f}\%", RUN)], width=1.7, buff=2.4), rf"rates rise, and safe bonds lose {-100 * S['change']:.0f}\%", BOND),
                B.Panel(B.sheet([(r"cash", S["reserves"], CB), (r"loans", S["loans"], LOAN), (r"bonds", round(S["bonds"] - S["loss"], 1), BOND)], [(r"equity", round(S["equity"] - S["loss"], 1), RUN), (r"deposits", S["deposits"], DEPOSIT)]), rf"the cushion shrinks to {100 * S['after_loss']:.0f}\%", RUN),
                B.Panel(B.row(D.bank_building(2.8, sign="SVB"), B.bars([(s["htm_book"], rf"\${s['htm_book'] / 1e9:.0f}bn", r"in the books", BOND), (s["htm_book"] - s["htm_gap"], rf"\${(s['htm_book'] - s['htm_gap']) / 1e9:.0f}bn", r"if sold", RUN)], width=1.5, buff=1.4), buff=1.6), r"real only if you have to sell", HOLD),
            ], tag=tag)
        self.clear_scene()

    def debate(self):
        tag = published_tag(r"Admati and Hellwig, \emph{The Bankers' New Clothes} (2013)", corner=DR, font_size=16)
        with self.voiceover(
            "How much capital, then? <bookmark mark='a'/> Banks argue that equity is expensive, so requiring more "
            "of it means less lending. <bookmark mark='b'/> Anat Admati and Martin Hellwig argued in 2013 that equity "
            "is expensive for banks mainly because their debt is subsidized, by insurance and expected rescues, and "
            "proposed equity of twenty to thirty percent of total assets. <bookmark mark='c'/> Their argument is "
            "Modigliani and Miller's, from Part twenty-three: more equity makes each share safer, so the return "
            "shareholders require falls. <bookmark mark='d'/> Today's rules require much less than their number, "
            "and the argument continues."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[B.sheet([], [(r"", e, EQUITY), (r"", 100 - e, DEPOSIT)], unit=0.036, width=1.7)[1] for e in (4, 10, 25)], buff=1.6), r"how thick should the cushion be?", E.ACCENT),
                B.Panel(B.row(D.bank_building(3.0), B.bubble(r"equity is expensive!", LOAN, 44), buff=0.6), r"the banks: more equity, less lending", LOAN),
                B.Panel(B.row(D.book(2.0, color=EQUITY), B.bars([(25, r"20--30\%", r"their proposal", EQUITY)], width=1.6), buff=2.0), r"Admati and Hellwig: debt is subsidized", EQUITY),
                B.Panel(B.then(B.named(B.coins(6, 2.4, color=EQUITY), r"more equity", EQUITY, 38), B.named(D.umbrella(2.0, color=STAY), r"safer shares", STAY, 38), B.named(B.coins(2, 1.0, color=RATE), r"lower return asked", RATE, 38), buff=0.7), r"Modigliani and Miller's logic", GREY_A),
                B.Panel(B.bars([(9, r"today's rules", r"", GREY_B), (25, r"their number", r"", EQUITY)], width=1.7, buff=2.6), r"far apart, still argued (not to scale)", HOLD),
            ], tag=tag)
        self.clear_scene()
