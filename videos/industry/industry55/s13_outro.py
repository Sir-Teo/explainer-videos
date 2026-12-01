from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("a league sells a contest, which rivals must make together", CLUB),
                 ("so rivals agree rules: shared rights, shared money, caps, drafts", TV),
                 ("the law allows it, by statute or by bargaining with the players", GATE),
                 ("the rules move money between owners, players, fans and taxpayers", PLAYER),
                 ("and beside the leagues, live shows earn on fees, not on stage", LIVE)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "So why are sports leagues allowed to run as cartels, and who pays for it? <bookmark mark='a'/> Because a league "
             "sells a contest, and rivals must make it together. <bookmark mark='b'/> So they agree rules no other industry "
             "could: one seller for the rights, shared money, caps and drafts. <bookmark mark='c'/> The law allows it, by a "
             "statute of 1961 for television and by bargaining with the players for the rest. <bookmark mark='d'/> The rules "
             "move money between owners, players, fans and, through stadiums, taxpayers. <bookmark mark='e'/> And beside the "
             "leagues, live entertainment earns its profits on the fees and the sponsors, not on the stage.",
             base=[head("Rivals who share")], steps=list(g))

    def numbers(self):
        H, L, S, Lv = R["hook"], R["leagues"], R["stadiums"], R["live"]
        c1 = stat_cards([(mn(H["national"], 1), "the Packers' share of the NFL's national money", TV),
                         (f"£{get('mu55.pl_rights'):.1f}bn", "the Premier League's four-year domestic rights", CLUB),
                         (f"{L['mu_ratio']:.0f}%", "of Manchester United's revenue on players' wages and fees", PLAYER)],
                        y=1.1, size=30, span=12.4)
        c2 = stat_cards([(mn(S["public"]), "public money in the Braves' ballpark", PUBLIC),
                         (f"{100 * Lv['seg']['concerts'][1] / Lv['seg']['concerts'][0]:.1f}%", "Live Nation's operating margin on concerts", LIVE)],
                        y=-1.3, size=30, span=9.6)
        src = source("Packers' report; Manchester United 20-F; Braves Holdings and Live Nation 10-Ks", size=12)
        beat(self,
             f"Five numbers to keep. <bookmark mark='a'/> {H['national']:.0f} million dollars of national money for a club in a "
             f"small Wisconsin city. <bookmark mark='b'/> {get('mu55.pl_rights'):.1f} billion pounds for four years of English "
             f"football on British screens. <bookmark mark='c'/> {L['mu_ratio']:.0f} per cent of a great club's revenue spent on "
             f"players' wages and transfer fees. <bookmark mark='d'/> {S['public']:.0f} million dollars of public money for one "
             "ballpark. <bookmark mark='e'/> And less than half a cent of profit on each dollar of concert tickets.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.trophy(1.6).move_to([-4.2, 0.4, 0])
        b = draw.stadium(2.6).move_to([0, 0.4, 0])
        c = draw.ticket(1.8, TICKET, "ADMIT ONE").move_to([4.2, 0.4, 0])
        nxt = tx("Next: Part 56, The Energy Transition", 26, GATE, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("A trophy, a stadium and a ticket: what the rivals compete for, what the public helps build, and what "
                            "the fans pay. Next time, Act Ten begins, and the series reads its industries as one system: the "
                            "energy transition."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
