from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("an hour offshore costs a quarter of one in America", OFFSHORE),
                 ("the firms sell billed person-months, by the hundred thousand", ONSITE),
                 ("fixed prices hand the winner of a bid the risk, and the curse", CLIENT),
                 ("agencies sell a spread on a wage, and swing with the economy", TEMP),
                 ("and a business priced by the head must learn to price outcomes", MARGIN)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "Back to the bank in New York whose code is written in Bengaluru. So how did selling other people's hours across a border become a two-hundred-billion-dollar export? "
             "<bookmark mark='a'/> Because an hour of skilled work offshore costs about a quarter of one in America. "
             "<bookmark mark='b'/> Because firms learned to run hundreds of thousands of people as a machine for billing "
             "person-months. <bookmark mark='c'/> Because clients pushed the risk onto them with fixed prices, and they learned "
             "to bid. <bookmark mark='d'/> At home, agencies sell a spread on a wage and swing with every cycle. "
             "<bookmark mark='e'/> And now a business priced by the head must learn to price outcomes.",
             base=[head("Hours across a border")], steps=list(g))

    def numbers(self):
        H, A, Cl, S = R["hook"], R["arbitrage"], R["called"], R["staffing"]
        c1 = stat_cards([(f"${H['ind25']:.0f}bn", "India's computer-services exports, 2025", OFFSHORE),
                         (f"{usd(A['us_dev'])} vs {usd(A['cost_per'])}", "an American developer against an offshore professional", ONSITE),
                         (f"{get('in54.onsite'):.0f}%", "of Infosys's effort onsite", CLIENT)], y=1.1, size=28, span=12.4)
        c2 = stat_cards([(f"{S['peak22']:.2f}m to {S['last']:.2f}m", "American temporary help jobs, 2022 peak to 2026", TEMP),
                         ("-78%", "computer programmers in America since 2004", COST)], y=-1.3, size=28, span=9.6)
        src = source("World Bank; BLS; Infosys 20-F; FRED", size=12)
        beat(self,
             "What to carry away. <bookmark mark='a'/> India now sells the world about two hundred billion dollars of "
             "computer services a year. <bookmark mark='b'/> An offshore engineer costs a firm about a quarter of an American "
             "developer's pay. <bookmark mark='c'/> Nearly a quarter of the work is still done at the client's site. "
             "<bookmark mark='d'/> Temporary jobs in America have fallen by a fifth since 2022, without a recession. "
             "<bookmark mark='e'/> And nearly four in five American computer-programming jobs have gone since 2004.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.satellite_dish(1.8).move_to([-4.2, 0.3, 0])
        b = draw.headset(1.8).move_to([0, 0.4, 0])
        c = draw.passport(1.2).move_to([4.2, 0.3, 0])
        nxt = tx("Next: Part 55, Sports and Live Entertainment", 26, STOCK, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("Now an industry whose product cannot be sent down a wire at all. Green Bay, Wisconsin, is a small city. Yet its "
                            "football club, owned by its fans, receives the same share of the league's television money as the clubs of New "
                            "York and Los Angeles, because the whole league sells its games together. How can rivals agree to share like "
                            "that, and who pays for it? Next time: sports and live entertainment."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
