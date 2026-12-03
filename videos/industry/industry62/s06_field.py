from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403


def mf(m: str) -> float:
    return int(m[:4]) + (int(m[5:7]) - 1) / 12


class Field(VoiceoverScene):
    def construct(self):
        card(self, 5, "Primary research and alternative data", "What can you learn that nobody has filed?",
             "Chapter five. Primary research and alternative data. What can you learn that nobody has filed?",
             lit=("make", "moat"))
        self.scuttlebutt()
        self.checks()
        self.alt()
        self.postings()
        self.blind()
        self.lesson_()

    def scuttlebutt(self):
        ppl = VGroup(*[draw.person(1.0, c) for c in (CORE, NEW, LIVE, CASH, OLD)]).arrange(RIGHT, buff=1.35).move_to([0, 0.6, 0])
        labs = VGroup(*[tx(t, 15, c, bold=True) for t, c in (("customers", CORE), ("suppliers", NEW), ("competitors", LIVE),
                                                              ("former employees", CASH), ("trade associations", OLD))])
        for p_, l_ in zip(ppl, labs):
            l_.next_to(p_, DOWN, buff=0.25)
        q = tx("'scuttlebutt': Philip Fisher, Common Stocks and Uncommon Profits (1958)", 17, NEW).move_to([0, -1.9, 0])
        tag = estimate_tag("this series' summary of Fisher (1958)", size=12)
        beat(self,
             "<bookmark mark='a'/> The oldest method needs no data at all. In 1958 the investor Philip Fisher called it "
             "scuttlebutt, the sailors' word for gossip: before buying a company's shares, ask the people around it. "
             "<bookmark mark='b'/> Its customers know whether the product is better. Its suppliers know whether orders are "
             "rising. Its competitors know where it is strong, and they will say so, grudgingly. Former employees know how "
             "it is run. <bookmark mark='c'/> Fisher's point was that the picture forms from many small answers, none of "
             "them secret.",
             base=[tag], steps=[VGroup(ppl[:2], labs[:2]), VGroup(ppl[2:], labs[2:]), q])

    def checks(self):
        rows = [["method", "what it finds", "what it misses"],
                ["a channel check", "distributors' orders and stock", "the company's own plans"],
                ["a store visit", "crowds, shelves, prices, staff", "every other store"],
                ["a trade show", "new products, rivals' claims", "which ones will sell"],
                ["a site visit", "the plant, and its managers", "what they chose not to show"],
                ["a call with an expert", "how the industry really works", "the line the law draws (chapter six)"]]
        t = ctable(rows, col_x=[-6.2, -2.6, 1.6], top=2.0, row_h=0.68, size=17, colors=[NEW, LIVE, DEAD])
        tag = estimate_tag("this series' summary", size=12)
        beat(self,
             "<bookmark mark='a'/> Professionals have formalized it. <bookmark mark='b'/> A channel check calls the "
             "distributors and dealers that sell a company's products, to hear whether orders are up and stock is piling "
             "up. A store visit counts the cars in the car park and reads the price tags. <bookmark mark='c'/> A trade show "
             "shows next year's products and the rivals' boasts. A site visit shows the plant and the managers who run it. "
             "And a paid call with an expert, often arranged by a firm that does nothing else, explains how the industry "
             "really works, up to a line the law draws, which is chapter six.",
             base=[tag, t[0]], steps=[VGroup(), VGroup(*t[1:3]), VGroup(*t[3:])])

    def alt(self):
        sat = draw.satellite(1.6).move_to([-5.0, 1.4, 0])
        card_ = draw.pay_card(1.4).move_to([-1.7, 1.4, 0])
        ph = draw.phone(0.8).move_to([1.4, 1.4, 0])
        ship = draw.ship(2.2, 8).move_to([4.6, 1.2, 0])
        rows = VGroup(*[tx(t, 16, c) for t, c in (
            ("satellites: cars in car parks, oil in tanks, crops in fields", OLD),
            ("card receipts: what shoppers spent, and where", NEW),
            ("app usage and web traffic: who is using what", CORE),
            ("job postings: who is hiring, and for what", LIVE),
            ("shipping records: what crossed the border, for whom", CASH))]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([0, -1.5, 0])
        tag = estimate_tag("this series' summary of the main kinds of alternative data", size=12)
        beat(self,
             "<bookmark mark='a'/> Since the 2010s a whole industry sells the same kind of knowledge as data, called "
             "alternative data because it is not in the filings. Satellite pictures count cars in car parks and oil in "
             "tanks. <bookmark mark='b'/> Panels of card receipts show what shoppers spent, and where. <bookmark mark='c'/> "
             "App and web traffic show who is using what. <bookmark mark='d'/> Job postings show who is hiring, and "
             "shipping records what crossed a border, and for whom. Each sees one slice of a business, earlier than the "
             "company reports it.",
             base=[tag], steps=[VGroup(sat, rows[0]), VGroup(card_, rows[1]), VGroup(ph, rows[2]), VGroup(ship, rows[3:])])

    def postings(self):
        A = R["alt"]
        ser = {"Indeed's job postings": ({mf(m): v for m, v in A["indeed"].items()}, LIVE),
               "official job openings (JOLTS)": ({mf(m): v for m, v in A["jolts"].items()}, CORE)}
        ch = line_chart(ser, x=(2020, 2027), y=(40, 180), xticks=[2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027],
                        yticks=[40, 80, 120, 160], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}",
                        ylabel="February 2020 = 100", width=8.2, height=4.2, center=(-1.2, -0.4),
                        nudge={"Indeed's job postings": -0.2, "official job openings (JOLTS)": 0.2})
        src = source("Indeed Hiring Lab and US Bureau of Labor Statistics (JOLTS), both via FRED", size=12)
        beat(self,
             "<bookmark mark='a'/> One alternative series can be laid against its official twin. This is the number of job "
             "postings on Indeed, the job site, published daily, against the government's count of job openings, the JOLTS "
             "survey, published monthly and more than a month late. Both are set to a hundred in February 2020. "
             "<bookmark mark='b'/> They moved together through the pandemic, the hiring boom of 2022 and the cooling since: "
             f"the correlation is {A['corr']:.2f}. The alternative series got there first. That is what the data vendors "
             "sell: not a different answer, the same answer sooner.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["official job openings (JOLTS)"], ch.labels["official job openings (JOLTS)"]),
                                          VGroup(ch.lines["Indeed's job postings"], ch.labels["Indeed's job postings"])])

    def blind(self):
        lines = [("it sees one slice: shoppers, cars, postings", OLD),
                 ("its panel is not the population, and drifts", CASH),
                 ("everyone can buy it, so its edge decays", DEAD),
                 ("and it cannot see what chapter one's filings saw", CORE)]
        lines_beat(self,
                   "<bookmark mark='a'/> Its limits are the analyst's to know. It sees one slice: card panels miss cash and "
                   "contractors' accounts; car parks miss the website. <bookmark mark='b'/> Its panel is not the population, "
                   "and the panel itself changes. <bookmark mark='c'/> Anyone can buy it, so whatever edge it gives fades as "
                   "more funds do. <bookmark mark='d'/> And it cannot see what chapter one's filings saw: no satellite counts "
                   "a fifty-third week, or a distributor bought in June.",
                   lines, "this series' reading")

    def lesson_(self):
        lesson(self, "Primary research and alternative data",
               [("ask the people around a company: Fisher's scuttlebutt", NEW),
                ("channel checks, visits, shows and experts formalize it", LIVE),
                ("alternative data sells the same answer sooner", CORE),
                ("each source sees a slice; the filings see the rest", OLD)],
               "So: <bookmark mark='a'/> the oldest research is asking the people around a company. "
               "<bookmark mark='b'/> Channel checks, store and site visits, trade shows and expert calls formalize it. "
               "<bookmark mark='c'/> Alternative data sells the same answers sooner, as numbers. <bookmark mark='d'/> And "
               "each source sees a slice; the analyst's work is to join them to the filings.")
