from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ12.common import *  # noqa: F403

FUND = "#7EC8F5"
ALGO = "#C9A0FF"


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 16, r"Frontier: \ common owners \ and pricing algorithms", r"What if the rivals share their owners, "
             r"\ or let software set their prices?", "Chapter sixteen. Frontier: common owners and pricing "
             "algorithms.", lit={2018: r"Azar, Schmalz and Tecu", 2020: r"Calvano et al."},
             scale=("firm", "market", "world"), horizon=("a year", "a decade"))
        self.owners()
        self.mhhi()
        self.algorithms()
        self.open()

    def owners(self):
        tag = published_tag(r"Azar, Schmalz and Tecu, JF 73(4) (2018); \ Dennis, Gerardi and Schenone, JF 77(5) "
                            r"(2022)", corner=DR, font_size=16)
        with self.voiceover(
            "Two new worries sit at the frontier. The first is about who owns firms. <bookmark mark='a'/> Index "
            "funds now own a few percent of almost every listed company, which means they own rivals too. "
            "<bookmark mark='b'/> A fund that owns both airlines on a route gains little when one wins passengers "
            "from the other, so if owners steer firms at all, they might steer them away from competing. "
            "<bookmark mark='c'/> In 2018 Jose Azar, Martin Schmalz and Isabel Tecu reported that on American air "
            "routes, fares were higher where common ownership was higher. <bookmark mark='d'/> In 2022 Patrick "
            "Dennis, Kristopher Gerardi and Carola Schenone argued that the link came from the market shares built "
            "into the measure, not from ownership. <bookmark mark='e'/> The original authors dispute that reply, "
            "and the question remains open."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(*[B.note_(t, E.ACCENT, 90, 1.8) for t in "12"], buff=1.4), r"two new worries", E.ACCENT),
                B.Panel(B.row(D.fund_jar(2.6), B.arrow(), B.many(lambda j: B.tower(1.6), 6, 6, 0.3), buff=0.8), r"index funds own a slice of nearly everyone", ENTRANT),
                B.Panel(B.row(D.plane(2.8), D.fund_jar(2.0), D.plane(2.8), buff=0.7), r"own both, and why would you want them to fight?", ENTRANT),
                B.Panel(B.row(label(r"2018", font_size=120, color=HOLD), D.plane(2.6), D.price_tag("$$$", 2.2), buff=0.8), r"fares higher where owners are shared", HOLD),
                B.Panel(B.row(label(r"2022", font_size=120, color=COMPETE), D.magnifier(1.2), B.crossed(D.fund_jar(2.0)), buff=0.9), r"or is it the shares inside the measure?", COMPETE),
                B.Panel(B.row(D.person(2.2, color=HOLD), B.pic("speech", 2.0), D.person(2.2, color=COMPETE), buff=0.8), r"disputed, and still open", GREY_A),
            ], tag=tag)
        self.clear_scene()

    def mhhi(self):
        c = load("common")
        xs = np.array(c["xs"])
        ax = plane([0, 0.5], [4800, 10200], center=LEFT * 3.0 + DOWN * 0.3, x_length=6.0, y_length=4.6,
                   xticks=[0, 0.1, 0.28, 0.5], yticks=[5000, 7500, 10000], xlabel=r"share of each airline held by "
                   r"the common funds", ylabel=r"modified HHI", font_size=16, xfmt=lambda v: f"{100 * v:.0f}\\%",
                   yfmt=lambda v: f"{v:,.0f}".replace(",", "{,}"))
        a = ax.ax
        one = path(ax, xs, c["curve_one"], color=FUND, width=3.5)
        many = path(ax, xs, c["curve_many"], color=CARTEL, width=3.5)
        ol_ = label(r"the rest held by one owner", font_size=15, color=FUND).next_to(a.c2p(0.25, 5700), UP,
                                                                                    buff=0.15)
        ml_ = label(r"the rest held by a thousand small ones", font_size=15, color=CARTEL).next_to(
            a.c2p(0.32, 9450), DOWN, buff=0.1)
        cs = c["common_share"]
        d1 = Dot(a.c2p(cs, c["mhhi_one"]), radius=0.08, color=FUND)
        d2 = Dot(a.c2p(cs, c["mhhi_many"]), radius=0.08, color=CARTEL)
        side = VGroup(
            label(r"O'Brien and Salop (2000): \\ the modified HHI adds what each firm's \\ owners gain from its rivals' "
                  r"profits", font_size=21),
            label(rf"two airlines, \ half the market each: \\ HHI {c['hhi']:,.0f}".replace(",", "{,}"), font_size=21,
                  color=GREY_A),
            label(rf"{c['funds']} funds own {100 * c['stake']:.0f}\% of each: \ {100 * cs:.0f}\% in common",
                  font_size=21, color=FUND),
            label(rf"rest with one owner: \ MHHI {c['mhhi_one']:,.0f}; \\ rest dispersed: \ {c['mhhi_many']:,.0f}, \ "
                  r"nearly a merger".replace(",", "{,}"), font_size=21, color=CARTEL),
            label(r"the same holdings, \ two answers: \\ it depends on who actually controls the firm", font_size=21,
                  color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        tag = published_tag(r"O'Brien and Salop, Antitrust Law Journal 67 (2000); \ the numbers: \ Agora", corner=DR,
                            font_size=13)
        with self.voiceover(
            "How would one measure the effect? <bookmark mark='a'/> Daniel O'Brien and Steven Salop's modified "
            "Herfindahl index adds to the usual index what each firm's controlling owners gain from its rivals' "
            "profits. <bookmark mark='b'/> Take two airlines with half the market each, an ordinary index of five "
            "thousand. <bookmark mark='c'/> Four funds each own seven percent of both, so twenty-eight percent of "
            "each airline is held in common. <bookmark mark='d'/> If the rest of each airline belongs to one large "
            "owner, the modified index rises only to about five thousand one hundred and eighty. If the rest is "
            "spread over a thousand small shareholders, the funds control both firms, and the index reaches nearly "
            "ten thousand, almost a merger. <bookmark mark='e'/> The same holdings give two answers. It depends on "
            "who actually controls the firm, which is exactly what the two sides dispute."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(Create(one), Create(many), FadeIn(ol_), FadeIn(ml_), FadeIn(d1), FadeIn(d2), FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def algorithms(self):
        tag = published_tag(r"Calvano et al., AER 110(10) (2020); \ Assad et al., JPE 132(3) (2024)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "The second worry is software. <bookmark mark='a'/> In 2020 Emilio Calvano, Giacomo Calzolari, Vincenzo "
            "Denicolo and Sergio Pastorello let two simple learning algorithms set prices against each other, over "
            "and over. <bookmark mark='b'/> They had no instruction to collude and no way to communicate, yet they "
            "learned to price above the competitive level. <bookmark mark='c'/> And they learned to answer a price "
            "cut with a short price war before returning to the high price: chapter eight's punishment, discovered "
            "by trial and error. <bookmark mark='d'/> Is it happening? In 2024 Stephanie Assad, Robert Clark, Daniel "
            "Ershov and Lei Xu studied German petrol stations that adopted pricing software. "
            "<bookmark mark='e'/> Adoption raised margins only for stations that had rivals, and in markets of two "
            "or three stations, only when all of them adopted."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("robot_head", 2.6), D.price_tag("$", 2.4), buff=1.0), r"the second worry is software", E.ACCENT),
                B.Panel(B.row(B.pic("robot_head", 2.4), B.pic("repeat", 1.9), B.pic("robot_head", 2.4), buff=0.8), r"2020: two simple learners set prices, over and over", ENTRANT),
                B.Panel(B.row(B.crossed(B.pic("speech", 2.0)), B.arrow(), D.price_tag("$$$", 2.8), buff=0.9), r"no instruction, no messages, and high prices", CARTEL),
                B.Panel(B.plot((lambda x: 0.75 if x < 0.3 else min(0.75, 0.25 + 1.1 * (x - 0.3)), CARTEL), names=((r"a cut", 0.3, 0.12, HOLD),)), r"a cut, a short war, then back up (schematic)", HOLD),
                B.Panel(B.row(D.car(2.6), D.price_tag("PETROL", 2.6), B.pic("robot_head", 1.9), buff=0.8), r"2024: German stations bought pricing software", PUMP),
                B.Panel(B.row(B.named(VGroup(B.pic("robot_head", 1.4), D.car(1.6)).arrange(RIGHT, buff=0.2), r"one adopts: no change", GREY_A, 42), B.named(VGroup(B.pic("robot_head", 1.4), B.pic("robot_head", 1.4)).arrange(RIGHT, buff=0.3), r"all adopt: margins rise", HOLD, 42), buff=1.8), r"in markets of two or three", HOLD),
            ], tag=tag)
        self.clear_scene()

    def open(self):
        tag = published_tag(r"U.S. v.\ RealPage (M.D.N.C., filed 2024; proposed settlement, November 2025)",
                            corner=DR, font_size=16)
        with self.voiceover(
            "Open questions follow. <bookmark mark='a'/> Is it an agreement when rivals hand their prices to the "
            "same software? In 2024 the Justice Department sued RealPage, alleging that its software recommended "
            "rents to competing landlords using their private data; in November 2025 the company agreed to a proposed "
            "settlement that stops it using rivals' current private data. <bookmark mark='b'/> Should funds that "
            "own rivals be limited, or their votes? <bookmark mark='c'/> Can regulators audit an algorithm's prices "
            "the way the F B I once listened to a cartel's tapes? <bookmark mark='d'/> Platforms, and how to measure "
            "market power directly, are Parts forty-four and forty-three."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.6), label("?", font_size=170, color=E.ACCENT), buff=0.8), r"open questions", E.ACCENT),
                B.Panel(B.row(B.many(lambda j: D.house(1.0), 4, 2, 0.25), B.arrow(), B.pic("robot_head", 2.2), B.arrow(), D.price_tag("RENT", 2.4), buff=0.6), r"sharing software: is that an agreement?", CARTEL),
                B.Panel(B.row(D.fund_jar(2.4), B.crossed(D.certificate(2.6, title="VOTE")), buff=1.1), r"should funds that own rivals be limited?", ENTRANT),
                B.Panel(B.row(D.magnifier(1.3), B.pic("robot_head", 2.4), D.headphones(1.8), buff=0.9), r"can an algorithm be listened in on?", LEADER),
                B.Panel(B.row(B.named(D.phone(2.2), r"Part 44", GREY_B, 46), B.named(B.pic("gauge_face", 2.0), r"Part 43", GREY_B, 46), buff=2.0), r"platforms, and measuring market power", GREY_B),
            ], tag=tag)
        self.clear_scene()
