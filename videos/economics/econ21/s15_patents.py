from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ21.common import *  # noqa: F403


class Patents(VoiceoverScene):
    def construct(self):
        card(self, 13, r"Patents, \ prizes and public research", r"What does the evidence say moves innovation?",
             "Chapter thirteen. Patents, prizes and public research.",
             lit={1714: r"the Longitude prize", 2005: r"Moser", 2013: r"Williams"}, scale=("firm", "nation"),
             horizon=("decades",))
        self.bargain()
        self.evidence()

    def bargain(self):
        cards = point_cards([
            (r"patents", r"a temporary monopoly \\ in exchange for disclosure", IDEA, "seal"),
            (r"prizes", r"pay for a result, \\ then give it away: \\ the Longitude prize of 1714", LIGHT, "trophy"),
            (r"public research", r"pay scientists directly; \\ publish everything", INST, "flask"),
            (r"secrecy", r"keep the recipe; \\ no disclosure at all", WEDGE, "lock"),
        ], width=12.6, cols=2, font_size=22, fill=5.5).move_to(DOWN * 0.15)
        head = label(r"four ways to pay for ideas", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Chapter two showed that ideas must be paid for somehow. Societies have four ways. "
            "<bookmark mark='a'/> Patents: a monopoly for about twenty years, in exchange for publishing how the "
            "invention works. <bookmark mark='b'/> Prizes: pay for a result and give it to everyone, like the "
            "British Parliament's Longitude prize of 1714 for a way to find a ship's longitude at sea. "
            "<bookmark mark='c'/> Public research: pay scientists directly and publish what they find. "
            "<bookmark mark='d'/> And secrecy, which pays the inventor but tells the world nothing."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def evidence(self):
        tag = published_tag(r"Moser, AER 95(4) (2005); \ Williams, JPE 121(1) (2013): \ 1--27", corner=DR,
                            font_size=16)
        with self.voiceover(
            "Which works best is an empirical question, and a few natural experiments have answered parts of it. "
            "<bookmark mark='a'/> Petra Moser studied the inventions shown at the world's fairs of 1851 and 1876. "
            "Inventors from countries without patent laws were not obviously less inventive, but concentrated in industries "
            "where secrets could be kept, like scientific instruments and food processing. "
            "<bookmark mark='b'/> Patents shifted the direction of invention more than its rate. "
            "<bookmark mark='c'/> Heidi Williams studied the human genome. Genes first sequenced by the private "
            "firm Celera were covered by its intellectual property for up to two years; genes sequenced by the "
            "public project were free. The Celera genes saw twenty to thirty percent less subsequent research and "
            "product development, and the gap persisted. <bookmark mark='d'/> Protection meant to reward the first "
            "inventor can block the next, cutting exactly the spillover that makes research valuable. "
            "<bookmark mark='e'/> How large that value is, and what public money does with it, come next."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.certificate(2.8, title="PATENT"), D.flask(2.4), buff=1.0), r"which works best? ask nature", E.ACCENT),
                B.Panel(B.row(D.ferris_wheel(2.8) , B.named(D.magnifier(0.9), r"instruments", GREY_A, 38), B.named(D.can(1.6), r"food", GREY_A, 38), buff=1.2), r"world's fairs: no patents, so keep it secret", GREY_A),
                B.Panel(B.row(B.pic("two_paths", 2.8), B.pic("light_bulb", 2.0), buff=1.0), r"patents steer invention more than speed it", IDEA),
                B.Panel(B.bars([(100, r"public genes", "", IDEA), (75, r"$-20$ to $30\%$", r"Celera's genes", HOLD)], width=1.8, buff=2.6), r"later research on each", HOLD),
                B.Panel(B.row(B.pic("light_bulb", 1.9), B.pic("lock", 1.9), B.crossed(B.arrow(1.8)), B.pic("light_bulb", 1.9).set_opacity(0.35), buff=0.6), r"rewarding the first can block the next", HOLD),
                B.Panel(B.row(D.capitol(2.6), D.price_tag("?", 2.4), buff=1.0), r"next: how big, and what public money does", GREY_B),
            ], tag=tag)
        self.clear_scene()
