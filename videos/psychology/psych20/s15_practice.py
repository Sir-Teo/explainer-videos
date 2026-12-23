from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych20.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.interview()
        self.surveys()
        self.clinic()

    def card(self):
        card = chapter_card(14, r"In practice: \ interviews, \ surveys, \ the clinic",
                            r"Where does knowing how recall works change what people do?", lit=(), part=PART,
                            scale=("person", "culture"), marr=("what",))
        with self.voiceover("Chapter fourteen. In practice: interviews, surveys, the clinic."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def interview(self):
        k = archive.KOHNKEN_1999.data
        head = heading(r"The cognitive interview")
        steps = VGroup(*[word_chip(t, color=c, font_size=22) for t, c in (
            (r"reinstate the context", CTX), (r"report everything", WORD), (r"change the order", CUE),
            (r"change the perspective", MODEL))]).arrange(RIGHT, buff=0.3).move_to([0, 2.0, 0])
        rows = rows_of([
            (r"Fisher and Geiselman, \ 1985: \ an interview for witnesses built from memory research", WHITE),
            (r"reinstating context, \ chapter 5; \ many cues, \ chapter 6; \ new orders of search, \ chapter 7", CTX),
            (rf"K\"ohnken and colleagues, \ 1999: \ {k['studies']} studies, \ {k['comparisons']} comparisons, \ nearly "
             rf"{num(k['people'])} people", DATA),
            (rf"more correct details: \ $d = {k['d_correct']:.2f}$; \ a few more errors too: \ $d \approx "
             rf"{k['d_incorrect']:.2f}$", MODEL),
            (rf"so accuracy hardly changes: \ {k['accuracy_ci']}\% of details correct, \ against "
             rf"{k['accuracy_si']}\% in standard interviews", WORD),
            (r"used by police forces in Britain and elsewhere; \ the interview of Part 56", GREY_A),
        ], 12.4, 24, 0.27).move_to([0, -1.05, 0])
        tag = published_tag(archive.KOHNKEN_1999.cite)
        with self.voiceover(
            "In the 1980s Ronald Fisher and Edward Geiselman set out to build a police interview for witnesses out "
            "of what the laboratory had learned about recall. <bookmark mark='a'/> It has four main instructions. "
            "Reinstate the context: picture the place, the light, how you felt. Report everything, even what seems "
            "trivial. Go through the events in a different order. And describe them from another person's point of "
            "view. <bookmark mark='b'/> Each is a chapter of this part: context as a cue, many cues instead of one, "
            "and a search that starts from somewhere new. <bookmark mark='c'/> Günter Köhnken and his colleagues "
            f"combined {k['studies']} studies in 1999. <bookmark mark='d'/> The cognitive interview drew many more "
            f"correct details than a standard interview, an effect of {k['d_correct']:.2f} standard deviations, and "
            "a small increase in errors as well. <bookmark mark='e'/> Because both rose, accuracy hardly changed: "
            f"{k['accuracy_ci']} percent of details correct, against {k['accuracy_si']}. More is remembered, and "
            "what is remembered is no less reliable. <bookmark mark='f'/> Versions of it are used by police in "
            "Britain and elsewhere, and Part 56 takes it into the courtroom."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(rows[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.1) for s in steps], lag_ratio=0.3), run_time=2.0)
            for m, r in zip("bcdef", rows[1:]):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def surveys(self):
        tag = historical_tag(r"Loftus \& Marburger (1983)")
        with self.voiceover(
            "Surveys depend on recall all the time: how many times did you see a doctor last year, were you a "
            "victim of a crime? <bookmark mark='a'/> A well-known error is telescoping. People remember events as "
            "more recent than they were, and pull them into the period being asked about, so they report too much. "
            "<bookmark mark='b'/> Elizabeth Loftus and Wesley Marburger found that anchoring the question to a "
            "landmark, an event everyone remembers, reduces it: the period then has an edge that memory can find. "
            "<bookmark mark='c'/> The lesson from encoding specificity is direct. A date is a poor cue, because "
            "dates are rarely part of what was stored. Events are good cues. So good questionnaires first ask about "
            "the period, its landmarks and routines, and then about what happened in it. "
            "<bookmark mark='d'/> Calendars and diaries used in research work the same way: the cue that works is "
            "part of the episode."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("clipboard"), B.pic("calendar"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"how often did you see a doctor last year?"),
                B.Panel(B.then(B.pair(B.pic("clock")), B.pair(B.pic("calendar"))), r"events feel more recent than they were"),
                B.Panel(B.pair(D.skyline(3.0), B.pic("calendar"), h=2.6, w=3.6, buff=0.7), r"anchor the question to a landmark"),
                B.Panel(B.row(B.named(B.pair(B.crossed(B.pic("calendar"))), r"a date", size=40), B.named(B.pair(B.pic("key")), r"an event", size=40), buff=0.9), r"dates are poor cues; events are good ones"),
                B.Panel(B.pair(B.pic("quill"), B.pic("calendar"), B.pic("repeat"), h=2.2, w=3.0, buff=0.6), r"diaries work the same way"),
            ], tag=tag)
        self.clear_scene()

    def clinic(self):
        with self.voiceover(
            "And the clinic. <bookmark mark='a'/> Almost every neuropsychological assessment includes a word-list "
            "test like the one you took today. A list of fifteen words is read aloud and recalled, five times over; "
            "then a second list is read, to interfere; then the first is recalled again, after a delay, and finally "
            "recognised. <bookmark mark='b'/> The Rey test and the California test are the best known. "
            "<bookmark mark='c'/> Each stage asks a different question: how fast does the person learn, how much is "
            "lost to interference, how much survives the delay? <bookmark mark='d'/> The pattern matters. If recall "
            "fails but recognition is fine, the trouble is in the search; if both fail, the memory was never stored. "
            "<bookmark mark='e'/> Even the serial-position curve is used. In early Alzheimer's disease, recall of "
            "the first words, which depends on long-term storage, falls before recall of the last few. "
            "<bookmark mark='f'/> It's chapter two's curve, read for one person, against norms for their age."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pair(D.stethoscope(2.2), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"memory in the clinic"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"15", "#FF7A7A")), r"words", size=40), B.pic("repeat"), B.named(B.pair(B.say_(r"5", "#FF7A7A")), r"times", size=40), buff=0.9), r"learn, interfere, wait, recall"),
                B.Panel(B.pic("two_docs"), r"the Rey test and the California test"),
                B.Panel(B.row(B.named(B.pair(B.pic("growth_line")), r"learning", size=40), B.named(B.pair(B.pic("outage")), r"interference", size=40), B.named(B.pair(B.pic("decay")), r"delay", size=40), buff=0.9), r"each stage asks its own question"),
                B.Panel(B.row(B.named(B.pair(D.magnifier()), r"search", size=40), B.say_(r"or", "#FF9F43"), B.named(B.pair(B.pic("bucket")), r"never stored", size=40), buff=0.9), r"the pattern tells you which failed"),
                B.Panel(B.pair(B.crossed(B.pic("u_curve")), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"early Alzheimer's: the first words go first"),
                B.Panel(B.pair(B.pic("u_curve"), D.person(2.4), B.pic("hist"), h=2.2, w=3.0, buff=0.6), r"one person's curve, against their age"),
            ])
        self.clear_scene()
