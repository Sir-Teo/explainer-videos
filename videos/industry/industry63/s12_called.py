from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "What did diligence miss in deals that failed?",
             "Chapter ten. Called it? What diligence missed, in deals on the public record.", lit=("change",))
        self.offer()
        self.writedown()
        self.court()
        self.cat()
        self.msft()
        self.study()
        self.ours()

    def offer(self):
        H = R["called"]["hp"]
        c = stat_cards([(f"£{H['offer']:.2f}", f"a share, a {H['premium']:.0f}% premium", CASH),
                        (f"${H['consideration']:.1f}bn", "the total paid", CASH),
                        (f"{get('aut63.gm10'):.0f}%", "Autonomy's gross margin, 2010", SELLER),
                        (f"{get('aut63.om10'):.0f}%", "its adjusted operating margin", SELLER)], y=0.6, size=32, span=12.6)
        q = tx("'HP expects the acquisition to be accretive to Non-GAAP earnings per share ... in the first full year'", 16, OLD).move_to([0, -1.6, 0])
        fit(q)
        src = source("HP, offer announcement of 18 August 2011 (Form 8-K); Form 10-K for fiscal 2012", size=12)
        beat(self,
             f"<bookmark mark='a'/> In August 2011 Hewlett-Packard offered £{H['offer']:.2f} a share for Autonomy, a "
             f"British software company: a {H['premium']:.0f} per cent premium to its share price, about "
             f"{H['consideration']:.0f} billion dollars in all. <bookmark mark='b'/> HP's announcement described "
             f"Autonomy's 'consistent track record of double-digit revenue growth, with {get('aut63.gm10'):.0f} per cent "
             f"gross margins and {get('aut63.om10'):.0f} per cent operating margins'. <bookmark mark='c'/> And it expected "
             "the deal to add to its earnings per share in the first full year.",
             base=[src], steps=[VGroup(c[0], c[1]), VGroup(c[2], c[3]), q])

    def writedown(self):
        H = R["called"]["hp"]
        q = quote(["'The majority of this impairment charge is linked to serious accounting",
                   "improprieties, disclosure failures and outright misrepresentations",
                   "at Autonomy Corporation plc that occurred prior to HP's acquisition'"],
                  f"HP, 20 November 2012, announcing an ${H['impairment']:.1f}bn charge", size=22)
        q.move_to([0, 0.4, 0])
        src = source("HP, fourth-quarter fiscal 2012 results (exhibit 99.1 to Form 8-K of 20 November 2012)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Fifteen months later HP wrote down {H['impairment']:.1f} billion dollars of what it had "
             "paid, and said why.",
             base=[src], steps=[q])

    def court(self):
        H = R["called"]["hp"]
        c = stat_cards([(f"${H['hardware']:.0f}m", "of 'pure' hardware resold, usually at a loss, 2009-2011", FOUND),
                        (f"{H['share']:.0f}%", "of Autonomy's reported revenue", FOUND),
                        (f"£{H['quantum']:.0f}m", f"damages, July 2025 (about ${H['sought']:.0f}bn was sought)", CASH)],
                       y=0.5, size=34, span=12.6)
        src = source("ACL Netherlands BV v Lynch [2022] EWHC 1178 (Ch); Hewlett Packard Enterprise, Form 10-K for fiscal 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> In 2022 England's High Court found that HP's claims against two of Autonomy's former "
             "managers had substantially succeeded. Among much else, Autonomy had bought hardware and "
             f"resold it, usually at a loss, about {H['hardware']:.0f} million dollars of it over two and a half years, "
             f"<bookmark mark='b'/> some {H['share']:.0f} per cent of its reported revenue, while presenting itself as a "
             "pure software company. That is how a reseller of hardware could appear to have software's margins. "
             f"<bookmark mark='c'/> In July 2025 the court set the damages at {H['quantum']:.0f} million pounds, against "
             f"about {H['sought']:.0f} billion dollars claimed. The chapter's lesson: revenue by product, and the margin on "
             "each sale, were the checks that mattered.",
             base=[src], steps=list(c))

    def cat(self):
        C = R["called"]
        q = quote(["'discrepancies were identified in November 2012 between the inventory",
                   "recorded in Siwei's accounting records and the company's actual",
                   "physical inventory'"], "Caterpillar, 18 January 2013", size=22)
        q.move_to([0, 0.5, 0])
        note = tx(f"a ${C['cat']:.0f}m write-off, months after buying a listed company with audited accounts", 17, FOUND).move_to([0, -1.7, 0])
        src = source("Caterpillar, press release of 18 January 2013 (exhibit 99.1 to Form 8-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> In 2012 Caterpillar bought ERA Mining Machinery, the Hong Kong-listed owner of Siwei, a "
             "Chinese maker of roof supports for coal mines. Within months, a physical count of the inventory at Siwei "
             "did not match the books, and an investigation found what Caterpillar called deliberate, multi-year, "
             f"coordinated accounting misconduct. <bookmark mark='b'/> It wrote off {C['cat']:.0f} million dollars. "
             "Siwei's accounts had been audited. The count that found the problem was the physical one.",
             base=[src], steps=[q, note])

    def msft(self):
        p, w = R["called"]["msft"]
        c = stat_cards([(f"${p:.1f}bn", "paid for aQuantive, 2007", CASH),
                        (f"${w:.1f}bn", "written off, 2012", FOUND)], y=0.6, size=40, span=8.4)
        q = tx("'the acquisition did not accelerate growth to the degree anticipated'", 18, OLD).move_to([0, -1.4, 0])
        src = source("Microsoft, press release of 2 July 2012 (exhibit 99.1 to Form 8-K)", size=12)
        beat(self,
             f"<bookmark mark='a'/> And no fraud is needed. In 2007 Microsoft paid just over {p:.1f} billion dollars for "
             f"aQuantive, an online advertising company. In 2012 it wrote off {w:.1f} billion of goodwill, almost all of it. "
             "<bookmark mark='b'/> Its explanation: the acquisition 'did not accelerate growth to the degree anticipated'. "
             "The forecast in the price did not come true; this part's chapter two in reverse.",
             base=[src], steps=[c, q])

    def study(self):
        loss, cents, c80 = R["called"]["mss"]
        c = stat_cards([(f"{cents:.0f} cents", "lost per dollar spent on acquisitions, 1998-2001", FOUND),
                        (f"${loss:.0f}bn", "lost by acquirers' shareholders in those four years", FOUND),
                        (f"{c80:.1f} cents", "per dollar in the 1980s", OLD)], y=0.4, size=34, span=12.4)
        src = source("Moeller, Schlingemann and Stulz, Journal of Finance (2005), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> These are not rare. Sara Moeller, Frederik Schlingemann and René Stulz measured how "
             f"buyers' share prices reacted to acquisitions. From 1998 to 2001, acquirers' shareholders lost {cents:.0f} "
             f"cents for every dollar spent, <bookmark mark='b'/> {loss:.0f} billion dollars in all, <bookmark mark='c'/> "
             f"against {c80:.1f} cents a dollar in the 1980s. Most of the loss came from a few large deals by companies "
             "whose own shares were very highly valued: buyers who could pay a great deal, and did.",
             base=[src], steps=list(c))

    def ours(self):
        claim = VGroup(tx("Our call, 2 December 2026", 20, NEW, bold=True),
                       tx("The Home Depot will record no impairment of goodwill in its 10-K for fiscal 2026", 18, WHITE, bold=True),
                       tx("(the year after buying GMS for about $5.5bn; Part 62)", 17, OLD),
                       tx(f"Probability: {get('wk63.call'):.0f}%", 20, NEW, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        claim.move_to([0, 1.3, 0])
        for x in claim:
            fit(x)
        why = VGroup(tx("for: sales grew about 4.5% in 2026, by the company's own guidance; the deals are recent", 16, LIVE),
                     tx("for: goodwill is tested against the value of the whole business it sits in", 16, LIVE),
                     tx("against: building-products distribution is cyclical, and housing is slow", 16, FOUND)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([0, -1.2, 0])
        for x in why:
            fit(x)
        rule = tx("scored on The Home Depot's Form 10-K for fiscal 2026 (expected March 2027)", 15, OLD).move_to([0, -2.9, 0])
        tag = estimate_tag("our call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "<bookmark mark='a'/> Our own forecast ties Part 62 to this one. The Home Depot bought SRS in 2024 and GMS in "
             "2025, and carries what it paid above the value of their assets as goodwill. If either deal disappoints, that "
             "goodwill is where it will show, as a write-down. We say its annual report for fiscal 2026 will record no "
             f"impairment of goodwill, and give that {get('wk63.call'):.0f} per cent. <bookmark mark='b'/> For: sales are growing about four and a half "
             "per cent this year, by the company's own guidance, and goodwill is tested against the value of the whole "
             "business it sits in. Against: building-products distribution is cyclical, and housing has been slow. It is "
             "scored on the 10-K, due in March 2027.",
             base=[tag, rule], steps=[claim, why])
