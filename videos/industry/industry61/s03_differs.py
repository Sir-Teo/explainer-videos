from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403

ORDER = ("us", "germany", "japan", "korea", "china", "india")


class Differs(VoiceoverScene):
    def construct(self):
        card(self, 2, "What differs", "What, exactly, is different from one country to the next?",
             "Chapter two. What differs. Four things: who owns the firms, who lends to them, how they hire and fire, and "
             "what the state buys and builds.", lit=("dollar", "moat"))
        self.four()
        self.credit()
        self.credit_growth()
        self.manufacturing()
        self.exports()
        self.jobs()
        self.lesson_()

    def four(self):
        lines = [("owners: shareholders, families, banks, groups or the state", NEW),
                 ("lenders: stock markets, main banks, state banks", CASH),
                 ("workers: hired and fired freely, or kept and trained", LIVE),
                 ("the state: customer, banker, licenser, owner", CORE)]
        lines_beat(self,
                   "<bookmark mark='a'/> Who owns the firms: scattered shareholders, families, banks, business groups or the "
                   "state. <bookmark mark='b'/> Who lends to them: stock and bond markets, a main bank, or state banks. "
                   "<bookmark mark='c'/> How they treat workers: hired and fired with the market, or kept, trained and "
                   "represented on the board. <bookmark mark='d'/> And what the state does: buy, lend, license, own. Political "
                   "economists call the bundles 'varieties of capitalism'.",
                   lines, "this series' summary, after Hall and Soskice (eds), Varieties of Capitalism (2001)")

    def _bars(self, key, title, fmt, maxv):
        F = R["finance"]
        items = []
        for k in ORDER:
            v = F[k][key]
            y, val = (v if isinstance(v, tuple) else (None, v))
            items.append((f"{NAME[k]}" + (f" ({y})" if y else ""), val, COL[k], fmt(val)))
        rows = hbars(items, max_value=maxv, x0=0.6, top=1.9, row=0.66, length=5.0, size=17, bar_h=0.42)
        hd = tx(title, 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        return rows, hd

    def credit(self):
        F = R["finance"]
        rows, hd = self._bars("credit", "Domestic credit to the private sector, % of GDP", lambda v: f"{v:.0f}%", 220)
        beat(self,
             f"<bookmark mark='a'/> Start with money. Lending to private firms and households is about "
             f"{F['us']['credit'][1]:.0f} per cent of a year's output in America, {F['japan']['credit'][1]:.0f} in Japan "
             f"and {F['germany']['credit'][1]:.0f} in Germany. <bookmark mark='b'/> In Korea it is "
             f"{F['korea']['credit'][1]:.0f}, in China {F['china']['credit'][1]:.0f}, and in India only "
             f"{F['india']['credit'][1]:.0f}: an Indian firm that wants to build a mill has far less borrowed money to draw on.",
             base=[rows.axis, hd, source("World Bank, World Development Indicators (FS.AST.PRVT.GD.ZS)", size=12)],
             steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def credit_growth(self):
        F = R["finance"]
        items = []
        for k in ("korea", "china", "india"):
            items.append((f"{NAME[k]}, 2000", F[k]["credit00"], OLD, f"{F[k]['credit00']:.0f}%"))
            items.append((f"{NAME[k]}, {F[k]['credit'][0]}", F[k]["credit"][1], COL[k], f"{F[k]['credit'][1]:.0f}%"))
        rows = hbars(items, max_value=220, x0=0.6, top=1.9, row=0.62, length=5.0, size=17, bar_h=0.4)
        hd = tx("Credit to the private sector, % of GDP, then and now", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("World Bank, World Development Indicators", size=12)
        beat(self,
             f"<bookmark mark='a'/> And it moves. Korea's credit went from {F['korea']['credit00']:.0f} per cent of output "
             f"in 2000 to {F['korea']['credit'][1]:.0f}; China's from {F['china']['credit00']:.0f} to "
             f"{F['china']['credit'][1]:.0f}. <bookmark mark='b'/> India's, from {F['india']['credit00']:.0f} to "
             f"{F['india']['credit'][1]:.0f}. In China, credit and steel mills grew together: the mills made "
             f"{R['steel']['series']['china'][2000]:.0f} million tonnes in 2000 and {R['steel']['series']['china'][2024]:,.0f} "
             "million in 2024.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:4]), VGroup(*rows[4:])])

    def manufacturing(self):
        F = R["finance"]
        rows, hd = self._bars("manuf", "Manufacturing, % of GDP", lambda v: f"{v:.1f}%", 32)
        beat(self,
             f"<bookmark mark='a'/> Then what the economy makes. Manufacturing is {F['us']['manuf'][1]:.1f} per cent of "
             f"America's output, {F['germany']['manuf'][1]:.1f} of Germany's and {F['japan']['manuf'][1]:.1f} of Japan's. "
             f"<bookmark mark='b'/> It is {F['korea']['manuf'][1]:.1f} per cent of Korea's and {F['china']['manuf'][1]:.1f} "
             f"of China's: these are factory economies. And {F['india']['manuf'][1]:.1f} per cent of India's, which, as "
             "Part 54 showed, sells services to the world.",
             base=[rows.axis, hd, source("World Bank, World Development Indicators (NV.IND.MANF.ZS); latest year each", size=12)],
             steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def exports(self):
        F = R["finance"]
        rows, hd = self._bars("exports", "Exports of goods and services, % of GDP", lambda v: f"{v:.0f}%", 50)
        beat(self,
             f"<bookmark mark='a'/> And who they sell to. America exports {F['us']['exports'][1]:.0f} per cent of what it "
             f"makes, Japan {F['japan']['exports'][1]:.0f}. <bookmark mark='b'/> Germany exports "
             f"{F['germany']['exports'][1]:.0f} per cent and Korea {F['korea']['exports'][1]:.0f}. In this series' reading, "
             "their steel mills serve carmakers and shipyards that sell to the world.",
             base=[rows.axis, hd, source("World Bank, World Development Indicators (NE.EXP.GNFS.ZS); latest year each", size=12)],
             steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def jobs(self):
        F = R["finance"]
        items = []
        for k in ORDER:
            items.append((f"{NAME[k]}, 1991 → {F[k]['jobs'][0]}", F[k]["jobs"][1], COL[k],
                          f"{F[k]['jobs91']:.0f}% → {F[k]['jobs'][1]:.0f}%"))
        rows = hbars(items, max_value=45, x0=1.2, top=1.9, row=0.66, length=4.4, size=16, bar_h=0.42)
        hd = tx("Industry's share of all jobs", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("World Bank, World Development Indicators (SL.IND.EMPL.ZS, modelled ILO estimates)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Industry's share of jobs fell in the rich countries: from {F['germany']['jobs91']:.0f} "
             f"to {F['germany']['jobs'][1]:.0f} per cent in Germany, {F['japan']['jobs91']:.0f} to "
             f"{F['japan']['jobs'][1]:.0f} in Japan. <bookmark mark='b'/> It rose in China, from {F['china']['jobs91']:.0f} "
             f"to {F['china']['jobs'][1]:.0f}, and in India, from {F['india']['jobs91']:.0f} to {F['india']['jobs'][1]:.0f}. "
             "Industrial work moved east.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:4]), VGroup(*rows[4:])])

    def lesson_(self):
        lesson(self, "What differs",
               [("owners, lenders, workers and the state differ by country", NEW),
                ("credit: about twice output in America, China and Japan; under half in India", CASH),
                ("Korea and China are factory economies; India grew on services first", LIVE),
                ("industry's jobs moved from the rich countries to Asia", CORE)],
               "So: <bookmark mark='a'/> owners, lenders, workers and the state differ by country. <bookmark mark='b'/> "
               "Credit is about twice output in America, China and Japan, and under half in India. <bookmark mark='c'/> Korea "
               "and China are factory economies; India grew on services first. <bookmark mark='d'/> And industry's jobs "
               "moved from the rich countries to Asia.")
