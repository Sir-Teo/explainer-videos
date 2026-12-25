"""What every scene of *The Last Ten Minutes* starts from.

    class Hook(StoryScene):
        def construct(self):
            self.film(shots.camp)                               # a moving picture behind everything
            self.slate("Gimli, Manitoba", "马尼托巴省，吉姆利", "Saturday 23 July 1983", "1983年7月23日，星期六")
            self.mark("music:dusk")                             # the score follows the marks (score.py)
            with self.voiceover("...") as vo:
                ...

* ``film(shot)`` plays a function ``shot(t, w, h) -> linear RGB`` behind the drawing, dissolving from whatever was there;
  ``film(None)`` dissolves to the plain ground that drawn scenes stand on; ``dim(0.4)`` darkens it under text; ``hush()`` lets it go dark
  and out of focus behind a drawn page; ``chapter("2", en, zh, shots.montreal)`` lays the chapter's name over its first shot.
* Words on screen are written in both languages where they are used: ``T("Winnipeg", "温尼伯", 40)`` sets the one being filmed.
* A drawn scene's camera moves in very slowly (``push``), so nothing on screen is ever quite still.
"""

from __future__ import annotations

import hashlib
import os
import sys
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from manim import (BOLD, DL, DOWN, LEFT, NORMAL, ORIGIN, RIGHT, UP, FadeIn, FadeOut, Line, Mobject, MovingCameraScene, RoundedRectangle, Text, VGroup, Create,
                   config, linear, smooth)

from PIL import Image
from scipy.ndimage import gaussian_filter

from explainer import lang, zh_text
from explainer.voiceover import VoiceoverScene

from .render3d import develop, develop_linear

config.disable_caching = True       # a film's frames are not part of manim's cache key

GROUND = "#0B0E14"
INK, SOFT, FAINT = "#F1EEE6", "#A9B0BC", "#5C6573"
RED, AMBER, BLUE, GREEN = "#F0524B", "#F6B73C", "#74C0EA", "#7ED6A0"
THOUGHT, TRUE = BLUE, RED           # what they believed, and what was so: the same two colours in every film
PANEL, EDGE = "#161B25", "#2C3442"
FONT, FONT_ZH, MONO = "Inter", "Noto Sans CJK SC", "DejaVu Sans Mono"
ZH = lang.LANG == "zh"
# A folder: with manim's -s (no frames), save the picture as it stands at every bookmark and at the end of every line, to look a
# film over in a minute (tools/lastten_walk.py).
WALK = os.environ.get("EXPLAINER_WALK_STILLS", "")


def tr(en: str, zh: str) -> str:
    return zh if ZH else en


def T(en: str, zh: str | None = None, size: float = 32, color: str = INK, bold: bool = False, mono: bool = False, **kw) -> Text:
    """A line of text in the film's language (``zh`` left out: the same in both)."""
    s = tr(en, zh) if zh is not None else en
    cjk = any("一" <= ch <= "鿿" for ch in s)
    with zh_text.verbatim():            # the words are already in the film's language
        return Text(s, font=FONT_ZH if cjk else MONO if mono else FONT, font_size=size, color=color, weight=BOLD if bold else NORMAL, **kw)


def lines(*rows, size: float = 32, color: str = INK, bold: bool = False, buff: float = 0.18, align=LEFT) -> VGroup:
    g = VGroup(*[T(*(r if isinstance(r, tuple) else (r,)), size=size, color=color, bold=bold) for r in rows]).arrange(DOWN, buff=buff, aligned_edge=align)
    pitch = T("H", "国", size, bold=bold).height * 1.3 + buff           # even lines, whatever hangs below them
    top = g.get_top()[1]
    for k, row in enumerate(g):
        row.shift(UP * (top - k * pitch - row.get_top()[1]))
    return g


