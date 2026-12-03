from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "Who was right about the index fund, and about hedge funds' fees?",
             "Chapter ten. Called it? Two famous forecasts about fees, scored: Bogle's in 1976 and Buffett's in 2007. Then ours.",
             lit=("change",))
        self.bogle()
        self.bogle_score()
        self.bet()
        self.bet_path()
        self.bet_score()
        self.ours()
        self.path()
        self.watch()

    def bogle(self):
        C = R["called"]
        cert = draw.certificate(2.6, color=INDEX, title="FIRST INDEX INVESTMENT TRUST").move_to([-3.8, 0.6, 0])
        claim = VGroup(tx("Bogle's bet, 1976:", 20, INDEX, bold=True),
                       tx("a fund that does not try to beat the market,", 18, WHITE),
                       tx("at the lowest possible cost, will beat most that try", 18, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.4, 1.0, 0])
        rec = tx(f"its reception: ${C['raised']:.1f}m raised of a ${C['target']:.0f}m target; 'considerable skepticism'", 16, GREY_A).move_to([1.0, -1.4, 0])
        src = source("Vanguard, news release of 31 August 2026; the claim is this series' summary of the fund's idea", size=12)
        beat(self,
             "<bookmark mark='a'/> First, Bogle's. The first index fund was itself a forecast: <bookmark mark='b'/> that a fund "
             "which did not try to beat the market, run at the lowest possible cost, would over time do better than most funds "
             "that tried. <bookmark mark='c'/> The market's verdict in 1976 was eleven million dollars raised against a target "
             "of a hundred and fifty, and, in the company's word, scepticism. Fifty years is long enough to score it.",
             base=[src], steps=[cert, claim, rec])

    def bogle_score(self):
        C = R["called"]
        c = stat_cards([(f"${C['grew'] / 1e6:.2f}m", "$10,000 from the end of 1976 to July 2026", INDEX),
                        (f"{C['share'][2024]}%", "index funds' share of America's long-term fund assets, 2024", ETF),
                        (f"{R['beat']['score']['passive_eq'][10]}%", "of a good active firm's equity funds beat the index fund over 10 years", ACTIVE)],
                       y=0.6, size=38, span=12.4)
        verdict = tx("scored: right", 30, IN, bold=True).to_edge(DOWN, buff=1.1)
        src = source("Vanguard, 31 August 2026; ICI, 2025 Fact Book; T. Rowe Price Group, Form 10-K for 2025", size=12)
        beat(self,
             f"Scored, fifty years on. <bookmark mark='a'/> Ten thousand dollars became {C['grew'] / 1e6:.1f} million. "
             f"<bookmark mark='b'/> Index funds became {C['share'][2024]} per cent of the money in America's long-term funds. "
             "<bookmark mark='c'/> And even a well-run active firm, by its own count, has fewer than half of its stock funds "
             "beating the index over ten years. <bookmark mark='d'/> Scored: right, and by a wide margin. The scepticism was "
             "wrong.",
             base=[src], steps=list(c) + [verdict])

    def bet(self):
        C = R["called"]
        left = VGroup(tx("Warren Buffett", 20, INDEX, bold=True), tx("an S&P 500 index fund", 17, WHITE), tx("'virtually cost-free'", 15, GREY_A)
                      ).arrange(DOWN, buff=0.12).move_to([-3.6, 0.8, 0])
        right = VGroup(tx("Protégé Partners", 20, HEDGE, bold=True), tx("five funds of funds", 17, WHITE),
                       tx(f"holding more than {get('bf46.hedge_n')} hedge funds", 15, GREY_A)).arrange(DOWN, buff=0.12).move_to([3.6, 0.8, 0])
        vs = tx("vs", 26, GREY_B, bold=True).move_to([0, 0.8, 0])
        # what each side held: one basket; and a square for each hedge fund under the funds of funds
        left.shift(UP * 0.9)
        right.shift(UP * 0.9)
        vs.shift(UP * 0.9)
        left.add(draw.basket(1.6, color=INDEX).next_to(left, DOWN, buff=0.25))
        hf = pictogram(int(get("bf46.hedge_n")), total=int(get("bf46.hedge_n")), cols=25, cell=0.11, color=HEDGE).next_to(right, DOWN, buff=0.25)
        right.add(hf)
        prize = VGroup(draw.coin_stack(6, r=0.14), tx("$1m", 15, STOCK, bold=True)).arrange(RIGHT, buff=0.12)
        terms = tx(f"ten years from 1 January 2008; the bet made on 19 December {C['date']}; a $1 million prize for charity", 16, GREY_A).move_to([0, -1.25, 0])
        prize.next_to(terms, LEFT, buff=0.25)
        if prize.get_left()[0] < -6.9:
            terms.shift(RIGHT * (-6.9 - prize.get_left()[0]))
            prize.shift(RIGHT * (-6.9 - prize.get_left()[0]))
        terms = VGroup(prize, terms)
        fees = tx(f"the funds-of-funds' fixed fees: 'averaging a staggering 2 1/2% of assets or so'", 17, OUT, bold=True).to_edge(DOWN, buff=1.1)
        src = source("Berkshire Hathaway, Chairman's letter for 2017", size=12)
        beat(self,
             "Second, a bet. <bookmark mark='a'/> In December 2007 Warren Buffett wagered that an S&P 500 index fund would beat, "
             "over ten years, <bookmark mark='b'/> any set of hedge funds a professional cared to pick. Protégé Partners took him "
             f"on, choosing five funds of funds that owned stakes in more than {get('bf46.hedge_n')} hedge funds. "
             "<bookmark mark='c'/> The stake was a million dollars for charity. <bookmark mark='d'/> Buffett's reason was "
             "chapter seven's arithmetic: by his account, the funds of funds' investors paid fixed fees averaging about two and "
             "a half per cent a year.",
             base=[src], steps=[left, VGroup(vs, right), terms, fees])

    def bet_path(self):
        P = R["called"]["paths"]
        cols = {"A": "#C9A7FF", "B": "#B58CFF", "C": "#9D74F0", "D": "#8A62DC", "E": "#7A55C8", "S&P": INDEX}
        ser = {(k if k == "S&P" else f"fund {k}"): (P[k], cols[k]) for k in ("A", "B", "C", "D", "E")}
        ser_sp = {"the index fund": (P["S&P"], INDEX)}
        ch = line_chart({**ser, **ser_sp}, x=(2007, 2017), y=(40, 240), xticks=list(range(2007, 2018, 2)), yticks=[50, 100, 150, 200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="value of 100 at the end of 2007",
                        width=8.4, height=4.3, center=(-1.3, -0.45), lw=2.5,
                        nudge={"fund C": 0.1, "fund B": 0.05, "fund E": 0.0, "fund A": -0.12, "fund D": -0.05})
        L, Lb = ch.lines, ch.labels
        src = source("Berkshire Hathaway, Chairman's letter for 2017 (each year's returns, compounded by this series)", size=12)
        funds = VGroup(*[VGroup(L[f"fund {k}"], Lb[f"fund {k}"]) for k in ("A", "B", "C", "D", "E") if f"fund {k}" in L])
        beat(self,
             "<bookmark mark='a'/> Here are the ten years, each fund's yearly returns compounded. All five funds of funds lost "
             "less than the index in the crash of 2008. <bookmark mark='b'/> Then the index fund pulled ahead, and in every one "
             "of the nine years that followed, Buffett wrote, the funds of funds as a group trailed it.",
             base=[ch.frame, src], steps=[funds, VGroup(L["the index fund"], Lb["the index fund"])])

    def bet_score(self):
        C = R["called"]
        fin = C["bet"]["final"]
        items = [("the S&P 500 index fund", fin["S&P"], INDEX, f"+{fin['S&P']:.1f}%")] + \
                [(f"fund of funds {k}" + (" (9 years)" if k == "D" else ""), fin[k], HEDGE, f"+{fin[k]:.1f}%") for k in ("C", "B", "E", "A", "D")]
        rows = hbars(items, max_value=130, x0=-0.2, top=2.0, row=0.62, length=5.8, size=16, bar_h=0.38)
        verdict = tx(f"scored: Buffett, by a wide margin; Girls Inc. of Omaha received ${C['prize']:,}", 19, IN, bold=True).to_edge(DOWN, buff=1.0)
        hd = tx("Final gains, 2008-2017", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Berkshire Hathaway, Chairman's letter for 2017", size=12)
        beat(self,
             f"<bookmark mark='a'/> The final score: the index fund gained {fin['S&P']:.1f} per cent over the ten years, "
             f"<bookmark mark='b'/> the best of the funds of funds {fin['C']:.1f}, and the worst {fin['D']:.1f} before it was "
             "wound up. <bookmark mark='c'/> Scored: Buffett, by a wide margin. The charity, which had expected a million dollars, "
             f"received more than {C['prize'] / 1e6:.1f} million. The hedge funds' managers may well have been skilful; the "
             "fees were the larger force, and they were charged every year, win or lose.",
             base=[rows.axis, hd, src], steps=[rows[:1], rows[1:], verdict])

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, STOCK, bold=True),
                       tx("T. Rowe Price will report net cash outflows for 2027.", 20, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        why = bullets([f"for: outflows in every year from 2022 to 2025, and ${-C['flows26']:.1f}bn in the first nine months of 2026",
                       "for: money keeps moving from active stock funds to index funds and ETFs",
                       "against: its target-date funds took in money in 2025, and it sells ETFs too",
                       "against: a strong run of performance can turn flows quickly"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on T. Rowe Price's Form 10-K for 2027: net cash flows for the year below zero", 15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Our own forecast, dated the twenty-ninth of November 2026. <bookmark mark='a'/> The slow bleed of the Run it goes "
             "on: T. Rowe Price will report net outflows for 2027, more money leaving than arriving. Our odds: "
             f"{100 * C['prob']:.0f} in a hundred. <bookmark mark='b'/> For: it has lost money, net, every year since 2022, and "
             "the tide from active to index has not turned. Against: its target-date funds still take money in, it sells ETFs "
             "too, and a few good years of performance can change flows fast. <bookmark mark='c'/> The firm's own annual "
             "report, early in 2028, will show whether we were right.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        fl = dict(C["flows"])
        items = [(str(y), v, OUT, f"-${-v:.0f}bn") for y, v in fl.items()] + [("2026 (9 months)", C["flows26"], OUT, f"-${-C['flows26']:.1f}bn")]
        rows = hbars(items, max_value=90, x0=3.2, top=1.8, row=0.72, length=5.6, size=17, bar_h=0.42)
        q = tx("2027: our call, below zero, at 80%", 17, STOCK, bold=True).move_to([0.6, 1.8 - 0.72 * 5, 0])
        hd = tx("T. Rowe Price: net cash flows by year", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("T. Rowe Price Group, Forms 10-K for 2022 and 2025 and Form 10-Q to September 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> The record so far: money out in every year since 2022, between about forty and eighty "
             f"billion dollars a year, <bookmark mark='b'/> and {-C['flows26']:.1f} billion more in the first nine months of "
             f"this year. <bookmark mark='c'/> Meanwhile its assets rose, to nearly {C['aum26'] / 1000:.1f} trillion dollars in "
             "September, because markets rose. So read the call carefully: it is about customers, not markets, and a rising "
             "market can hide a shrinking business for a long time.",
             base=[rows.axis, hd, src], steps=[rows[:4], rows[4:], q])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("fees: whether index fees can fall further from a few hundredths", 18, INDEX),
                   tx("active ETFs: active management in the cheaper, tax-efficient wrapper", 18, ETF),
                   tx("private markets sold to individuals: the next high-fee product (Part 47)", 18, HEDGE),
                   tx("votes: who casts them, the managers or the savers", 18, STOCK)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Four things to watch. <bookmark mark='a'/> Fees: whether an index fee of a few hundredths of a per cent can fall "
             "further. <bookmark mark='b'/> Active ETFs: stock-picking in the cheaper, tax-efficient wrapper. "
             "<bookmark mark='c'/> Private markets sold to ordinary savers: the industry's next high-fee product, and Part 47's "
             "subject. <bookmark mark='d'/> And votes: whether the managers or the savers cast them.",
             base=[tag], steps=[g[:2], g[2], g[3], g[4]])
