"""Narration-driven scenes.

Usage inside ``construct``::

    with self.voiceover(
        "A fluid is described by a velocity <bookmark mark='field'/> field."
    ) as vo:
        self.play(FadeIn(title), run_time=vo.until("field"))
        self.play(Create(field), run_time=vo.remaining())

The block always lasts at least as long as the audio: whatever time the
animations inside don't use is filled with ``wait`` on exit.  Animations that
run *past* the audio simply push the next line later, so nothing overlaps.

Each rendered scene also gets a ``.srt`` subtitle file and a ``.narration.json``
next to its video; ``tools/build.py`` stitches those into the final cut.
"""

from __future__ import annotations

import ast
import inspect
import json
import os
import re
from contextlib import contextmanager
from pathlib import Path

from collections import OrderedDict

import manim.mobject.svg.svg_mobject as _svg_mobject
from manim import FadeOut, Scene

from . import lang, tts


class _BoundedCache(OrderedDict):
    """Manim keeps every parsed SVG (every distinct Tex string) forever. A readout that re-typesets a number each
    frame fills that cache by the thousand, and a long scene can grow past 6 GB. Keep only the most recent ones:
    the cache is an optimization, so rendering is unchanged."""

    def __init__(self, maxsize: int = 400):
        super().__init__()
        self.maxsize = maxsize

    def __getitem__(self, key):
        self.move_to_end(key)
        return super().__getitem__(key)

    def __setitem__(self, key, value):
        super().__setitem__(key, value)
        self.move_to_end(key)
        while len(self) > self.maxsize:
            self.popitem(last=False)


if not isinstance(_svg_mobject.SVG_HASH_TO_MOB_MAP, _BoundedCache):
    _svg_mobject.SVG_HASH_TO_MOB_MAP = _BoundedCache()

_BOOKMARK = re.compile(r"<bookmark\s+mark\s*=\s*['\"]([^'\"]+)['\"]\s*/>")


LATE = 0.4      # seconds a picture may trail its bookmark before it is worth a line in an audit


def _strip_bookmarks(text: str) -> tuple[str, dict[str, int]]:
    """Return clean text and {mark: index of the word (token) that follows it}."""
    marks: dict[str, int] = {}
    clean_parts: list[str] = []
    pos = 0
    for m in _BOOKMARK.finditer(text):
        clean_parts.append(text[pos : m.start()])
        marks[m.group(1)] = len(lang.tokens(lang.clean("".join(clean_parts))))
        pos = m.end()
    clean_parts.append(text[pos:])
    clean = lang.clean("".join(clean_parts))
    return clean, marks


def find_words(phrase: str, said: list[str]) -> int:
    """Where ``phrase`` starts in ``said``, ignoring case and punctuation."""
    bare = lambda w: re.sub(r"[^\w]", "", w).lower()  # noqa: E731
    want, have = [bare(w) for w in phrase.split()], [bare(w) for w in said]
    for k in range(len(have) - len(want) + 1):
        if have[k:k + len(want)] == want:
            return k
    raise ValueError(f"the narration does not say {phrase!r}: {' '.join(said[:12])}...")


