from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ37.common import *  # noqa: F403

PROBLEMS = [
    r"Rent gradient: \ commuting costs \$1,000 a kilometre a year and a household near the centre has 150 m$^2$. "
    r"\ How fast must floor rent fall with distance?",
    r"Von Th\"unen: \ grain yields 2.6 tons a hectare, \ sells for \$150 a ton, \ costs \$90 to grow and \$1 a "
    r"ton-kilometre to cart. \ Find its bid rent at the market and where it reaches zero.",
    r"Zipf: \ with an exponent of one and a largest city of 20 million, \ how large are the 10th and the 100th?",
    r"Agglomeration: \ with an elasticity of 0.03, \ how much more productive is a worker in a city twice as "
    r"dense? \ Ten times?",
    r"Quality of life: \ with $\alpha$ = 0.3, \ town A's log wage is 0.10 above B's and its log rent 0.40 above. "
    r"\ Which is nicer, \ and by how much?",
    r"Housing: \ demand rises 20\%, \ demand elasticity 1. \ Find the change in price and quantity with supply "
    r"elasticities 0.6 and 3.",
    r"Core and periphery: \ compute the break point for $\mu$ = 0.4 and $\sigma$ = 5.",
    r"$\bigstar$ \ Gibrat with a floor: \ show that a stationary power law has exponent $1/(1 - s_{\min}/\bar s)$.",
]


