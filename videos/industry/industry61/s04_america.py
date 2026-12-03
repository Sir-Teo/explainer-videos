from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class America(VoiceoverScene):
    def construct(self):
        card(self, 3, "America", "What did markets do to American steel?",
             "Chapter three. America. Capital markets, free entry and exit, and a steel industry remade from within.",
             lit=("make", "change"))
        self.output()
        self.minimills()
        self.nucor()
        self.rules()
        self.deal()
        self.foreign()
        self.lesson_()

    def output(self):
        S = R["america"]["steel"]
        ser = {"America": ({float(y): v for y, v in S.items()}, US)}
        ch = line_chart(ser, x=(1992, 2025), y=(0, 120), xticks=[1992, 2000, 2010, 2020, 2025], yticks=[0, 40, 80, 120],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="American crude steel, million tonnes",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        lo = min(S, key=S.get)
        m = marker(ch.ax, lo, S[lo], f"{lo}: {S[lo]:.0f}", DEAD, side=DOWN)
        src = source("World Steel Association, Steel Statistical Yearbooks and World Steel in Figures", size=12)
        beat(self,
             f"<bookmark mark='a'/> American steel output has hardly grown in thirty years: {S[1992]:.0f} million tonnes in "
             f"1992, {S[2025]:.0f} million in 2025. <bookmark mark='b'/> It fell to {S[lo]:.0f} million in {lo}, in the "
             "financial crisis. But under the flat line, the industry was replaced.",
             base=[ch.frame, src], steps=[ch.lines["America"], m])

    def minimills(self):
        E = R["america"]["eaf"]
        items = [(str(y), v, US if y < 2025 else LIVE, f"{v:.0f}%") for y, v in sorted(E.items())]
        rows = hbars(items, max_value=100, x0=0.0, top=1.5, row=0.85, length=5.4, size=19, bar_h=0.5)
        hd = tx("Share of American steel made in electric furnaces", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        e = draw.eaf(1.6).move_to([-4.6, -1.6, 0])
        src = source("World Steel Association, Steel Statistical Yearbooks 2002 and 2020, World Steel in Figures 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 1992 about {E[1992]:.0f} per cent of America's steel was made by melting scrap in "
             f"electric furnaces, in the small mills Part 11 described. <bookmark mark='b'/> By 2025, {E[2025]:.0f} per cent. "
             "In this series' reading, the old integrated mills, with blast furnaces and coke ovens, closed or shrank, and "
             "new scrap-melting mills took their place.",
             base=[rows.axis, hd, src, e], steps=[VGroup(*rows[:2]), VGroup(*rows[2:])])

    def nucor(self):
        c = stat_cards([(f"{int(get('nucor.darlington'))}", "Nucor's first mini mill, Darlington, South Carolina", LIVE),
                        (f"{int(get('nucor.crawfordsville'))}", "thin-slab casting at Crawfordsville: flat steel from scrap", NEW)],
                       y=0.6, size=40, span=10.0)
        src = source("Nucor Corporation, 'History' (company website)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Nucor opened its first mini mill in {int(get('nucor.darlington'))}. <bookmark mark='b'/> In "
             f"{int(get('nucor.crawfordsville'))} it made flat-rolled steel, the kind car bodies need, from scrap, which "
             "only the big integrated mills had made before. A newcomer could raise money, build a mill in a field, and take "
             "the incumbents' best customers: entry and exit did what in other countries ministries did.",
             base=[src], steps=list(c))

    def rules(self):
        lines = [("money from stock and bond markets, priced by investors", US),
                 ("bankruptcy closes plants and resets debts and pensions", DEAD),
                 ("layoffs are cheap; unions bargain plant by plant", OLD),
                 ("the state's main tool for steel: tariffs on imports", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> America's rule book, in this series' reading. Money comes from stock and bond "
                   "markets, priced by investors who move it quickly. <bookmark mark='b'/> Bankruptcy closes plants and "
                   "resets debts and pensions, as Part 60 showed for coal. <bookmark mark='c'/> Layoffs are cheap, and unions "
                   "bargain plant by plant. <bookmark mark='d'/> And the state's main tool for steel has been the tariff on "
                   "imports, not ownership or credit.",
                   lines, "this series' reading; Part 60 on bankruptcy")

    def deal(self):
        c = stat_cards([(f"${get('x61.price'):.0f}", "a share, Nippon Steel's offer for U. S. Steel, December 2023", JP),
                        (bn(get("x61.ev"), 1), "the deal's enterprise value", NEW),
                        ("18 June 2025", "the deal completed", LIVE)], y=0.6, size=34, span=12.4)
        src = source("Nippon Steel and U. S. Steel, press release of 18 December 2023; U. S. Steel, Form 8-K of 18 June 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> And then a twist. In December 2023 Nippon Steel offered ${get('x61.price'):.0f} a share for "
             "U. S. Steel, a forty per cent premium, <bookmark mark='b'/> a deal worth "
             f"{get('x61.ev'):.1f} billion dollars including debt. <bookmark mark='c'/> It closed on 18 June 2025, about a "
             "year later than the companies had expected. A Japanese company now owns U. S. Steel.",
             base=[src], steps=list(c))

    def foreign(self):
        lines = [("the buyer: a company built under Japan's rules", JP),
                 ("the target: a company shaped by America's", US),
                 ("rules travel with the owner: capital, technology, labour relations", NEW),
                 ("and the deal took a year longer than its makers expected", DEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> In this part's terms, a company built under one rule book bought one shaped by "
                   "another. <bookmark mark='b'/> The buyer brought cheaper capital and its own technology. "
                   "<bookmark mark='c'/> The target brought American customers and American labour law. "
                   "<bookmark mark='d'/> And it took a year longer than its makers expected: chapter ten scores their date.",
                   lines, "this series' reading")

    def lesson_(self):
        E = R["america"]["eaf"]
        lesson(self, "America",
               [("output flat for thirty years; the industry inside it replaced", US),
                (f"electric furnaces: {E[1992]:.0f}% of steel in 1992, {E[2025]:.0f}% in 2025", LIVE),
                ("entry and exit did what ministries did elsewhere", NEW),
                ("and a Japanese steelmaker now owns U. S. Steel", JP)],
               "So: <bookmark mark='a'/> America's steel output has been flat for thirty years, while the industry inside it "
               f"was replaced. <bookmark mark='b'/> Electric furnaces went from {E[1992]:.0f} to {E[2025]:.0f} per cent. "
               "<bookmark mark='c'/> Entry and exit did what ministries did elsewhere. <bookmark mark='d'/> And a Japanese "
               "steelmaker now owns U. S. Steel.")
