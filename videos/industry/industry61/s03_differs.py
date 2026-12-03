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
             "<bookmark mark='a'/> Start with the money, because a steel mill is mostly money: furnaces, rolling mills, a "
             "port, years before the first tonne is sold. In America and Japan, lending to private firms and households "
             "comes to about twice a year's output; in Germany, to less than one year's. "
             f"<bookmark mark='b'/> China's is close to America's. India's is {F['india']['credit'][1]:.0f} per "
             "cent: an Indian firm that wants to build a mill has far less borrowed money to draw on.",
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
             "<bookmark mark='a'/> And it moves. Since 2000 Korea's credit has more than doubled, and China's has almost "
             "doubled. <bookmark mark='b'/> India's has grown too, from a low base. In China, credit and steel mills grew "
             f"together: the mills made about {R['steel']['series']['china'][2000]:.0f} million tonnes in 2000 and more "
             "than a billion in 2024. Cheap loans became furnaces.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:4]), VGroup(*rows[4:])])

    def manufacturing(self):
        F = R["finance"]
        rows, hd = self._bars("manuf", "Manufacturing, % of GDP", lambda v: f"{v:.1f}%", 32)
        beat(self,
             "<bookmark mark='a'/> Next, what the economy makes, because that is who buys the steel. Manufacturing is about "
             "a tenth of America's output, and less than a fifth of Germany's and Japan's. <bookmark mark='b'/> It is about "
             "a quarter of Korea's and China's: these are factory economies, hungry for steel. And India's share is barely "
             "above America's, because India, as Part 54 showed, grew by selling services to the world before it built "
             "factories.",
             base=[rows.axis, hd, source("World Bank, World Development Indicators (NV.IND.MANF.ZS); latest year each", size=12)],
             steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def exports(self):
        F = R["finance"]
        rows, hd = self._bars("exports", "Exports of goods and services, % of GDP", lambda v: f"{v:.0f}%", 50)
        beat(self,
             "<bookmark mark='a'/> And who they sell to. America exports about a tenth of what it makes; its steel serves a "
             "huge home market. <bookmark mark='b'/> Germany and Korea export not far short of half. Their mills serve "
             "carmakers and shipyards that sell to the world, so their steel rises and falls with the world's orders.",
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
             "<bookmark mark='a'/> Finally the workers. Since 1991 industry's share of jobs has fallen in the rich "
             "countries, in Germany and Japan by about a third. <bookmark mark='b'/> It has risen in China and India. "
             "Industrial work moved east, and with it the question of who carries a slump: workers who can be laid off, "
             "or firms that must keep them.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:4]), VGroup(*rows[4:])])

    def lesson_(self):
        lesson(self, "What differs",
               [("owners, lenders, workers and the state differ by country", NEW),
                ("credit: about twice output in America, China and Japan; under half in India", CASH),
                ("Korea and China are factory economies; India grew on services first", LIVE),
                ("industry's jobs moved from the rich countries to Asia", CORE)],
               "<bookmark mark='a'/> Four things differ: owners, lenders, workers and the state. <bookmark mark='b'/> "
               "The money is plentiful in America, China and Japan, and scarce in India. <bookmark mark='c'/> Korea and "
               "China are factory economies; India grew on services first. <bookmark mark='d'/> And the factory jobs moved "
               "from the rich countries to Asia. Each country's steel industry grew inside its own mix.")
