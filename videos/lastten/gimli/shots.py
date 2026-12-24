"""The film's moving pictures: each shot is a function of the time since it began (seconds) that returns a frame, linear colour,
``h`` by ``w`` by 3.  ``kit.StoryScene.film`` plays one behind whatever a scene draws.  Contact sheet: ``python -m
videos.lastten.gimli.shots``."""

from __future__ import annotations

import math

import numpy as np

from explainer.lastten.airliner import WHEELS, b767
from explainer.lastten.render3d import Camera, Mesh, draw_mesh, puff, rotation, surface

from . import world as W
from .compute import TOUCH_FT

TOUCH = TOUCH_FT * 0.3048           # where the main wheels met the runway: 244 m from its near end
STOP = 1330.0                       # where the body came to rest (the report says only: before the campers)
V0 = 88.0                           # touchdown speed, m/s: about 170 knots, flapless
ROLL = 2 * (STOP - TOUCH) / V0      # seconds from touchdown to a stop at a steady deceleration
NOSE = 3.2                          # seconds after touchdown when the nose came down


def ease(a: float, b: float, t: float) -> float:
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return tuple(x + (y - x) * k for x, y in zip(a, b))


# --------------------------------------------------------------------------------------------------------- high up
def _above(cam, sky, w, h, gear="up", lit=True, turbine=False, pitch=2.0, bank=0.0, z=12_500.0, heading=0.0):
    img = W.backdrop(cam, w, h, sky)
    draw_mesh(img, cam, b767(gear, lit, turbine).moved(rotation(heading, pitch, bank), (0, 0, z)), sky, fog=False)
    return img


def cruise(t, w, h, engines=True):
    """Beside it at 41,000 feet, drifting slowly from the wing towards the nose."""
    z = 12_500.0
    a = math.radians(62 - 1.5 * t)
    sky = W.cruise(drift=230.0 * t)
    cam = Camera((80 * math.cos(a), 80 * math.sin(a), z + 5 - 0.10 * t), (-2, 0, z + 4), 44)
    return _above(cam, sky, w, h, bank=0.4 * math.sin(0.5 * t), z=z)


def descending(t, w, h):
    """From behind and above, going away into the evening: no lights, nose a little down."""
    z = 10_650.0 - 9 * t
    sky = W.cruise(20.35, drift=200.0 * t)
    cam = Camera((-105 + 1.0 * t, -46 + 1.2 * t, z + 21), (14, 0, z - 2), 40)
    return _above(cam, sky, w, h, lit=False, turbine=True, pitch=-3.0, bank=0.8 * math.sin(0.35 * t), z=z)


def gliding(t, w, h):
    """In front of it, looking back: two still engines."""
    z = 8_500.0
    a = math.radians(17 + 1.1 * t)
    sky = W.cruise(20.45, drift=190.0 * t)
    cam = Camera((88 * math.cos(a), 88 * math.sin(a), z - 7 + 0.35 * t), (0, 2, z - 1), 36)
    return _above(cam, sky, w, h, lit=False, turbine=True, pitch=-2.5, bank=1.2 * math.sin(0.4 * t), z=z)


def turning(t, w, h):
    """The turn for Gimli, seen from outside it."""
    z = 4_200.0
    bank = 24 * ease(0, 4, t)
    sky = W.cruise(20.53, drift=170.0 * t, cloud_top=2300.0, cover=0.62)
    cam = Camera((-70, 62, z + 26), (6, 0, z), 42)
    return _above(cam, sky, w, h, lit=False, turbine=True, pitch=-3.0, bank=bank, heading=-3.0 * max(0, t - 1), z=z)


def through_cloud(t, w, h, bank=0.0):
    """What the pilots see ahead: the top of the cloud and the low sun, for the cockpit window."""
    sky = W.cruise(20.4, drift=0.0)
    head = math.radians(18 - bank * t * 0.12)
    z = 9_500.0
    cam = Camera((210.0 * t, 0, z), (210.0 * t + 100 * math.cos(head), 100 * math.sin(head), z - 7), 62, roll=bank)
    return W.backdrop(cam, w, h, sky)


