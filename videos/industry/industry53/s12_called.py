from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "In 2013 two Oxford researchers scored which jobs computers would take. How are they doing?",
             "Chapter ten. Called it? In 2013 Carl Frey and Michael Osborne estimated, for seven hundred and two occupations, "
             "the probability that computers would take them over. We score the professional ones, then make our own call.",
             lit=("change",))
        self.forecast()
        self.probs()
        self.score()
        self.verdict()
        self.ours()
        self.path()
        self.watch()

    def forecast(self):
        C = R["called"]
        q = quote(["According to our estimates around 47 percent of total US employment is in the high risk category. We refer",
                   "to these as jobs at risk - i.e. jobs we expect could be automated relatively soon, perhaps over the next",
                   "decade or two."], who="Frey and Osborne, 'The Future of Employment', 17 September 2013", size=18,
                  width=11.6).move_to([0, 0.5, 0])
        src = source("Frey and Osborne (2013), Oxford Martin School working paper", size=12)
        beat(self,
             "<bookmark mark='a'/> Their paper became one of the most quoted forecasts of the decade. It put "
             f"{C['share']:.0f} per cent of American jobs in a high-risk category: jobs that could be automated relatively soon, "
             "perhaps over the next decade or two.",
             base=[src], steps=[q])

    def probs(self):
        C = R["called"]
        items = [(d["name"], 100 * d["prob"], OUT if d["prob"] > 0.7 else IN, f"{100 * d['prob']:.1f}%") for d in C["rows"]]
        rows = hbars(items, max_value=100, x0=-0.4, top=2.1, row=0.52, length=5.8, size=16, bar_h=0.34)
        hd = tx("Probability of computerisation, Frey and Osborne (2013)", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Frey and Osborne (2013), appendix; red: above 70%, their high-risk category", size=12)
        beat(self,
             "<bookmark mark='a'/> For the professions, their numbers were stark. Tax preparers, ninety-nine per cent. Legal "
             "secretaries and bookkeeping clerks, ninety-eight. Paralegals and accountants, ninety-four. <bookmark mark='b'/> "
             "But management analysts, thirteen per cent; lawyers, three and a half; architects, under two: jobs of judgement and "
             "persuasion, they argued, were safe.",
             base=[rows.axis, hd, src], steps=[rows[:5], rows[5:]])

    def score(self):
        C = R["called"]
        items = [(f"{d['name']} ({100 * d['prob']:.0f}%)", d["change"], OUT if d["prob"] > 0.7 else IN, f"{d['change']:+.0f}%")
                 for d in C["rows"]]
        rows = hbars(items, max_value=60, x0=0.4, top=2.1, row=0.52, length=4.6, size=15, bar_h=0.34)
        hd = tx("Change in employment, May 2013 to May 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx(f"all jobs: {C['all']:+.0f}%", 18, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("BLS, Occupational Employment and Wage Statistics, May 2013 and May 2025; this series' arithmetic", size=12)
        d = {x["name"]: x for x in C["rows"]}
        beat(self,
             "<bookmark mark='a'/> Twelve years on, here is what happened to each. <bookmark mark='b'/> The two most exposed "
             f"clerical jobs did shrink: legal secretaries {d['legal secretaries']['change']:+.0f} per cent, bookkeeping clerks "
             f"{d['bookkeeping clerks']['change']:+.0f}. <bookmark mark='c'/> But paralegals grew "
             f"{d['paralegals']['change']:.0f} per cent, accountants {d['accountants and auditors']['change']:.0f}, and tax "
             f"preparers {d['tax preparers']['change']:.0f}, all of them faster than or close to the {C['all']:.0f} per cent "
             "growth of all jobs.",
             base=[rows.axis, hd, src], steps=[VGroup(), VGroup(rows[1], rows[2]), VGroup(rows[0], rows[3:], note)])

    def verdict(self):
        g = VGroup(tx("scored so far: mostly wrong for the professions", 26, OUT, bold=True),
                   tx("right about clerks and secretaries; wrong about paralegals, accountants and tax preparers", 18, WHITE, bold=True),
                   tx("their window, 'a decade or two', runs to 2033: this is an interim score", 18, GREY_A),
                   tx("note: from 2021 the BLS counts legal secretaries with legal administrative assistants", 16, GREY_B)
                   ).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict and reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Scored so far: mostly wrong for the professions. <bookmark mark='b'/> Right about the clerks "
             "and secretaries, whose work was most like a routine. Wrong, so far, about paralegals, accountants and tax "
             "preparers, whose jobs changed instead of disappearing. <bookmark mark='c'/> Their window, a decade or two, runs to "
             "2033, so this is an interim score, and the arrival of language models since 2022 may yet change it. "
             "<bookmark mark='d'/> One caution: since 2021 the government counts legal secretaries together with legal "
             "administrative assistants, so the true fall is larger than shown.",
             base=[tag], steps=list(g))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 1 December 2026", 20, STOCK, bold=True),
                       tx(f"The BLS's May 2027 estimate of paralegals and legal assistants employed in America will be higher than "
                          f"May 2025's {C['para25']:,.0f}.", 18, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        why = bullets([f"for: it rose in every survey shown, by {100 * (C['para25'] / C['para24'] - 1):.0f}% in the last year",
                       "for: legal services' employment and prices are still rising",
                       "against: language models now draft, summarise and review documents, paralegals' core work",
                       "against: firms may hire fewer juniors of every kind"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on the BLS's national Occupational Employment and Wage Statistics for May 2027 (SOC 23-2011), "
                  "published in 2028", 15, GREY_B).to_edge(DOWN, buff=0.7)
        fit(rule)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Now ours, on the same question. <bookmark mark='a'/> We say that the government's count of paralegals and legal "
             f"assistants for May 2027 will be higher than May 2025's {C['para25']:,.0f}, and give it "
             f"{100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: the count rose in every survey we show, by seven per "
             "cent in the latest year, and the legal industry is still growing. Against: language models now do the drafting, "
             "summarising and document review that paralegals do, and firms may hire fewer juniors of every kind. "
             "<bookmark mark='c'/> The survey for May 2027, published in 2028, will settle it.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        ser = {"paralegals and legal assistants": ({float(y): v for y, v in C["para_path"].items()}, TRAINEE)}
        ch = line_chart(ser, x=(2013, 2027), y=(200, 450), xticks=[2013, 2016, 2019, 2022, 2025, 2027], yticks=[200, 300, 400],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}k", ylabel="employed, May of each year shown",
                        width=7.8, height=4.0, center=(-1.6, -0.45), nudge={"paralegals and legal assistants": -0.35})
        bar = hline(ch.ax, C["para25"] / 1000, 2025, 2027, color=STOCK, text="the bar for May 2027")
        L, Lb = ch.lines, ch.labels
        src = source("BLS, Occupational Employment and Wage Statistics (May 2013, 2019, 2024, 2025)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Here is the path: {C['para13'] / 1000:.0f} thousand in 2013, {C['para19'] / 1000:.0f} "
             f"thousand in 2019, {C['para25'] / 1000:.0f} thousand in 2025. <bookmark mark='b'/> To win, the line must still be "
             "above this bar in May 2027.",
             base=[ch.frame, src], steps=[VGroup(L["paralegals and legal assistants"], Lb["paralegals and legal assistants"]), bar])

    def watch(self):
        items = [("law-firm hiring", "first-year classes and summer programmes at the largest firms", ASSOC),
                 ("legal employment", "the BLS's monthly count of jobs in legal services", CLIENT),
                 ("legal prices", "whether clients still pay by the hour for juniors' work", PARTNER),
                 ("the tools", "how much document review and drafting moves to software", TRAINEE)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.0, 0])
        for row in g:
            fit(row)
        hd = tx("What would move the call", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' watch list; descriptions are this series' reading", size=12)
        beat(self,
             "What would move the call? <bookmark mark='a'/> The size of the big firms' first-year classes. "
             "<bookmark mark='b'/> The monthly count of jobs in legal services. <bookmark mark='c'/> Whether clients keep paying "
             "by the hour for juniors' work. <bookmark mark='d'/> And how much of the reading and drafting moves into software.",
             base=[hd, tag], steps=list(g))
