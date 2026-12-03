from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Create(VoiceoverScene):
    def construct(self):
        card(self, 3, "Where deposits come from", "When a bank lends, whose money is it lending?",
             "Chapter three. Where deposits come from. The last chapter called deposits a bank's raw material. For one bank "
             "that is true. For the banking system as a whole, it runs the other way round.", lit=("make", "unit"))
        self.stories()
        self.books()
        self.payment()
        self.destroy()
        self.money()
        self.limits()
        self.lesson()

    def stories(self):
        old = flow(["savers deposit", "the bank holds it", "the bank lends it"], colors=[DEP, GREY_A, LOAN], width=10.4, y=0.9, size=17)
        new = flow(["the bank lends", "a deposit appears", "the borrower spends it"], colors=[LOAN, DEP, CASH], width=10.4, y=-1.4,
                   size=17)
        la = tx("the story in many textbooks", 16, GREY_B).next_to(old, UP, buff=0.3)
        lb = tx("what happens in the books", 16, GREY_B).next_to(new, UP, buff=0.3)
        src = source("Michael McLeay, Amar Radia and Ryland Thomas, 'Money creation in the modern economy', Bank of England "
                     "Quarterly Bulletin 2014 Q1", size=12)
        beat(self,
             "The story many of us were taught goes like this. <bookmark mark='a'/> Savers bring their money to a bank, the bank "
             "keeps a little in the vault and lends out the rest. <bookmark mark='b'/> In 2014 three economists at the Bank of "
             "England wrote down what actually happens, and it runs the other way. Whenever a bank makes a loan, it "
             "simultaneously creates a matching deposit in the borrower's account, and with it new money. The lending comes "
             "first. The deposit is its shadow.",
             base=[src], steps=[VGroup(la, old), VGroup(lb, new)])

    def books(self):
        X = R["create"]["example"]
        a = t_account("A bank", -3.2)
        b = t_account("Another bank", 3.3, color=GREY_B)
        hd = head("A loan, in the books")
        loan = entry(a, "own", 0, f"loan to a builder  +${X:,.0f}", LOAN)
        dep = entry(a, "owe", 0, f"builder's deposit  +${X:,.0f}", DEP)
        tag = estimate_tag("a worked example; the amount is illustrative", size=12)
        beat(self,
             f"Follow one loan through the books. A builder asks a bank for {X:,.0f} dollars to put up a house. <bookmark mark='a'/> "
             "When the bank says yes, the loan goes on the left of its balance sheet, among the things it owns: the builder's "
             "promise to pay it back, with interest. <bookmark mark='b'/> And the bank pays the builder by typing the same "
             "amount into the builder's account, on the right, among the things it owes. Nobody's savings were touched. Both "
             "sides of the balance sheet grew at once, and the builder now holds money that did not exist a minute before.",
             base=[hd, a, b, tag], steps=[loan, dep])
        self.keep = (a, b, hd, tag, loan, dep)

    def payment(self):
        X = R["create"]["example"]
        a = t_account("A bank", -3.2)
        b = t_account("Another bank", 3.3, color=GREY_B)
        hd = head("Spending it moves the deposit, and the reserves with it")
        loan = entry(a, "own", 0, f"loan to a builder  +${X:,.0f}", LOAN)
        gone = VGroup(entry(a, "owe", 0, f"builder's deposit  +${X:,.0f}", DEP).set_opacity(0.25),
                      entry(a, "own", 1, f"reserves  -${X:,.0f}", LOSS))
        arrive = VGroup(entry(b, "owe", 0, f"merchant's deposit  +${X:,.0f}", DEP), entry(b, "own", 0, f"reserves  +${X:,.0f}", CASH))
        arr = Arrow([-0.3, -1.95, 0], [2.0, -1.95, 0], buff=0, color=CASH, stroke_width=5)
        al = tx("the builder pays a timber merchant", 15, CASH, bold=True).next_to(arr, DOWN, buff=0.12)
        tag = estimate_tag("a worked example; the amount is illustrative", size=12)
        beat(self,
             "Now the builder spends the money. <bookmark mark='a'/> He pays a timber merchant who banks somewhere else. "
             "<bookmark mark='b'/> The deposit leaves the first bank and turns up at the merchant's bank. <bookmark mark='c'/> And "
             "to settle the payment, the first bank hands over the same amount of its reserves: the money banks keep in their own "
             "accounts at the central bank, which is the only thing they accept from each other. That is why a single bank still "
             "competes for deposits. Not to lend them out, but because deposits that stay are reserves it does not have to find "
             "when its borrowers spend.",
             base=[hd, a, b, loan, tag], steps=[VGroup(arr, al), arrive[0], VGroup(gone, arrive[1])])

    def destroy(self):
        q = quote(["'Just as taking out a new loan creates money,",
                   "the repayment of bank loans destroys money.'"],
                  "McLeay, Radia and Thomas, Bank of England Quarterly Bulletin, 2014", size=22).move_to([0, 0.9, 0])
        house = draw.house(1.4).move_to([-3.4, -1.9, 0])
        key = draw.house_key(0.9).move_to([-1.9, -1.9, 0])
        note = tx("a loan repaid: the loan and the deposit vanish together", 18, GREY_A).move_to([2.2, -1.9, 0])
        beat(self,
             "The film runs backwards too. <bookmark mark='a'/> When the house is sold and the builder repays the loan, the "
             "money leaves his account and the loan leaves the bank's books, and both are simply gone. "
             "<bookmark mark='b'/> In the paper's words: just as taking out a new loan creates money, the repayment of bank loans "
             "destroys it. So the amount of money in an economy rises and falls with how much banks lend.",
             base=[q], steps=[VGroup(house, key), note])

    def money(self):
        X = R["create"]
        dep = {k: v for k, v in X["dep"].items()}
        cur = {k: v for k, v in X["cur"].items()}
        ch = line_chart({"deposits at commercial banks": (dep, DEP), "notes and coins in circulation": (cur, CASH)}, x=(1973, 2027),
                        y=(0, 21), xticks=[1975, 1985, 1995, 2005, 2015, 2025], yticks=[0, 5, 10, 15, 20],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}tn", ylabel="United States, $ trillion",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        src = source("Federal Reserve H.8 (deposits, all commercial banks) and currency in circulation, via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "That is why most money is bank deposits. <bookmark mark='a'/> Americans and the world hold about "
             f"{X['cur_last']:.1f} trillion dollars of American notes and coins. <bookmark mark='b'/> Deposits at American "
             f"commercial banks come to about {X['dep_last']:.0f} trillion, roughly {X['ratio']:.0f} times as much. Nearly all "
             "the money you will spend this year began as a loan that some bank decided to make.",
             base=[ch.frame, src], steps=[VGroup(L["notes and coins in circulation"], Lb["notes and coins in circulation"]),
                                          VGroup(L["deposits at commercial banks"], Lb["deposits at commercial banks"])])

    def limits(self):
        X = R["create"]
        lines = [("a borrower the bank expects to repay", LOAN),
                 ("owners' capital to absorb the loans that are not repaid", EQUITY),
                 ("reserves to settle the payments, at the central bank's price", CASH),
                 ("the central bank's interest rate, the price of it all", RATE)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.2, 0])
        src = source("Federal Reserve, Reserve Requirements (ratios at zero since 26 March 2020)", size=12)
        beat(self,
             "If a bank can type money into existence, what stops it? Not a fixed ratio of reserves: America's reserve "
             f"requirement has been {X['reserve_req']:.0f} per cent since March 2020. The limits are commercial. "
             "<bookmark mark='a'/> It needs a borrower it expects to be repaid by. <bookmark mark='b'/> It needs capital, its "
             "owners' money, to absorb the loans that go bad, and regulators set the minimum. <bookmark mark='c'/> It needs "
             "reserves to settle its customers' payments, and it pays for them. <bookmark mark='d'/> And the central bank's "
             "interest rate sets the price of all of it, which is how a central bank steers the amount of lending without "
             "counting a single loan.",
             base=[head("What limits a bank's lending"), src], steps=list(g))

    def lesson(self):
        lines = [("a loan creates a deposit; a repayment destroys one", LOAN),
                 ("so most money is deposits that banks created by lending", DEP),
                 ("spending moves deposits and reserves between banks", CASH),
                 ("borrowers, capital and the central bank's rate set the limit", RATE)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "The idea to carry into the rest of the film: <bookmark mark='a'/> a bank does not wait for savings before it lends. "
             "Its loan creates the deposit, and a repayment destroys it. <bookmark mark='b'/> Most of the money in an economy "
             "is deposits that banks created this way. <bookmark mark='c'/> Spending moves those deposits from bank to bank, and "
             "reserves follow. <bookmark mark='d'/> What holds it all in check is whether borrowers repay, how much capital "
             "stands behind the loans, and the price the central bank sets.",
             base=[head("Where deposits come from")], steps=list(g))
