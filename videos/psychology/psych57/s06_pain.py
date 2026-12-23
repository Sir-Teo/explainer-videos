from __future__ import annotations

from videos.psychology.psych57.common import *  # noqa: F403


class Pain(VoiceoverScene):
    def construct(self):
        card_section(self, 5, r"Chronic pain", r"When does pain outlast its injury?", scale=("person",))
        self.learned()
        self.treat()

    def learned(self):
        board_section(self, [
            ("bolt calendar*2", r"the tissue heals; the pain stays", WHITE),
            ("cycle3 !sneaker", r"pain, fear, avoidance, more pain", AUTH),
            ("gauge_face brain", r"the nervous system turns up its volume", MODEL),
            ("brain >> scanner", r"the mind predicts it better than the scan", PERSON),
        ], narration="When does pain outlast its injury? <bookmark mark='a'/> Acute pain signals damage. Chronic pain, lasting "
           "months, often persists after the tissue has healed. <bookmark mark='b'/> The fear-avoidance model: pain, "
           "then fear of movement, then avoidance, deconditioning, and more pain. That's Part 16's avoidance, "
           "maintained by relief. <bookmark mark='c'/> Central sensitization: the nervous system's gain turns up, and "
           "Part 14's priors predict pain. <bookmark mark='d'/> Psychological factors predict which back pain becomes "
           "chronic better than scans do.")

    def treat(self):
        board_section(self, [
            ("speech brain shield_check", r"CBT and acceptance", MODEL),
            ("steps sneaker", r"graded activity", GOOD),
            ("chalkboard brain", r"pain education", PERSON),
            ("!pill_bottle", r"what to avoid", AUTH),
        ], narration="How is it treated? <bookmark mark='a'/> Cognitive behavioural and acceptance-based therapies have modest, "
           "real effects on pain and disability, small on average. <bookmark mark='b'/> Graded activity is exposure "
           "for movement: the feared activity, step by step, like Part 42's exposure. <bookmark mark='c'/> Pain "
           "education explains pain as a protective output of the brain, which reduces fear, with small effects. "
           "<bookmark mark='d'/> And what to avoid: long-term opioids for chronic pain not caused by cancer, which "
           "bring little benefit and real harm.")
