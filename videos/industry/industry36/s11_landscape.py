from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry36.common import *  # noqa: F403

OFFSET = {"Microsoft": UP, "Oracle": UP, "SAP": LEFT, "Salesforce": DOWN, "Adobe": UP, "Intuit": DOWN, "ServiceNow": RIGHT,
          "Palo Alto": UP, "Workday": DOWN, "Autodesk": LEFT, "Synopsys": UP, "Atlassian": DOWN, "Cadence": UP, "Twilio": DOWN,
          "Zoom": UP, "CrowdStrike": DOWN, "Snowflake": RIGHT, "Palantir": RIGHT, "Datadog": UP, "Zscaler": RIGHT, "Veeva": UP,
          "DocuSign": RIGHT, "HubSpot": LEFT, "Okta": LEFT, "MongoDB": LEFT, "Tyler": UP, "Cloudflare": DOWN, "Dynatrace": RIGHT,
          "Box": LEFT, "GitLab": LEFT, "Freshworks": RIGHT}
FLOOR = -0.42
UNLABELLED = {"Box", "Tyler", "Dynatrace", "DocuSign", "HubSpot", "Zscaler", "Freshworks", "Zoom", "Autodesk"}


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who sells the software, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: platforms, applications, design tools, developer tools, data "
             "and security, by size and by what they keep.", lit=("moat", "change"))
        self.scatter()
        self.profits()
        self.beyond()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([-0.15, 2.6], [FLOOR - 0.02, 0.5], x_length=10.0, y_length=4.9,
                           xticks=[lx(1), lx(3), lx(10), lx(30), lx(100), lx(300)], yticks=[-0.4, -0.2, 0, 0.2, 0.4],
                           xfmt=lambda v: f"${10 ** v:g}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="operating income per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest fiscal year (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.02 * np.sqrt(c["rev"] / 3)
            y = max(c["margin"], FLOOR)
            d = Dot(pa.ax.c2p(lx(c["rev"]), y), radius=min(r, 0.3), color=col, fill_opacity=0.85)
            lab = tx(c["name"], 11, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.05)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d) if c["name"] in UNLABELLED else VGroup(d, lab))
        order = ["platform", "apps", "design", "dev", "data", "security"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Software: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        zero = DashedLine(pa.ax.c2p(-0.15, 0), pa.ax.c2p(2.6, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K and 20-F via SEC company facts (SAP in euros at the Federal Reserve's annual average rate)", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        beat(self,
             "Here is the whole industry: size along the bottom, and up the side the share of each dollar of revenue a "
             "company kept as operating income, its median over five years. <bookmark mark='a'/> The platforms sit on top: "
             f"Microsoft kept {pc('Microsoft'):.0f} cents of each dollar, Oracle a little under a third. <bookmark mark='b'/> "
             "The big application companies spread out below them, from Adobe, which keeps about a third, down through "
             "Intuit and Salesforce to Workday, near zero. <bookmark mark='c'/> The design-tool makers, Cadence and Synopsys, "
             "whose software chips are designed with, keep between a fifth and a third. <bookmark mark='d'/> The developer "
             "tools. <bookmark mark='e'/> The data companies, many still losing money on this measure, partly because of "
             "the stock they pay their staff. <bookmark mark='f'/> And security, growing fast around the break-even line.",
             base=[pa, xl, hd, key, zero, src],
             steps=[groups["platform"], groups["apps"], groups["design"], groups["dev"], groups["data"], groups["security"]])

    def profits(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["Microsoft", "Oracle", "Adobe", "SAP", "Salesforce", "Intuit", "Cadence", "ServiceNow", "Snowflake"]
        items = []
        for n in names:
            c = C[n]
            v = c["rev"] * c["margin"]
            items.append((n, v, GROUP_COL[c["group"]], f"{'-' if v < 0 else ''}${abs(v):.1f}bn"))
        rows = hbars(items, max_value=150, x0=-0.2, top=2.4, row=0.56, length=6.0, size=15, bar_h=0.33)
        hd = tx("Revenue times its five-year median margin, $bn: a typical year's operating income", 19, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Forms 10-K and 20-F via SEC company facts; revenue times the median margin", size=12)
        beat(self,
             "Count it in dollars. <bookmark mark='a'/> On a typical year's margin, Microsoft earns about "
             f"{items[0][1]:.0f} billion dollars of operating income. <bookmark mark='b'/> Oracle, Adobe, SAP and Salesforce "
             f"between them about {sum(i[1] for i in items[1:5]):.0f} billion. <bookmark mark='c'/> Everyone else is far behind. "
             "Scale pays unusually well in software, because the same code, sold to one more customer, costs almost "
             "nothing more to supply.",
             base=[rows.axis, hd, src], steps=[rows[0], VGroup(*rows[1:5]), VGroup(*rows[5:])])

    def beyond(self):
        B = R["beyond"]
        I = R["infosys"]
        gcol = {"SAP": GROUP_COL["apps"], "Kingdee": GROUP_COL["apps"], "Trend Micro": GROUP_COL["security"], "Infosys": ENG}
        rows = [["", "home", "what it does", "revenue", "profit per $"]]
        cols = [None]
        for b in B:
            c = gcol[b["name"]]
            rows.append([b["name"], b["home"], b["what"], f"${b['rev']:.1f}bn", f"{100 * b['margin']:.1f}c"])
            cols.append([c, GREY_A, GREY_A, c, PROFIT if b["margin"] > 0 else LOSS])
        t = table(rows, col_x=[-6.7, -3.6, -1.6, 3.4, 5.2], top=2.2, row_h=0.7, size=15, colors=cols)
        hd = head("Beyond America: leaders elsewhere, latest fiscal year, in dollars", 20)
        src = source("SAP's Form 20-F via SEC company facts; Kingdee's 2025 results (HKEX); Trend Micro's 2025 results; "
                     "Infosys's Form 20-F for the year to March 2026; converted at H.10 average rates", size=11)
        beat(self,
             "That chart is mostly American, because it is built from filings made to America's securities regulator. "
             "Here are four leaders from elsewhere, each one's latest year turned into dollars, with net profit per dollar "
             "of revenue. <bookmark mark='a'/> Germany's SAP, whose software runs many large companies' accounts, supply "
             "chains and payrolls, keeps about a fifth of each dollar, like its American rivals. <bookmark mark='b'/> China's Kingdee sells accounting and "
             "business software to Chinese firms. Its cloud services now bring in more than four-fifths of its revenue, and in "
             "2025, after a loss the year before, it turned a small profit. <bookmark mark='c'/> Japan's Trend Micro sells security software "
             "and keeps about twelve cents. <bookmark mark='d'/> And India's great software exporters mostly sell people's "
             f"time. Infosys employs about {I['staff'] / 1e3:.0f} thousand people and takes in about "
             f"{I['per'] / 1e3:.0f} thousand dollars a year for each of them; Microsoft takes in about "
             f"{I['ms_per'] / 1e6:.1f} million per employee. A services firm grows by hiring, a product firm by selling the "
             "same code again.",
             base=[t[0], hd, src], steps=[t[1], t[2], t[3], t[4]])

    def map(self):
        cols = [("Platforms", GROUP_COL["platform"], ["Microsoft", "Oracle", "Apple", "Google", "IBM"]),
                ("Applications", GROUP_COL["apps"], ["Salesforce", "SAP", "Adobe", "ServiceNow", "Workday", "Intuit", "Zoho", "Kingdee", "Yonyou"]),
                ("Design and engineering", GROUP_COL["design"], ["Autodesk", "Cadence", "Synopsys", "Dassault Systemes"]),
                ("Developers and data", GROUP_COL["data"], ["Snowflake", "Databricks", "Datadog", "MongoDB", "Atlassian", "GitLab"]),
                ("Security", GROUP_COL["security"], ["Palo Alto", "CrowdStrike", "Zscaler", "Cloudflare", "Okta", "Trend Micro", "Check Point"]),
                ("Services and owners", GA, ["Infosys", "TCS", "Accenture", "Constellation Software", "private equity's portfolios"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.3, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: Apple, Google, IBM, Zoho, Yonyou, Dassault Systemes, Databricks, "
                  "Check Point, TCS, Accenture and Constellation Software", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Put every name on one page. <bookmark mark='a'/> The platforms. <bookmark mark='b'/> The applications, from Salesforce and "
             "Germany's SAP to India's Zoho and China's Kingdee and Yonyou. <bookmark mark='c'/> "
             "The design and engineering tools, with France's Dassault. <bookmark mark='d'/> The developer and data tools, "
             "including Databricks, still private. <bookmark mark='e'/> Security, with Japan's Trend Micro and Israel's "
             "Check Point. <bookmark mark='f'/> And the businesses around the code: India's service firms, Infosys and "
             "TCS, and the buyers of many small software companies, like Canada's Constellation Software and private equity, "
             "which Part 47 takes up.",
             base=[head("The map of the business"), note], steps=list(gr))
