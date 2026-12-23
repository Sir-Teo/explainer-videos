from __future__ import annotations

from videos.psychology.psych55.common import *  # noqa: F403


class Ethics(VoiceoverScene):
    def construct(self):
        card_section(self, 12, r"Ethics and limits", r"Who decides which way to steer?", scale=("society",))
        self.autonomy()
        self.frame()

    def autonomy(self):
        board_section(self, [
            ("two_paths hand", r"steer, but leave every option open", MODEL),
            ("eye shield_check", r"would it survive being disclosed?", GOOD),
            ("desk_phone lease barrier", r"sludge: friction that works against you", AUTH),
            ("piggy or slots", r"the same tool, for whom?", PERSON),
        ], narration="Who decides which way to steer? <bookmark mark='a'/> Thaler and Sunstein's defence was libertarian "
           "paternalism: steer, but leave every option open and cheap to choose. <bookmark mark='b'/> Transparency is "
           "one test. A nudge that would fail if disclosed is closer to manipulation, and most defaults survive "
           "disclosure. <bookmark mark='c'/> Sludge is the reverse: friction that steers people against their own "
           "interest, like cancellations by phone only, or rebates that need a form and a stamp. Those are Part 52's "
           "dark patterns. <bookmark mark='d'/> And who benefits: the same tool serves a pension saver or a "
           "subscription seller.")

    def frame(self):
        board_section(self, [
            ("person weights", r"obesity, pensions, carbon: your fault?", WHITE),
            ("capitol gavel price_tag", r"the big changes are rules and prices", AUTH),
            ("person + capitol", r"critics: it takes both", MODEL),
            ("person ? options", r"the choice, or the choices on offer?", YOU),
        ], narration="There's a larger criticism. <bookmark mark='a'/> In 2023 Nick Chater and George Loewenstein argued that "
           "behavioural science focused on nudging individuals, and so helped frame problems like obesity, pensions "
           "and carbon as personal failings. <bookmark mark='b'/> The largest changes, they argued, come from rules, "
           "prices and products, the system frame, and nudges can distract from them. <bookmark mark='c'/> Their "
           "critics replied that the two frames are complements, and that psychology also designs better rules. "
           "<bookmark mark='d'/> For a practitioner the question is whether the problem is the person's choice, or "
           "the choices they're given.", tag=published_tag(r"Chater \& Loewenstein (2023)"))
