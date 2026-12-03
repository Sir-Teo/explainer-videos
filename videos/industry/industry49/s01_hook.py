from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.origin()
        self.who_pays()
        self.agencies()
        self.tolls()
        self.title()

    def origin(self):
        H = R["hook"]
        bk = draw.book(1.6, color="#6B4E2E").move_to([-4.2, 0.4, 0])
        lab = VGroup(tx("MOODY'S", 15, "#F6C453", bold=True), tx("ANALYSES OF", 10, "#E8EAED"), tx("RAILROAD", 10, "#E8EAED"),
                     tx("INVESTMENTS", 10, "#E8EAED"), tx(str(H["year"]), 12, "#F6C453", bold=True)).arrange(DOWN, buff=0.05).move_to(bk[1].get_center())
        loco = draw.locomotive(2.6).move_to([-0.6, -1.6, 0])
        q = quote(["'In 1909, John Moody published a book that partitioned the majority", "of listed railroad bonds into letter-graded ratings'"],
                  "Bernstein, Frydman and Hilt, The Value of Ratings (2024)", size=17).move_to([2.4, 1.0, 0])
        p = tx(f"list price: about ${H['price']}, more than $350 in today's money", 17, STOCK, bold=True).move_to([2.4, -0.2, 0])
        src = source("Bernstein, Frydman and Hilt (2024), a study of the first bond ratings", size=12)
        get("bfh49.1909")
        beat(self,
             f"<bookmark mark='a'/> In April {H['year']} an analyst named John Moody published an annual book about America's "
             "railways, <bookmark mark='b'/> the dominant issuers of securities in his day. <bookmark mark='c'/> Its novelty, as a study "
             "of it puts it, was a letter grade for most of the railroad bonds that were listed: Aaa, Aa, A and so on down. "
             f"<bookmark mark='d'/> Investors paid about {H['price']} dollars for the book, more than 350 dollars in today's money.",
             base=[src], steps=[VGroup(bk, lab), loco, q, p])

    def who_pays(self):
        left = VGroup(draw.person(1.0, color=CUSTODY), tx("1909: the investor pays", 18, IN, bold=True),
                      tx("buys the book, reads the grade", 14, GREY_A)).arrange(DOWN, buff=0.1).move_to([-3.6, 0.3, 0])
        right = VGroup(draw.bank_building(1.4, color=RATE, sign="ISSUER"), tx("today: the issuer pays", 18, RATE, bold=True),
                       tx("the borrower pays for its own grade", 14, GREY_A)).arrange(DOWN, buff=0.1).move_to([3.6, 0.3, 0])
        arr = Arrow([-1.6, 0.3, 0], [1.6, 0.3, 0], color=GREY_B, stroke_width=4)
        al = tx("from the 1970s", 15, GREY_A).next_to(arr, UP, buff=0.08)
        q = tx("'Rating fees paid by debt issuers account for most of the revenue of MIS.' (Moody's, 2025)", 15, GREY_A).to_edge(DOWN, buff=1.0)
        get("bfh49.investors")
        get("bfh49.issuer")
        get("mo49.issuer")
        src = source("Bernstein, Frydman and Hilt (2024); Moody's, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Moody's early rivals, Poor's, Standard Statistics and Fitch, did the same: the investor bought "
             "the grades. <bookmark mark='b'/> Beginning in the nineteen-seventies the agencies turned the model round. "
             "<bookmark mark='c'/> Today the borrower pays for its own rating, and Moody's says rating fees paid by issuers are most "
             "of its ratings revenue.",
             base=[src], steps=[left, VGroup(arr, al), VGroup(right, q)])

    def agencies(self):
        H = R["hook"]
        c = stat_cards([(bn(H["sp"], 1), "S&P's ratings revenue, 2025", RATE), (bn(H["mis"], 1), "Moody's ratings revenue, 2025", RATE),
                        (f"{H['big3']:.0f}%", "of all ratings outstanding held by three agencies", STOCK)], y=0.5, size=40, span=12.6)
        note = tx(f"operating margins on rating: about {H['sp_margin']:.0f}% at both", 19, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        src = source("S&P Global and Moody's, Forms 10-K for 2025; SEC staff report on NRSROs (2025)", size=12)
        beat(self,
             f"<bookmark mark='a'/> A century later, S&P's rating business took in {H['sp']:.1f} billion dollars in 2025, "
             f"<bookmark mark='b'/> and Moody's {H['mis']:.1f} billion. <bookmark mark='c'/> With Fitch, three agencies hold "
             f"{H['big3']:.0f} per cent of all the ratings outstanding. <bookmark mark='d'/> And each keeps about "
             f"{H['sp_margin']:.0f} cents of every revenue dollar from rating as operating profit.",
             base=[src], steps=list(c) + [note])

    def tolls(self):
        E = R["exchanges"]
        Cu = R["custody"]
        I_ = R["index"]
        rows = VGroup(tx(f"CME: about {100 * E['rpc']:.0f} cents on each of {E['adv']:.0f} million contracts a day", 19, EXCH, bold=True),
                      tx(f"MSCI: a fee on {tn(I_['etf'] / 1000, 2)} of funds that copy its indexes", 19, INDEX, bold=True),
                      tx(f"State Street: about a cent a year on every $100 of the {tn(Cu['stt'], 1)} it holds", 19, CUSTODY, bold=True),
                      tx("FICO: a fee each time a lender pulls a credit score", 19, BUREAU, bold=True)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        src = source("CME Group, MSCI and State Street, Forms 10-K for 2025; FICO, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "Ratings are one toll among many. <bookmark mark='a'/> An exchange takes a few cents on every contract traded. "
             "<bookmark mark='b'/> An index maker takes a sliver of the money in funds that copy its list. <bookmark mark='c'/> A "
             "custodian takes a sliver of the trillions it holds. <bookmark mark='d'/> A score maker takes a fee every time a lender "
             "checks a borrower. None of them lends or invests a dollar of its own.",
             base=[src], steps=list(rows))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part forty-nine: the toll collectors. Who earns a fee every time finance moves, without "
                            "lending or investing a dollar?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
