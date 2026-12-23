from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych41.common import *  # noqa: F403


class Causes(VoiceoverScene):
    def construct(self):
        self.card()
        self.genes()
        self.environment()
        self.mothers()

    def card(self):
        card = chapter_card(6, r"Causes", r"Genes, \ environments, \ and a theory that did harm",
                            lit={2003: r"Sullivan et al.", 2016: r"Sekar et al.", 2022: r"Trubetskoy et al."},
                            part=PART, scale=("molecule", "person", "society"), marr=("what",))
        with self.voiceover("Chapter six. Causes."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def genes(self):
        head = heading(r"Many genes, \ each tiny")
        A = axes([-4, 4], [0, 0.45], x_length=5.4, y_length=2.6, xticks=None, yticks=None,
                 xlabel=r"liability: \ genes plus environment", ylabel=r"people", center=[-3.4, 0.6, 0], font_size=13)
        x = np.linspace(-4, 4, 300)
        y = np.exp(-x ** 2 / 2) / np.sqrt(2 * np.pi)
        dens = curve(A.ax, x, y, PERSON, stroke_width=3)
        cut = DashedLine(A.ax.c2p(2.7, 0), A.ax.c2p(2.7, 0.42), color=AUTH, stroke_width=2)
        xt = np.linspace(2.7, 4, 40)
        tail = area_under(A.ax, xt, np.exp(-xt ** 2 / 2) / np.sqrt(2 * np.pi), AUTH, 0.6)
        c_l = label(r"threshold", font_size=13, color=AUTH).next_to(A.ax.c2p(2.7, 0.42), UP, buff=0.06)
        lm = label(r"schematic: \ Part 9's liability-threshold model", font_size=13, color=GREY_B).next_to(
            A, DOWN, buff=0.3)
        rows = rows_of([
            (r"Sullivan, \ Kendler and Neale, \ 2003: \ twin studies put the heritability of liability near 0.8", WHITE),
            (r"Trubetskoy and colleagues, \ 2022: \ 287 regions of the genome, \ each adding a tiny amount of risk", MODEL),
            (r"Sekar and colleagues, \ 2016: \ variants of the immune gene C4 raise risk, \ and C4 marks synapses for "
             r"pruning in adolescence, \ when onset begins", SYMP),
            (r"Part 9's lesson again: \ heritable does not mean fixed, \ and no single gene of large effect", YOU),
        ], 6.0, 19, 0.36).move_to([3.4, -0.2, 0])
        tag = published_tag(r"Sullivan, \ Kendler \& Neale (2003); \ Trubetskoy et al.\ (2022); \ Sekar et al.\ (2016)")
        with self.voiceover(
            "Start with genes. <bookmark mark='a'/> In 2003 Patrick Sullivan, Kenneth Kendler and Michael Neale "
            "pooled the twin studies. They put the heritability of liability to schizophrenia near eighty percent. "
            "<bookmark mark='b'/> The genes behind it are many. In 2022 a consortium led by Vassily Trubetskoy "
            "reported two hundred and eighty-seven regions of the genome, each adding a tiny amount of risk. "
            "<bookmark mark='c'/> One clue to mechanism: in 2016 Aswin Sekar and colleagues showed that variants of "
            "an immune gene, C4, raise risk, and that C4 marks synapses for pruning in adolescence, just when onset "
            "begins. <bookmark mark='d'/> It's Part 9's lesson again. Heritable doesn't mean fixed, and there's no "
            "single gene of large effect."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(lm), Create(dens))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]), FadeIn(cut), FadeIn(tail), FadeIn(c_l))
            for m, r in zip("bcd", rows[1:]):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def environment(self):
        tag = published_tag(r"Marconi et al.\ (2016)")
        with self.voiceover(
            "Environments matter too. <bookmark mark='a'/> Heavy cannabis use: in a 2016 meta-analysis led by Arianna "
            "Marconi, the heaviest users had about four times the odds of a psychotic disorder. Whether cannabis "
            "causes it is still debated. <bookmark mark='b'/> Growing up in a city: higher rates with urban "
            "upbringing, in a dose-response pattern. <bookmark mark='c'/> Migration: higher rates in migrants and "
            "their children, especially where they're a small, excluded minority. <bookmark mark='d'/> And "
            "adversity: childhood trauma and social defeat go with higher risk. <bookmark mark='e'/> All of this is "
            "observational. Confounding and reverse causation are live, and genes and environments are tangled "
            "together."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.person(2.2), B.city(3.6), h=2.6, w=3.6, buff=0.7), r"where and how you live matters too"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"$\times 4$", "#FF7A7A")), r"the heaviest users", size=40), B.pair(B.pic("leaf"), h=2.3, w=3.2), buff=0.9), r"heavy cannabis use: higher odds; cause debated"),
                B.Panel(B.pair(B.city(3.6), B.pic("growth_line"), h=2.6, w=3.6, buff=0.7), r"growing up in a city"),
                B.Panel(B.pair(D.plane(), B.people(1, "#B79CFF", lit=range(1)), h=2.6, w=3.6, buff=0.7), r"moving, and being a small minority"),
                B.Panel(B.pair(B.pic("rain"), D.person(1.4), h=2.6, w=3.6, buff=0.7), r"hardship in childhood"),
                B.Panel(B.pair(B.pic("causal_graph"), B.say_(r"?", "#48D6C8"), h=2.6, w=3.6, buff=0.7), r"but none of this was an experiment"),
            ], tag=tag)
        self.clear_scene()

    def mothers(self):
        tag = historical_tag(r"Fromm-Reichmann (1948)")
        with self.voiceover(
            "One theory of cause did real harm. <bookmark mark='a'/> In 1948 the psychoanalyst Frieda Fromm-Reichmann "
            "wrote of the schizophrenogenic mother, cold and controlling, who was said to cause schizophrenia in her "
            "child. <bookmark mark='b'/> For decades, families were blamed, and mothers treated as the cause of their "
            "children's illness. <bookmark mark='c'/> No evidence supported it. Twin and adoption studies pointed "
            "elsewhere. <bookmark mark='d'/> A theory isn't harmless because it's only a theory. Autism's refrigerator "
            "mother, later in this part, repeated the mistake."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(D.book(1.8), r"a theory that did harm"),
                B.Panel(B.pair(B.say_(r"1948", "#FF7A7A"), B.pic("megaphone"), D.person(2.4), h=2.2, w=3.0, buff=0.6), r"it blamed the mother"),
                B.Panel(B.pair(D.house(1.6), B.pic("calendar"), h=2.6, w=3.6, buff=0.7), r"for decades, families carried it"),
                B.Panel(B.pair(B.crossed(B.pic("two_docs")), B.pic("helix"), h=2.6, w=3.6, buff=0.7), r"no evidence supported it"),
                B.Panel(B.row(D.book(1.8), B.say_(r"$\neq$", "#FF9F43"), B.named(B.pair(B.say_(r"0", "#FF9F43")), r"harm", size=40), buff=0.9), r"no theory is only a theory"),
            ], tag=tag)
        self.clear_scene()
