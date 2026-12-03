from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.fire()
        self.resin()
        self.reach()
        self.question()
        self.web()
        self.title()

    def fire(self):
        f = draw.factory(2.6).move_to([-4.4, 0.4, 0])
        lines = VGroup(tx("Saturday 31 March 2012, 1.40 p.m.", 21, WHITE, bold=True),
                       tx("a fire at Evonik's CDT plant in the Marl Chemicals Park, Germany", 19, SHOCK, bold=True),
                       tx(f"{get('ev57.deaths'):.0f} workers killed", 19, GREY_A, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        lines.move_to([1.6, 0.6, 0])
        for m in lines:
            fit(m, 8.4)
        src = source("Evonik Industries, press release of 4 April 2012", size=12)
        beat(self,
             "<bookmark mark='a'/> On a Saturday afternoon at the end of March 2012, a fire broke out at a chemical plant in "
             "Marl, in Germany's Ruhr. <bookmark mark='b'/> The plant belonged to Evonik and made a chemical called CDT. "
             f"<bookmark mark='c'/> {get('ev57.deaths'):.0f} workers were killed.",
             base=[f, src], steps=list(lines))

    def resin(self):
        steps = [("CDT", GREY_A), ("laurolactam", NODE), ("polyamide 12 (PA12)", STOCK), ("parts for cars", CAR)]
        boxes = VGroup()
        for i, (n, c) in enumerate(steps):
            b = RoundedRectangle(width=2.6, height=0.8, corner_radius=0.12, stroke_color=c, stroke_width=2.5, fill_color=c,
                                 fill_opacity=0.15).move_to([-4.6 + i * 3.1, 0.6, 0])
            t = tx(n, 15, c, bold=True).move_to(b)
            fit(t, 2.4)
            boxes.add(VGroup(b, t))
        arrows = VGroup(*[Arrow(boxes[i][0].get_right(), boxes[i + 1][0].get_left(), buff=0.06, stroke_width=3, color=GREY_B,
                                max_tip_length_to_length_ratio=0.3) for i in range(3)])
        note = tx("Evonik: PA12 parts are 'key components in automobile production, in the photovoltaic industry, and in offshore "
                  "pipelines'", 15, GREY_A).move_to([0, -1.2, 0])
        fit(note)
        src = source("Evonik Industries, press release of 4 April 2012", size=12)
        beat(self,
             "<bookmark mark='a'/> Few people outside chemistry had heard of CDT, short for cyclododecatriene. It is turned "
             "into laurolactam, <bookmark mark='b'/> the building block of a tough plastic, polyamide 12, or PA12 for short. "
             "<bookmark mark='c'/> Plastic parts made of PA12, Evonik said, are key components in making cars, "
             "<bookmark mark='d'/> and Evonik was one of the leading producers. Hardly any car maker buys CDT. But many buy "
             "parts made of PA12, from suppliers who buy the plastic from others, who make it from someone's laurolactam. The "
             "fire showed how far back a car's supply chain runs, and how little of it the car maker can see.",
             base=[arrows, note, src], steps=list(boxes))

    def reach(self):
        uses = [("cars", "fuel and brake lines and other parts", CAR), ("solar", "parts for the photovoltaic industry", STOCK),
                ("energy", "offshore pipelines", SEA), ("everything else", "sporting goods and household goods", NODE)]
        g = VGroup(*[VGroup(tx(a, 19, c, bold=True), tx(d, 16, GREY_A)).arrange(RIGHT, buff=0.3) for a, d, c in uses]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0.6, 0.0, 0])
        for m in g:
            fit(m)
        hd = tx("Where Evonik said PA12 goes", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Evonik Industries, press release of 4 April 2012; fuel and brake lines: this series' example", size=12)
        beat(self,
             "<bookmark mark='a'/> The fire reached far beyond one plant. Evonik's release listed four of its product families "
             "affected, and the places polyamide 12 goes: <bookmark mark='b'/> cars, <bookmark mark='c'/> the solar industry, "
             "<bookmark mark='d'/> offshore pipelines, and sporting and household goods. One chemical sat under all of them. "
             "That is what makes a chokepoint: not its size, but how many different industries lean on it without knowing. "
             "Evonik also pointed to the way out. It said a plant-based plastic of its own could be modified to do much the "
             "same job in many of those uses. Whether a lost link hurts depends on exactly that: how quickly something else "
             "can take its place.",
             base=[hd, src], steps=list(g))

    def question(self):
        lines = VGroup(tx("a link: one plant, one country's refineries, one toolmaker, one sea lane", 19, NODE, bold=True),
                       tx("days of inventory: how long the buyers can wait", 19, STOCK, bold=True),
                       tx("a share of world supply: how much has no other source", 19, SHOCK, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("this series' units for the part", size=12)
        beat(self,
             "<bookmark mark='a'/> This part is about such links: a single plant, one country's refineries, one maker of a "
             "tool, one sea lane. <bookmark mark='b'/> Whether losing one hurts depends on how many days of stock the buyers "
             "hold, <bookmark mark='c'/> and on how much of the world's supply has nowhere else to come from.",
             base=[tag], steps=list(lines))

    def web(self):
        g = web_diagram()
        tag = estimate_tag("the Works' web (explainer/industry/works/world.py): this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> To watch such a loss travel, we use the Works: model companies built in code over earlier "
             "parts, a chemical plant, a chip fab, a car maker and dozens more, whose figures come from simulating how they "
             "operate. Here they are joined into one web: on the left, the chokepoints; in the middle, the industries that "
             "draw on them; on the right, the cars, phones and solar panels the world buys. <bookmark mark='b'/> First we pull "
             "links out of this model web, where every strand is in plain sight. Then we look at the real ones, where nobody "
             "can see them all.",
             base=[tag], steps=[VGroup(g[0], g[1]), g[2]])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part fifty-seven: chokepoints. Which single factories, countries and sea lanes "
                            "does the world economy depend on?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
