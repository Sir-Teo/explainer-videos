from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ26.common import *  # noqa: F403


class Bagehot(VoiceoverScene):
    def construct(self):
        card(self, 6, r"Bagehot's rule: \ the lender of last resort", r"Who lends to a bank that everyone is "
             r"running from?", "Chapter six. Bagehot's rule: the lender of last resort.",
             lit={1866: r"Overend, Gurney", 1873: r"\emph{Lombard Street}"}, scale=("nation",),
             horizon=("a day",))
        self.overend()
        self.rule()
        self.numbers()

    def overend(self):
        tag = published_tag(r"Bagehot, \emph{Lombard Street: A Description of the Money Market} (1873)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "The third cure is older. <bookmark mark='a'/> In May 1866, Overend, Gurney and Company, the biggest "
            "discount house in London, failed. <bookmark mark='b'/> The next day, remembered as Black Friday, "
            "depositors ran on banks across the City. <bookmark mark='c'/> The Bank of England lent heavily to "
            "anyone who could offer good security, and the panic subsided. <bookmark mark='d'/> Walter Bagehot, "
            "the editor of The Economist, turned that into a rule in his book Lombard Street, in 1873."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(D.book(2.4, color=CB), r"the third cure is older", E.ACCENT),
                B.Panel(B.row(D.bank_building(3.4, sign="1866", color=RUN).rotate(-0.1), D.rating_stamp("FAILED", 3.4, RUN)), r"May 1866: Overend, Gurney fails", RUN),
                B.Panel(B.row(*[VGroup(D.bank_building(2.2), B.many(lambda k: person(0.7, color=RUN), 5, 5, 0.12)).arrange(DOWN, buff=0.25) for _ in range(3)], buff=0.8), r"Black Friday: a run on the whole City", RUN),
                B.Panel(B.then(D.bank_building(2.8, color=CB, sign="B OF E"), B.coins(6, 2.4), B.row(D.bank_building(1.9), D.bank_building(1.9), buff=0.4)), r"the Bank of England lends, heavily", CB),
                B.Panel(B.row(person(3.0, color=E.ACCENT), D.book(2.0, color="#8A5A44"), buff=0.6), r"Bagehot makes it a rule, 1873", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def rule(self):
        with self.voiceover(
            "Bagehot's rule has three parts, as it is usually summarized. <bookmark mark='a'/> In a panic, the "
            "central bank should lend freely, without limit, so that nobody needs to run for fear of being last. "
            "<bookmark mark='b'/> At a penalty rate, so that only banks that need the money borrow it, and repay as "
            "soon as they can. <bookmark mark='c'/> And against good collateral: to banks that are illiquid, short of "
            "cash but sound, not to banks that are insolvent. <bookmark mark='d'/> The hard part, every time, is "
            "telling the two apart in the middle of a panic."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(D.book(2.4, color="#8A5A44"), r"Bagehot's rule, in three parts", E.ACCENT),
                B.Panel(B.row(D.tap(2.6), B.many(lambda k: B.coins(4, 1.3), 8, 4, 0.25)), r"1. lend freely", CB),
                B.Panel(B.bars([(1.4, r"usual rate", r"in calm", GREY_B), (3.0, r"penalty rate", r"in a panic", RATE)], buff=2.4, width=1.6), r"2. at a penalty rate", RATE),
                B.Panel(B.row(B.named(D.house(2.4, color=EQUITY), r"good collateral", EQUITY, 38), B.named(B.crossed(D.house(2.4, color=GREY_D)), r"bad collateral", RUN, 38), buff=2.4), r"3. against good collateral", EQUITY),
                B.Panel(B.row(D.bank_building(2.8), D.magnifier(1.2), D.bank_building(2.8), buff=0.7), r"which is sound? decide by morning", HOLD),
            ])
        self.clear_scene()

    def numbers(self):
        L = load("llr")
        tag = island_tag(corner=DR, font_size=16)
        with self.voiceover(
            "Agora makes the point with numbers. <bookmark mark='a'/> A sound bank holds ten in reserves and ninety "
            f"in loans, against ninety of deposits and ten of equity. <bookmark mark='b'/> In a panic, depositors "
            f"withdraw {L['withdraw']:.0f}, twenty more than its reserves. <bookmark mark='c'/> With no lender, it "
            f"must sell loans in a hurry, at sixty percent of their value: {L['sold']:.0f} of loans to raise twenty, "
            f"and its equity falls to {L['equity_fire']:.1f}. It is insolvent. <bookmark mark='d'/> With Bagehot's "
            "lender, it borrows twenty against its loans at a penalty rate of five percent, and its equity is "
            f"{L['equity_llr']:.0f}. <bookmark mark='e'/> The fire sale is what kills it: it turns a shortage of "
            "cash into a hole in the balance sheet."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(D.scales(3.8), r"a bank in numbers", E.ACCENT),
                B.Panel(B.sheet([(r"cash", L["liquid"], CB), (r"loans", L["loans"], LOAN)], [(r"equity", L["equity"], EQUITY), (r"deposits", L["deposits"], DEPOSIT)]), r"sound: it owns more than it owes", EQUITY),
                B.Panel(B.row(B.many(lambda k: person(1.0, color=RUN), 6, 3, 0.25), B.bars([(L["withdraw"], f"{L['withdraw']:.0f}", r"withdrawn", RUN), (L["liquid"], f"{L['liquid']:.0f}", r"cash", CB)], width=1.4, buff=1.2), buff=1.6), rf"it is short by {L['need']:.0f}", RUN),
                B.Panel(B.sheet([(r"loans left", round(L["loans"] - L["sold"], 1), LOAN)], [(r"equity", round(L["equity_fire"], 1), RUN), (r"deposits", L["deposits"] - L["withdraw"], DEPOSIT)], unit=0.05), r"loans dumped at 60 cents: insolvent", RUN),
                B.Panel(B.sheet([(r"loans", L["loans"], LOAN)], [(r"equity", L["equity_llr"], EQUITY), (r"owed to the lender", round(L["need"] * (1 + L["penalty"]), 1), CB), (r"deposits", L["deposits"] - L["withdraw"], DEPOSIT)]), r"with a lender: it survives", CB),
                B.Panel(B.row(D.house(2.4, color=LOAN), D.flame(2.8), D.price_tag("-40%", 2.6, color=RUN), buff=0.8), r"the fire sale is what kills it", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