def _frame(shot, t: float, w: int, h: int, kw: dict) -> np.ndarray:
    """One frame of a shot, kept on disk: the Chinese film is made of the same frames as the English one."""
    k = round(t * 30)
    src = Path(shot.__code__.co_filename)
    seen = _HASH.get(src)
    if seen is None:
        here = Path(__file__).parent
        files = [here / f"{m}.py" for m in ("render3d", "airliner")]
        files += [here / f"{m}.py" for m in getattr(sys.modules[shot.__module__], "DRAWN_WITH", ())]       # the other modules a film's shots are made with
        files += [src.parent / f"{m}.py" for m in ("compute", "world") if (src.parent / f"{m}.py").exists()]
        seen = _HASH[src] = hashlib.sha1(b"".join(f.read_bytes() for f in files) + src.read_bytes()).hexdigest()[:12]
    name = shot.__name__ + "".join(f"_{a}{b}" for a, b in sorted(kw.items()))
    path = Path(".cache/lastten") / f"{seen}_3" / f"{name}_{w}x{h}" / f"{k:05d}.jpg"
    rest = path.with_suffix(".npy")
    if rest.exists() and path.exists():
        with Image.open(path) as im:
            code = np.asarray(im, np.float32)
        return np.expm1((code + _resize(np.load(rest).astype(np.float32) / 60.0, w, h, Image.BILINEAR)) * (_TOP / 255.0)) / 9.0
    img = shot(k / 30, w, h, **kw).astype(np.float32)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Eight bits on a logarithmic scale would leave steps in a clear sky, so what the picture lost is kept beside it, small.
    code = np.log1p(9.0 * np.clip(img, 0, 4.0)) * (255.0 / _TOP)
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    Image.fromarray((code + 0.5).astype(np.uint8)).save(tmp, "JPEG", quality=95, subsampling=0)
    with Image.open(tmp) as im:
        lost = code - np.asarray(im, np.float32)
    small = np.clip(_resize(lost, w // 8, h // 8, Image.BOX) * 60.0, -127, 127).round().astype(np.int8)
    half = rest.with_suffix(f".{os.getpid()}.npy")
    np.save(half, small)
    tmp.replace(path)
    half.replace(rest)
    return img


def _resize(x: np.ndarray, w: int, h: int, how) -> np.ndarray:
    return np.stack([np.asarray(Image.fromarray(x[..., c]).resize((w, h), how)) for c in range(3)], -1)


_HASH: dict = {}
_TOP = float(np.log1p(36.0))


class Film(Mobject):
    """The moving picture behind a scene.  It has no points: on each frame it paints the camera's background."""

    FADE = 0.8

    def __init__(self, scene):
        super().__init__()
        self.scene, self.now, self.was, self.mix, self.fade = scene, None, None, 1.0, self.FADE
        self.goal, self.pace, self.soft_goal = 1.0, 1.0, 0.0       # where the light and the focus of the shot now playing are going
        self.clock, self.frame_no = 0.0, 0
        self.grain = None
        self.add_updater(lambda m, dt: m.advance(dt))

    def __deepcopy__(self, memo):
        return self

    def play_shot(self, shot, start, speed, fade, kw, bright=1.0, soft=0.0):
        """Each shot carries its own light and focus (0 sharp, 1 blurred), so the one going out keeps the look it had."""
        self.was = self.now if self.mix >= 1 or self.now else self.was
        self.now = [shot, start, speed, kw, bright, soft] if shot else None
        self.mix, self.fade = (0.0 if fade > 0 else 1.0), fade

    def _paint(self, what, w, h):
        if what is None:
            return _resize(self._plain(), w, h, Image.BICUBIC)
        shot, t, _, kw, bright, soft = what
        k = soft * soft * (3 - 2 * soft)
        if k <= 0:
            return _frame(shot, t, w, h, kw) * bright
        few = _frame(shot, t, 480, 270, kw)             # out of focus, a small picture says as much as a large one
        far = _resize(np.stack([gaussian_filter(few[..., c], 7.0 * max(k, 0.25)) for c in range(3)], -1).astype(np.float32), w, h, Image.BICUBIC)
        return (far if k >= 1 else _frame(shot, t, w, h, kw) * (1 - k) + far * k) * bright

    def _plain(self, w=64, h=36):
        """The ground of a drawn page: dark blue, with two soft lights that wander over it."""
        yy, xx = np.mgrid[-1:1:h * 1j, -1:1:w * 1j].astype(np.float32)
        t = self.clock
        g = np.clip(0.94 - 0.42 * (xx * xx + (yy + 0.15) ** 2), 0.32, 1)
        a = np.exp(-(((xx - 0.75 * np.sin(0.11 * t)) / 0.75) ** 2 + ((yy + 0.55 - 0.25 * np.cos(0.17 * t)) / 0.65) ** 2))
        b = np.exp(-(((xx + 0.80 * np.sin(0.083 * t + 1.1)) / 0.60) ** 2 + ((yy - 0.75 + 0.2 * np.sin(0.13 * t)) / 0.55) ** 2))
        return (g[..., None] * np.array([0.080, 0.103, 0.155]) + a[..., None] * np.array([0.012, 0.024, 0.044]) + b[..., None] * np.array([0.030, 0.018, 0.010]) + 0.005).astype(np.float32)

    def advance(self, dt):
        r = self.scene.renderer
        self.clock += dt
        for x in (self.now, self.was if self.mix < 1 else None):
            if x:
                x[1] += dt * x[2]
        if self.mix < 1:
            self.mix = min(1.0, self.mix + dt / max(self.fade, 1e-3))
        if self.now:
            step = dt / max(self.pace, 1e-3)
            self.now[4] += np.clip(self.goal - self.now[4], -step, step)
            self.now[5] += np.clip(self.soft_goal - self.now[5], -dt / 0.8, dt / 0.8)
        if not r.skip_animations:
            self.draw()

    def draw(self):
        cam = self.scene.camera
        h, w = cam.background.shape[:2]
        self.frame_no += 1
        if self.now is None and self.mix >= 1:
            cam.background = self._page(w, h)
            return
        img = self._paint(self.now, w, h)
        if self.mix < 1:
            k = self.mix * self.mix * (3 - 2 * self.mix)
            img = self._paint(self.was, w, h) * (1 - k) + img * k
        cam.background = develop(img, vignette=0.16, grain=0.007, seed=self.frame_no, bloom=0.5)

    def _page(self, w, h):
        """The plain ground developed small and enlarged, with one of a few sheets of grain laid over it: quick, and free of bands."""
        if self.grain is None or self.grain.shape[1:3] != (h, w):
            self.grain = np.random.default_rng(1).standard_normal((3, h, w), dtype=np.float32) * (0.007 * 255)
        few = develop_linear(self._plain(160, 90), vignette=0.16) * 255.0
        n = self.grain[self.frame_no % 3]
        out = np.empty((h, w, 4), dtype=np.uint8)
        for c in range(3):
            up = np.asarray(Image.fromarray(few[..., c]).resize((w, h), Image.BICUBIC))
            out[..., c] = np.clip(up + n, 0, 255)
        out[..., 3] = 255
        return out


class StoryScene(VoiceoverScene, MovingCameraScene):
    PUSH = 0.0016            # share of the frame closed in on per second in a drawn scene

    def setup(self):
        super().setup()
        self._film = Film(self)
        self.add(self._film)
        self._pushing, self._creep = True, 0.0
        self._home = None                   # while a shot dissolves in over a drawn page: where the frame is on its way back to its own size
        fr = self.camera.frame

        def drift(m, dt):
            if self._home is not None and not np.allclose(self._home, (m.width, *m.get_center()), atol=1e-4):
                self._home = None                                                    # the scene has moved the camera itself: that counts
            if self._home is not None:
                left = (1 - self._film.mix) * self._film.fade                        # seconds of the dissolve still to come
                k = dt / (dt + left) if dt > 0 else 0.0
                m.set(width=m.width + (config.frame_width - m.width) * k).move_to(m.get_center() * (1 - k))
                self._home = (m.width, *m.get_center()) if left > 1e-6 else None
                return
            page = self._film.now is None or self._film.soft_goal > 0
            if self._creep:
                m.scale(1 - self._creep * dt)
            elif self._pushing and page and m.width > config.frame_width * 0.94:
                m.scale(1 - self.PUSH * dt)
        fr.add_updater(drift)
        self.add(fr)

    @contextmanager
    def voiceover(self, text, **kw):
        with super().voiceover(text, **kw) as vo:
            if WALK:
                wait = vo.wait_until

                def stop(mark):
                    wait(mark)
                    self.snap()
                vo.wait_until = stop
            yield vo
            if WALK:
                self.wait(max(0.1, vo.duration - vo.elapsed()))
                self.snap()

    def snap(self):
        """Save the picture as it stands (only on a walk)."""
        n = self._snaps = getattr(self, "_snaps", 0) + 1
        self._film.draw()
        self.renderer.static_image = None
        self.renderer.update_frame(self)
        out = Path(WALK)
        out.mkdir(parents=True, exist_ok=True)
        self.camera.get_image().convert("RGB").save(out / f"{type(self).__name__}_{n:02d}.png")

    # ------------------------------------------------------------------------------------------------- the picture
    def film(self, shot, start: float = 0.0, speed: float = 1.0, dissolve: float = 0.8, bright: float = 1.0, **kw):
        """Dissolve to a shot (or, with None, to the plain ground).  Returns at once: the change happens under what follows."""
        f = self._film
        f.play_shot(shot, start, speed, dissolve, kw, bright)
        f.goal, f.pace, f.soft_goal = bright, 1.0, 0.0
        self._creep = 0.0
        if shot is not None:
            if dissolve > 0:
                fr = self.camera.frame                                               # not at once: the drawn page is still on the screen
                self._home = (fr.width, *fr.get_center())
            else:
                self.level()

    def film_time(self) -> float:
        return self._film.now[1]

    def dim(self, bright: float = 0.4, over: float = 1.0):
        self._film.goal, self._film.pace = bright, over

    def hush(self, bright: float = 0.30, speed: float = 0.35, shot=None, start: float = 0.0, **kw):
        """Let the shot go out of focus, dark and slow, behind a drawn page (``film`` brings the next one back sharp).  With ``shot``,
        dissolve straight to that one, already out of focus."""
        f = self._film
        if shot is not None:
            f.play_shot(shot, start, speed, 0.8, kw, bright, 1.0)
        elif f.now:
            f.now[2] = speed
        f.goal, f.pace, f.soft_goal = bright, 1.0, 1.0

    def creep(self, rate: float = 0.004):
        """Close in slowly, whatever is on the screen, until the next shot or :meth:`level`."""
        self._creep = rate

    def level(self):
        self._home = None
        self.camera.frame.set(width=config.frame_width).move_to(ORIGIN)

    def sweep(self, *keep, run_time: float = 0.7, extra=()):
        """Take away everything drawn except ``keep``; the film goes on."""
        own = {self._film, self.camera.frame, *keep}
        for k in keep:
            own.update(k.get_family())
        gone = [m for m in self.mobjects if m not in own]
        for m in gone:
            m.clear_updaters()
        if gone or extra:
            self.play(*[FadeOut(m) for m in gone], *extra, run_time=run_time)
        if self._film.now is None or self._film.soft_goal > 0:
            self.level()

    # --------------------------------------------------------------------------------------------------- the words
    def slate(self, en: str, zh: str, sub_en: str = "", sub_zh: str = "", hold: float = 4.0):
        """Where and when, in the lower left corner; it goes by itself after ``hold`` seconds."""
        a = T(en, zh, 40, bold=True)
        b = T(sub_en, sub_zh, 27, "#D5D9E0") if sub_en else VGroup()
        words = VGroup(a, b).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        bar = Line(UP * words.height / 2, DOWN * words.height / 2, color=RED, stroke_width=5).next_to(words, LEFT, buff=0.22)
        plate = RoundedRectangle(corner_radius=0.12, width=words.width + 0.95, height=words.height + 0.5, fill_color="#080A0F", fill_opacity=0.0,
                                 stroke_width=0).move_to(VGroup(bar, words))
        g = VGroup(plate, bar, words).to_corner(DL, buff=0.5)
        g.life = 0.0

        def upd(m, dt):
            m.life += dt
            o = min(1.0, m.life / 0.6) * min(1.0, max(0.0, (hold + 0.6 - m.life) / 0.6))
            bar.set_stroke(opacity=o)
            words.set_opacity(o)
            plate.set_fill(opacity=0.62 * o)
        words.set_opacity(0)
        bar.set_stroke(opacity=0)
        g.add_updater(upd)
        self.add(g)
        return g

    def chapter(self, n: str, en: str, zh: str, shot=None, start: float = 0.0, bright: float = 1.0, **kw):
        """A quiet card between two parts of the story, over the chapter's first shot, dark; when the words go, the light comes up."""
        num = T(n, None, 34, RED, bold=True)
        ttl = T(en, zh, 72, bold=True)
        g = VGroup(num, ttl).arrange(DOWN, buff=0.32)
        g.set_stroke("#05070B", 7, 0.75, background=True)                            # it may lie over a pale sail
        rule = Line(LEFT * 0.9, RIGHT * 0.9, color=RED, stroke_width=4).next_to(g, DOWN, buff=0.42)
        if shot is not None:
            self.film(shot, start=start, dissolve=1.2, bright=0.26, **kw)
        self.mark("card")
        self.play(FadeIn(num, shift=UP * 0.15), FadeIn(ttl, shift=UP * 0.2), run_time=0.8)
        self.play(Create(rule), run_time=0.5)
        self.wait(1.3)
        if shot is not None:
            self.dim(bright, 0.9)
        self.play(FadeOut(VGroup(g, rule), shift=UP * 0.25), run_time=0.6)

    def source(self, en: str, zh: str):
        t = T(en, zh, 17, FAINT).to_corner(DL, buff=0.3)
        return t


__all__ = ["StoryScene", "T", "tr", "lines", "Film", "ZH", "GROUND", "INK", "SOFT", "FAINT", "RED", "AMBER", "BLUE", "GREEN", "THOUGHT", "TRUE",
           "PANEL", "EDGE", "FONT", "FONT_ZH", "MONO", "linear", "smooth"]
