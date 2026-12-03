from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403

LABEL_SHIFT = {"USA": (0.1, 0.25), "CHE": (0.1, 0.2), "SGP": (0.2, -0.25), "JPN": (0.3, 0.42), "KOR": (-0.2, -0.27), "GBR": (0.0, -0.25),
               "DEU": (0.0, -0.25), "CHN": (0.0, 0.25), "IND": (0.0, 0.25), "MEX": (0.0, -0.25), "BRA": (0.0, 0.25)}


class World(VoiceoverScene):
    def construct(self):
        card(self, 8, "Other systems", "Do other rich countries pay less, and do they get less?",
             "Chapter eight. Other systems: how other countries organize and pay for hospitals, and what they get for it.",
             lit=("change", "moat"))
        self.scatter()
        self.share()
        self.pocket()
        self.models()
        self.lesson()

    def scatter(self):
        W = R["world"]["countries"]
        pa = viz.plot_axes([0, 14000], [70, 86], x_length=9.2, y_length=4.6, xticks=[0, 4000, 8000, 12000], yticks=[70, 74, 78, 82, 86],
                           xfmt=lambda v: f"${v / 1000:.0f}k", yfmt=lambda v: f"{v:.0f}", xlabel="health spending per person, US dollars",
                           ylabel="life expectancy at birth, years", size=14).move_to([-0.4, -0.4, 0])
        ax = pa.ax
        dots = VGroup()
        for c, v in W.items():
            if v["pc"] is None or v["life"] is None:
                continue
            col = OUT if c == "USA" else (STOCK if c in ("SGP", "JPN") else PATIENT)
            d = Dot(ax.c2p(v["pc"], v["life"]), radius=0.08 if c == "USA" else 0.06, color=col)
            dx, dy = LABEL_SHIFT.get(c, {"ESP": (-0.38, 0.1), "ITA": (-0.05, 0.27)}.get(c, (0.0, 0.22)))
            lab = tx(v["name"] if c in LABEL_SHIFT else c, 12 if c != "USA" else 15, col, bold=c in ("USA", "SGP", "JPN")).move_to(d.get_center() + np.array([dx, dy, 0]))
            dots.add(VGroup(d, lab))
        src = source("WHO Global Health Expenditure Database and UN data, via the World Bank (latest year: 2023 or 2024)", size=12)
        u = W["USA"]
        beat(self,
             "<bookmark mark='a'/> Set each country's health spending per person against how long its people live. Most rich countries "
             "spend between three and seven thousand dollars a person and live past eighty. <bookmark mark='b'/> The United States "
             f"spends about {u['pc'] / 1000:.1f} thousand dollars a person, roughly twice as much, and its people live "
             f"{u['life']:.0f} years. Singapore and Japan spend under four thousand and live past eighty-three. Spending is not the "
             "only thing that sets a lifespan, but on this chart America is far from the line the others make.",
             base=[pa, src], steps=[dots[1:], dots[0]])

    def share(self):
        W = R["world"]["countries"]
        order = ["USA", "DEU", "CHE", "FRA", "GBR", "CAN", "JPN", "KOR", "CHN", "SGP", "IND"]
        order = sorted((c for c in order if W[c]["gdp"]), key=lambda c: -W[c]["gdp"])
        items = [(W[c]["name"], W[c]["gdp"], OUT if c == "USA" else PATIENT, f"{W[c]['gdp']:.1f}%") for c in order]
        rows = hbars(items, max_value=18, x0=-0.6, top=2.2, row=0.43, length=6.0, size=15, bar_h=0.28)
        hd = tx("Health spending as a share of GDP, latest year", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("WHO Global Health Expenditure Database, via the World Bank", size=12)
        beat(self,
             f"<bookmark mark='a'/> As a share of the economy, the United States spends about {W['USA']['gdp']:.0f} per cent; "
             f"Germany and Switzerland about twelve, Britain and Japan about eleven. <bookmark mark='b'/> China spends about "
             f"{W['CHN']['gdp']:.0f} per cent, Singapore {W['SGP']['gdp']:.1f}, India {W['IND']['gdp']:.1f}.",
             base=[rows.axis, hd, src], steps=[rows[:7], rows[7:]])

    def pocket(self):
        W = R["world"]["countries"]
        order = ["IND", "MEX", "KOR", "CHN", "SGP", "GBR", "JPN", "USA", "DEU", "FRA"]
        items = [(W[c]["name"], W[c]["oop"], OOP if W[c]["oop"] > 20 else PATIENT, f"{W[c]['oop']:.0f}%") for c in order if W[c]["oop"]]
        rows = hbars(items, max_value=50, x0=-0.6, top=2.1, row=0.44, length=6.0, size=15, bar_h=0.28)
        hd = tx("Share of health spending paid by patients themselves", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("WHO Global Health Expenditure Database, via the World Bank", size=12)
        beat(self,
             f"<bookmark mark='a'/> Who pays at the point of care differs even more. In India patients pay about {W['IND']['oop']:.0f} "
             f"per cent of all health spending themselves; in Mexico {W['MEX']['oop']:.0f}; in China {W['CHN']['oop']:.0f}; in "
             f"Singapore, which makes people save into health accounts, {W['SGP']['oop']:.0f}. <bookmark mark='b'/> In Britain, Japan, "
             f"America, Germany and France, a tenth to a seventh.",
             base=[rows.axis, hd, src], steps=[rows[:5], rows[5:]])

    def models(self):
        names = [("Britain's NHS", "the state is the main payer and owns most hospitals", MEDICARE),
                 ("Germany's sickness funds", "many non-profit insurers, prices negotiated for all", MEDICAID),
                 ("Japan's fee schedule", "one national price list for every hospital and doctor, revised every two years", STOCK),
                 ("Singapore's accounts", "compulsory medical savings, insurance for the large bills, and public hospitals", IN),
                 ("India and China", "private hospital chains and public insurance; state hospitals and bulk buying of drugs", PRIVATE)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' map: descriptions are this series' reading; no figures shown", size=12)
        beat(self,
             "How do they do it? By this series' reading, in very different ways. <bookmark mark='a'/> In Britain the state both pays "
             "and owns most hospitals. <bookmark mark='b'/> Germany has many non-profit sickness funds that negotiate prices together. "
             "<bookmark mark='c'/> Japan sets one national price list for every hospital and doctor. <bookmark mark='d'/> Singapore "
             "makes people save for their own care, insures the large bills and runs public hospitals. <bookmark mark='e'/> India and "
             "China mix private hospital chains, public insurance and state buying. What most share, and America lacks, is one price "
             "for the same care, whoever pays.",
             base=[tag], steps=list(g))

    def lesson(self):
        lines = [("America spends about twice what other rich countries spend", OUT),
                 ("and lives shorter lives than most of them", PATIENT),
                 ("others set one price for the same care, whoever pays", STOCK),
                 ("who pays at the bedside varies from a tenth to nearly half", OOP)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> America spends about twice what other rich countries spend per person, <bookmark mark='b'/> and "
             "its people live shorter lives than most of theirs. <bookmark mark='c'/> Most others set one price for the same care, "
             "whoever pays. <bookmark mark='d'/> And what patients pay at the bedside varies from a tenth to nearly half of all "
             "spending.",
             base=[head("Other systems"), tag], steps=list(g))
