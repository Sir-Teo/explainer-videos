from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Partners(VoiceoverScene):
    def construct(self):
        card(self, 5, "Why partnerships", "Why are most of these firms owned by the people who work in them?",
             "Chapter five. Why partnerships: who owns a professional firm, who decides, and why so few are listed on a stock "
             "exchange.", lit=("moat",))
        self.assets()
        self.votes()
        self.networks()
        self.swing()
        self.listed()
        self.lesson()

    def assets(self):
        cases = VGroup(*[draw.briefcase(0.9) for _ in range(5)]).arrange(RIGHT, buff=0.35).move_to([0, 1.1, 0])
        door = Rectangle(width=1.0, height=1.8, stroke_color=GREY_B, stroke_width=3, fill_opacity=0).move_to([5.2, 1.0, 0])
        lines = VGroup(tx("the clients trust a person, not a building", 19, CLIENT, bold=True),
                       tx("the knowledge is in people's heads", 19, ASSOC, bold=True),
                       tx("so the people who could walk out own the firm", 19, PARTNER, bold=True)).arrange(DOWN, aligned_edge=LEFT,
                                                                                                          buff=0.3).move_to([0, -1.4, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> A professional firm's assets go home every evening. <bookmark mark='b'/> Its clients trust a "
             "person, and follow that person if they move. <bookmark mark='c'/> Its know-how is in people's heads. "
             "<bookmark mark='d'/> So, in this series' reading, it makes sense for the people who could walk out to own the firm: "
             "a partnership ties the best of them to it with a share of the profit and a vote.",
             base=[tag], steps=[VGroup(cases, door), lines[0], lines[1], lines[2]])

    def votes(self):
        q = quote(["Each partner has a single vote, although on certain matters (such as the arrangements for remuneration of",
                   "equity partners) only equity partners are entitled to vote."], who="Clifford Chance LLP, report to the members, 2025",
                  size=18, width=11.5).move_to([0, 1.2, 0])
        pts = VGroup(tx("partners elect the managing partner and the senior partner", 18, PARTNER),
                     tx("partners vote on admitting new partners, mergers and the partnership agreement", 18, ASSOC),
                     tx("an elected Partnership Council reviews the leadership", 18, TRAINEE)).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([0, -1.3, 0])
        for m in pts:
            fit(m)
        src = source("Clifford Chance LLP, financial statements for the year ended 30 April 2025, report to the members", size=12)
        beat(self,
             "<bookmark mark='a'/> Clifford Chance's accounts describe how a partnership governs itself. Each partner has one "
             "vote. <bookmark mark='b'/> The partners elect their managing partner and senior partner, <bookmark mark='c'/> vote "
             "on who joins them, on mergers and on changes to their agreement, <bookmark mark='d'/> and elect a council to watch "
             "the leaders. The owners are the workers, and the leaders answer to them.",
             base=[q, src], steps=[VGroup()] + list(pts))

    def networks(self):
        q1 = quote(["KPMG International Limited performs no services for clients nor, concomitantly, generates any client revenue."],
                   who="KPMG International, December 2025", size=18, width=11.5).move_to([0, 1.5, 0])
        q2 = quote(["This news release has been issued by EYGM Limited, a member of the global EY organization that also does",
                    "not provide any services to clients."], who="EY, October 2026", size=18, width=11.5).move_to([0, -0.6, 0])
        note = tx("each country's firm is a separate partnership or company, licensed to use the name", 17, GREY_A).to_edge(DOWN, buff=1.0)
        fit(note)
        src = source("KPMG International and EY, their annual revenue releases; the last line is this series' summary", size=12)
        beat(self,
             "<bookmark mark='a'/> The Big Four accounting firms are not single companies at all. KPMG's own release says its "
             "international entity performs no services for clients. <bookmark mark='b'/> EY's says the same of its own. "
             "<bookmark mark='c'/> Each is a network: in each country a separate firm, owned by its own partners, shares a name, "
             "standards and a brand. Their famous revenue figures are added up, not consolidated.",
             base=[src], steps=[q1, q2, note])

    def swing(self):
        H = R["hook"]
        M24 = get("cc53.members24")
        items = [("revenue", 100 * (H["revenue"] / H["revenue24"] - 1), CLIENT, f"+{100 * (H['revenue'] / H['revenue24'] - 1):.1f}%"),
                 ("profit for the members", 100 * (H["pbt"] / H["pbt24"] - 1), PROFIT, f"+{100 * (H['pbt'] / H['pbt24'] - 1):.1f}%"),
                 ("number of members", 100 * (get('cc53.members') / M24 - 1), PARTNER, f"+{100 * (get('cc53.members') / M24 - 1):.1f}%"),
                 ("profit per member", 100 * (H["pbt"] / get('cc53.members') / (H["pbt24"] / M24) - 1), STOCK,
                  f"+{100 * (H['pbt'] / get('cc53.members') / (H['pbt24'] / M24) - 1):.1f}%")]
        rows = hbars(items, max_value=12, x0=0.6, top=1.6, row=0.85, length=5.0, size=18, bar_h=0.5)
        hd = tx("Clifford Chance, year to April 2025 against a year earlier", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Clifford Chance LLP, financial statements for the years ended 30 April 2025 and 2024; this series' arithmetic",
                     size=12)
        beat(self,
             f"<bookmark mark='a'/> Owners also bear the swings. Clifford Chance's revenue rose "
             f"{100 * (H['revenue'] / H['revenue24'] - 1):.1f} per cent. <bookmark mark='b'/> Profit for the members rose faster, "
             f"{100 * (H['pbt'] / H['pbt24'] - 1):.1f} per cent, because its costs grew more slowly than its fees. <bookmark mark='c'/> But there were more members to share it, <bookmark mark='d'/> so each took "
             f"{100 * (H['pbt'] / get('cc53.members') / (H['pbt24'] / M24) - 1):.1f} per cent more. In a bad year the same arithmetic runs "
             "backwards, and it is the partners' pay, not a shareholder's dividend, that falls.",
             base=[rows.axis, hd, src], steps=list(rows))

    def listed(self):
        C = [c for c in R["landscape"]["companies"] if c["ticker"] in ("ACN", "BAH", "FCN", "J", "ACM", "IT")]
        items = [(c["name"], c["revenue"], GROUP_COL[c["group"]], bn(c["revenue"], 1)) for c in sorted(C, key=lambda c: -c["revenue"])]
        rows = hbars(items, max_value=80, x0=-0.6, top=1.9, row=0.62, length=6.0, size=16, bar_h=0.4)
        hd = tx("Some professional firms that are listed: revenue, latest fiscal year", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx("no Big Four network, and no large law firm, is listed in the United States", 17, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("SEC company facts (Forms 10-K); the last line is this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Some professional firms do sell shares. Accenture is the largest, then engineers like Jacobs "
             "and AECOM, government consultants like Booz Allen, and advisers like Gartner and FTI. <bookmark mark='b'/> But no "
             "Big Four network and no large law firm is listed in America. Auditors must be independent of the companies they "
             "check, and American rules limit who may own a law firm: in this series' reading, rules as much as economics keep "
             "them partnerships.",
             base=[rows.axis, hd, src], steps=[rows, note])

    def lesson(self):
        lines = [("the people who could leave own the firm", PARTNER),
                 ("partners vote, share the profit and bear the swings", PROFIT),
                 ("the Big Four are networks of national partnerships under one name", AUDIT),
                 ("the listed exceptions sell engineering, technology and advice", ASSOC)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> the people who could leave own the firm. <bookmark mark='b'/> Partners vote, share the "
             "profit and take the swings. <bookmark mark='c'/> The Big Four are networks of national partnerships under one name. "
             "<bookmark mark='d'/> And the exceptions that list their shares mostly sell engineering, technology and advice.",
             base=[head("Why partnerships"), tag], steps=list(g))
