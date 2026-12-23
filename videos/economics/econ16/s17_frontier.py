from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ16.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ new auctions, \ new bidders", r"What happens "
             r"when the seller can cheat, \ the bidders are machines, \ and the goods must be bought back first?",
             "Chapter fifteen. Frontier: new auctions, new bidders.",
             lit={2017: r"the incentive auction", 2019: r"display ads go first-price", 2020: r"Akbarpour and Li"},
             scale=("market", "nation"), horizon=("a decade",))
        self.incentive()
        self.credible()
        self.machines()
        self.open_q()

    def incentive(self):
        f = load("spectrum")["fcc"]
        hc = history_card(2017, r"the FCC's broadcast incentive auction", r"buy the airwaves back from television "
                          r"stations, \ and sell them to phone companies, \ at once", color=SECOND, width=11.6,
                          font_size=24, pic="tv").to_edge(UP, buff=0.4)
        left = VGroup(
            label(r"the reverse auction", font_size=28, color=FIRST),
            flush(r"a falling clock: \ each station \\ stays, \ or sells its channel", font_size=23, color=GREY_A),
            flush(r"a computer checks, \ at every step, \\ that the stations left can be \\ repacked into fewer "
                  r"channels", font_size=23, color=GREY_A),
            flush(rf"\${f['reverse_bn']:.2f} billion \\ to {f['stations']} stations", font_size=28, color=FIRST),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        right = VGroup(
            label(r"the forward auction", font_size=28, color=SECOND),
            flush(r"a rising clock: \\ phone companies bid \\ for the freed spectrum", font_size=23, color=GREY_A),
            flush(r"if the sale didn't cover the purchase, \\ try again, \ clearing less",
                  font_size=23, color=GREY_A),
            flush(rf"\${f['forward_bn']:.1f} billion; \\ {f['mhz']} MHz cleared", font_size=28, color=SECOND),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        VGroup(left, right).arrange(RIGHT, buff=1.4, aligned_edge=UP).next_to(hc, DOWN, buff=0.45)
        foot = label(r"Milgrom and Segal: \ a falling clock is ``obviously strategy-proof'': \ stay while the price "
                     r"beats your value", font_size=22, color=E.ACCENT).to_edge(DOWN, buff=0.75)
        tag = published_tag(r"FCC, Auction 1000 (2017); \ Milgrom and Segal, JPE 128(1) (2020)", corner=DR,
                            font_size=12)
        with self.voiceover(
            "The largest design problem yet was the FCC's incentive auction, which closed in April 2017. The "
            "spectrum phone companies wanted was being used by television stations, so the auction had to buy it "
            "back and sell it on, at the same time. <bookmark mark='a'/> In the reverse auction, a clock offered each "
            "station a falling price for its channel, and each decided whether to stay on the air or sell. At every "
            "step a computer checked that the stations still broadcasting could be repacked into fewer channels, "
            "a hard puzzle, solved again and again. It paid ten billion dollars to a hundred and seventy-five "
            "stations. <bookmark mark='b'/> In the forward auction, phone companies bid on a rising clock for the "
            "spectrum freed. If their bids did not cover what the stations were paid, the auction tried again, "
            "aiming to clear less spectrum, stage by stage, until they did: nineteen point eight billion dollars, "
            "for eighty-four megahertz. <bookmark mark='c'/> Paul Milgrom and Ilya Segal "
            "designed the clocks so that a station's best plan was plain even to someone who does not trust game "
            "theory: stay in while the price beats your value. Such an auction is called obviously "
            "strategy-proof."
        ) as vo:
            self.play(FadeIn(hc, shift=UP * 0.2), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(left))
            vo.wait_until("b")
            self.play(FadeIn(right))
            vo.wait_until("c")
            self.play(FadeIn(foot))
        self.clear_scene()

    def credible(self):
        tag = published_tag(r"Akbarpour and Li, Econometrica 88(2) (2020)", corner=DR, font_size=16)
        with self.voiceover(
            "Chapter three's poet comes back. <bookmark mark='a'/> In 2020 Mohammad Akbarpour and Shengwu Li asked "
            "which auctions a seller cannot cheat in without being caught. <bookmark mark='b'/> In a sealed "
            "second-price auction, a seller can slip in a fake bid just below the winner's, and nobody can tell. "
            "<bookmark mark='c'/> They proved that among the auctions that raise the most, the first-price auction "
            "is the only sealed one that is credible, since the winner pays what it bid, whatever else was "
            "written. <bookmark mark='d'/> And the ascending clock is the only credible one in which honest bidding "
            "is dominant, since everyone sees the price rise. <bookmark mark='e'/> The market had found the same "
            "thing. In 2019 the big exchanges that sell display advertisements on websites moved from second price "
            "to first. <bookmark mark='f'/> Among the reasons: advertisers, bidding through many layers of software, "
            "could not check the second price they were charged."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.person(2.8, color=GREY_A), D.book(2.0), buff=0.7), r"the poet's problem again", E.ACCENT),
                B.Panel(B.row(D.gavel(2.8), B.pic("mask", 2.6), buff=1.4), r"which auctions can a seller not rig?", E.ACCENT),
                B.Panel(B.bars([(100, r"100", r"your bid", YOU), (99, r"99", r"a fake", HOLD), (60, r"60", r"the real second", GREY_B)], width=1.6, buff=1.6), r"second price: a fake bid nobody can spot", HOLD),
                B.Panel(B.row(B.pic("envelope", 2.6), B.bubble(r"I pay what I bid", FIRST, 46), buff=0.6), r"first price: nothing to fake", FIRST),
                B.Panel(B.row(D.gavel(2.8), B.people(4, SECOND, 1.6), buff=1.2), r"an open clock: everyone sees the price rise", SECOND),
                B.Panel(B.then(B.note_(r"second price", SECOND, 46), B.note_(r"first price", FIRST, 46)), r"2019: the ad exchanges switch", E.ACCENT),
                B.Panel(B.row(D.person(2.4, color=YOU), *[B.note_(r"software", GREY_B, 34) for _ in range(3)], label("?", font_size=120, color=HOLD), buff=0.35), r"the buyers could not check what they were charged", GREY_A),
            ], tag=tag)
        self.clear_scene()

    def machines(self):
        tag = published_tag(r"Aggarwal, Badanidiyuru and Mehta, WINE (2019); \ Amin, Rostamizadeh and Syed, NeurIPS "
                            r"(2013)", corner=DR, font_size=16)
        with self.voiceover(
            "The bidders are changing too. <bookmark mark='a'/> Most advertisers no longer choose bids. They set a "
            "budget and a target, so many dollars of sales per dollar spent, and the platform's software bids for "
            "them in every auction. <bookmark mark='b'/> That software buys as much value as it can, subject to the "
            "target. It does not maximize profit, which is what every theorem in this part assumed. "
            "<bookmark mark='c'/> And with such bidders, even Vickrey's auction loses its dominant strategy. "
            "<bookmark mark='d'/> What survives is a guarantee: Gagan Aggarwal, Ashwinkumar Badanidiyuru and Aranyak "
            "Mehta showed in 2019 that with these bidders, Vickrey's rule still delivers at least half the best "
            "possible value. <bookmark mark='e'/> Sellers are learning too, and that has its own trap: a seller "
            "who sets tomorrow's reserve from today's bids gives bidders a reason to bid low today, to lower "
            "tomorrow's reserve."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(2.6, color=GREY_B), B.arrow(), D.laptop(3.2), buff=0.7), r"the bidders are changing", E.ACCENT),
                B.Panel(B.row(B.note_(r"budget", ALLPAY, 50), B.note_(r"target", ALLPAY, 50), B.arrow(), D.laptop(3.0), buff=0.5), r"you set a budget; software bids", ALLPAY),
                B.Panel(B.row(B.named(B.coins(6, 2.4), r"the most value", ALLPAY, 38), B.named(B.crossed(B.coins(3, 1.6, color=GREY_C)), r"not profit", HOLD, 38), buff=2.4), r"it isn't after what the theorems assumed", HOLD),
                B.Panel(B.crossed(B.note_(r"bid your value", SECOND, 70)), r"even Vickrey's advice fails", HOLD),
                B.Panel(B.donut(0.5, E.ACCENT, says=r"$\geq \frac{1}{2}$"), r"what survives: half the best, at least", E.ACCENT),
                B.Panel(B.then(B.named(B.coins(2, 1.2, color=YOU), r"low bid today", YOU, 36), B.named(D.price_tag("low", 2.0, color=RESERVE), r"low reserve tomorrow", RESERVE, 36), buff=0.8), r"and learning sellers get gamed", RESERVE),
            ], tag=tag)
        self.clear_scene()

    def open_q(self):
        with self.voiceover(
            "So the frontier has open questions. <bookmark mark='a'/> When software bids against software, what "
            "equilibrium do they reach, if any? <bookmark mark='b'/> Can a seller learn the right reserve without "
            "being gamed, and how quickly? <bookmark mark='c'/> How should auctions sell things that come in "
            "packages, such as computing power, spectrum, or electricity across hours? <bookmark mark='d'/> And "
            "when a design is copied from one country or one market to another, how do we know it fits the new "
            "bidders? The Dutch learned that one the expensive way."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.gavel(2.8), label(r"?", font_size=200, color=E.ACCENT), buff=1.0), r"open questions", E.ACCENT),
                B.Panel(B.row(D.laptop(3.2), label(r"vs", font_size=70), D.laptop(3.2), buff=0.8), r"machines against machines", GREY_A),
                B.Panel(B.row(D.price_tag("?", 2.4, color=RESERVE), B.pic("mask", 2.6), buff=1.4), r"can a seller learn without being gamed?", RESERVE),
                B.Panel(B.row(D.server_rack(2.8), D.cell_tower(2.8), B.pic("light_bulb", 2.0), buff=1.4), r"how to sell things that come in packages?", SECOND),
                B.Panel(B.row(D.blueprint(2.8), B.arrow(), D.blueprint(2.8), label("?", font_size=130, color=HOLD), buff=0.6), r"a copied design may not fit", HOLD),
            ])
        self.clear_scene()