class VoiceoverTracker:
    def __init__(self, scene: Scene, utt: tts.Utterance, marks: dict[str, int], start: float):
        self.scene = scene
        self.utt = utt
        self.marks = marks
        self.start = start
        self.said: list[str] = []       # the English words, to find a phrase in (`mark_time`)

    @property
    def duration(self) -> float:
        return self.utt.duration

    def elapsed(self) -> float:
        return self.scene.renderer.time - self.start

    def remaining(self, minimum: float = 0.5) -> float:
        """Seconds of audio left in this block (at least ``minimum``)."""
        return max(minimum, self.duration - self.elapsed())

    def mark_time(self, mark: str) -> float:
        """Seconds into the line at which ``mark`` falls: a bookmark, or a few words of the English narration itself
        (in another language, the same share of the way through)."""
        words = self.utt.words
        if mark in self.marks:
            idx = self.marks[mark]
        else:
            idx = find_words(mark, self.said)
            if lang.LANG != "en":
                return self.duration * idx / len(self.said)
        if idx >= len(words):
            return self.duration
        return words[idx].start

    def until(self, mark: str, minimum: float = 0.5) -> float:
        """Seconds from *now* until the word after ``<bookmark mark=.../>``."""
        return max(minimum, self.mark_time(mark) - self.elapsed())

    def wait_until(self, mark: str) -> None:
        dt = self.mark_time(mark) - self.elapsed()
        if dt > 1.2 and getattr(self.scene, "_dark", bool)():
            dt = 0.6                # nothing is drawn yet: don't leave the viewer in the dark until the word
        if dt > 1 / 60:
            self.scene.wait(dt)
        elif dt < (-LATE if self.mark_time(mark) > 0.5 else -3 * LATE) and hasattr(self.scene, "_late"):
            # (a mark on the very first word is always behind the picture that comes up with the line)
            self.scene._late.append({"mark": mark, "late": round(-dt, 2), "line": " ".join(self.said[:8])})


