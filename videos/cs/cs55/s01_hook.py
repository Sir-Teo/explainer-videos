from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs55.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, load, mono

LAYERS = [(r"gates and memory", r"Rowhammer: \ hammering one DRAM row flips bits in its neighbours", r"Part 5"),
          (r"the processor", r"Spectre: \ speculation leaves secrets in the cache", r"Part 8"),
          (r"programs", r"a stack smash returns into the attacker's input", r"Part 11"),
          (r"the kernel", r"a sandbox escape crosses the line Part 31 drew", r"Part 31"),
          (r"the compiler", r"a compiler that inserts a backdoor its source never shows", r"Part 13"),
          (r"the network", r"a BGP announcement steals a block of addresses", r"Part 36"),
          (r"the web", r"a string becomes code: \ injection", r"Part 42"),
          (r"the supply chain", r"a maintainer plants a backdoor in a compression library", r"Part 41")]


class Hook(WatchScene):
    def construct(self):
        self.halfsecond()
        self.thompson()
        self.title(PART)

    def halfsecond(self):
        with self.voiceover(
            "In March 2024 a programmer called Andres Freund noticed that logging in to his test machine was "
            "slow. It took about half a second longer than it should. <bookmark mark='a'/> Most people would have "
            "shrugged. He went looking. <bookmark mark='b'/> He found a secret door, hidden in a small, boring "
            "piece of software that computers all over the world rely on. <bookmark mark='c'/> The person who put "
            "it there had spent two years being helpful, until the tired volunteer who ran the project trusted "
            "them with it. <bookmark mark='d'/> It was on its way into a large part of the world's servers. "
            "Anyone reading the source code would have missed it, because the way in was hidden outside the code."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("laptop > clock"), r"half a second too slow"),
                B.Panel(picture("p1 > magnifier"), r"he went looking"),
                B.Panel(picture("trojan"), r"a secret door, in boring software"),
                B.Panel(picture("calendar > deal"), r"two years of being helpful"),
                B.Panel(picture("world > lock"), r"on its way to everywhere"),
            ])
        self.clear_scene()

    def thompson(self):
        t = load("trojan")
        st = t["stages"]
        head = label(r"A backdoor with no source", font_size=36).to_edge(UP, buff=0.3)
        quote = wrapped_label(r"``You can't trust code that you did not totally create yourself.'' \ --- Ken "
                              r"Thompson, \ \textit{Reflections on Trusting Trust}, \ 1984", 12.0, font_size=20,
                              color=GREY_A).next_to(head, DOWN, buff=0.35)
        rows = VGroup()
        for s, col in zip(st, (YES, NO, NO)):
            rows.add(VGroup(label(s["stage"], font_size=21, color=col), mono(s["sha256"][:16], size=18, color=col),
                            label(rf"{s['size']:,} bytes", font_size=19, color=GREY_B)).arrange(RIGHT, buff=0.5))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(quote, DOWN, buff=0.6)
        notes = VGroup(
            label(r"the reproduced compiler was built from clean source, \ by the trojaned binary", font_size=19,
                  color=WHITE),
            label(r"its hash is the trojan's: \ the backdoor survives with no trace in any source", font_size=19,
                  color=NO)).arrange(DOWN, buff=0.15).next_to(rows, DOWN, buff=0.5)
        with self.voiceover(
            "And then there is the attack that closes this series. <bookmark mark='a'/> In his Turing Award lecture "
            "of 1984 Ken Thompson described a compiler that inserts a backdoor whenever it compiles the login "
            "program, and inserts itself whenever it compiles a compiler. <bookmark mark='b'/> We built it. Here are "
            "the hashes of our clean compiler, of the trojaned one, <bookmark mark='c'/> and of a compiler rebuilt "
            "from the clean source by the trojaned binary. The last two are identical, byte for byte. "
            "<bookmark mark='d'/> Delete the trojan from every source file and it survives in the binary forever, "
            "still letting a secret password into login. By the end of this part we will catch it."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(quote))
            vo.wait_until("b")
            self.play(FadeIn(rows[0]), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes))
        self.wait(0.4)
        self.clear_scene()



_ = (BG, DATA, KERN, LAM, NO, YES, HEAD)
