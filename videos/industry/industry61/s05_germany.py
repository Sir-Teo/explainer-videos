from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class Germany(VoiceoverScene):
    def construct(self):
        card(self, 4, "Germany", "What changes when workers sit on the board?",
             "Chapter four. Germany. Steel made by companies whose boards are half workers.",
             lit=("make", "moat"))
        self.output()
        self.montan()
        self.law1976()
        self.why()
        self.exports()
        self.jobs()
        self.lesson_()

    def output(self):
        S = R["steel"]["series"]["germany"]
        ser = {"Germany": ({float(y): v for y, v in S.items()}, DE)}
        ch = line_chart(ser, x=(1992, 2025), y=(0, 60), xticks=[1992, 2000, 2010, 2020, 2025], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="German crude steel, million tonnes",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        pk = max(S, key=S.get)
        m = marker(ch.ax, pk, S[pk], f"{pk}: {S[pk]:.1f}", DE, side=UP)
        src = source("World Steel Association, Steel Statistical Yearbooks and World Steel in Figures", size=12)
        beat(self,
             f"<bookmark mark='a'/> Germany is the European Union's largest steelmaker. It made {S[1992]:.0f} million tonnes in 1992, "
             f"<bookmark mark='b'/> {S[pk]:.0f} million at its peak in {pk}, and {S[2025]:.0f} million in 2025: a slow "
             "decline, with no collapse and no boom.",
             base=[ch.frame, src], steps=[ch.lines["Germany"], m])

    def montan(self):
        seats = VGroup()
        cols = [OLD] * 5 + [LIVE] * 5 + [NEW]
        for i, c in enumerate(cols):
            seats.add(Circle(radius=0.32, stroke_width=0, fill_color=c, fill_opacity=1).move_to([-3.6 + 0.72 * i, 0.9, 0]))
        lab = VGroup(tx("4 shareholders' representatives + 1", 16, OLD).move_to([-2.2, -0.1, 0]),
                     tx("4 workers' representatives + 1", 16, LIVE).move_to([1.4, -0.1, 0]),
                     tx("1 more, from neither side", 16, NEW).move_to([3.4, -0.55, 0]))
        hd = tx("A coal or steel company's supervisory board, by the law of 1951", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Montan-Mitbestimmungsgesetz of 21 May 1951, section 4", size=12)
        beat(self,
             "<bookmark mark='a'/> In 1951 West Germany passed a law for its coal and steel companies alone. Their "
             f"supervisory boards have {int(get('de61.montan'))} members: four representatives of the shareholders and one "
             "further member, four of the workers and one further member, <bookmark mark='b'/> and one more, who may belong "
             "to neither side. The workers have as many seats as the owners.",
             base=[hd, src], steps=[VGroup(seats[:10], lab[0], lab[1]), VGroup(seats[10], lab[2])])

    def law1976(self):
        c = stat_cards([(f"{int(get('de61.mitb')):,}", "employees: above this, the 1976 law applies", NEW),
                        ("6, 8 or 10", "seats each for shareholders and workers, by size", LIVE)], y=0.6, size=38, span=10.0)
        src = source("Mitbestimmungsgesetz of 1976, sections 1 and 7", size=12)
        beat(self,
             "<bookmark mark='a'/> In 1976 a second law extended a version of it to every large company: those that "
             f"normally employ more than {int(get('de61.mitb')):,} people. <bookmark mark='b'/> Their supervisory boards have "
             "equal numbers of shareholders' and workers' members, six, eight or ten each, with some of the workers' seats "
             "for union representatives.",
             base=[src], steps=list(c))

    def why(self):
        lines = [("closing a plant is negotiated on the board, not announced to it", LIVE),
                 ("layoffs are slower; short-time work spreads the cuts", OLD),
                 ("investment plans have to carry the workers' side", NEW),
                 ("Run it: Germany's rules cut fewer jobs in the slump than America's", DE)]
        lines_beat(self,
                   "<bookmark mark='a'/> What it changes, in this series' reading. Closing a plant is negotiated on the "
                   "board rather than announced to it. <bookmark mark='b'/> Layoffs come more slowly, and hours are cut before "
                   "jobs. <bookmark mark='c'/> Investment plans need the workers' side to carry them. <bookmark mark='d'/> In "
                   "Run it's terms, Germany's rules cut "
                   f"{R['run']['res']['Germany']['slump_job_cut']:.0f} per cent of jobs in the slump against America's "
                   f"{R['run']['res']['America']['slump_job_cut']:.0f}.",
                   lines, "this series' reading; the Works")

    def exports(self):
        F = R["finance"]
        c = stat_cards([(f"{F['germany']['exports'][1]:.0f}%", "of Germany's output exported", DE),
                        (f"{F['germany']['manuf'][1]:.1f}%", "of its output from manufacturing", NEW),
                        (f"{F['us']['exports'][1]:.0f}%", "America's exports, for comparison", US)], y=0.6, size=38, span=12.0)
        src = source("World Bank, World Development Indicators", size=12)
        beat(self,
             f"<bookmark mark='a'/> Germany sells abroad: {F['germany']['exports'][1]:.0f} per cent of its output is "
             f"exported, <bookmark mark='b'/> and manufacturing makes {F['germany']['manuf'][1]:.1f} per cent of it. "
             f"<bookmark mark='c'/> America exports {F['us']['exports'][1]:.0f} per cent. In this series' reading, German "
             "steel goes into cars, machines and trucks sold all over the world, so it rises and falls with the world's "
             "orders.",
             base=[src], steps=list(c))

    def jobs(self):
        F = R["finance"]
        c = stat_cards([(f"{F['germany']['jobs91']:.0f}%", "of German jobs in industry, 1991", OLD),
                        (f"{F['germany']['jobs'][1]:.0f}%", f"in {F['germany']['jobs'][0]}", DE)], y=0.6, size=40, span=8.0)
        src = source("World Bank, World Development Indicators (modelled ILO estimates)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Industry's share of German jobs fell from {F['germany']['jobs91']:.0f} per cent in 1991 "
             f"<bookmark mark='b'/> to {F['germany']['jobs'][1]:.0f} per cent. In this series' reading, co-determination "
             "slowed the decline of steelmaking; it did not stop it.",
             base=[src], steps=list(c))

    def lesson_(self):
        S = R["steel"]["series"]["germany"]
        lesson(self, "Germany",
               [("since 1951, coal and steel boards have as many workers as owners", LIVE),
                ("since 1976, so do the boards of all large companies, nearly", OLD),
                ("slower layoffs; a slow decline rather than a collapse", DE),
                (f"steel: {S[1992]:.0f}m tonnes in 1992, {S[2025]:.0f}m in 2025", NEW)],
               "So: <bookmark mark='a'/> since 1951 Germany's coal and steel companies have had as many workers as owners on "
               "their boards; <bookmark mark='b'/> since 1976, nearly so for all large companies. <bookmark mark='c'/> The "
               "result, in this series' reading, is slower layoffs and a slow decline rather than a collapse. "
               f"<bookmark mark='d'/> German steel: {S[1992]:.0f} million tonnes in 1992, {S[2025]:.0f} million in 2025.")
