from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class America(VoiceoverScene):
    def construct(self):
        card(self, 3, "America", "What did markets do to American steel?",
             "Chapter three. America. Where investors decide which mills get built, and the state's tool is the border.",
             lit=("make", "change"))
        self.output()
        self.minimills()
        self.nucor()
        self.rules()
        self.tariff()
        self.deal()
        self.golden()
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
             "<bookmark mark='a'/> Start in America. Its steel output has barely moved in thirty years: "
             f"about {S[1992]:.0f} million tonnes in 1992, about {S[2025]:.0f} million in 2025. <bookmark mark='b'/> Its "
             f"worst year was {lo}, in the financial crisis. A flat line looks like a sleepy industry. It hides "
             "a revolution.",
             base=[ch.frame, src], steps=[ch.lines["America"], m])

    def minimills(self):
        E = R["america"]["eaf"]
        items = [(str(y), v, US if y < 2025 else LIVE, f"{v:.0f}%") for y, v in sorted(E.items())]
        rows = hbars(items, max_value=100, x0=0.0, top=1.5, row=0.85, length=5.4, size=19, bar_h=0.5)
        hd = tx("Share of American steel made in electric furnaces", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        e = draw.eaf(1.6).move_to([-4.6, -1.6, 0])
        src = source("World Steel Association, Steel Statistical Yearbooks 2002 and 2020, World Steel in Figures 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> The money did it. In America a steel mill is paid for by investors who can put their "
             "money anywhere, so it has to earn more than the alternatives. Old integrated mills, with their blast furnaces "
             "and coke ovens, could not. Small mills that melt scrap in electric furnaces, the kind Part 11 described, "
             f"could. In 1992 they made about {E[1992]:.0f} per cent of America's steel. <bookmark mark='b'/> By 2025 they "
             "made more than two-thirds. Nobody planned it: the capital simply moved to where it earned most.",
             base=[rows.axis, hd, src, e], steps=[VGroup(*rows[:2]), VGroup(*rows[2:])])

    def nucor(self):
        c = stat_cards([(f"{int(get('nucor.darlington'))}", "Nucor's first mini mill, Darlington, South Carolina", LIVE),
                        (f"{int(get('nucor.crawfordsville'))}", "thin-slab casting at Crawfordsville: flat steel from scrap", NEW)],
                       y=0.6, size=40, span=10.0)
        src = source("Nucor Corporation, 'History' (company website)", size=12)
        beat(self,
             "<bookmark mark='a'/> The best-known case is Nucor. It opened its first mini mill in South Carolina in "
             f"{int(get('nucor.darlington'))}, melting scrap. <bookmark mark='b'/> Twenty years later, at "
             "Crawfordsville in Indiana, it began making flat sheet, the kind car bodies need, which only the big integrated "
             "mills had made before. A newcomer raised money, built a mill in a field and took the incumbents' best "
             "customers. In America, entry and exit did the job that a ministry did elsewhere.",
             base=[src], steps=list(c))

    def rules(self):
        lines = [("money: stock and bond markets, priced by investors", US),
                 ("failure: bankruptcy closes plants and resets debts and pensions", DEAD),
                 ("workers: cheap layoffs; unions bargain plant by plant", OLD),
                 ("the state: neither owner nor lender, until recently", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> Put that together and you have America's rule book. The money comes from markets "
                   "that move it quickly. <bookmark mark='b'/> A company that fails goes through bankruptcy, which closes "
                   "plants and resets debts and pensions, as Part 60 showed for coal. <bookmark mark='c'/> Layoffs are cheap, "
                   "and unions bargain plant by plant, so when demand falls the workers carry most of the slump, just as Run "
                   "it predicted. <bookmark mark='d'/> And the state, for most of these thirty years, neither owned the mills "
                   "nor lent to them.",
                   lines, "a summary; Part 60 on bankruptcy")

    def tariff(self):
        A = R["america"]
        tl = timeline([(2018, f"a {A['tariff18']:.0f}% tariff on imported steel, for 'national security'"),
                       (2025, f"raised to {A['tariff25']:.0f}%")], width=10.0, size=16, y=-0.2, colors=[NEW, DEAD])
        hd = tx("What America's state did instead: tax the steel at the border", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        ship = draw.container(1.6).move_to([-5.2, -2.4, 0])
        cl = draw.coil(0.45).move_to([-3.3, -2.4, 0])
        buyers = VGroup(draw.car(1.7), draw.house_frame(1.2)).arrange(RIGHT, buff=0.5, aligned_edge=DOWN).move_to([4.2, -2.35, 0])
        pay = tx("who pays: every buyer of steel", 14, GREY_A).next_to(buyers, UP, buff=0.15)
        c = stat_cards([(f"{A['tariff18']:.0f}%", "the tariff, March 2018", NEW),
                        (f"{A['tariff25']:.0f}%", "the tariff, June 2025", DEAD)], y=1.55, size=34, span=8.0)
        src = source("Proclamation 9705 of March 8, 2018, 83 FR 11625; Proclamation 10947 of June 3, 2025, 90 FR 24199", size=12)
        beat(self,
             "<bookmark mark='a'/> What the American state did instead was use the border. In March 2018 the President "
             f"put a tax of {A['tariff18']:.0f} per cent on most imported steel, on a finding by the Commerce Department "
             "that imports and the world's 'global excess capacity' threatened 'to impair the national security'. "
             f"<bookmark mark='b'/> In June 2025 it was doubled. A tariff protects the mills without owning them: the "
             "price is paid by every American company that buys steel, from carmakers to builders.",
             base=[tl.line, hd, src, ship, cl, buyers, pay], steps=[VGroup(tl.events[0], c[0]), VGroup(tl.events[1], c[1])])

    def deal(self):
        c = stat_cards([(f"${get('x61.price'):.0f}", "a share, Nippon Steel's offer for U. S. Steel, December 2023", JP),
                        (bn(get("x61.ev"), 1), "the deal's enterprise value", NEW),
                        ("18 June 2025", "the deal completed", LIVE)], y=0.6, size=34, span=12.4)
        src = source("Nippon Steel and U. S. Steel, press release of 18 December 2023; U. S. Steel, Form 8-K of 18 June 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Which brings us back to Pittsburgh. Nippon Steel offered {get('x61.price'):.0f} dollars a "
             "share for U. S. Steel, forty per cent more than the market had been paying. <bookmark mark='b'/> With the "
             f"company's debt, the deal was worth about {get('x61.ev'):.0f} billion dollars. <bookmark mark='c'/> In a pure "
             "market rule book that would have been the end of it: a buyer and a seller had agreed a price. Instead it took "
             "a year and a half and two presidents.",
             base=[src], steps=list(c))

    def golden(self):
        cert = draw.certificate(2.8, color=NEW, title="GOLDEN SHARE").move_to([-4.4, 0.2, 0])
        lines = VGroup(tx("one share, held by the U.S. government", 19, NEW, bold=True),
                       tx("a say over governance, production at home and trade", 19, US, bold=True),
                       tx("the right to name a director to the board", 19, LIVE, bold=True),
                       tx("the buyer brings cheaper money and its own technology", 19, JP, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([1.8, 0.2, 0])
        for m in lines:
            fit(m, 8.0)
        src = source("U. S. Steel, Form 8-K of 18 June 2025 (National Security Agreement); Letter of November 20, 2025, 90 FR 54223", size=12)
        beat(self,
             "<bookmark mark='a'/> The price of approval was the golden share. <bookmark mark='b'/> Under the national "
             "security agreement, its holder has rights over matters outside the ordinary course of business, among them "
             "governance, production at home and trade. <bookmark mark='c'/> And, as the letter in the cold open showed, "
             "the right to put a director on the board. <bookmark mark='d'/> So a steelmaker founded in 1901 now has "
             "a Japanese owner, which brings cheaper money and its own technology, and an American state with a seat at "
             "the table. Rule books, it turns out, can be bought and sold along with the furnaces.",
             base=[src, cert], steps=list(lines))

    def lesson_(self):
        E = R["america"]["eaf"]
        lesson(self, "America",
               [("investors moved the money from blast furnaces to scrap mills", US),
                (f"electric furnaces: {E[1992]:.0f}% of steel in 1992, {E[2025]:.0f}% in 2025", LIVE),
                ("easy layoffs: the workers carried the slumps", OLD),
                ("the state's tools: tariffs, and now a golden share", NEW)],
               "<bookmark mark='a'/> America's steel was remade by its money: investors moved it from blast furnaces to "
               "scrap mills, <bookmark mark='b'/> until electric furnaces made most of the country's steel. "
               "<bookmark mark='c'/> Its workers carried the slumps. <bookmark mark='d'/> And its state, which long stayed "
               "out, now protects the industry at the border and holds a share in U. S. Steel.")
