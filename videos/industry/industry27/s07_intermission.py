from __future__ import annotations

from videos.industry.industry27.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.freight()
        self.oil()
        self.imports()
        self.growth()

    def freight(self):
        E = R["extra"]
        ch = line_chart({"deep-sea freight prices": (E["ppi_long"], RATE)}, x=(1989, 2026), y=(0.5, 5.5),
                        xticks=[1989, 1995, 2000, 2005, 2010, 2015, 2020, 2026], yticks=[1, 2, 3, 4, 5], yfmt=lambda v: f"x{v:.0f}",
                        ylabel="producer prices for deep-sea freight transportation, 1989 = 1", width=9.4, height=4.4,
                        center=(-0.6, -0.45), label_end=False)
        k = max(E["ppi_long"], key=E["ppi_long"].get)
        m1 = marker(ch.ax, 2025, E["ppi_long"][2025], f"2025: x{E['ppi_long'][2025]:.1f}", RATE, side=LEFT)
        m2 = marker(ch.ax, 2026, E["ppi_2026"], f"2026, first {E['ppi_2026_n']} months: x{E['ppi_2026']:.1f}", BAD, side=LEFT)
        hd = tx("Intermission: freight, oil and imports", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("BLS, producer price index for deep sea freight transportation (annual averages), via FRED", size=12)
        beat(self,
             "An intermission, and three long views. First, what American shippers pay for deep-sea freight, as the Bureau "
             "of Labor Statistics measures it. <bookmark mark='a'/> By 2025 it was almost four times its 1989 level, with "
             f"its highest full year in {k}. <bookmark mark='b'/> And 2026, with the Strait of Hormuz shut, is running "
             "higher still. Cheap is not the same as stable.",
             base=[hd, ch.frame, src], steps=[[ch.lines["deep-sea freight prices"], m1], m2])

    def oil(self):
        E = R["extra"]
        b = E["brent"]
        ch = line_chart({"Brent crude": (b, FUEL)}, x=(2005, 2026), y=(0, 140), xticks=[2005, 2010, 2015, 2020, 2026],
                        yticks=[0, 40, 80, 120], yfmt=lambda v: f"${v:.0f}", ylabel="Brent crude oil, dollars a barrel (annual average)",
                        width=9.4, height=4.4, center=(-0.6, -0.45), label_end=False)
        m1 = marker(ch.ax, 2026, b[2026], f"2026 so far: ${b[2026]:.0f}", BAD, side=LEFT)
        src = source("EIA, Brent crude oil price (monthly), via FRED; ZIM, Form 20-F for 2025", size=12)
        beat(self,
             "Second, the fuel. In ZIM's words, the price of ships' fuel 'moves in close interdependence with crude oil "
             "prices'. "
             f"<bookmark mark='a'/> Brent averaged about {b[2025]:.0f} dollars a barrel in 2025. <bookmark mark='b'/> In 2026, with "
             "the Strait of Hormuz all but closed, it has averaged almost a hundred so far, and reached "
             f"{E['brent_now']:.0f} in October.",
             base=[ch.frame, src], steps=[ch.lines["Brent crude"], m1])

    def imports(self):
        E = R["extra"]
        imp = E["imports"]
        ch = line_chart({"goods America imports": (imp, BOX)}, x=(2005, 2026), y=(0, 5), xticks=[2005, 2010, 2015, 2020, 2026],
                        yticks=[0, 1, 2, 3, 4, 5], yfmt=lambda v: f"${v:.0f}tn", ylabel="American imports of goods a year (annual rate)",
                        width=9.4, height=4.4, center=(-0.6, -0.45), label_end=False)
        m1 = marker(ch.ax, 2005, imp[2005], f"2005: ${imp[2005]:.1f}tn", ALL, side=UP)
        m2 = marker(ch.ax, 2026, imp[2026], f"2026: ${imp[2026]:.1f}tn", BOX, side=LEFT)
        src = source("Census Bureau and BEA, imports of goods (balance of payments basis), via FRED", size=12)
        beat(self,
             "And third, what fills the ships into America. <bookmark mark='a'/> In 2005 the country imported about two "
             "trillion dollars of goods. <bookmark mark='b'/> In 2026, at the rate so far, more than four and a half "
             "trillion: well over twice as much, in the dollars of each year.",
             base=[ch.frame, src], steps=[[ch.lines["goods America imports"], m1], m2])

    def growth(self):
        P = R["box"]["ports"]
        names = {"Korea, Rep.": "South Korea", "Viet Nam": "Vietnam", "United Arab Emirates": "UAE"}
        keys = ["China", "United States", "Singapore", "Korea, Rep.", "Malaysia", "Viet Nam", "India", "Netherlands"]
        items = [(names.get(k, k), P[k][2010], P[k][2024]) for k in keys if 2010 in P[k] and 2024 in P[k]]
        db = dumbbell(items, x=(0, 320), center=(1.0, -0.4), width=8.6, height=4.6, xticks=[0, 100, 200, 300],
                      xfmt=lambda v: f"{v:.0f}m", size=15)
        lab = tx("container port traffic, million TEU: 2010 (grey) and 2024", 17, GREY_A).to_edge(UP, buff=0.6)
        src = source("World Bank, World Development Indicators: container port traffic", size=12)
        c = {k: (P[k][2010], P[k][2024]) for k in keys}
        beat(self,
             "And where the growth went. <bookmark mark='a'/> China's ports more than doubled their traffic between 2010 "
             "and 2024, and the boxes they added are more than twice America's entire traffic. <bookmark mark='b'/> "
             "Vietnam's ports nearly quadrupled theirs and India's more than doubled, as factories spread across Asia, while "
             "the Netherlands, home of Rotterdam, grew by a little more than a quarter.",
             base=[lab, src, db.frame], steps=[VGroup(*db.rows[:1]), VGroup(*db.rows[1:])])
