from __future__ import annotations

from dataclasses import replace

from explainer.industry.works import report as W
from videos.industry.industry64.common import *  # noqa: F403


class Home(VoiceoverScene):
    def construct(self):
        card(self, 5, "The model company", "What does one funeral home look like inside?",
             "Chapter five. The model company. What does one funeral home look like inside?", lit=("unit", "make", "money"))
        self.inputs()
        self.year()
        self.against()
        self.leverage()
        self.shift()
        self.fails()
        self.lesson_()

    def inputs(self):
        h = R["home"]["model"]
        rows = [["input", "value", "range tried", "from"],
                ["funerals a year", f"{h.calls:.0f}", "", "SCI: services per location"],
                ["share that are cremations", f"{100 * h.cremation:.1f}%", "", "SCI's comparable rate"],
                ["revenue from a burial", f"${h.price_burial:.1f}k", f"{span('wk64.burial')}", "this series' assumption"],
                ["revenue from a cremation", f"${h.price_cremation:.1f}k", f"{span('wk64.cremation_price')}", "this series' assumption"],
                ["merchandise bought", f"{100 * h.merchandise:.0f}% of revenue", f"{span('wk64.merch')}", "this series' assumption"],
                ["staff", f"{h.staff:.0f} at ${h.wage:.0f}k", f"{span('wk64.staff')}", "BLS medians, plus benefits"],
                ["building, vehicles, upkeep", f"${h.fixed:.0f}k a year", f"{span('wk64.fixed')}", "this series' assumption"]]
        t = ctable(rows, col_x=[-6.4, -2.0, 0.6, 2.9], top=2.3, row_h=0.6, size=15, colors=[WHITE, NEW, OLD, GREY_A])
        tag = estimate_tag("the Works' model funeral home (Register rows wk64.*)", size=12)
        beat(self,
             "<bookmark mark='a'/> The model company is one funeral home, built from what the filings say and from "
             f"assumptions marked as such. <bookmark mark='b'/> It handles {h.calls:.0f} funerals a year, SCI's average, "
             f"{100 * h.cremation:.0f} per cent of them cremations. <bookmark mark='c'/> A burial brings in about "
             f"{h.price_burial:.0f} thousand dollars with its casket and vault; a cremation about {h.price_cremation:.1f} "
             f"thousand. <bookmark mark='d'/> It buys merchandise worth {100 * h.merchandise:.0f} per cent of revenue, "
             f"employs {h.staff:.0f} people at about {h.wage:.0f} thousand dollars each with benefits, and spends "
             f"{h.fixed:.0f} thousand a year on the building and the vehicles.",
             base=[tag, t[0]], steps=[VGroup(), VGroup(t[1], t[2]), VGroup(t[3], t[4]), VGroup(*t[5:])])

    def year(self):
        y = R["home"]["year"]
        items = [("revenue", y["revenue"] / 1000, BURIAL, m(y["revenue"] / 1000, 2)),
                 ("merchandise", y["merchandise"] / 1000, CASH, m(y["merchandise"] / 1000, 2)),
                 ("staff", y["labour"] / 1000, CHECK, m(y["labour"] / 1000, 2)),
                 ("building, vehicles", y["fixed"] / 1000, OLD, m(y["fixed"] / 1000, 2)),
                 ("profit before head office", y["profit"] / 1000, LIVE, m(y["profit"] / 1000, 2))]
        bars = vbars(items, max_value=1.5, base_y=-2.3, width=1.2, gap=0.8, height=4.0, size=15)
        hd = tx("One funeral home's year", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Its year. {y['burials']:.0f} burials and {y['cremations']:.0f} cremations bring in "
             f"{y['revenue'] / 1000:.2f} million dollars. <bookmark mark='b'/> Out go {y['merchandise'] / 1000:.2f} million "
             f"for merchandise, {y['labour'] / 1000:.2f} million for staff and {y['fixed'] / 1000:.2f} million for the "
             f"building and vehicles. <bookmark mark='c'/> About {y['profit'] / 1000:.2f} million is left, "
             f"{100 * y['margin']:.0f} per cent of revenue, before any head office, tax or return on the capital tied up "
             "in the building.",
             base=[hd, tag], steps=[bars[0], VGroup(bars[1], bars[2], bars[3]), bars[4]])

    def against(self):
        hm = R["home"]
        y = hm["year"]
        rows = [["", "the model", "SCI (2025)", "Carriage (2025)"],
                ["revenue per funeral", f"${1000 * y['per_call']:,.0f}", f"${get('sci64.arps'):,.0f}", f"${get('csv64.arpc'):,.0f}"],
                ["cremation share", f"{100 * hm['model'].cremation:.1f}%", f"{get('sci64.cremation'):.1f}%", f"{get('csv64.cremation'):.1f}%"],
                ["margin", f"{100 * y['margin']:.0f}% before head office", f"{R['sci']['funeral_gm']:.0f}% funeral gross margin", ""]]
        t = ctable(rows, col_x=[-6.3, -2.6, 0.6, 3.9], top=1.6, row_h=0.8, size=17, colors=[WHITE, NEW, CHECK, CHECK])
        src = source("the Works; SCI and Carriage Services, Forms 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Laid beside the filings. <bookmark mark='b'/> The model takes about "
             f"{1000 * y['per_call']:,.0f} dollars a funeral; SCI reported {get('sci64.arps'):,.0f} and Carriage "
             f"{get('csv64.arpc'):,.0f}, both with somewhat fewer cremations or richer services. <bookmark mark='c'/> The "
             f"model keeps {100 * y['margin']:.0f} per cent before head office; SCI's funeral homes kept "
             f"{R['sci']['funeral_gm']:.0f} per cent as gross profit, which also bears some regional costs. Close enough to "
             "trust the model's shape, not its decimals.",
             base=[src, t[0]], steps=[VGroup(), t[1], VGroup(t[2], t[3])])

    def leverage(self):
        h = R["home"]["model"]
        pts = {float(c): W.home(replace(h, calls=c))["profit"] / 1000 for c in range(100, 341, 10)}
        ser = {"profit": (pts, LIVE)}
        ch = line_chart(ser, x=(100, 340), y=(-0.4, 0.8), xticks=[100, 160, 220, 280, 340], yticks=[-0.4, 0, 0.4, 0.8],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:+.1f}" if v else "0", ylabel="profit, $m a year",
                        xlabel="funerals a year", width=8.4, height=4.0, center=(-0.8, -0.4))
        be = R["home"]["year"]["break_even"]
        zero = hline(ch.ax, 0, 100, 340, GREY_B)
        mk = marker(ch.ax, be, 0, f"break-even: {be:.0f}", DEAD, side=DR)
        mk2 = marker(ch.ax, h.calls, R["home"]["year"]["profit"] / 1000, f"{h.calls:.0f}: {m(R['home']['year']['profit'] / 1000, 2)}",
                     LIVE, side=UP)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> The model's most useful lesson is its shape. Staff and buildings are "
             f"{100 * R['home']['year']['fixed_share']:.0f} per cent of its costs, and they do not change with the number of "
             f"funerals. <bookmark mark='b'/> So the home breaks even at about {be:.0f} funerals a year, <bookmark mark='c'/> "
             f"and at {h.calls:.0f} it makes {R['home']['year']['profit'] / 1000:.2f} million. Every funeral above the "
             "break-even is mostly profit, and every one lost to a rival comes straight out of it. That is why funeral "
             "homes fight for volume, and why a chain shares its vehicles and embalming across a city.",
             base=[ch.frame, tag, zero], steps=[VGroup(ch.lines["profit"], ch.labels["profit"]), mk, mk2])

    def shift(self):
        h = R["home"]["model"]
        rows = [["cremation share", "revenue", "per funeral", "profit", "margin", "break-even"]]
        for sh in (h.cremation, 0.75, 0.85):
            y = W.home(replace(h, cremation=sh))
            rows.append([f"{100 * sh:.0f}%", m(y["revenue"] / 1000, 2), f"${1000 * y['per_call']:,.0f}", m(y["profit"] / 1000, 2),
                         f"{100 * y['margin']:.0f}%", f"{y['break_even']:.0f}"])
        t = ctable(rows, col_x=[-6.0, -3.6, -1.4, 0.8, 2.9, 4.7], top=1.7, row_h=0.72, size=17,
                   colors=[CREM, BURIAL, WHITE, LIVE, LIVE, DEAD])
        y75, y85 = W.home(replace(h, cremation=0.75)), W.home(replace(h, cremation=0.85))
        tag = estimate_tag("the Works' model funeral home, same funerals, same costs", size=12)
        beat(self,
             "<bookmark mark='a'/> Now run the same home with more cremations and nothing else changed. "
             f"<bookmark mark='b'/> At {100 * h.cremation:.0f} per cent it keeps {R['home']['year']['profit'] / 1000:.2f} "
             f"million. <bookmark mark='c'/> At 75 per cent, {y75['profit'] / 1000:.2f} million, and it needs "
             f"{y75['break_even']:.0f} funerals to break even. At 85 per cent, {y85['profit'] / 1000:.2f} million. The "
             "building, the vehicles and the staff cost the same whether the family chooses a viewing and a burial or a "
             "simple cremation, so the shift falls almost wholly on profit.",
             base=[tag, t[0]], steps=[VGroup(), t[1], VGroup(t[2], t[3])])

    def fails(self):
        lines = [("preneed: funerals sold years ahead, the money in trusts and insurance", NEW),
                 ("cemeteries: graves sold before they are needed, revenue on sale", CREM),
                 ("insurers' commissions on preneed policies", CASH),
                 ("clusters: costs shared across a city's homes", CHECK)]
        lines_beat(self,
                   "Where does the model fail? <bookmark mark='a'/> It has no preneed: SCI sells funerals years before "
                   "they happen, and the money waits in trusts or insurance policies, earning a return. "
                   "<bookmark mark='b'/> It has no cemetery, where graves and niches are sold long before they are used. "
                   "<bookmark mark='c'/> It earns no commissions from the insurers who write the preneed policies. "
                   "<bookmark mark='d'/> And it stands alone, where SCI's homes share embalming, vehicles and staff across "
                   "a cluster. Each is a reason the large operator earns more than a single home could.",
                   lines, "this series' reading of SCI's Form 10-K", title="What the model leaves out")

    def lesson_(self):
        y = R["home"]["year"]
        lesson(self, "The model company",
               [(f"one home: {R['home']['model'].calls:.0f} funerals, about {m(y['revenue'] / 1000, 2)} of revenue", BURIAL),
                (f"{100 * y['margin']:.0f}% before head office; SCI's funeral homes {R['sci']['funeral_gm']:.0f}%", LIVE),
                (f"{100 * y['fixed_share']:.0f}% of costs fixed: break-even at {y['break_even']:.0f} funerals", DEAD),
                ("the money a single home cannot make: preneed, cemeteries, clusters", NEW)],
               f"So: <bookmark mark='a'/> one home, {R['home']['model'].calls:.0f} funerals and "
               f"{y['revenue'] / 1000:.1f} million dollars of revenue. <bookmark mark='b'/> About {100 * y['margin']:.0f} "
               f"per cent kept before head office, near SCI's {R['sci']['funeral_gm']:.0f}. <bookmark mark='c'/> Costs mostly "
               f"fixed, so it breaks even at about {y['break_even']:.0f} funerals and lives on volume. "
               "<bookmark mark='d'/> And the money a single home cannot make, from preneed, cemeteries and clusters, is "
               "much of the reason a large operator exists.")
