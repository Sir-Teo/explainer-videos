from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry54.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, December 2026", "Who sells hours, seats and shifts, and how much do they keep?",
             "Chapter nine. The landscape, as of December 2026: the listed firms that sell other people's work, and the countries "
             "that export it.", lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.legacy()
        self.exports()
        self.world()
        board_beat(self, PART)
        self.map()

    def revenue(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["revenue"]], key=lambda c: -c["revenue"])
        items = [(c["name"], c["revenue"], GROUP_COL[c["group"]], bn(c["revenue"], 1)) for c in C]
        rows = hbars(items, max_value=56, x0=-0.4, top=2.6, row=0.235, length=6.0, size=12, bar_h=0.16)
        hd = tx("Revenue, latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.2)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[k]), tx(GROUP_NAME[k], 13, GROUP_COL[k])).arrange(RIGHT, buff=0.06)
                       for k in GROUP_COL]).arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.75)
        src = source("SEC company facts (Forms 10-K and 20-F); Infosys fiscal 2026 from its 20-F text", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> By revenue, Uber is the giant, {g['UBER']['revenue']:.0f} billion dollars, though it sells "
             f"rides rather than staff. <bookmark mark='b'/> Then Cognizant and Infosys at about twenty billion each, Aramark, "
             f"ManpowerGroup, Kyndryl, DoorDash and DXC; the staffing agencies and the call-centre firms between one and ten "
             f"billion. Wipro, which reports in rupees, took in about {R['landscape']['wit'] / 1000:.0f} trillion rupees.",
             base=[rows.axis, hd, key, src], steps=[rows[0], rows[1:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["margin"] is not None], key=lambda c: -c["margin"])
        items = [(c["name"], c["margin"], GROUP_COL[c["group"]], f"{c['margin']:.1f}%") for c in C]
        rows = hbars(items, max_value=26, x0=-0.4, top=2.4, row=0.25, length=5.0, size=12, bar_h=0.17)
        hd = tx("Pre-tax income over revenue, median of the last five years", 21, WHITE, bold=True).to_edge(UP, buff=0.2)
        src = source("Forms 10-K and 20-F via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> Margins sort the business. Infosys kept a median {g['INFY']['margin']:.0f} cents of "
             f"pre-tax profit on the dollar, Cognizant {g['CTSH']['margin']:.0f}, EXL and Genpact about fourteen. "
             "<bookmark mark='b'/> Specialist agencies like Robert Half keep up to nine; general staffing agencies and "
             "facilities firms one to three; Kyndryl and DXC, which run old corporate systems, almost nothing; and DoorDash "
             "lost money. The rule: the further from scarce skills and the closer to pure labour, the thinner the margin.",
             base=[rows.axis, hd, src], steps=[rows[:8], rows[8:]])

    def legacy(self):
        L = R["landscape"]
        ser = {"DXC Technology": ({float(y): v for y, v in L["dxc"].items()}, MARKET),
               "Kyndryl": ({float(y): v for y, v in L["kd"].items()}, COST)}
        ch = line_chart(ser, x=(2018, 2026), y=(0, 25), xticks=[2018, 2020, 2022, 2024, 2026], yticks=[0, 5, 10, 15, 20, 25],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue, fiscal years to March",
                        width=7.8, height=4.0, center=(-1.6, -0.45), nudge={"DXC Technology": -0.15, "Kyndryl": 0.15})
        Lx, Lb = ch.lines, ch.labels
        src = source("SEC company facts (Forms 10-K; Kyndryl's history before its 2021 spin-off from IBM as reported by it)", size=12)
        beat(self,
             "<bookmark mark='a'/> And the oldest kind of outsourcing is shrinking. DXC, which runs other companies' data "
             "centres and old systems, has lost about two-fifths of its revenue since fiscal 2018, down to "
             f"{L['dxc'][2026]:.0f} billion dollars. <bookmark mark='b'/> Kyndryl, IBM's former infrastructure services "
             f"business, has lost about a quarter, down to {L['kd'][2026]:.0f} billion. The likeliest cause is the cloud of "
             "Part 37: clients rent computers by the hour instead of paying someone to run their own.",
             base=[ch.frame, src], steps=[VGroup(Lx["DXC Technology"], Lb["DXC Technology"]), VGroup(Lx["Kyndryl"], Lb["Kyndryl"])])

    def exports(self):
        E = R["landscape"]["exports"]
        items = [(n, v, OFFSHORE if c != "IRL" else PLATFORM, bn(v, 1)) for c, (n, v) in sorted(E.items(), key=lambda kv: -kv[1][1])]
        rows = hbars(items, max_value=380, x0=-0.4, top=2.2, row=0.46, length=5.8, size=15, bar_h=0.3)
        hd = tx("Exports of computer and telecom services, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("IMF balance-of-payments statistics via the World Bank", size=12)
        beat(self,
             "<bookmark mark='a'/> Among countries, Ireland, India and the United States lead, then China and Israel, then "
             "Central Europe and the Philippines. Each of these flows is, underneath, a pyramid of people billed by the month.",
             base=[rows.axis, hd, src], steps=[rows])

    def world(self):
        W = R["world"]
        col = {"Europe": TEMP, "Japan": "#FF8FB1", "America": GREY_B, "China": "#E8554E"}
        items = [(n, v, col[g], bn(v, 1)) for n, v, g in W["rows"]]
        rows = hbars(items, max_value=30, x0=0.9, top=1.95, row=0.72, length=5.2, size=16, bar_h=0.42)
        hd = tx("Beyond America and India: revenue, US$ billion", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"Chinasoft: {W['csi_people']:,.0f} people; {W['csi_top5']:.0f}% of service revenue from five customers", 14,
                  "#E8554E").next_to(rows, DOWN, buff=0.4)
        fit(note)
        src = source("Randstad (Feb 2026); Recruit Holdings (15 May 2026); ManpowerGroup 10-K; Teleperformance (26 Feb 2026); "
                     "Chinasoft International (HKEX, 26 Mar 2026); at H.10 rates averaged over each fiscal year", size=11)
        beat(self,
             "<bookmark mark='a'/> The biggest sellers of other people's hours are not all American or Indian. The largest "
             "staffing agency in these accounts is Dutch: Randstad, which says it supported more than a million and a half "
             "workers in 2025. <bookmark mark='b'/> Japan's Recruit is almost as large. It owns Indeed, the job-search site, as "
             "well as staffing agencies in Japan, Europe, America and Australia. <bookmark mark='c'/> ManpowerGroup, the largest "
             "American agency listed, is smaller than both. <bookmark mark='d'/> In call centres, France's Teleperformance is "
             "larger than Concentrix, the biggest of the American ones. <bookmark mark='e'/> And China's IT services "
             "firms mostly serve China. Chinasoft International counts Huawei, Tencent and Alibaba among its clients, and earns "
             "well over half its service revenue from just five customers: the pyramid, built for a few giant buyers at home.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], rows[2], rows[3], VGroup(rows[4], note)])

    def map(self):
        names = [("India's IT firms", "Tata Consultancy Services, Infosys, HCLTech, Wipro, Tech Mahindra", OFFSHORE),
                 ("Global integrators", "Accenture, Capgemini, IBM Consulting, Cognizant, Kyndryl, DXC", ONSITE),
                 ("Business processes", "Teleperformance, Concentrix, Genpact, EXL, TaskUs, TTEC", BPO),
                 ("Staffing", "Randstad, Adecco, Recruit, ManpowerGroup, Robert Half, Kelly", TEMP),
                 ("Facilities and platforms", "Compass, Sodexo, ISS, Aramark, ABM; Uber, DoorDash, Upwork, Fiverr", PLATFORM)]
        g = VGroup(*[VGroup(tx(n, 17, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            fit(row)
        tag = estimate_tag("this series' map: names are this series' selection; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Last, the wider field, including the firms not listed in America. India's IT firms, led by "
             "Tata Consultancy Services. <bookmark mark='b'/> The global integrators. <bookmark mark='c'/> The process "
             "outsourcers. <bookmark mark='d'/> The staffing agencies, the largest of them European and Japanese. "
             "<bookmark mark='e'/> And the caterers, cleaners and platforms.",
             base=[tag], steps=list(g))