# ------------------------------------------------------------------------------------------------ the approach and the landing
def state(t):
    """The aircraft ``t`` seconds after its main wheels touched: (centre, rotation, gear).  Before that: the slip, then level."""
    if t < 0:
        x = TOUCH + 92.0 * t + 0.10 * t * t
        slip = ease(-33, -28, t) * (1 - ease(-9.5, -5.5, t))
        s = -t
        # steep in the slip, then the flare
        h = 0.55 * s + 0.075 * s * s if s < 9 else 11.0 + 1.90 * (s - 9) + 0.42 * (s - 9) ** 2 if s < 14 else 31.0 + 6.1 * (s - 14) + 0.62 * (s - 14) ** 2 if s < 28 else \
            237.9 + 23.4 * (s - 28)
        wing = -21 * slip                             # nose to the right, left wing low: crossed
        lean = -7.0 * slip * 6                       # drifts off line a little, and back
        return (x, lean * 0.25, h - WHEELS + 2.0 * slip), rotation(-13 * slip, 3.6 - 2.4 * ease(-60, -12, -abs(t)) - 3.5 * slip, wing), "main"
    k = min(t, ROLL)
    x = TOUCH + V0 * k - 0.5 * V0 / ROLL * k * k
    pitch = 3.6 * (1 - ease(0.3, 2.2, t)) - 8.3 * ease(1.9, NOSE, t)
    rot = rotation(0, pitch, 0)
    wheel = np.array([-2.1, 0, WHEELS])
    at = np.array([x - 2.1, 0, 0]) - rot @ wheel
    if NOSE < t < ROLL:
        at[2] += 0.05 * math.sin(31 * t) * (1 - t / ROLL)
    return tuple(at), rot, "main"


def _landing(t, cam, w, h, hour=20.63, field=True, more=(), wheels=True):
    sky = W.evening(hour)
    img = W.backdrop(cam, w, h, sky)
    at, rot, gear = state(t)
    plane = b767(gear if wheels else "up", False, t < 0).moved(rot, at)
    ahead = np.linalg.norm(np.array(at) - cam.eye)
    drawn = False
    # the ground's things are far or near of the aircraft according to where the camera stands
    for m in W.things() if field else []:
        near = np.linalg.norm(m.v.mean(0)[:2] - np.array(cam.eye)[:2])
        if not drawn and near < ahead:
            _shadow(img, cam, at, rot)
            draw_mesh(img, cam, plane, sky)
            drawn = True
        draw_mesh(img, cam, m, sky)
    if not drawn:
        _shadow(img, cam, at, rot)
        draw_mesh(img, cam, plane, sky)
    for m in more:
        draw_mesh(img, cam, m, sky)
    _smoke(img, cam, t)
    return img


def _shadow(img, cam, at, rot):
    """Darker concrete under the body when it is close to the ground."""
    high = at[2] + WHEELS
    if high > 14:
        return
    a = 0.55 * (1 - high / 14)
    for k in np.linspace(-20, 20, 9):
        p = rot @ np.array([k, 0, 0]) + np.array(at)
        puff(img, cam, (p[0], p[1], 0.05), 4.2, (0.05, 0.05, 0.06), a * 0.4)


def _smoke(img, cam, t):
    rng = np.random.default_rng(11)
    if t > 0:
        for k in range(26):                 # rubber, where the wheels met the ground
            age = t - 0.04 * k
            if 0 < age < 5:
                x = TOUCH + V0 * 0.04 * k
                for side in (-4.6, 4.6):
                    puff(img, cam, (x + rng.uniform(-1, 1), side, 0.8 + 0.9 * age), 1.6 + 2.2 * age, (0.78, 0.74, 0.72), 0.30 * (1 - age / 5))
    if t > NOSE:                            # dust and smoke from the nose
        last = min(t, ROLL)
        for k in range(70):
            born = NOSE + 0.30 * k
            if born > last:
                break
            age = t - born
            if age < 9:
                at, rot, _ = state(born)
                p = rot @ np.array([20.0, 0, -2.3]) + np.array(at)
                puff(img, cam, (p[0] + 4 * min(age, 1), p[1] + rng.uniform(-1, 1) * (1 + 0.4 * age), 0.5 + 0.55 * age), 1.2 + 0.85 * age,
                     (0.62, 0.57, 0.54), 0.50 * (1 - age / 9))
        if t > ROLL:                        # a little smoke goes on rising
            for k in range(8):
                age = np.mod(t - ROLL + 0.8 * k, 6.4)
                puff(img, cam, (STOP + 20 + 0.6 * age, 0.5 * math.sin(k), 1 + 1.5 * age), 0.9 + 0.8 * age, (0.50, 0.47, 0.46), 0.42 * (1 - age / 6.4))


