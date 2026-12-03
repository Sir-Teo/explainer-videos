from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


def _dated(tl, labels):
    """Replace a timeline's year labels with written dates (the timeline prints fractional years as decimals)."""
    for e, text in zip(tl.events, labels):
        old = e[2][0]
        new = tx(text, 15, old.get_color(), bold=True).move_to(old)
        old.become(new)
    return tl


class Hook(VoiceoverScene):
    def construct(self):
        self.letter()
        self.road()
        self.puzzle()
        self.furnace()
        self.china()
        self.others()
        self.plan()
        self.title()

    def letter(self):
        cert = draw.certificate(3.6, color=NEW, title="CLASS G · GOLDEN SHARE").move_to([-4.0, 0.4, 0])
        q = quote(["'American national security depends on the", "continued operation of the United States",
                   "Steel Corporation ... I, President Donald J. Trump,", "hold the Class G Preferred Stock",
                   "(Golden Share) in U.S. Steel.'"],
                  "Letter to U. S. Steel, 600 Grant Street, Pittsburgh, 20 November 2025", size=19, width=7.2
                  ).move_to([2.6, 0.4, 0])
        src = source("Letter of November 20, 2025, 90 FR 54223; U. S. Steel, Form 8-K of 18 June 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> On the twentieth of November 2025 the President of the United States wrote to the "
             "general counsel of U. S. Steel, at the company's head office on Grant Street in Pittsburgh. "
             "<bookmark mark='b'/> 'American national security,' the letter began, 'depends on the continued operation of "
             "the United States Steel Corporation.' And then: 'I, President Donald J. Trump, hold the Class G Preferred "
             "Stock, Golden Share, in U.S. Steel.' With that single share, he named a director to the company's board.",
             base=[src], steps=[cert, q])

    def road(self):
        tl = timeline([(0, "Nippon Steel agrees to buy U. S. Steel"),
                       (1, "President Biden forbids the sale"),
                       (2, "President Trump allows it, on conditions"),
                       (3, "the deal closes: one golden share"),
                       (4, "the President names a director")],
                      width=12.2, size=15, y=0.1, colors=[JP, DEAD, NEW, LIVE, US])
        _dated(tl, ["Dec 2023", "3 Jan 2025", "13 Jun 2025", "18 Jun 2025", "20 Nov 2025"])
        tl.shift(UP * 0.5)
        icons = [draw.blast_furnace(1.2), draw.capitol(1.3, color=DEAD), draw.capitol(1.3, color=NEW),
                 draw.certificate(1.5, color=NEW, title="GOLDEN SHARE"), draw.person(0.9, color=US)]
        steps = []
        for e, ic in zip(tl.events, icons):
            ic.move_to([e[0].get_center()[0], -2.35, 0])
            steps.append(VGroup(e, ic))
        hd = tx("How a Japanese company came to own U. S. Steel, and the American state a share of it", 20, WHITE,
                bold=True).to_edge(UP, buff=0.6)
        fit(hd)
        src = source("Joint press release of 18 December 2023; orders of 3 January and 13 June 2025 (90 FR 2605, 26185); "
                     "Form 8-K of 18 June 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> It had taken two years. In December 2023 Nippon Steel, Japan's largest steelmaker, agreed "
             "to buy U. S. Steel, a company founded in 1901. <bookmark mark='b'/> In January 2025 President Biden forbade "
             "the sale, on grounds of national security. <bookmark mark='c'/> Five months later his successor let it go "
             "ahead, on conditions. <bookmark mark='d'/> It closed in June, with one extra share issued to the American "
             "government: a golden share, with rights over the company's governance, its production at home and its "
             "trade. <bookmark mark='e'/> In November the President used it.",
             base=[tl.line, hd, src], steps=steps)

    def puzzle(self):
        cap = draw.capitol(2.2, color=US).move_to([-4.6, -0.2, 0])
        lines = VGroup(tx("America: the state takes a veto over a private steelmaker", 19, US, bold=True),
                       tx("Japan: the buyer grew up with main banks and a ministry", 19, JP, bold=True),
                       tx("Korea: the government did not guide its steelmaker; it founded it", 19, KR, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([1.6, 0.2, 0])
        for m in lines:
            fit(m, 8.6)
        tag = estimate_tag("Federal Register; POSCO Holdings, Form 20-F for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> That is a strange thing to happen in America, of all places: the country best known for "
             "leaving industry to the market, where who owns a company is its shareholders' business. Here the state "
             "blocked a sale, then allowed it in exchange for a say over the company. <bookmark mark='b'/> The buyer grew "
             "up under other rules. In Japan, for decades, steelmakers borrowed from banks that watched over them and took "
             "guidance from a ministry. <bookmark mark='c'/> And across the sea, Korea's government did not guide its steel "
             "company. It founded it.",
             base=[tag, cap], steps=list(lines))

    def furnace(self):
        bf = draw.blast_furnace(3.0).move_to([-3.2, 0.0, 0])
        lines = VGroup(*[tx(t, 19, c, bold=True) for t, c in (("iron ore, coke and limestone go in at the top", OLD),
                                                              ("hot air blows in at the bottom", CASH),
                                                              ("molten iron comes out, then becomes steel", NEW),
                                                              ("the same chemistry in every country", WHITE))]
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([2.4, 0.1, 0])
        tag = estimate_tag("Part 11 on how steel is made", size=12)
        beat(self,
             "<bookmark mark='a'/> Yet the thing all three companies own works the same way everywhere. Iron ore, coke and "
             "limestone go in at the top of a blast furnace, hot air blows in at the bottom, and molten iron runs out to "
             "be made into steel. <bookmark mark='b'/> The chemistry is the same in Pennsylvania, the Ruhr, Japan, Korea, "
             "China and India. The industries built around it are not: who owns the furnace, who lent the money for it, "
             "who works it, and who may shut it down all differ from one country to the next.",
             base=[tag], steps=[bf, lines])

    def china(self):
        S = R["steel"]
        ys = sorted(S["series"]["china"])
        ser = {"China": ({float(y): S["series"]["china"][y] for y in ys}, CN),
               "the rest of the world": ({float(y): S["world"][y] - S["series"]["china"][y] for y in ys if y in S["world"]}, OLD)}
        ch = line_chart(ser, x=(1992, 2025), y=(0, 1200), xticks=[1992, 2000, 2010, 2020, 2025], yticks=[0, 300, 600, 900, 1200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:,.0f}", ylabel="crude steel, million tonnes a year",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        src = source("World Steel Association, Steel Statistical Yearbooks and World Steel in Figures", size=12)
        H = R["hook"]
        beat(self,
             "<bookmark mark='a'/> And the industries differ in more than their rules. In 1992 China made about as much "
             "steel as America. <bookmark mark='b'/> Then it built. By "
             f"{H['china_peak_year']} it made more than the rest of the world together, and in 2025 it still made "
             f"{H['share25']:.0f} per cent of the world's steel.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["the rest of the world"], ch.labels["the rest of the world"]),
                                          VGroup(ch.lines["China"], ch.labels["China"])])

    def others(self):
        S = R["steel"]["series"]
        ks = ("india", "japan", "us", "korea", "germany")
        ser = {NAME[k]: ({float(y): v for y, v in S[k].items()}, COL[k]) for k in ks}
        ch = line_chart(ser, x=(1992, 2025), y=(0, 180), xticks=[1992, 2000, 2010, 2020, 2025], yticks=[0, 60, 120, 180],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="crude steel, million tonnes a year",
                        width=8.2, height=4.2, center=(-1.0, -0.4),
                        nudge={"America": 0.15, "Japan": -0.12, "South Korea": 0.0, "Germany": 0.0, "India": 0.0})
        src = source("World Steel Association, Steel Statistical Yearbooks and World Steel in Figures", size=12)
        beat(self,
             "<bookmark mark='a'/> Everyone else, on a scale six times larger. Japan and America ended about where they "
             "began, Germany shrank, and Korea more than doubled before levelling off. <bookmark mark='b'/> And India, "
             "which made a fifth as much as Japan in 1992, climbed past both Japan and America to become the second-largest "
             "steelmaker in the world.",
             base=[ch.frame, src], steps=[VGroup(*[VGroup(ch.lines[NAME[k]], ch.labels[NAME[k]]) for k in ks[1:]]),
                                          VGroup(ch.lines["India"], ch.labels["India"])])

    def plan(self):
        wm = draw.world_map(12.0, lon=(-130.0, 150.0), lat=(0.0, 66.0)).move_to([0, 0.75, 0])
        at = {"us": (-95, 38), "germany": (10, 51), "japan": (138, 36), "korea": (128, 36), "china": (105, 33),
              "india": (78, 21)}
        spots = [(("us",), "America", DOWN), (("germany",), "Germany", UP), (("japan", "korea"), "Japan and Korea", UP),
                 (("china",), "China", DOWN), (("india",), "India", DOWN)]
        steps = []
        for ks, label, side in spots:
            pins = VGroup(*[Dot(wm.p(*at[k]), radius=0.13, color=COL[k]) for k in ks])
            lab = tx(label, 16, COL[ks[0]], bold=True).next_to(pins, side, buff=0.12)
            steps.append(VGroup(pins, lab))
        qs = VGroup(tx("where did the money come from?", 17, CASH, bold=True),
                    tx("what happened to the workers?", 17, LIVE, bold=True),
                    tx("what did the state want?", 17, CORE, bold=True)).arrange(RIGHT, buff=0.7).move_to([0, -2.35, 0])
        fit(qs, 12.4)
        tag = estimate_tag("the film's six countries, in five chapters", size=12)
        beat(self,
             "<bookmark mark='a'/> So this film takes one industry, steel, through six countries in five places. "
             "America, <bookmark mark='b'/> Germany, <bookmark mark='c'/> Japan and Korea, <bookmark mark='d'/> China, "
             "<bookmark mark='e'/> and India. <bookmark mark='f'/> In each it asks the same three things. Where did the "
             "money for the mills come from? What happened to the workers when demand fell? And what did the state want "
             "from the industry, and do to get it? Underneath all three sits one more: when a state sets out to build an "
             "industry on purpose, as Korea and China did with steel, does it pay, and who pays for it?",
             base=[wm, tag], steps=steps + [qs])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part sixty-one: one industry, five countries. Why does the same industry look "
                            "so different from one country to the next? Five places, six countries: Japan and South Korea share a chapter, "
                            "as they shared a model."):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
