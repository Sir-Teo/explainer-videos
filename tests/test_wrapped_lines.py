"""Text wrapping preserves greedy breaks without compiling each prefix."""

import pytest

from explainer.analysis import _tex_words, _wrapped_lines


def linear(words, limit, measure):
    lines, current = [], words[0][1]
    for sep, word in words[1:]:
        trial = current + sep + word
        if measure(trial) <= limit:
            current = trial
        else:
            lines.append(current)
            current = word
    return lines + [current]


@pytest.mark.parametrize("text", [
    "premises and conclusions have different logical roles",
    "如果所有独角兽都是马，那么有些马是否一定是独角的？",
    r"the $x^2 = x$ law and \textit{its consequence} follow from these assumptions",
    r"true\ premises and a false conclusion",
    "oversizedword a b c d",
])
@pytest.mark.parametrize("limit", [1, 5, 12, 20, 40])
def test_same_breaks_as_greedy(text, limit):
    words = _tex_words(text)
    assert _wrapped_lines(words, limit, len) == linear(words, limit, len)


def test_long_cjk_paragraph_needs_fewer_width_probes():
    words = _tex_words("哲学的论证需要清楚地区分前提与结论。" * 20)
    probes = []

    def measure(s):
        probes.append(s)
        return len(s)

    assert _wrapped_lines(words, 60, measure) == linear(words, 60, len)
    assert len(probes) < len(words) // 3


def test_cjk_estimate_is_verified_with_proportional_punctuation():
    words = _tex_words("哲学，为什么？因为每一个论证都需要前提……以及结论。" * 3)

    def measure(s):
        return sum(0.4 if c in "，？。…" else 1.0 for c in s)

    for limit in (0.1, 3.5, 7.0, 12.3):
        assert _wrapped_lines(words, limit, measure) == linear(words, limit, measure)


def test_prose_is_broken_with_two_or_three_probes_a_line():
    words = _tex_words("The gain is mostly organisational: each team deploys its own service when it is ready, and scales it "
                       "on its own, with $n^2$ calls between them and 40 minutes of MIGHTY waiting in Illinois. " * 4)
    probes = []

    def measure(s):
        probes.append(s)
        return sum({"i": 2.8, "l": 2.8, "t": 3.9, "m": 8.3, "w": 7.2, " ": 3.3}.get(c, 5.0) for c in s)

    for limit in (60, 200, 420, 900):
        probes.clear()
        lines = _wrapped_lines(words, limit, measure)
        assert len(probes) <= 3.2 * len(lines) + 2, (limit, len(probes), len(lines))
        assert lines == linear(words, limit, measure)


def test_negative_numbers_take_a_minus_sign():
    from explainer.analysis import _minus

    assert _minus(r"slope, \ -0.65, \ then (-2) and -.5") == r"slope, \ $-$0.65, \ then ($-$2) and $-$.5"
    assert _minus(r"{-}2.00") == r"$-$2.00"
    assert _minus(r"1980{-}{-}90: {-}38\%") == r"1980--90: $-$38\%"
    assert _minus(r"-\$40 a head") == r"$-$\$40 a head"
    assert _minus(r"rare ($p < .05$, or p < 0.01)") == r"rare ($p < .05$, or p $<$ 0.01)"
    for same in (r"3-28\%", r"$x = -1$ and 1990-95", r"\texttt{x = -1}", r"\texttt{a<b>}", r"a\\[-4pt] b", r"\hspace{-2pt}a", r"\kern -1pt a",
                 r"$-$0.65", r"cost \$5 - \$9", r"well-known", r"$\$ -1$"):
        assert _minus(same) == same
