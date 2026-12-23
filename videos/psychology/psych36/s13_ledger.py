from __future__ import annotations

from explainer import storyboard as B

from videos.psychology.psych36.common import *  # noqa: F403

ROWS = [
    ("minimal_group",
     "Eight new rows today. The first: assigning people to groups by a trivial criterion is enough for them to favour "
     "their own group. <bookmark mark='a'/> The original: Tajfel and colleagues' schoolboys, in 1971. "
     "<bookmark mark='b'/> The record: Balliet, Wu and De Dreu's two hundred and twelve studies. <bookmark mark='c'/> "
     "Robust but modest when groups are mere labels, and mostly warmth for us rather than hostility to them. "
     "<bookmark mark='d'/> Replicated."),
    ("iat_group",
     "The second: on average, people sort faster when categories are paired as common associations pair them. "
     "<bookmark mark='a'/> The original: Greenwald, McGhee and Schwartz, 1998. <bookmark mark='b'/> The record: "
     "Greenwald and Lai's review, with internal consistency near point eight and retest near point five. "
     "<bookmark mark='c'/> The average effect is robust; what it means for one person is the next row. "
     "<bookmark mark='d'/> Replicated."),
    ("iat_individual",
     "The third: a person's IAT score predicts their discriminatory behaviour well enough to judge individuals, and "
     "changing it changes behaviour. <bookmark mark='a'/> The original: Greenwald and colleagues' meta-analysis of "
     "2009. <bookmark mark='b'/> The record: Oswald and colleagues' reanalysis, and Forscher and colleagues' four "
     "hundred and ninety-two studies. <bookmark mark='c'/> The score is a weak guide to one person, and changing it "
     "doesn't change behaviour. <bookmark mark='d'/> Failed."),
    ("hiring_audits",
     "The fourth: identical applications get fewer callbacks when the name signals a Black applicant. "
     "<bookmark mark='a'/> The original: Bertrand and Mullainathan, 2004. <bookmark mark='b'/> The record: "
     "Quillian and colleagues' twenty-eight studies. <bookmark mark='c'/> Consistent, measured as behaviour, and "
     "unchanged in a quarter century. <bookmark mark='d'/> Replicated."),
    ("stereotype_threat",
     "The fifth: reminding people of a negative stereotype about their group lowers their test performance. "
     "<bookmark mark='a'/> The original: Steele and Aronson, 1995. <bookmark mark='b'/> The record: Sackett and "
     "colleagues on the adjustment, and the Dutch registered study. <bookmark mark='c'/> Its size and reach are "
     "unsettled. <bookmark mark='d'/> Contested."),
    ("intergroup_contact",
     "The sixth: contact between groups reduces prejudice. <bookmark mark='a'/> The original evidence: Pettigrew and "
     "Tropp's meta-analysis of 2006. <bookmark mark='b'/> The record: the twenty-seven randomized studies. "
     "<bookmark mark='c'/> The average holds, but the causal evidence is thin where it matters most. "
     "<bookmark mark='d'/> Replicated."),
    ("deep_canvassing",
     "The seventh: a single conversation at the door can durably reduce prejudice. <bookmark mark='a'/> The "
     "original: LaCour and Green's paper of 2014, fabricated and retracted. <bookmark mark='b'/> The record: "
     "Broockman and Kalla's real experiment of 2016. <bookmark mark='c'/> Replicated by the people who exposed the "
     "fake. <bookmark mark='d'/> Replicated."),
    ("robbers_cave",
     "And the eighth: competition at a summer camp produced hostility, and shared goals removed it. "
     "<bookmark mark='a'/> The original: Sherif and colleagues, 1954. <bookmark mark='b'/> The record: Perry's "
     "archives, with a failed first run left out of the report. <bookmark mark='c'/> A demonstration with the "
     "conditions arranged. <bookmark mark='d'/> Story and record."),
]


class Ledger(VoiceoverScene):
    def construct(self):
        self.card()
        for key, text in ROWS:
            self.row(key, text)
        self.tally()

    def card(self):
        card = chapter_card(12, r"The Ledger", r"What happened when today's findings were checked?", lit=(),
                            part=PART, scale=("group",), marr=("what",))
        with self.voiceover("Chapter twelve. The Ledger."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    @staticmethod
    def _get(key):
        return {f.key: f for f in ledger.rows(part=PART)}[key]

    def row(self, key, text):
        card = ledger_card(self._get(key), width=13.2, font_size=21, fill=7.0)
        with self.voiceover(text) as vo:
            self.play(FadeIn(card.box), FadeIn(card.tag), FadeIn(card.claim))
            vo.wait_until("a")
            self.play(FadeIn(card.original, shift=RIGHT * 0.15))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.record], lag_ratio=0.6),
                      run_time=1.5)
            vo.wait_until("c")
            self.play(FadeIn(card.note))
            vo.wait_until("d")
            self.play(FadeIn(card.status, scale=1.3))
        self.wait(1.0)
        self.clear_scene()

    def tally(self):
        counts = {}
        for f in ledger.rows(part=PART):
            counts[f.status] = counts.get(f.status, 0) + 1
        assert counts == {"replicated": 5, "failed": 1, "contested": 1, "story and record": 1}, counts
        with self.voiceover(
            "The tally. <bookmark mark='a'/> What holds: favouritism for a mere label, the average implicit "
            "association, discrimination in hiring audits, contact, and deep canvassing. <bookmark mark='b'/> What "
            "failed: the IAT as a guide to one person, or as a lever on behaviour. <bookmark mark='c'/> What's "
            "argued: stereotype threat. <bookmark mark='d'/> And one story set against its record, Robbers Cave. "
            "The strongest evidence in this part measures behaviour, at scale, with random assignment."
        ) as vo:
            B.storyboard(self, vo, "bcd", [
                B.Panel(B.pair(B.pic("two_crowds"), B.pic("clipboard"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"labels, hiring audits, contact: they hold"),
                B.Panel(B.pair(B.crossed(B.pic("gauge_face")), B.crossed(B.pic("lever")), h=2.6, w=3.6, buff=0.7), r"one test can't judge or change one person"),
                B.Panel(B.pair(B.pic("exam"), B.say_(r"?", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"stereotype threat: argued"),
                B.Panel(B.pair(B.pic("dice"), B.pic("crowd_dots"), B.pic("hand"), h=2.2, w=3.0, buff=0.6), r"best: behaviour, at scale, by lottery"),
            ])
        self.clear_scene()