class Outro(VoiceoverScene):
    def construct(self):
        self.answer()
        self.recap()
        self.problems()
        self.references()
        self.next_part()
        end_screen(self)

    def answer(self):
        q = wrapped_label(ASK, 12.0, 40, E.ACCENT).move_to(UP * 2.2)
        a = wrapped_label(r"Because crowding together makes people more productive, \ through sharing, \ matching "
                          r"and learning, \ and because small advantages compound, \ activity piles up; \ "
                          r"people follow until rents and congestion offset the gains, \ so in equilibrium the "
                          r"places differ more in prices than in welfare. \ Tight housing turns booms into rents, \ "
                          r"and where a child grows up changes the adult.", 11.6, 25, WHITE)
        a.next_to(q, DOWN, buff=0.5)
        S = load("schelling")
        logo = board(S["frames"][-1], size=1.3).next_to(a, DOWN, buff=0.35)
        with self.voiceover(
            "So: why is economic activity piled up in a few places, and what does that do to the people in them? "
            "<bookmark mark='a'/> Because crowding together makes people more productive, through sharing, "
            "matching and learning, and because small advantages compound, activity piles up. People follow until "
            "rents and congestion offset the gains, so in equilibrium places differ more in their prices than in "
            "the welfare of the people who live there. Tight housing turns booms into rents, and where a child "
            "grows up changes the adult."
        ) as vo:
            self.play(FadeIn(q, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=2)
            self.play(FadeIn(logo, lag_ratio=0.002), run_time=1.5)
        self.clear_scene()

    def recap(self):
        S, M, A, Z, C, R, H, B_, W = (load(x) for x in ("schelling", "mono", "agglo", "zipf", "cp", "towns", "housing", "berlin", "wfh"))
        chk = H["chk"]
        items = [
            (B.row(label(rf"{100 * S['start']:.0f}\%", font_size=54, color=GREY_B), B.arrow(0.8), label(rf"{100 * S['final']:.0f}\%", font_size=60, color=TEAL), buff=0.2), r"alike, from mild preferences", TEAL),
            (VGroup(*[Circle(radius=r, stroke_width=0, fill_color=c, fill_opacity=0.9) for r, c in ((0.75, FARM), (0.52, AMENITY), (0.28, GOLD))]), r"rings: land to the top bidder", FARM),
            (B.plot((lambda x: 0.85 * 2.718 ** (-2 * x), RENT), w=2.3, h=1.4), rf"rent falls {M['grad']:.1f}\% a kilometre", CITY),
            (B.row(label(f"{A['naive']:.3f}", font_size=48, color=GREY_B), B.arrow(0.7), label(f"{A['movers']:.3f}", font_size=54, color=WAGE), buff=0.2), r"density's pay, less the talent", WAGE),
            (B.row(B.city(1.5), B.city(0.9), B.city(0.5), buff=0.15, edge=DOWN), r"Zipf's law, from luck", GOLD),
            (D.locomotive(1.9), r"cheap transport can tip a country", RENT),
            (D.scales(1.7), r"wages, rents, amenities balance", AMENITY),
            (D.price_tag("RENT", 1.7), r"booms become rents", RENT),
            (B.row(B.pic("lock", 1.0), D.house(1.2), buff=0.2), r"rent control: helps tenants, shrinks supply", CITY),
            (B.say_(rf"$+{chk['pct']}\%$", GAIN, 76), r"pay, if moved as a child", GAIN),
            (B.say_(rf"${100 * B_['division'][-1]:+.0f}\%$", WHITE, 72), r"near a wall, in the line city", WHITE),
            (B.row(D.laptop(1.3), label(rf"{W['last12']:.0f}\%", font_size=60, color=ROAD), buff=0.2), r"of days, worked from home", ROAD),
        ]
        head = label(r"Part 37, \ in twelve pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part thirty-seven in twelve lines. <bookmark mark='r1'/> Mild preferences sort a board of coins. <bookmark mark='r2'/> Land "
            "goes to whoever bids most, so crops and then commuters arrange themselves in rings, <bookmark mark='r3'/> and rents fall "
            "with distance from the centre; cars spread cities out and lifts build them up. <bookmark mark='r4'/> Density makes workers "
            "more productive, by less than it seems, because talent sorts into cities. <bookmark mark='r5'/> City sizes follow Zipf's "
            "law, which random proportional growth explains. <bookmark mark='r6'/> Falling transport costs can tip a country suddenly "
            "into a core and a periphery. <bookmark mark='r7'/> In spatial equilibrium, wages, rents and amenities move together, <bookmark mark='r8'/> and "
            "local booms become rents, above all where housing is hard to build. <bookmark mark='r9'/> Rent control protects sitting "
            "tenants and shrinks the supply. <bookmark mark='r10'/> Better neighbourhoods raise the earnings of children who move young. "
            "<bookmark mark='r11'/> The Berlin Wall measured how local agglomeration is. <bookmark mark='r12'/> And transport, and now remote work, keep "
            "redrawing the map."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, run_time=40.0, vo=vo, marks=["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12"])
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=19, width=13.0)
        with self.voiceover(
            "The problems. The rent gradient; von Thünen's bid rent; Zipf's arithmetic; agglomeration by the "
            "doubling; quality of life read from prices; housing supply and a demand shock; the break point of the "
            "tomahawk; and a starred derivation of Zipf's law from Gibrat's growth with a floor. Full solutions are "
            "in the part's notes."
        ):
            self.play(FadeIn(ps.head), FadeIn(ps.rows[0], shift=UP * 0.1), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r) for r in ps.rows[1:]], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"Jan Brueckner, \emph{Lectures on Urban Economics} (2011)",
             r"Edward Glaeser, \emph{Triumph of the City} (2011)",
             r"Masahisa Fujita, \ Paul Krugman and Anthony Venables, \emph{The Spatial Economy} (1999)",
             r"Stephen Redding and Esteban Rossi-Hansberg, \ ``Quantitative Spatial Economics'', \emph{Annual Review "
             r"of Economics} 9 (2017)"],
            [r"von Th\"unen (1826); \ Alonso (1964); \ Schelling (1971); \ Rosen (1979); \ Roback (1982)",
             r"Krugman (1991); \ Ciccone and Hall (1996); \ Gabaix (1999); \ Duranton and Puga (2004)",
             r"Baum-Snow (2007); \ Saiz (2010); \ Combes et al.\ (2010); \ Kline and Moretti (2014)",
             r"Ahlfeldt et al.\ (2015); \ Chetty, \ Hendren and Katz (2016); \ Donaldson (2018)",
             r"Diamond, \ McQuade and Qian (2019); \ Hsieh and Moretti (2019); \ Greaney (2026)"])
        with self.voiceover(
            "The reading: Jan Brueckner's lectures for the models; Edward Glaeser's Triumph of the City; Fujita, "
            "Krugman and Venables for core and periphery; and Redding and Rossi-Hansberg's survey of quantitative "
            "spatial models. Then the papers, from von Thünen to the comment of 2026."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        hc = history_card(1992, r"David Card and Alan Krueger", r"New Jersey raises its minimum wage from \$4.25 to "
                          r"\$5.05; \ Pennsylvania, \ next door, \ does not; \ two economists survey the fast-food "
                          r"restaurants on both sides of the border", color=E.ACCENT, width=10.4, font_size=24)
        nxt = VGroup(label(r"Next: \ Part 38 \ $\cdot$ \ Act VIII, \ Work and the State", font_size=30,
                           color=GREY_B),
                     label(r"Work and Wages", font_size=46),
                     label(r"what sets a wage, \ and what happens when the law sets it instead?", font_size=24,
                           color=E.ACCENT)).arrange(DOWN, buff=0.22)
        head = label(r"from where people work \ to what they are paid", font_size=26, color=GREY_A).to_edge(
            UP, buff=0.5)
        VGroup(hc, nxt).arrange(DOWN, buff=0.6).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            "This part asked where people work. The next asks what they are paid, and opens a new act: work and the "
            "state. <bookmark mark='a'/> In 1992 New Jersey raised its minimum wage from four dollars and "
            "twenty-five cents to five dollars and five cents an hour. Pennsylvania, next door, did not. David Card "
            "and Alan Krueger surveyed fast-food restaurants on both sides of the border, before and after. "
            "<bookmark mark='b'/> Part thirty-eight: work and wages. What sets a wage, and what happens when the "
            "law sets it instead?"
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.2))
        self.wait(1.0)
        self.clear_scene()