def slip_from_front(t, w, h):
    """A long lens from the runway: it comes down sideways."""
    s = t - 31.0
    at, _, _ = state(s)
    eye = (TOUCH + 330, -10, 5)
    far = math.dist(eye, at)
    cam = Camera(eye, (at[0], at[1], at[2] - 0.6), min(16.0, math.degrees(2 * math.atan((36 + 0.4 * t) / far))))
    return _landing(s, cam, w, h)


def slip_chase(t, w, h, wheels=True):
    """Behind and above it in the slip, the runway ahead."""
    s = t - 28.5
    at, _, _ = state(s)
    cam = Camera((at[0] - 92, at[1] - 34, at[2] + 24), (at[0] + 60, at[1] + 12, at[2] - 12), 50)
    return _landing(s, cam, w, h, wheels=wheels)


def cockpit_view(t, w, h, start=-22.0, slip=True):
    """From the captain's seat."""
    s = start + t
    at, rot, _ = state(s)
    eye = rot @ np.array([20.0, 0.6, 1.0]) + np.array(at)
    b = math.degrees(math.asin(rot[2, 1]))
    look = rot @ np.array([1.0, 0, -0.06])
    cam = Camera(tuple(eye), tuple(eye + 100 * look), 60, roll=b)
    sky = W.evening()
    img = W.backdrop(cam, w, h, sky)
    for m in W.things():
        draw_mesh(img, cam, m, sky)
    return img


def touchdown(t, w, h):
    """Beside the runway as the wheels meet it, and then keeping up."""
    s = t - 3.4
    at, _, _ = state(s)
    k = ease(-3.4, 6, s)
    cam = Camera((at[0] + 48 - 10 * k, -58 + 8 * k, 4.2), (at[0] + 4, 0, max(4.0, at[2] - 1.0)), 44)
    return _landing(s, cam, w, h)


def nose_down(t, w, h, start=1.2):
    """Low and ahead of the nose as it falls."""
    s = start + t
    at, _, _ = state(s)
    cam = Camera((at[0] + 58, -19, 2.4), (at[0] + 10, 0, 3.2), 46)
    return _landing(s, cam, w, h)


def last_metres(t, w, h):
    """From among the tents, looking back down the runway."""
    s = ROLL - 11 + t
    cam = Camera((1503, 13.5, 2.3), (1330, 1, 5.5), 40)
    return _landing(s, cam, w, h)


def at_rest(t, w, h, people=False):
    """Nose on the concrete, tail in the air, the evening going on."""
    a = math.radians(-52 + 0.7 * t)
    cam = Camera((STOP + 5 + 78 * math.cos(a), 78 * math.sin(a), 6 + 0.12 * t), (STOP - 1, 0, 6), 44)
    return _landing(ROLL + 6 + t, cam, w, h, hour=20.75, more=[_slides()] + ([_runners(t)] if people else []))


def _slides():
    """The rear slides: far too steep, their ends off the ground."""
    at, rot, _ = state(ROLL + 1)
    parts = []
    for side in (1, -1):
        door = rot @ np.array([-17.5, side * 2.35, 0.2]) + np.array(at)
        foot = np.array([door[0] - 1.0, side * 5.6, 0.8])
        across = np.array([0.9, 0, 0])
        p = np.array([[door - across, door + across], [foot - across, foot + across]])
        parts.append(surface(p, (0.80, 0.62, 0.16), 0.1, flip=side < 0))
        parts.append(surface(p, (0.80, 0.62, 0.16), 0.1, flip=side > 0))
    return Mesh.join(*parts)


