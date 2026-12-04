from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry42.common import *  # noqa: F403

OFFSET = {"Amazon": UP, "Alphabet": UP, "Microsoft": UP, "Nvidia": UP, "Meta": DOWN, "Micron": DOWN, "Dell": DOWN, "Oracle": DOWN,
          "Broadcom": UP, "Super Micro": DOWN, "AMD": UP, "Vertiv": UP, "Arista": UP, "Marvell": DOWN, "CoreWeave": DOWN,
          "Palantir": UP, "Nebius": DOWN}
FLOOR = -0.18


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 14, "The landscape, November 2026", "Who sells the shovels, who rents them out, and who keeps the most?",
             "Chapter fourteen. The landscape, as of November 2026: chips, equipment, clouds and the companies selling AI "
             "itself, in America and beyond.",
             lit=("moat", "change"))
        self.scatter()
        self.private()
        self.dollars()
        self.world()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([0.0, 3.0], [FLOOR - 0.02, 0.6], x_length=10.0, y_length=4.9,
                           xticks=[lx(1), lx(3), lx(10), lx(30), lx(100), lx(300), lx(1000)], yticks=[-0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5],
                           xfmt=lambda v: f"${10 ** v:g}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="operating income per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest fiscal year (log scale); companies under $1bn of revenue, such as Nebius, left out", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            if c["rev"] < 1.0:
                continue
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.015 * np.sqrt(c["rev"])
            y = max(c["margin"], FLOOR)
            d = Dot(pa.ax.c2p(lx(max(c["rev"], 0.35)), y), radius=min(r, 0.32), color=col, fill_opacity=0.85)
            lab = tx(c["name"], 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.05)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["chips", "kit", "cloud", "neocloud", "apps"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("AI's companies: size against what each kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        zero = DashedLine(pa.ax.c2p(0.0, 0), pa.ax.c2p(3.0, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K and 20-F via SEC company facts (fiscal years as each company keeps them)", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        steps = [groups[k] for k in order if k in groups]
        beat(self,
             "The American listed companies in one picture: size along the bottom, and up the side what each typically "
             "keeps as operating income, the median of its last five years. <bookmark mark='a'/> The chip makers sit high: "
             f"Nvidia keeps about {pc('Nvidia'):.0f} cents of each dollar, Broadcom about {pc('Broadcom'):.0f}. "
             "<bookmark mark='b'/> The makers of servers, switches and cooling are mostly thin, except Arista's networks. "
             "<bookmark mark='c'/> The clouds and platforms are both big and profitable, Microsoft most of all; Amazon looks "
             "thin only because it also runs shops. <bookmark mark='d'/> The new GPU clouds hover near zero. "
             "<bookmark mark='e'/> And one company selling AI software to governments and businesses, Palantir.",
             base=[pa, xl, hd, key, zero, src], steps=steps)

    def private(self):
        c = stat_cards([("not filed", "OpenAI, Anthropic, xAI: private, no public accounts", LAB),
                        ("not broken out", "TSMC's AI sales: it reports its whole foundry business", CHIP)], y=0.4, size=40, span=11)
        note = tx("what this film knows of the labs comes from their partners' filings", 17, GREY_B).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("this series' note on its sources", size=12)
        beat(self,
             "<bookmark mark='a'/> The two companies at the centre of the story, OpenAI and Anthropic, are private and publish "
             "no accounts, nor does Elon Musk's xAI. <bookmark mark='b'/> TSMC, the foundry Nvidia names first among those that "
             "make its wafers, reports its foundry business as a whole, so its AI sales cannot be separated. <bookmark mark='c'/> So everything this film says about the labs comes from what "
             "Microsoft and Amazon disclose about them.",
             base=[tag], steps=[c[0], c[1], note])

    def dollars(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["Microsoft", "Alphabet", "Nvidia", "Meta", "Amazon", "Broadcom", "Micron", "Oracle", "Dell", "Arista", "AMD", "CoreWeave"]
        items = []
        for n in names:
            if n not in C:
                continue
            v = C[n]["rev"] * C[n]["margin"]
            items.append((n, v, GROUP_COL[C[n]["group"]], f"{'-' if v < 0 else ''}${abs(v):.0f}bn"))
        rows = hbars(items, max_value=160, x0=-0.2, top=2.5, row=0.46, length=5.4, size=14, bar_h=0.3)
        hd = tx("Revenue times its five-year median margin, $bn: a typical year's operating income", 19, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K via SEC company facts; this series' calculation", size=12)
        beat(self,
             "Count it in dollars. <bookmark mark='a'/> The platforms earn the most, on everything they do, not only AI: "
             "Microsoft and Alphabet more than a hundred billion dollars in a typical year. <bookmark mark='b'/> Nvidia, on its "
             "five-year median margin, already in their company, and on its latest year's margin far above. "
             "<bookmark mark='c'/> Then the rest of the chain, in tens of billions and less.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:2]), VGroup(*rows[2:3]), VGroup(*rows[3:])])

    def world(self):
        W = R["regions"]["world"]
        Rg = R["regions"]
        col = {"China": RIVAL, "Europe": CLOUD, "Korea": MEM, "India": APP}
        rows = [["", "company", "what it sells", "revenue", "operating margin"]]
        cols = [None]
        for w in W:
            rows.append([w["region"], w["name"], w["what"], f"${w['rev']:.0f}bn", f"{100 * w['margin']:.0f}%"])
            c_ = col[w["region"]]
            cols.append([c_, WHITE, GREY_A, c_, PROFIT if w["margin"] > 0 else LOSS])
        t = table(rows, col_x=[-6.6, -5.2, -1.9, 2.6, 4.6], top=2.35, row_h=0.5, size=15, colors=cols)
        by = {}
        for i, w in enumerate(W):
            by.setdefault(w["region"], VGroup()).add(t[i + 1])
        jp = tx("Japan: mostly upstream, in the machines and materials that make chips (Part 15)", 15, GREY_B).to_edge(DOWN, buff=0.75)
        hd = tx("Beyond America: latest fiscal year, in dollars at the year's average exchange rate", 19, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 20-F of Alibaba, Baidu, ASML, SAP and Infosys; Tencent, Samsung and SK hynix annual results; "
                     "Federal Reserve H.10 rates", size=12)
        beat(self,
             "Beyond America, the other regions sit in different layers of the stack. <bookmark mark='a'/> China has a whole "
             "stack of its own. Alibaba, a shopkeeper that is also, by the research firm IDC's count, China's largest public "
             f"cloud, grew its cloud sales by a third last year, and its capital spending has risen about {Rg['ba_capex_x']:.0f}-fold in two years. Tencent, in games and "
             "messaging, is the most profitable of the three; Baidu, the search company, wrote down assets and made a "
             "loss. <bookmark mark='b'/> Europe sells tools. ASML, the Dutch maker of the machines that print patterns on "
             "chips, keeps about a third of its sales as operating profit; SAP sells business software with AI inside. "
             "<bookmark mark='c'/> Korea makes the memory. SK hynix kept nearly half of its sales as operating profit last "
             "year; Samsung, more than three times its size, kept far less. <bookmark mark='d'/> India sells people: Infosys "
             "employs more than three hundred thousand, and the state is paying for shared computing. "
             "<bookmark mark='e'/> And Japan's companies enter mostly upstream, in the machines and materials for making "
             "chips, which Part 15 covers.",
             base=[hd, src, t[0]], steps=[by["China"], by["Europe"], by["Korea"], by["India"], jp])

    def map(self):
        cols = [("Chips", CHIP, ["Nvidia", "AMD", "Broadcom", "TSMC", "Micron", "SK hynix, Samsung", "Huawei"]),
                ("Equipment", "#9FE0D0", ["ASML", "Dell", "Super Micro", "Arista", "Vertiv"]),
                ("Clouds", CLOUD, ["Microsoft", "Amazon", "Google", "Oracle", "CoreWeave", "Nebius"]),
                ("Labs", LAB, ["OpenAI", "Anthropic", "Google DeepMind", "Meta", "xAI", "Mistral"]),
                ("China", RIVAL, ["DeepSeek", "Alibaba", "Tencent", "Baidu", "ByteDance"]),
                ("Applications", APP, ["Palantir", "SAP", "Infosys", "the software makers", "of Part 36"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.3, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: TSMC, Huawei, Nebius, OpenAI, Anthropic, xAI, Mistral and "
                  "ByteDance", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Put the whole business on one page. <bookmark mark='a'/> The chips, designed mostly in America, made in "
             "Taiwan, with memory from Korea and America, and Huawei designing China's own. <bookmark mark='b'/> The "
             "equipment that makes and houses them. <bookmark mark='c'/> The clouds that rent them out, the old giants and "
             "the newcomers. <bookmark mark='d'/> The handful of labs that spend the most. <bookmark mark='e'/> China's own "
             "labs and platforms, which publish many of their models openly. <bookmark mark='f'/> And the applications at the "
             "top, where the money is supposed to come from.",
             base=[head("The map of the business"), note], steps=list(gr))
