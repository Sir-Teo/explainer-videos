from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ26.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ digital runs, \ narrow banks, \ stablecoins", r"Are runs faster now, \ and can "
             r"money be made unrunnable?", "Chapter fifteen. Frontier: digital runs, narrow banks, stablecoins.",
             lit={1933: r"the Chicago Plan", 2023: r"digital runs"}, scale=("firm", "nation"), horizon=("an hour",))
        self.speed()
        self.weekend()
        self.narrow()
        self.open_()

    def speed(self):
        s = load("svb")
        tag = published_tag(r"Cookson, \ Fox, \ Gil-Bazo, \ Imbet and Schiller, \ ``Social media as a bank run "
                            r"catalyst'' (2023)", corner=DR, font_size=16)
        with self.voiceover(
            "The frontier begins with speed. <bookmark mark='a'/> Silicon Valley Bank lost "
            f"{s['withdrawn_mar9'] / 1e9:.0f} billion dollars in one day, and was asked for "
            f"{s['requested_mar10'] / 1e9:.0f} billion more overnight. <bookmark mark='b'/> A run used to need a "
            "queue on the pavement. Now it needs a phone. <bookmark mark='c'/> And a crowd that talks: the bank's "
            "depositors were start-up founders and their investors, many of them connected on social media. "
            "<bookmark mark='d'/> Anthony Cookson and his coauthors found that banks that had been discussed most "
            "on Twitter before the run lost more of their stock-market value during it, <bookmark mark='e'/> beyond "
            "what their unrealized losses and uninsured deposits would predict. Diamond and Dybvig's depositors "
            "coordinate on a sunspot; these ones could watch each other do it."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.bank_building(2.8), D.rocket(3.2), buff=1.6), r"the frontier begins with speed", E.ACCENT),
                B.Panel(B.bars([(s["withdrawn_mar9"], rf"\${s['withdrawn_mar9'] / 1e9:.0f}bn", r"Thursday", RUN), (s["requested_mar10"], rf"\${s['requested_mar10'] / 1e9:.0f}bn", r"asked for overnight", RUN)], width=1.8, buff=2.6), r"Silicon Valley Bank, in a day and a night", RUN),
                B.Panel(B.row(B.many(lambda k: person(1.5, color=GREY_B), 6, 6, 0.2), Arrow(LEFT * 0.7, RIGHT * 0.7, stroke_width=9), D.phone(3.0), buff=0.6), r"from a queue to a phone", GREY_A),
                B.Panel(B.row(B.bubble(r"get out now", RUN, 40), *[person(1.7, color=DEPOSIT) for _ in range(3)], B.bubble(r"already did", RUN, 40), buff=0.45), r"and a crowd that talks", DEPOSIT),
                B.Panel(B.bars([(1.2, r"", r"little discussed", GREY_B), (3.0, r"", r"most discussed", RUN)], width=1.8, buff=2.6), r"more tweets, bigger loss (schematic)", E.ACCENT),
                B.Panel(B.row(*[VGroup(D.phone(1.5, screen=RUN), person(1.7, color=RUN)).arrange(DOWN, buff=0.15) for _ in range(6)], buff=0.6), r"they could watch each other run", HOLD),
            ], tag=tag)
        self.clear_scene()

    def weekend(self):
        tag = published_tag(r"Treasury, \ Federal Reserve and FDIC, \ joint statement, \ 12 March 2023; \ the Bank "
                            r"Term Funding Program", corner=DR, font_size=16)
        with self.voiceover(
            "The response came on Sunday the twelfth of March. <bookmark mark='a'/> The Treasury, the Federal "
            "Reserve and the FDIC announced that every depositor of Silicon Valley Bank and of Signature Bank, "
            "insured or not, would be paid in full. <bookmark mark='b'/> And the Federal Reserve opened a new "
            "programme lending to banks for up to a year against Treasury and agency bonds, valued not at their "
            "market price but at par. <bookmark mark='c'/> That goes beyond Bagehot. He asked for collateral that "
            "would be good in ordinary times, valued as it would be without the panic. These bonds had lost value "
            "because interest rates had risen, not because of the panic. <bookmark mark='d'/> The run "
            "stopped. What the weekend promised for the next run, every uninsured depositor could work out."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(label(r"Sunday", font_size=90, color=E.ACCENT), label(r"12 March 2023", font_size=70, color=GREY_A), buff=0.7), r"the response", E.ACCENT),
                B.Panel(B.row(D.umbrella(3.4, color=CB), B.row(D.bank_building(2.2, sign="SVB"), D.bank_building(2.2, sign="SBNY"), buff=0.4), buff=1.0), r"every depositor paid, insured or not", CB),
                B.Panel(B.bars([(100, r"par", r"what the Fed lent on", CB), (80, r"market", r"what bonds would fetch", RUN)], width=1.8, buff=3.0), r"bonds taken at full value (schematic)", CB),
                B.Panel(B.row(D.book(2.2, color="#8A5A44"), B.crossed(D.certificate(2.8, title="BOND")), buff=1.6), r"further than Bagehot would go", HOLD),
                B.Panel(B.row(D.bank_building(2.8, color=STAY), label(r"next time?", font_size=80, color=HOLD), buff=1.2), r"the run stopped; the question did not", GREY_A),
            ], tag=tag)
        self.clear_scene()

    def narrow(self):
        tag = published_tag(r"Fisher, \emph{100\% Money} (1935); \ Circle's statements, \ 10--13 March 2023",
                            corner=DR, font_size=16)
        with self.voiceover(
            "Could money be made unrunnable? <bookmark mark='a'/> That is the idea of narrow banking. "
            "<bookmark mark='b'/> In 1933 a group of Chicago economists proposed it, and in 1935 Irving Fisher made "
            "the case in a book called One Hundred Percent Money: back every deposit one for one with reserves at "
            "the central bank. <bookmark mark='c'/> Lending would then be financed by equity and long-term debt, "
            "which cannot run. <bookmark mark='d'/> The objection has always been that the maturity transformation "
            "would not disappear. It would move outside the banks, into the shadows of chapter nine. "
            "<bookmark mark='e'/> A stablecoin backed by Treasury bills is a narrow bank outside the law of banks, "
            "and it can still be run. On Friday the tenth of March 2023, Circle disclosed that three point three "
            "billion dollars of the reserves behind its coin, USDC, were at Silicon Valley Bank. Over the weekend "
            "the coin fell to about eighty-eight cents, and recovered its dollar only when the depositors were "
            "protected."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.coins(6, 2.4), label(r"unrunnable?", font_size=80, color=E.ACCENT), buff=1.0), r"can money be made safe?", E.ACCENT),
                B.Panel(D.bank_building(1.7, color=CB).stretch(1.7, 1), r"narrow banking", E.ACCENT),
                B.Panel(B.sheet([(r"reserves", 100, CB)], [(r"deposits", 100, DEPOSIT)]), r"100\% money: one for one", CB),
                B.Panel(B.sheet([(r"loans", 100, LOAN)], [(r"shares", 40, EQUITY), (r"long-term debt", 60, STAY)]), r"loans funded by money that cannot run (an example)", LOAN),
                B.Panel(B.then(D.bank_building(2.6, color=CB), D.bank_building(2.8, color="#3A4454", sign="?")), r"but the risk may just move to the shadows", HOLD),
                B.Panel(B.bars([(100, r"\$1.00", r"the promise", STAY), (88, r"\$0.88", r"that weekend", RUN)], width=1.8, buff=2.6), r"a coin that promised a dollar", RUN),
            ], tag=tag)
        self.clear_scene()

    def open_(self):
        with self.voiceover(
            "The questions still open. <bookmark mark='a'/> Should deposit insurance cover companies' payroll "
            "accounts in full, since in practice it did? <bookmark mark='b'/> If a run can take hours, must the "
            "lender of last resort be ready at any hour, with collateral already pledged? "
            "<bookmark mark='c'/> How much capital should banks hold, and should the bonds they plan to keep be "
            "counted at market prices? <bookmark mark='d'/> And can stablecoins and tokenized deposits be made safe "
            "without becoming banks, with everything that comes with that?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.bank_building(2.6), label(r"?", font_size=200, color=E.ACCENT), buff=1.0), r"still open", E.ACCENT),
                B.Panel(B.row(D.umbrella(3.2, color=DEPOSIT), D.office_tower(1.7), buff=1.2), r"insure a company's payroll in full?", DEPOSIT),
                B.Panel(B.row(D.bank_building(3.0, color=CB, sign="FED"), B.pic("clock", 2.8), buff=1.4), r"a lender of last resort, open all night?", CB),
                B.Panel(B.row(*[B.sheet([], [(r"", e, EQUITY), (r"", 100 - e, DEPOSIT)], width=1.7)[1] for e in (5, 15, 30)], buff=1.6), r"how much capital, and at what prices?", EQUITY),
                B.Panel(B.row(D.coin(1.1, color=BOND), D.phone(2.8, screen=BOND), buff=1.4), r"stablecoins, safe without being banks?", BOND),
            ])
        self.clear_scene()
