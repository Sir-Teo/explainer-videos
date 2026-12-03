from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Books(VoiceoverScene):
    def construct(self):
        card(self, 2, "An insurer's books", "What does an insurer earn on a premium dollar?",
             "Chapter two. An insurer's books: premiums in, claims out, and a thin layer in between.", lit=("dollar", "make"))
        self.dollar()
        self.ratios()
        self.floor()
        self.overhead()
        self.squeeze()
        self.lesson()

    def dollar(self):
        B = R["books"]
        c = stat_cards([(bn(B["premiums"]), "UnitedHealth's premiums, 2025", PLAN),
                        (bn(B["claims"]), "medical costs paid", OUT),
                        (f"{B['mcr']}%", "the medical care ratio", OUT)], y=0.9, size=40, span=12.4)
        c2 = stat_cards([(bn(B["rev"]), "all revenue, including Optum's", MARKET),
                         (bn(B["ops"]), "earnings from operations", IN),
                         (f"{B['margin']:.1f}%", "of revenue", IN)], y=-1.3, size=36, span=12.4)
        src = source("UnitedHealth Group, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The largest American insurer is UnitedHealth. In 2025 it collected {B['premiums']:.0f} "
             "billion dollars of premiums <bookmark mark='b'/> and paid out most of it as medical costs: <bookmark mark='c'/> "
             f"{B['mcr']} cents of every premium dollar, a figure the industry calls the medical care ratio, or the loss "
             "ratio. <bookmark mark='d'/> Add its other businesses, which we meet in chapter eight, <bookmark mark='e'/> take "
             f"away all its costs, <bookmark mark='f'/> and it kept {B['margin']:.1f} cents on each dollar of revenue. An "
             "insurer is a very large business with a very thin margin: a pipe through which hundreds of billions of dollars "
             "flow on their way to doctors and hospitals.",
             base=[src], steps=list(c) + list(c2))

    def ratios(self):
        B = R["books"]
        cols = {"UnitedHealth": PLAN, "Elevance": PATIENT, "CVS (Aetna)": OUT, "Humana": PBM}
        ser = {k: ({float(y): v for y, v in d.items()}, cols[k]) for k, d in B["lines"].items()}
        ch = line_chart(ser, x=(2017, 2025), y=(76, 96), xticks=[2017, 2019, 2021, 2023, 2025], yticks=[76, 80, 84, 88, 92, 96],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="medical costs over premiums", width=8.2, height=4.1,
                        center=(-1.4, -0.45), nudge={"Humana": -0.12, "Elevance": 0.12, "UnitedHealth": -0.05})
        L, Lb = ch.lines, ch.labels
        src = source("Forms 10-K via SEC company facts (claims and premiums as tagged); this series' ratios", size=12)
        beat(self,
             "<bookmark mark='a'/> That ratio is the number every insurer watches, and investors watch it with them. "
             "<bookmark mark='b'/> For years it sat in the eighties. <bookmark mark='c'/> Then, as the companies' filings put "
             "it, the use and cost of care rose faster than the premiums they had set a year ahead. <bookmark mark='d'/> "
             f"UnitedHealth's climbed from {B['mcr23']} to {B['mcr']} per cent in two years, and Aetna's passed 93, leaving "
             "about seven cents of each premium dollar for everything else.",
             base=[ch.frame, src], steps=[VGroup(L[k], Lb[k]) for k in ("Elevance", "Humana", "UnitedHealth", "CVS (Aetna)")])

    def floor(self):
        B = R["books"]
        F = B["floors"]
        bars = VGroup()
        for i, (name, fl) in enumerate((("individual and small group", F["small"]), ("large group", F["large"]), ("Medicare Advantage", F["ma"]))):
            x = -4.2 + i * 4.2
            col_bg = Rectangle(width=1.6, height=4.0, stroke_color=GREY_B, stroke_width=1.5, fill_opacity=0).move_to([x, -0.4, 0])
            care = Rectangle(width=1.6, height=4.0 * fl / 100, stroke_width=0, fill_color=OUT, fill_opacity=0.85).move_to(
                [x, col_bg.get_bottom()[1] + 2.0 * fl / 100, 0])
            t1 = tx(f"at least {fl}% on care", 16, WHITE, bold=True).move_to(care.get_center())
            t2 = tx(f"at most {100 - fl}% for everything else", 14, PLAN, bold=True).next_to(col_bg, UP, buff=0.12)
            nm = tx(name, 15, WHITE, bold=True).next_to(col_bg, DOWN, buff=0.15)
            bars.add(VGroup(col_bg, care, t1, t2, nm))
        src = source("45 CFR 158.210 and 42 CFR 422.2410 (the medical loss ratio rules)", size=12)
        beat(self,
             "<bookmark mark='a'/> And the law puts a floor under it. Since the Affordable Care Act, an insurer selling to "
             f"individuals and small employers must spend at least {F['small']} per cent of premiums on care, "
             f"<bookmark mark='b'/> {F['large']} per cent for large employers, <bookmark mark='c'/> and the same in Medicare "
             "Advantage, the private plans Medicare pays for, or pay back the difference to its customers. Administration, "
             "sales and profit must all fit in what is left. Notice the curious incentive. A cap on the share of premiums an "
             "insurer keeps is not a cap on the dollars it keeps: to earn more dollars, it can let the claims, and so the "
             "premiums, grow.",
             base=[src], steps=list(bars))

    def overhead(self):
        B = R["books"]
        ser = {"non-medical spending, share of premiums": ({float(y): v for y, v in B["phi_nonmed"].items() if y >= 1970}, PLAN)}
        ch = line_chart(ser, x=(1970, 2024), y=(0, 16), xticks=[1970, 1980, 1990, 2000, 2010, 2020], yticks=[0, 4, 8, 12, 16],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="private health insurance", width=8.2, height=3.8,
                        center=(-1.4, -0.6))
        L, Lb = ch.lines, ch.labels
        c = stat_cards([(tn(B["phi_total"] / 1000, 2), "private insurance premiums, 2024", PLAN), (bn(B["phi_benefits"], 0), "paid out as benefits", OUT),
                        (bn(B["phi_admin"], 0), "administration and profit", MARKET)], y=2.6, size=28, span=12.4)
        src = source("CMS, National Health Expenditure Accounts, Table 20; this series' ratio", size=12)
        beat(self,
             "<bookmark mark='a'/> Across all of America's private insurance, the national health accounts, the government's "
             f"own tally of health spending, put 2024's premiums at {B['phi_total'] / 1000:.2f} trillion dollars, of which "
             f"{B['phi_admin']:.0f} billion went to administration and profit. <bookmark mark='b'/> That share has stayed "
             f"between about {min(v for y, v in B['phi_nonmed'].items() if y >= 1970):.0f} and "
             f"{max(v for y, v in B['phi_nonmed'].items() if y >= 1970):.0f} per cent for fifty years. Through computerised "
             "claims, the rise of managed care and the loss-ratio rule, the slice for running the system has hardly moved.",
             base=[ch.frame, src], steps=[c, VGroup(L["non-medical spending, share of premiums"], Lb["non-medical spending, share of premiums"])])

    def squeeze(self):
        B = R["books"]
        O = B["others"]
        items = [("Elevance", O["elv23"], O["elv"]), ("Centene (2024 to 2025)", O["cnc24"], O["cnc"]),
                 ("Molina (2024 to 2025)", O["moh24"], O["moh"]), ("Cigna's health plans", O["ci23"], O["ci"]),
                 ("UnitedHealth", B["mcr23"], B["mcr"])]
        d = recolor(dumbbell(items, x=(78, 94), center=(1.4, -0.3), width=7.4, height=3.8, xticks=[78, 82, 86, 90, 94],
                             xfmt=lambda v: f"{v:.0f}%"), [OUT] * len(items))
        hd = tx("Medical costs over premiums, 2023 to 2025 unless shown", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Forms 10-K for 2025 of Elevance, Centene, Molina, Cigna and UnitedHealth", size=12)
        u = R["books"]
        beat(self,
             "<bookmark mark='a'/> Then 2025 squeezed them all. <bookmark mark='b'/> Elevance, Centene, Molina and Cigna's "
             "health plans all paid out more of each premium dollar. A point of that ratio sounds small, but on "
             f"UnitedHealth's premiums one point is {u['premiums'] / 100:.1f} billion dollars. Its operating earnings fell "
             f"from {u['ops24']:.0f} billion the year before to {u['ops']:.0f} billion.",
             base=[d.frame, hd, src], steps=[d.rows[:2], d.rows[2:]])

    def lesson(self):
        lines = [("an insurer pays out 80 to 90 cents of each premium dollar", OUT),
                 ("the law sets a floor under that share", PLAN),
                 ("margins are a few cents, on a very large base", IN),
                 ("so a small error in forecasting costs is a large loss", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> An insurer pays out eighty to ninety cents of each premium dollar. <bookmark mark='b'/> "
             "The law sets a floor under that share. <bookmark mark='c'/> Its margin is a few cents, on a very large base, "
             "<bookmark mark='d'/> and because premiums are set a year ahead, a small error in forecasting costs becomes a "
             "large loss.",
             base=[head("An insurer's books"), tag], steps=list(g))
