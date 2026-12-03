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
        self.thyssen()
        self.changes()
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
             "<bookmark mark='a'/> Germany is the European Union's largest steelmaker, and its line looks nothing like "
             f"China's or India's. It made about {S[1992]:.0f} million tonnes in 1992, <bookmark mark='b'/> a little more "
             f"at its peak in {pk}, and about {S[2025]:.0f} million in 2025: a long, slow decline, with no collapse and no "
             "boom. Why so slow? The answer is in who sits on a German steel company's board.",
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

    def thyssen(self):
        G = R["germany"]
        lo, hi = G["tk_ship"]
        c = stat_cards([(f"{G['tk_jobs']:,.0f}", "jobs to be cut or outsourced at thyssenkrupp Steel", DEAD),
                        (f"{lo:.1f}-{hi:.0f}m", "tonnes a year it will still ship", DE),
                        ("1 Dec 2025", "the plan signed with the IG Metall union, to run to 2030", LIVE)],
                       y=0.6, size=34, span=12.4)
        src = source("thyssenkrupp Steel Europe, press release of 1 December 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> How do we know the boards matter? Watch a German steelmaker shrink. In November 2024 "
             "thyssenkrupp Steel, the country's largest, said it would cut or outsource about eleven thousand jobs, "
             "<bookmark mark='b'/> and keep only enough capacity to ship about nine million tonnes a year. "
             "<bookmark mark='c'/> It then took a year to agree with the union how: a 'reconciliation of interests', a "
             "social plan, and a collective agreement running to 2030, signed on the first of December 2025. The "
             "company's head of personnel was blunt that there would be 'a lot of lay-offs'. But, he said, 'without "
             "compulsory redundancies': the jobs go by outsourcing and by people who agree to leave, not by dismissal.",
             base=[src], steps=list(c))

    def changes(self):
        lines = [("a closure is negotiated on the board, not announced to it", LIVE),
                 ("outsourcing and voluntary departures first; dismissals last, or never", OLD),
                 ("the firm carries more of the slump; the workers less", NEW),
                 (f"in Run it: {R['run']['res']['Germany']['slump_job_cut']:.0f}% of jobs cut in the slump, "
                  f"America {R['run']['res']['America']['slump_job_cut']:.0f}%", DE)]
        lines_beat(self,
                   "<bookmark mark='a'/> That is what co-determination changes. A closure is negotiated with the people who "
                   "will lose their jobs, sitting on the same board as the owners. <bookmark mark='b'/> Outsourcing "
                   "and people who agree to leave come first, dismissals last, or never. <bookmark mark='c'/> So the company "
                   "carries more of the slump, paying for workers it would rather not keep, and the workers carry less. "
                   "<bookmark mark='d'/> Run it found the same: Germany's rules cut about "
                   f"{R['run']['res']['Germany']['slump_job_cut']:.0f} per cent of the jobs in the slump, against "
                   f"{R['run']['res']['America']['slump_job_cut']:.0f} under America's. The cut still comes. It comes "
                   "slowly, and by agreement.",
                   lines, "a summary of the two laws and thyssenkrupp's agreement; the Works")

    def exports(self):
        F = R["finance"]
        c = stat_cards([(f"{F['germany']['exports'][1]:.0f}%", "of Germany's output exported", DE),
                        (f"{F['germany']['manuf'][1]:.1f}%", "of its output from manufacturing", NEW),
                        (f"{F['us']['exports'][1]:.0f}%", "America's exports, for comparison", US)], y=0.6, size=38, span=12.0)
        src = source("World Bank, World Development Indicators", size=12)
        beat(self,
             "<bookmark mark='a'/> The customers explain the rest. German steel is sold to companies that sell to the "
             f"world: Germany exports "
             f"{F['germany']['exports'][1]:.0f} per cent of its output, <bookmark mark='b'/> and manufacturing makes a far "
             f"larger share of it than in America. <bookmark mark='c'/> America exports about a tenth. So German steel rises "
             "and falls with the world's orders for cars, machines and lorries, not with building at home.",
             base=[src], steps=list(c))

    def jobs(self):
        F = R["finance"]
        c = stat_cards([(f"{F['germany']['jobs91']:.0f}%", "of German jobs in industry, 1991", OLD),
                        (f"{F['germany']['jobs'][1]:.0f}%", f"in {F['germany']['jobs'][0]}", DE)], y=0.6, size=40, span=8.0)
        src = source("World Bank, World Development Indicators (modelled ILO estimates)", size=12)
        beat(self,
             "<bookmark mark='a'/> And the slow decline shows in the jobs. In 1991 more than a third of German workers were "
             f"in industry; <bookmark mark='b'/> now about a quarter are. The boards slowed the decline of steelmaking. They "
             "did not stop it.",
             base=[src], steps=list(c))

    def lesson_(self):
        S = R["steel"]["series"]["germany"]
        lesson(self, "Germany",
               [("since 1951, coal and steel boards have as many workers as owners", LIVE),
                ("since 1976, so do the boards of all large companies, nearly", OLD),
                ("slower layoffs; a slow decline rather than a collapse", DE),
                ("thyssenkrupp Steel, 2025: a deep cut, agreed with the union", NEW)],
               "<bookmark mark='a'/> Germany gave its workers as many seats as the owners on the boards of its coal and "
               "steel companies in 1951, <bookmark mark='b'/> and equal numbers on the boards of all its large companies in "
               "1976. "
               "<bookmark mark='c'/> The result is a decline that is negotiated: slower layoffs, and a slow fall in output "
               "rather than a collapse. <bookmark mark='d'/> When thyssenkrupp Steel had to shrink, it shrank by agreement.")
