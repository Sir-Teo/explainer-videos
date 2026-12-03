from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class Asia(VoiceoverScene):
    def construct(self):
        card(self, 5, "Japan and Korea", "Can a state build a steel industry on purpose?",
             "Chapter five. Japan and Korea. Groups, main banks, jobs for life, and a state that chose its industries.",
             lit=("make", "moat"))
        self.output()
        self.posco()
        self.state()
        self.hci()
        self.japan()
        self.credit()
        self.run_()
        self.lesson_()

    def output(self):
        A = R["asia"]
        ser = {"Japan": ({float(y): v for y, v in A["japan"].items()}, JP),
               "South Korea": ({float(y): v for y, v in A["korea"].items()}, KR)}
        ch = line_chart(ser, x=(1992, 2025), y=(0, 140), xticks=[1992, 2000, 2010, 2020, 2025], yticks=[0, 35, 70, 105, 140],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="crude steel, million tonnes",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        src = source("World Steel Association, Steel Statistical Yearbooks and World Steel in Figures", size=12)
        J, K = A["japan"], A["korea"]
        beat(self,
             f"<bookmark mark='a'/> Japan made about {J[1992]:.0f} million tonnes of steel in 1992, still about a hundred "
             f"million in 2019, and {J[2025]:.0f} million in 2025. <bookmark mark='b'/> South Korea more than doubled, from "
             f"{K[1992]:.0f} million tonnes in 1992 to {max(K.values()):.0f} million at its peak, before easing to "
             f"{K[2025]:.0f} million: three-quarters as much as Japan.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["Japan"], ch.labels["Japan"]),
                                          VGroup(ch.lines["South Korea"], ch.labels["South Korea"])])

    def posco(self):
        A = R["asia"]
        c = stat_cards([(f"{A['founded']}", "POSCO established by the government, 1 April", KR),
                        ("70%+", "the government's share until 1988", OLD),
                        (f"{A['posco']:.1f}m", "tons of crude steel, 2025, mostly at Pohang and Gwangyang", NEW)],
                       y=0.6, size=36, span=12.4)
        bf = draw.blast_furnace(1.8).move_to([5.6, -2.0, 0])
        src = source("POSCO Holdings, Form 20-F for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Korea's steel industry was founded by its state. POSCO 'was established by the "
             f"Government on April 1, {A['founded']}', <bookmark mark='b'/> and the government owned more than seventy per "
             f"cent of it until 1988. <bookmark mark='c'/> In 2025 it made {A['posco']:.1f} million tons of steel, most of it "
             f"at its Pohang and Gwangyang works, and had capacity for {A['posco_cap']:.1f} million.",
             base=[src, bf], steps=list(c))

    def state(self):
        lines = [("the state chose industries: steel, ships, chemicals, cars", KR),
                 ("it steered cheap credit to the firms that built them", CASH),
                 ("in return, export targets: firms had to sell abroad", NEW),
                 ("and protection at home while they learned", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> How the state did it, in this series' summary of the classic accounts. It chose "
                   "industries: steel, ships, chemicals, cars. <bookmark mark='b'/> It steered cheap credit, through banks it "
                   "controlled, to the firms that would build them. <bookmark mark='c'/> In return it demanded results, above "
                   "all exports, which a world market judged. <bookmark mark='d'/> And it protected them at home while they "
                   "learned.",
                   lines, "this series' summary, after Amsden, Asia's Next Giant (1989), and Studwell, How Asia Works (2013)")

    def hci(self):
        q = quote(["'HCI policies promoted the expansion and dynamic", "comparative advantage of directly targeted",
                   "industries ... The benefits of HCI persisted", "even after the policy ended.'"],
                  "Lane, Quarterly Journal of Economics (2025)", size=22).move_to([0, 0.6, 0])
        src = source("Lane, 'Manufacturing Revolutions: Industrial Policy and Industrialization in South Korea' (2025), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> Did it work? Nathan Lane studied Korea's heavy and chemical industry drive of 1973 to "
             "1979 industry by industry. The targeted industries grew faster and became more competitive abroad; firms "
             "downstream that bought their products benefited too; and the gains lasted after the policy ended. In this "
             "series' reading, it is among the strongest evidence that a state can build an industry on purpose.",
             base=[src], steps=[q])

    def japan(self):
        lines = [("main banks: one bank lends to, watches and rescues each firm", JP),
                 ("groups: firms hold each other's shares", OLD),
                 ("lifetime employment for core workers at large firms", LIVE),
                 ("a ministry, MITI, that guided investment and cartels in slumps", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> Japan's version came earlier and was built on finance. A main bank lent to each large "
                   "firm, watched it, and rescued it in trouble. <bookmark mark='b'/> Firms in a group held one another's "
                   "shares, so no outsider could take them over. <bookmark mark='c'/> Core workers at big firms stayed for "
                   "life. <bookmark mark='d'/> And the trade ministry, MITI, guided investment and organized cartels in "
                   "slumps, in Chalmers Johnson's account.",
                   lines, "this series' summary, after Johnson, MITI and the Japanese Miracle (1982)")

    def credit(self):
        F = R["finance"]
        c = stat_cards([(f"{F['japan']['credit00']:.0f}%", "Japan's private credit, % of GDP, 2000", JP),
                        (f"{F['korea']['credit00']:.0f}%", "Korea's, 2000", KR),
                        (f"{F['korea']['credit'][1]:.0f}%", f"Korea's, {F['korea']['credit'][0]}", KR)], y=0.6, size=38, span=12.0)
        src = source("World Bank, World Development Indicators (FS.AST.PRVT.GD.ZS)", size=12)
        beat(self,
             f"<bookmark mark='a'/> The finance shows in the numbers. In 2000 lending to Japan's private sector was "
             f"{F['japan']['credit00']:.0f} per cent of a year's output, the highest of the six countries. "
             f"<bookmark mark='b'/> Korea's was {F['korea']['credit00']:.0f} per cent, <bookmark mark='c'/> and it has since "
             f"risen to {F['korea']['credit'][1]:.0f}.",
             base=[src], steps=list(c))

    def run_(self):
        r = R["run"]["res"]["Japan and Korea"]
        a = R["run"]["res"]["America"]
        c = stat_cards([(f"{100 * r['own_share_end']:.0f}%", "our company's share at the end, under Japan's and Korea's rules", JP),
                        (f"{100 * a['own_share_end']:.0f}%", "under America's", US),
                        (f"{r['slump_job_cut']:.0f}%", "jobs cut in the slump", LIVE)], y=0.6, size=36, span=12.4)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> In Run it, Japan's and Korea's rules kept our company at {100 * r['own_share_end']:.0f} "
             f"per cent of a larger industry, <bookmark mark='b'/> against {100 * a['own_share_end']:.0f} per cent under "
             f"America's, <bookmark mark='c'/> and cut only {r['slump_job_cut']:.0f} per cent of jobs in the slump. The price "
             "was profit: cheap capital and no exit built plants faster than they earned their keep.",
             base=[tag], steps=list(c))

    def lesson_(self):
        A = R["asia"]
        lesson(self, "Japan and Korea",
               [(f"Korea's state founded POSCO in {A['founded']} and owned most of it for twenty years", KR),
                ("cheap credit, export targets and protection built heavy industry", CASH),
                ("Lane: the 1970s drive worked, and its gains lasted", LIVE),
                ("Japan's main banks and jobs for life: capacity and share before profit", JP)],
               f"So: <bookmark mark='a'/> Korea's state founded POSCO in {A['founded']} and owned most of it for twenty years. "
               "<bookmark mark='b'/> Cheap credit, export targets and protection built its heavy industry. "
               "<bookmark mark='c'/> The best recent study finds the drive worked, and its gains lasted. "
               "<bookmark mark='d'/> And Japan's main banks and jobs for life put capacity and market share before profit.")