class VoiceoverScene(Scene):
    """A Scene whose pacing is driven by narration."""

    def setup(self):
        super().setup()
        self._narration: list[dict] = []
        self._marks: list[dict] = []
        self._late: list[dict] = []     # pictures that came after their words (tools/watch_audit.py lists them)

    def mark(self, name: str) -> None:
        """Record a named moment of the scene (``title``, ``run``, ...) in its ``.narration.json``, for whatever
        follows the film's timeline (a series' score places its theme at the ``title`` mark)."""
        self._marks.append({"name": name, "time": self.renderer.time})

    @contextmanager
    def voiceover(self, text: str, gain: float | None = None, pad: float = 0.15):
        raw = text
        text = lang.translate(text, Path(inspect.getfile(type(self))).parent, type(self).__name__)
        clean, marks = _strip_bookmarks(text)
        utt = tts.synthesize(clean)
        start = self.renderer.time
        self._add_narration(str(utt.audio_path), gain)
        tracker = VoiceoverTracker(self, utt, marks, start)
        tracker.said = _BOOKMARK.sub(" ", raw).split()
        yield tracker
        left = utt.duration - tracker.elapsed()
        if left > 1 / 60:
            self.wait(left)
        if pad > 0:
            self.wait(pad)
        self._narration.append(
            {
                "start": start,
                "duration": utt.duration,
                "text": clean,
                "raw": " ".join(raw.split()),
                "words": [[w.text, start + w.start, start + w.end] for w in utt.words],
            }
        )

    def _add_narration(self, path: str, gain: float | None) -> None:
        # Not Scene.add_sound: it returns early while renderer.skip_animations is set, which is also the
        # case right after any play() served from the partial-movie cache, so a re-render of a cached
        # scene silently lost most of its narration. Only genuine skipping (-n, -s) drops the sound.
        if getattr(self.renderer, "_original_skipping_status", False):
            return
        self.renderer.file_writer.add_sound(path, self.renderer.time, gain)

    def sound(self, path: str, gain: float | None = None) -> None:
        """Play a sound file (a demonstration the viewer should hear) from the current moment, mixed with the
        narration track. Call it between voiceover blocks and follow it with a wait as long as the sound."""
        self._add_narration(str(path), gain)

    def clear_scene(self, *keep, extra=(), run_time: float = 1.0, shift=None):
        """Fade out everything except ``keep`` (plus run any ``extra`` animations); with ``shift`` (a vector) the frame
        slides that way as it fades.

        Mobjects built piecewise (e.g. ``Write(eq[0])``, ``Write(eq[1:])``) are
        re-consolidated first, and updaters on the faded mobjects are cleared so
        ``always_redraw`` objects actually fade instead of popping out.
        """
        keep_family = set()
        for k in keep:
            self.add(k)
            keep_family.update(k.get_family())
        others = [m for m in self.mobjects if m not in keep_family]
        for m in others:
            m.clear_updaters()
        anims = [FadeOut(m) if shift is None else FadeOut(m, shift=shift) for m in others] + list(extra)
        if anims:
            self.play(*anims, run_time=run_time)

    # ------------------------------------------------------------------
    # Subtitles / script export
    # ------------------------------------------------------------------
    def tear_down(self):
        super().tear_down()
        out = os.environ.get("EXPLAINER_NARRATION_OUT")  # a dry run (no frames) can still record what is said
        if out and self._narration:
            meta = {"scene": type(self).__name__, "duration": self.renderer.time, "lines": self._narration,
                    "marks": getattr(self, "_marks", [])}
            path = Path(out) / f"{type(self).__name__}.narration.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(meta, ensure_ascii=False, indent=1))
            return
        try:
            movie = Path(self.renderer.file_writer.movie_file_path)
        except Exception:
            return
        if not self._narration or movie is None:
            return
        movie.parent.mkdir(parents=True, exist_ok=True)
        meta = {"scene": type(self).__name__, "duration": self.renderer.time, "lines": self._narration,
                    "marks": getattr(self, "_marks", [])}
        movie.with_suffix(".narration.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
        manifest = Path(inspect.getfile(type(self))).with_name("manifest.py")
        movie.with_suffix(".srt").write_text(to_srt(subtitle_cues(
            self._narration, preserve_terms=_subtitle_term_boundaries(manifest))))


# ---------------------------------------------------------------------------
# Subtitle helpers (also used by tools/build.py)
# ---------------------------------------------------------------------------
# Where a long sentence may be cut so that each piece still reads naturally.
_SOFT_BREAK = {"en": (",", ";", ":"), "zh": ("，", "、", "；", "：")}


def _subtitle_term_boundaries(manifest: Path) -> bool:
    """Read a static per-video opt-in without executing the scene or its producers."""
    if not manifest.exists():
        return False
    enabled = False
    for node in ast.parse(manifest.read_text()).body:
        if (isinstance(node, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == "SUBTITLE_TERM_BOUNDARIES" for t in node.targets)):
            enabled = isinstance(node.value, ast.Constant) and node.value.value is True
    return enabled


def _sentences(words: list, ends: tuple, *, preserve_terms: bool = False) -> list[list]:
    out, cur = [], []
    for w in words:
        cur.append(w)
        # A quoted modifier is not a sentence; punctuation inside a closing quote still is.
        ending = w[0].rstrip("”") if preserve_terms and "”" in ends else w[0]
        if ending.endswith(ends):
            out.append(cur)
            cur = []
    return out + [cur] if cur else out


def _keep_subtitle_terms(parts: list[list], language: str, max_chars: int) -> list[list]:
    """Keep versioned names and isolated Latin subjects intact in Chinese cues.

    Adjust neighbouring cuts, preserving the words and their original timings.
    If neither neighbour has room, give a fitting pair its own cue. Keep the
    original cuts when the complete name exceeds the cue limit.
    """
    if language != "zh" or not parts:
        return parts
    out = [list(parts[0])]
    for part in parts[1:]:
        right, left = list(part), out[-1]
        if (left and right
                and re.fullmatch(r"[A-Za-z][A-Za-z0-9-]*", left[-1][0].strip())
                and re.fullmatch(r"\d+(?:\.\d+)*[，。、；：？！]?", right[0][0].strip())):
            def width(words):
                return len(lang.join([w[0] for w in words], language))

            if width([left[-1], right[0]]) > max_chars:
                out.append(right)
                continue
            if width(left + [right[0]]) <= max_chars:
                left.append(right.pop(0))
            elif width([left[-1]] + right) <= max_chars:
                right.insert(0, left.pop())
            else:
                pair = [left.pop(), right.pop(0)]
                if not left:
                    out.pop()
                out.append(pair)
        if right:
            out.append(right)
    out = [part for part in out if part]
    i = 0
    while i + 1 < len(out):
        left, right = out[i:i + 2]
        if (len(left) == 1 and re.fullmatch(r"[A-Za-z][A-Za-z0-9-]*", left[0][0].strip())
                and len(lang.join([w[0] for w in left + right], language)) <= max_chars):
            out[i:i + 2] = [left + right]
        else:
            i += 1
    return out


def _even_split(words: list, language: str, max_chars: int, *, preserve_terms: bool = False) -> list[list]:
    """Cut one sentence into the fewest cues of at most ``max_chars``, as even in length as possible and preferring
    cuts after a comma: no orphaned last word, no cue twice as long as its neighbour."""
    n = len(words)
    sizes = [0]
    for w in words:
        sizes.append(sizes[-1] + len(w[0].strip()))
    gap = 1 if language == "en" else 0  # the joining space between English words

    def width(i: int, j: int) -> int:
        return sizes[j] - sizes[i] + gap * (j - i - 1)

    total = width(0, n)
    if total <= max_chars or n == 1:
        return [words]
    soft = _SOFT_BREAK.get(language, ())
    inf = float("inf")
    chosen, chosen_cost, first = [[w] for w in words], inf, None
    k = -(-total // max_chars)
    while k <= n and (first is None or k <= first + 1):  # the fewest cues, or one more if that cuts more cleanly
        target = total / k
        best = [[inf] * (k + 1) for _ in range(n + 1)]
        prev = [[0] * (k + 1) for _ in range(n + 1)]
        best[0][0] = 0.0
        for j in range(1, n + 1):
            for c in range(1, min(k, j) + 1):
                for i in range(c - 1, j):
                    w_ = width(i, j)
                    if best[i][c - 1] == inf or (w_ > max_chars and j - i > 1):
                        continue
                    cost = best[i][c - 1] + (w_ - target) ** 2
                    if j < n and not words[j - 1][0].endswith(soft):
                        cost += (0.4 * target) ** 2  # a cut mid-clause costs as much as being 40% off the target
                    if cost < best[j][c]:
                        best[j][c], prev[j][c] = cost, i
        if best[n][k] < inf:
            first = k if first is None else first
            cost = best[n][k] + k * (0.25 * max_chars) ** 2  # each extra cue costs a little
            if cost < chosen_cost:
                parts, j = [], n
                for c in range(k, 0, -1):
                    parts.append(words[prev[j][c]:j])
                    j = prev[j][c]
                chosen, chosen_cost = parts[::-1], cost
        k += 1
    return _keep_subtitle_terms(chosen, language, max_chars) if preserve_terms else chosen


def subtitle_cues(lines: list[dict], offset: float = 0.0, language: str | None = None,
                  *, preserve_terms: bool = False) -> list[tuple[float, float, str]]:
    """Split narration into cues; repaired Chinese term boundaries require an explicit video opt-in."""
    language = language or lang.LANG
    ends, max_chars = lang.SENTENCE_END[language], lang.CUE_CHARS[language]
    cues = []
    for line in lines:
        for sentence in _sentences(line["words"], ends, preserve_terms=preserve_terms):
            for part in _even_split(sentence, language, max_chars, preserve_terms=preserve_terms):
                cues.append([offset + part[0][1], offset + part[-1][2], lang.join([w[0] for w in part], language)])
    # Keep each cue on screen until the next one starts (max +1.5 s).
    for a, b in zip(cues, cues[1:]):
        a[1] = max(a[1], min(b[0], a[1] + 1.5))
    return [tuple(c) for c in cues]


def _ts(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def to_srt(cues) -> str:
    out = []
    for i, (a, b, text) in enumerate(cues, 1):
        out.append(f"{i}\n{_ts(a)} --> {_ts(b)}\n{text}\n")
    return "\n".join(out)
