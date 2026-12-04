from __future__ import annotations

from videos.industry.industry28.common import *  # noqa: F403

# approximate positions (longitude, latitude) for Delta's joint ventures
PLACE = {"Atlanta": (-84.4, 33.6), "Paris": (2.5, 49.0), "Amsterdam": (4.8, 52.3), "London": (-0.5, 51.5),
         "Mexico City": (-99.1, 19.4), "Santiago": (-70.8, -33.4), "Sao Paulo": (-46.5, -23.4), "Seoul": (126.4, 37.5)}


class Four(VoiceoverScene):
    def construct(self):
        card(self, 12, "Four airlines", "Why are there so few big airlines, and who owns the rest?",
             "Chapter twelve. Four airlines. If competition keeps an airline's margin near zero, one way out is to have "
             "fewer competitors. America's airlines took it, and abroad, governments and single dominant airlines hold "
             "the field.", lit=("moat", "change"))
        self.mergers()
        self.share()
        self.blocked()
        self.ventures()
        self.abroad()
        self.recap()

    def mergers(self):
        ev = [(2005, "US Airways\n+ America West"), (2008, "Delta\n+ Northwest"), (2010, "United\n+ Continental"),
              (2011, "Southwest\n+ AirTran"), (2013, "American\n+ US Airways"), (2024, "Alaska\n+ Hawaiian")]
        tl = timeline(ev, width=12.4, size=14, y=-0.3, colors=[ALL, SKY, BIZ, CASH, FUEL, LEISURE])
        hd = tx("The mergers that made America's four", 20, WHITE, bold=True).to_edge(UP, buff=0.35)
        nine = VGroup(*[draw.plane(0.95) for _ in range(9)]).arrange(RIGHT, buff=0.22)
        nine = VGroup(nine, tx("2005: nine major airlines", 15, GREY_A)).arrange(RIGHT, buff=0.35).move_to([0, 2.55, 0])
        four = VGroup(*[draw.plane(1.4) for _ in range(4)]).arrange(RIGHT, buff=0.4)
        for p_, c_ in zip(four, (SKY, BIZ, FUEL, CASH)):
            p_.set_color(c_)
        four = VGroup(four, tx("2013: four", 16, WHITE, bold=True)).arrange(RIGHT, buff=0.35).move_to([0, -2.75, 0])
        src = source("US v. US Airways Group and AMR Corp., complaint (2013), paragraphs 34 and 36; Forms 10-K of American and Alaska Air Group", size=12)
        F = R["four"]
        beat(self,
             f"In 2005 America had {F['nine']:.0f} major airlines, by the Justice Department's count. <bookmark mark='a'/> "
             "That year US Airways merged with America West. <bookmark mark='b'/> In 2008 Delta took over Northwest, "
             "<bookmark mark='c'/> in 2010 United joined Continental, <bookmark mark='d'/> and in 2011 Southwest bought "
             "AirTran. <bookmark mark='e'/> In 2013 American and US Airways merged, after the department had sued to stop "
             f"them, and {F['nine']:.0f} had become {F['four']:.0f}. <bookmark mark='f'/> In 2024 Alaska bought Hawaiian: the "
             "consolidation goes on among the smaller airlines too.",
             base=[tl.line, hd, nine, src], steps=[*tl.events[:4], [tl.events[4], four], tl.events[5]])

    def share(self):
        F = R["four"]
        pg = pictogram(round(100 * F["top4"]), total=100, cols=20, cell=0.22, color=SKY).move_to([-2.8, 0.5, 0])
        lab = VGroup(tx(f"{100 * F['top4']:.0f} of every $100", 24, SKY, bold=True),
                     tx("of the revenue of America's eight listed", 16, GREY_A), tx("airlines that sell their own tickets,", 16, GREY_A),
                     tx("taken by Delta, United, American and Southwest, 2025", 16, GREY_A)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([3.4, 0.9, 0])
        q = quote(["'Legacy airlines have taken advantage of increasing consolidation to exercise “capacity discipline.”'"],
                  "US v. US Airways Group and AMR Corp., complaint (2013), paragraph 59", size=15).move_to([0, -2.1, 0])
        src = source("Forms 10-K via SEC company facts; US v. US Airways Group and AMR Corp., complaint (2013)", size=12)
        beat(self,
             "What did it leave? <bookmark mark='a'/> In 2013 the Justice Department expected the four to hold more than "
             "four-fifths of America's domestic flying. By revenue in 2025, of the eight listed American airlines that sell "
             f"their own tickets, the four took about {100 * F['top4']:.0f} dollars in every hundred. <bookmark mark='b'/> "
             "Fewer airlines also behave differently. The department's complaint described what it called capacity "
             "discipline: airlines holding back growth, or cutting service, instead of fighting for every passenger with "
             "more seats. Fewer empty seats means fewer seats sold off cheap at the last minute, the Run it problem solved "
             "by the whole industry at once.",
             base=[src], steps=[[pg, lab], q])

    def blocked(self):
        p1 = VGroup(draw.plane(2.9), tx("JetBlue", 18, FUEL, bold=True)).arrange(DOWN, buff=0.12).move_to([-4.3, 1.2, 0])
        plus = tx("+", 40, WHITE, bold=True).move_to([-1.9, 1.3, 0])
        p2 = VGroup(draw.plane(2.9), tx("Spirit", 18, BAD, bold=True)).arrange(DOWN, buff=0.12).move_to([0.5, 1.2, 0])
        gv = draw.gavel(2.4).move_to([4.6, 1.2, 0])
        g = bullets(["March 2023: the Justice Department, six states and Washington DC sue to stop the deal",
                     "17 January 2024: the court grants a permanent injunction",
                     "March 2024: the deal is called off; JetBlue writes off $532m",
                     "November 2024 and August 2025: Spirit files for bankruptcy, twice"], size=17).move_to([0, -1.5, 0])
        src = source("JetBlue Airways, Form 10-K for 2024; Spirit Aviation Holdings, Form 10-K for 2025", size=12)
        beat(self,
             "Not every merger has been allowed. <bookmark mark='a'/> In 2022 JetBlue agreed to buy Spirit, the cheapest "
             "airline of chapter two. <bookmark mark='b'/> The Justice Department sued, and in January 2024 a federal "
             "court blocked the deal for good. <bookmark mark='c'/> The law protected Spirit's low fares from a merger. It "
             "could not protect them from Spirit's own costs: within months Spirit was in bankruptcy, the first of two times, "
             "as chapter nine showed.",
             base=[src], steps=[VGroup(p1, plus, p2), gv, g])

    def ventures(self):
        g = draw.world_map(width=12.6, lon=(-130.0, 140.0), lat=(-45.0, 62.0)).move_to([0, -0.35, 0])
        hub = g.p(*PLACE["Atlanta"])

        def arc(city, col):
            return ArcBetweenPoints(hub, g.p(*PLACE[city]), angle=-0.5, stroke_color=col, stroke_width=3)
        europe = VGroup(arc("Paris", SKY), arc("Amsterdam", SKY), arc("London", SKY),
                        *[Dot(g.p(*PLACE[c]), radius=0.08, color=SKY) for c in ("Paris", "Amsterdam", "London")],
                        tx("Air France-KLM, Virgin Atlantic", 13, SKY, bold=True).next_to(g.p(*PLACE["London"]), UP, buff=0.25))
        latam = VGroup(arc("Sao Paulo", LEISURE), arc("Santiago", LEISURE), arc("Mexico City", GREY_B),
                       *[Dot(g.p(*PLACE[c]), radius=0.08, color=LEISURE) for c in ("Sao Paulo", "Santiago")],
                       tx("LATAM", 13, LEISURE, bold=True).next_to(g.p(*PLACE["Santiago"]), RIGHT, buff=0.2),
                       tx("Aeromexico (immunity ended 2025)", 12, GREY_B).next_to(g.p(*PLACE["Mexico City"]), DOWN, buff=0.15))
        asia = VGroup(ArcBetweenPoints(hub, g.p(*PLACE["Seoul"]), angle=-0.35, stroke_color=BIZ, stroke_width=3),
                      Dot(g.p(*PLACE["Seoul"]), radius=0.08, color=BIZ),
                      tx("Korean Air", 13, BIZ, bold=True).next_to(g.p(*PLACE["Seoul"]), UP, buff=0.2))
        atl = VGroup(Dot(hub, radius=0.12, color=WHITE), tx("Delta", 14, WHITE, bold=True).next_to(hub, LEFT, buff=0.12))
        src = source("Delta Air Lines, Form 10-K for 2025: joint venture and cooperation agreements", size=12)
        beat(self,
             "Across borders, airlines join forces without merging. <bookmark mark='a'/> Delta "
             "runs a joint venture across the Atlantic with Air France, KLM and Virgin Atlantic: one shared business on those "
             "routes, with revenue and profits shared, prices and schedules planned together. It owns almost half of Virgin "
             "Atlantic. <bookmark mark='b'/> It has another with LATAM in South America, and had one with Aeromexico until "
             "the Department of Transportation withdrew its approval in 2025. <bookmark mark='c'/> And one with Korean Air "
             "across the Pacific. Each needed the department to grant immunity from the antitrust laws, because on those "
             "routes the partners no longer compete.",
             base=[g, atl, src], steps=[europe, latam, asia])

    def abroad(self):
        F = R["four"]
        loss = -sum(F["airchina"])
        cards = stat_cards([(f"{100 * F['cn_share']:.0f}%", "of China's passengers: three state-owned groups", BAD),
                            (f"{F['indigo']:.0f}%", "of India's domestic passengers: IndiGo", FUEL),
                            (f"{F['asiana']:.0f}%", "of Asiana Airlines bought by Korean Air, December 2024", BIZ),
                            (f"{100 * F['ek_margin']:.0f}c", "profit per dollar at Emirates, owned by Dubai's government", GOOD)],
                           y=0.4, size=34, span=12.8, columns=True)
        src = source("annual reports of Air China, China Southern and China Eastern for 2025 (HKEX); DGCA, domestic traffic, Jan-Oct "
                     "2025; Korean Air, business report for 2025 (DART); Emirates Group, Annual Report 2025-26", size=12)
        beat(self,
             "Elsewhere the field is just as narrow, and often the owner is a government. <bookmark mark='a'/> In China, "
             "three groups controlled by state-owned holding companies, Air China, China Southern and China Eastern, carried "
             f"about {100 * F['cn_share']:.0f} per cent of the country's passengers in 2025, and Air China lost money in every "
             "one of the last five years. <bookmark mark='b'/> In India, one airline, IndiGo, carries nearly two passengers "
             "in three, and Air India most of the rest. <bookmark mark='c'/> In Korea, Korean Air bought control of Asiana "
             "Airlines at the end of 2024, to help the country's airline industry out of a crisis, its report says. "
             "<bookmark mark='d'/> And in the Gulf, Emirates, owned by the Investment "
             "Corporation of Dubai, kept fifteen cents of every dollar in its latest year, more than any of America's four.",
             base=[src], steps=[cards[0], cards[1], cards[2], cards[3]])

    def recap(self):
        g = VGroup(tx("Fewer airlines", 22, WHITE, bold=True),
                   tx("America went from nine big airlines to four, and the four restrained their growth", 18, SKY),
                   tx("abroad, joint ventures and state owners do what mergers did at home", 18, BIZ),
                   tx("fewer rivals made airlines steadier, not the most profitable link in their own chain", 18, CASH)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.3, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "Fewer airlines, then. <bookmark mark='a'/> In America, mergers cut nine big airlines to four, and the four "
             "learned to hold back seats rather than fight over them. <bookmark mark='b'/> Abroad, joint ventures and "
             "governments did the same work. <bookmark mark='c'/> It made the survivors steadier, and Delta's eight cents on "
             "the dollar is the best of America's four. But even the best of them keeps less, per dollar, than the lessors "
             "who own the planes, and less in a year than American Express pays it for miles.",
             base=[], steps=[g[:2], g[2], g[3]])