def _runners(t):
    """People from the race track, coming to the nose with extinguishers."""
    n = 7
    k = np.arange(n)
    gone = np.minimum(1.0, np.maximum(0.0, (t - 0.4 * k) * 4.6 / (62 + 3 * k)))
    x = STOP + 26 + 1.1 * (k % 3) + (1 - gone) * (62 + 3 * k)
    y = (k - 3) * 1.7 + (1 - gone) * (k - 3) * 1.5
    return W._people(x, y, 23)


def camp(t, w, h, plane=True):
    """The families' tents, the old runway, and something coming."""
    sky = W.evening()
    cam = Camera((1905 - 1.2 * t, 24 - 0.10 * t, 4.6), (1000, -2.5, 20), 8.6)
    img = W.backdrop(cam, w, h, sky)
    if plane:
        at, rot, gear = state(min(-25 + t, -1))
        draw_mesh(img, cam, b767("main", False, True).moved(rot, at), sky)
    for m in W.things():
        draw_mesh(img, cam, m, sky)
    return img


def overhead(t, w, h):
    """It goes over the threshold, low, and there is nothing to hear but air."""
    s = -11.0 + t
    at, _, _ = state(s)
    cam = Camera((TOUCH - 470, -74, 1.7), (at[0] + 6, at[1], at[2] + 0.13 * math.hypot(at[0] - TOUCH + 470, 74)), 47)
    return _landing(s, cam, w, h)


# -------------------------------------------------------------------------------------------------------- on the ground
def _ramp(cam, sky, w, h, truck=True, lit=True):
    img = W.ramp(cam, w, h, sky)
    plane = b767("down", lit).moved(None, (0, 0, -WHEELS))
    things = W.ramp_things(truck)
    draw_mesh(img, cam, things[0], sky)
    for k in np.linspace(-20, 20, 9):
        puff(img, cam, (k, 0, 0.02), 5.0, (0.03, 0.03, 0.04), 0.22)
    draw_mesh(img, cam, plane, sky)
    for m in things[1:]:
        draw_mesh(img, cam, m, sky)
    return img


def edmonton(t, w, h):
    """The night before, under the lights."""
    a = math.radians(48 - 1.3 * t)
    cam = Camera((62 * math.cos(a), 62 * math.sin(a), 5.0 + 0.12 * t), (3, 0, 6.0), 48)
    return _ramp(cam, W.night(), w, h, truck=False)


def montreal(t, w, h):
    """In daylight, with the fuel truck at the wing."""
    a = math.radians(66 - 1.1 * t)
    cam = Camera((60 * math.cos(a), 60 * math.sin(a), 9.0 - 0.1 * t), (2, 4, 4.6), 46)
    return _ramp(cam, W.noon(), w, h, lit=False)


def under_wing(t, w, h):
    """Walking in under the wing."""
    cam = Camera((24 - 0.55 * t, 25 - 0.35 * t, 1.75), (0, 8, 3.9), 58)
    return _ramp(cam, W.noon(), w, h, lit=False)


ALL = {f.__name__: f for f in (camp, overhead, cruise, descending, gliding, turning, through_cloud, slip_from_front, slip_chase, cockpit_view,
                               touchdown, nose_down, last_metres, at_rest, edmonton, montreal, under_wing)}


def sheet(path, names=None, times=(1, 8, 16), w=640, h=360):
    from PIL import Image, ImageDraw

    from explainer.lastten.render3d import develop
    names = names or list(ALL)
    out = Image.new("RGB", (w * len(times), h * len(names)))
    for j, n in enumerate(names):
        for i, t in enumerate(times):
            im = Image.fromarray(develop(ALL[n](t, w, h))[..., :3])
            ImageDraw.Draw(im).text((8, 6), f"{n} {t}s", fill="white")
            out.paste(im, (i * w, j * h))
    out.save(path)


if __name__ == "__main__":
    import sys
    sheet(sys.argv[1] if len(sys.argv) > 1 else "renders/gimli_shots.png", sys.argv[2:] or None)
