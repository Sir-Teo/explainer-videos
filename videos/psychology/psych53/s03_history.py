from __future__ import annotations

from videos.psychology.psych53.common import *  # noqa: F403


class History(VoiceoverScene):
    def construct(self):
        card_section(self, 2, r"Testing a nation", r"Where did psychology at work begin?", scale=("society",))
        self.early()
        self.army()

    def early(self):
        board_section(self, [
            ("person billing_clock coin", r"time each motion, pay by the piece", AUTH),
            ("tram exam headset", r"1913: tests for tram drivers", MODEL),
            ("film_roll hand bed", r"film the motions, mind the fatigue", PERSON),
            ("exam > ?", r"but did a test predict who'd do well?", YOU),
        ], narration="Psychology at work began before the tests. <bookmark mark='a'/> Frederick Taylor's scientific management "
           "timed each motion, looked for the one best way, and paid by the piece. <bookmark mark='b'/> In 1913 Hugo "
           "Munsterberg applied laboratory psychology to work, with tests for tram drivers and telephone operators. "
           "<bookmark mark='c'/> Frank and Lillian Gilbreth studied motions, and Lillian Gilbreth attended to fatigue "
           "and to the worker. <bookmark mark='d'/> But none of them could yet say how well a test predicted who "
           "would do the job well.")

    def army(self):
        board_section(self, [
            ("exam or photo", r"two tests: for readers, and for the rest", WHITE),
            ("p15 1.75m", r"1.75 million recruits", MODEL),
            ("exam > !world", r"later misused to rank nations", AUTH),
            ("exam > factory", r"after the war, testing goes to work", PERSON),
        ], narration="Then came a war. <bookmark mark='a'/> It's Part 32's story. When the United States entered the First "
           "World War, Robert Yerkes's committee built group tests: Alpha for recruits who read English, and Beta for "
           "those who didn't. <bookmark mark='b'/> About one and three quarter million recruits were tested, the "
           "first mass testing. <bookmark mark='c'/> The tests sorted men into roles and officer training. Their "
           "later use to rank national groups was bad science and worse policy. <bookmark mark='d'/> After the war, "
           "testing moved into industry, and personnel psychology began asking this part's question with "
           "correlations.")
