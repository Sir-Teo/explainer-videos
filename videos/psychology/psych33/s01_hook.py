from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych33.common import *  # noqa: F403
from explainer.chapter_art import title_art

WORDS = [("talkative", E_), ("anxious", N_), ("kind", A_), ("careful", C_), ("curious", O_), ("moody", N_),
         ("bold", E_), ("tidy", C_), ("warm", A_), ("imaginative", O_), ("shy", E_), ("stubborn", A_),
         ("reliable", C_), ("irritable", N_), ("artistic", O_), ("cheerful", E_), ("lazy", C_), ("trusting", A_),
         ("calm", N_), ("inventive", O_), ("quiet", E_), ("thorough", C_), ("rude", A_), ("tense", N_)]


class Hook(VoiceoverScene):
    def construct(self):
        self.dictionary()
        self.three_turns()
        self.question()
        self.part()

    def dictionary(self):
        head = heading(r"1936: \ a dictionary, \ read for people")
        book = VGroup(RoundedRectangle(corner_radius=0.08, width=2.6, height=3.4, stroke_color=GREY_B,
                                       fill_color="#1B2029", fill_opacity=1),
                      label(r"Webster's", font_size=22, color=GREY_A), label(r"New International", font_size=18,
                                                                              color=GREY_A),
                      label(r"Dictionary", font_size=22, color=GREY_A)).move_to([-4.6, 0.0, 0])
        book[1:].arrange(DOWN, buff=0.15).move_to(book[0])
        rng = np.random.default_rng(1936)
        cloud = VGroup()
        for i, (w, c) in enumerate(WORDS):
            x = -1.6 + 1.9 * (i % 4) + rng.uniform(-0.25, 0.25)
            y = 2.0 - 0.75 * (i // 4) + rng.uniform(-0.12, 0.12)
            cloud.add(label(w, font_size=24, color=c).move_to([x, y, 0]))
        count = VGroup(label(r"17{,}953", font_size=64, color=YOU), label(r"words that describe a person",
                                                                          font_size=24, color=GREY_A))
        count.arrange(DOWN, buff=0.15).move_to([2.6, -2.6, 0])
        tag = historical_tag(r"Allport \& Odbert (1936)")
        with self.voiceover(
            "In 1936, at Harvard, Gordon Allport and Henry Odbert set out to read a dictionary. <bookmark mark='a'/> "
            "They went through Webster's New International Dictionary, some four hundred thousand entries, and copied "
            "out every word that could be used to tell one person's behaviour from another's. <bookmark mark='b'/> "
            "Talkative, anxious, kind, careful, curious, moody. <bookmark mark='c'/> They found seventeen thousand, "
            "nine hundred and fifty-three. <bookmark mark='d'/> Behind the exercise was an idea now called the "
            "lexical hypothesis: the differences between people that matter in daily life are the ones a language "
            "bothers to name."
        ) as vo:
            B.meanwhile(self, vo, "a", B.pair(D.book(), B.arrow(), D.person(2.6, color="#F6C453"), h=2.8, w=3.0),
                        r"every word there is for a person", WHITE, also=(FadeIn(head), FadeIn(tag)))
            self.play(FadeIn(book, shift=RIGHT * 0.2))
            B.beside(self, vo, (-2.6, 6.0, -2.7, 2.5), [None, "copied"], [
                ("bookshelf", r"four hundred thousand entries"), ("magnifier > quill", r"copy out every word about people")], until="b")
            self.play(LaggedStart(*[FadeIn(w, scale=0.8) for w in cloud], lag_ratio=0.12), run_time=3.5)
            vo.wait_until("c")
            self.play(FadeIn(count, shift=UP * 0.2))
            vo.wait_until("d")
            self.play(Indicate(count[0], color=YOU))
        self.clear_scene()

    def three_turns(self):
        tag = historical_tag(r"Mischel (1968)")
        with self.voiceover(
            "The story of personality psychology has three turns. <bookmark mark='a'/> Fifty years of factor "
            "analysis reduced the dictionary's words to five broad dimensions. <bookmark mark='b'/> In between, in "
            "1968, Walter Mischel nearly ended the field, by showing how weakly a trait predicted any single act. "
            "<bookmark mark='c'/> The answer turned out to be a lesson in measurement: one act is a noisy sample, "
            "and many acts are not. <bookmark mark='d'/> And now a trail of clicks can estimate the five traits, "
            "which raises new questions about what they're for."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.book(1.8), B.named(B.pair(B.say_(r"3", "#5AC8FA")), r"turns", size=40), buff=0.9), r"one story, three turns"),
                B.Panel(B.then(B.pair(D.bookshelf(2.4)), B.pair(B.say_(r"5", "#FF7A7A"))), r"fifty years: a dictionary becomes five words"),
                B.Panel(B.pair(B.crossed(B.pic("big_five")), B.say_(r"1968", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"then one book nearly ended the field"),
                B.Panel(B.pair(Dot(radius=0.22, color="#FF7A7A"), B.say_(r"$\neq$", "#B79CFF"), B.pic("crowd_dots"), h=2.2, w=3.0, buff=0.6), r"one act is noise; many acts are not"),
                B.Panel(B.then(B.pair(D.phone(2.2)), B.pair(B.pic("big_five"), B.say_("?", "#FF9F43"))), r"and now your clicks give you away"),
            ], tag=tag)
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks whether there's a you that stays the same. <bookmark mark='a'/> Across situations: at "
            "a party and at a funeral, at work and at home. <bookmark mark='b'/> Across years: at twenty and at "
            "sixty. <bookmark mark='c'/> And if there is, what it's made of, what it predicts, and who gets to "
            "measure it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pair(B.pic("mask"), B.pic("face"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"is there a you that stays the same?"),
                B.Panel(B.pair(B.pic("balloon"), D.headstone(), D.briefcase(), D.house(1.6), h=1.9, w=2.4), r"at a party, a funeral, at work, at home"),
                B.Panel(B.then(B.pair(B.say_(r"20", "#4CD98A")), B.pair(B.say_(r"60", "#4CD98A"))), r"at twenty, and at sixty"),
                B.Panel(B.pair(B.pic("puzzle"), B.pic("crystal"), D.magnifier(), h=2.2, w=3.0, buff=0.6), r"what it's made of, predicts, and who measures it"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 33", font_size=34, color=GREY_B), label(r"Personality", font_size=56))
        title_art("psych33", head, 0.25)
        with self.voiceover(
            "This is Part 33 of Psychology, Built: personality, the second part of Act Eight, on how people "
            "differ."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
