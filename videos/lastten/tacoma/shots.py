"""The moving pictures: each a function ``shot(t, w, h)`` of seconds since it began.  See world.py for what is invented in them."""

from __future__ import annotations

import numpy as np

from explainer.lastten.bridge import _least, frame_at, motor_car, rods, still, van
from explainer.lastten.render3d import Camera, Mesh, box, puff, rotation
from videos.lastten.tacoma import compute as C
from videos.lastten.tacoma.world import (DUSK, JULY, NEW, OLD, STATE, STORM, crawler, cutter, ease, folk, ride, shake, view, walker)

DRAWN_WITH = ("bridge", "paint_road", "sea", "brush", "windflow")
H = OLD.main / 2
CAR = H - 137.0                                             # 450 feet past the east tower
BLACK, GREEN_CAR, BLUE_CAR, TAN = (0.035, 0.037, 0.04), (0.045, 0.075, 0.055), (0.045, 0.06, 0.10), (0.24, 0.20, 0.14)


def full(t, most=38.0, ripple=1.0, start=1.1):
    """The bridge at its worst."""
    return lambda x: (C.bounce(x, t, ripple, 8), C.twist(x, t + start, most * (1 + 0.06 * np.sin(0.4 * t))))


def light(img, k=1.15):
    return (img * k).astype(np.float32)


def aim(eye, look, t=0.0, fov=40.0, much=0.0, roll=0.0) -> Camera:
    s = shake(t, much)
    return Camera(tuple(np.asarray(eye, float) + 0.1 * s), tuple(np.asarray(look, float) + s), fov, roll)


def riding(motion, x, y, up, look, fov, t=0.0, much=0.0) -> Camera:
    """A camera standing on the roadway: it goes up, down and over with it, and its horizon leans the other way."""
    q = np.array([x - 1.0, x, x + 1.0])
    lift, tilt = motion(q)
    e = frame_at(OLD, q, y, up, lift, tilt)[1]
    lx, ly, lz = look
    lift2, tilt2 = motion(np.array([lx, lx + 1.0]))
    f = frame_at(OLD, np.array([lx, lx + 1.0]), ly, lz, lift2, tilt2)[0]
    f = e + (f - e) * 1.0
    sign = 1.0 if lx < x else -1.0
    return Camera(tuple(e), tuple(f + shake(t, much)), fov, float(np.degrees(tilt[1])) * 0.55 * sign)


# --------------------------------------------------------------------------------------------------------------- the opening
def ribbon(t, w, h):
    """From low over the water, the whole span turning over."""
    m = full(t)
    cam = aim((262 - 1.6 * t, -78, 41 + 0.25 * t), (78 - 1.2 * t, 0, 61), t, 60, 0.5)
    return light(view(cam, w, h, t, m, extra=[ride(OLD, motor_car(BLACK), CAR, 1.6, m, 166)]))


def along(t, w, h):
    """Through the east tower, down the length of the bridge: the roadway turning one way near by and the other way beyond."""
    m = full(t, 40)
    cam = aim((516 - 0.7 * t, 0.0, 79), (180, 0, 55.5), t, 23 - 0.12 * t, 0.10)
    return light(view(cam, w, h, 40 + t, m, extra=[ride(OLD, motor_car(BLACK), CAR, 1.6, m, 166)]))


def left_behind(t, w, h):
    """The car, alone on the tilting road, and a man going away from it on his hands and knees."""
    m = full(t, 34, 1.2, 2.0)
    x = CAR + 8 + 0.45 * t
    cam = riding(m, CAR + 30, -3.4, 2.7, (CAR + 4, 0.6, 0.6), 44, t, 0.10)
    return light(view(cam, w, h, 80 + t, m, extra=[ride(OLD, motor_car(BLACK), CAR, 1.6, m, 166), ride(OLD, crawler(3, t), x, -3.0, m, -38)]))


def far_side(t, w, h):
    """From beside the roadway, near the tower: the whole of it lies over, and the car on it, and then goes back."""
    m = full(t, 41)
    cam = aim((404 - 0.7 * t, -62, 59), (190 - 0.5 * t, 0, 53), t, 40, 0.35)
    return light(view(cam, w, h, 120 + t, m, extra=[ride(OLD, motor_car(BLACK), CAR, 1.6, m, 166)]))


# ------------------------------------------------------------------------------------------------- the channel, and two bridges for it
def narrows(t, w, h):
    """The channel with no bridge, and the ferry on it."""
    from explainer.lastten.sea import Sea, Water
    from videos.lastten.tacoma.world import hills, land
    cam = aim((-150 + 3 * t, -1250, 95), (60, 200, 20), t, 52)
    water = Water(time=t, wind=70, rough=0.45, deep=(0.018, 0.070, 0.075), seed=9)
    sea = Sea(cam, w, h, JULY, water)
    boat = ferry().moved(rotation(4), (-190 + 6.0 * t, -420, 0))
    m = Mesh.join(land(), boat)
    for q in (hills(), m):
        sea.mirror(q)
    img = sea.surface()
    for q in (hills(), m):
        sea.draw(img, q)
    return img


def ferry() -> Mesh:
    white = (0.80, 0.79, 0.74)
    k = [box((46, 11, 1.6), (0, 0, 1.0), (0.10, 0.12, 0.12)), box((44, 10.6, 0.3), (0, 0, 2.0), (0.30, 0.25, 0.18)), box((30, 10.2, 3.2), (0, 0, 3.7), white), box((25, 8, 2.4), (0, 0, 6.5), white), box((26, 9, 0.2), (0, 0, 7.8), (0.35, 0.34, 0.32)), box((3.4, 3.4, 2.3), (8.5, 0, 8.9), white)]
    k += [box((1.7, 0.08, 1.2), (x, s * 5.14, 4.0), (0.05, 0.06, 0.07), 0.3) for x in np.arange(-13, 14, 3.1) for s in (-1, 1)]
    k.append(rods([[-3, 0, 7.5]], [[-3.3, 0, 13.0]], 0.95, (0.09, 0.09, 0.09), 0.05, 12))
    return Mesh.join(*k)


def _plan(t, w, h, b):
    cam = aim((-58 + 0.9 * t, -44, 53 + 0.12 * t), (8, 0, 58.5), t, 52)
    return view(cam, w, h, 5 + t, still, b, JULY, rough=0.35, extra=[ride(b, motor_car(GREEN_CAR), -30 + 9 * t, -2.0, still, 0), ride(b, motor_car(TAN), 95 - 9 * t, 2.0, still, 180)])


def plan_state(t, w, h):
    """The state's bridge: under the road a truss 25 feet deep."""
    return _plan(t, w, h, STATE)


def plan_built(t, w, h):
    """The bridge that was built: a steel plate eight feet deep along each side."""
    return _plan(t, w, h, OLD)


def slender(t, w, h):
    """The finished bridge from the south shore, on a fine day."""
    cars = [ride(OLD, motor_car(c), x + s * 14 * t, 2.0 * s * -1, still, 0 if s > 0 else 180) for x, s, c in ((-380, 1, BLACK), (-120, 1, TAN), (60, -1, GREEN_CAR), (330, -1, BLUE_CAR), (210, 1, BLACK))]
    cam = aim((330 + 4 * t, -880, 34), (-40, 0, 72), t, 58)
    return view(cam, w, h, 30 + t, still, OLD, JULY, rough=0.4, extra=cars)


# ------------------------------------------------------------------------------------------------------------------- the bounce
def rolling(t, feet=5.0, n=4, rate=0.16):
    return lambda x: (C.bounce(x, t, feet, n, rate), np.zeros_like(np.asarray(x, float)))


def driver(t, w, h):
    """From behind a windscreen: the road goes up and down like a swell, and the car ahead goes under."""
    v = 12.0
    m = lambda x: (C.bounce(x, t + 1.0, 9.0, 8, 0.21), np.zeros_like(np.asarray(x, float)))            # drawn at the height some drivers told of
    x = 235 - v * t
    cam = riding(m, x, 1.9, 1.45, (x - 130, 1.0, 1.4), 17, t, 0.05)
    cars = [ride(OLD, motor_car(TAN), x - 98, 1.9, m, 180), ride(OLD, motor_car(BLACK), x - 205, 1.9, m, 180), ride(OLD, motor_car(BLUE_CAR), x - 300 + 2 * v * t, -1.9, m, 0), ride(OLD, motor_car(GREEN_CAR), x - 420 + 2 * v * t, -1.9, m, 0)]
    return view(cam, w, h, 60 + t, m, OLD, JULY, rough=0.45, extra=cars)


def evening(t, w, h):
    """The waves in the road, seen from the shore against the evening."""
    m = rolling(t, 8.0, 7, 0.2)
    cars = [ride(OLD, motor_car(BLACK), x + s * 10 * t, -2.0 * s, m, 0 if s > 0 else 180) for x, s in ((-300, 1), (-40, 1), (130, -1), (330, -1))]
    cam = aim((455, -150 + 1.5 * t, 47), (-60, 0, 66), t, 34)
    return view(cam, w, h, 90 + t, m, OLD, DUSK, rough=0.4, extra=cars)


# ------------------------------------------------------------------------------------------------------------ Thursday morning
def early(t, w, h):
    """Eight waves in the road, a grey sea, and a car or two going over."""
    m = lambda x: (C.bounce(x, t, 3.6, 8), np.zeros_like(np.asarray(x, float)))
    cars = [ride(OLD, motor_car(GREEN_CAR), 190 - 11 * t, 1.9, m, 180), ride(OLD, motor_car(TAN), -200 + 11 * t, -1.9, m, 0)]
    cam = aim((452 - 0.8 * t, -46, 66), (60, 0, 60.5), t, 22, 0.12)
    return light(view(cam, w, h, 300 + t, m, extra=cars))


def last_cars(t, w, h):
    """The last to pay the toll: a car, a van far ahead, a man on foot."""
    m = lambda x: (C.bounce(x, t, 3.6, 8), np.zeros_like(np.asarray(x, float)))
    xc = 440 - 9.0 * t
    cam = riding(m, 402, -4.6, 2.2, (250, 0.0, 1.0), 40, t, 0.12)
    ex = [ride(OLD, van(), -40 - 9 * t, 1.9, m, 180), ride(OLD, walker(12, t), 372 - 1.4 * t, -4.6, m, 180, 0.2)]
    if xc < 396:
        ex.append(ride(OLD, motor_car(BLACK), xc, 1.9, m, 180))
    return light(view(cam, w, h, 340 + t, m, extra=ex))


def ties(t, w, h):
    """At mid-span: the short stays between the cable and the road slacken, and snap tight."""
    slip = float(ease(7.4, 7.9, t)) + 0.35 * float(ease(8.8, 9.2, t))
    m = lambda x: (C.bounce(x, t, 3.4, 9), C.twist(x, t - 7.6, 8.0 * float(ease(7.6, 12, t)), 0.23) * (t > 7.6))
    cam = aim((-30 + 0.5 * t, -22, 63.2), (3, -5, 60.8), t, 48, 0.10)
    q = np.array([-24.0, -12.0, 12.0, 24.0])
    lift, tilt = m(q)
    y = -OLD.wide / 2
    foot = frame_at(OLD, q, y, 1.0, lift, tilt)
    top = np.array([slip * 0.9, y, float(OLD.cable(0.0)) + 0.1])
    lift0, tilt0 = m(np.array([0.0]))
    top[2] += float(lift0[0] + y * np.sin(tilt0[0]))
    out = []
    for k, p in enumerate(foot):
        loose = 0.5 + 0.5 * np.sin(2 * np.pi * C.BOUNCE * t + (np.pi if k > 1 else 0))
        loose = max(loose, slip if k < 2 else 0.0)
        u = np.linspace(0, 1, 13)[:, None]
        c = top * (1 - u) + p * u
        c[:, 2] -= (4 * u * (1 - u))[:, 0] * 0.75 * loose
        out.append(rods(c[:-1], c[1:], 0.045, (0.10, 0.10, 0.10), 0.1, 5))
    out.append(rods([top - [0.75, 0, 0]], [top + [0.75, 0, 0]], 0.36, (0.20, 0.205, 0.20), 0.1, 12))                       # the band
    out.append(rods([[top[0] - 0.75 - 0.9 * slip, y, top[2]]], [[top[0] - 0.75, y, top[2]]], 0.262, (0.42, 0.43, 0.42), 0.2, 10))             # bright wire where it has rubbed
    return light(view(cam, w, h, 380 + t, m, extra=out))


TURN_AT = 4.5


def ten_oclock(t, w, h):
    """The change: eight waves up and down, and then, in a moment, two halves turning against each other."""
    k = float(ease(TURN_AT, TURN_AT + 1.2, t))
    grow = 14 * k + 24 * float(ease(TURN_AT + 1, TURN_AT + 11, t))
    m = lambda x: (C.bounce(x, t, 3.4 * (1 - 0.8 * k), 8), C.twist(x, t - TURN_AT, grow, 0.23) * (t > TURN_AT))
    cam = aim((446 - 0.4 * t, -34, 96), (85, 0, 54), t, 26, 0.10)
    x = H - 60 - 9 * min(t, 6.2) + 0.6 * max(0, t - 6.2)
    turn = 180 - 14 * float(ease(5.2, 7.5, t))
    return light(view(cam, w, h, 400 + t, m, extra=[ride(OLD, motor_car(BLACK), H - 60 - 9 * min(t, 8.4) + 0.5 * (min(t, 8.4) - 0) * 0, 1.8, m, turn), ride(OLD, van(), -190, 2.2, m, 180), ride(OLD, folk(12), 150, -4.6, m, 180, 0.2)]))


def crawling(t, w, h):
    """A man on the kerb, on his hands and knees, coming towards the tower."""
    m = full(t, 32, 1.0, 0.4)
    x = 366 + 0.55 * t
    cam = riding(m, 381 + 0.3 * t, -1.0, 1.5, (360, -3.0, 0.6), 46, t, 0.10)
    return light(view(cam, w, h, 460 + t, m, extra=[ride(OLD, crawler(3, t), x, -3.2, m, -30), ride(OLD, motor_car(BLACK), CAR, 1.6, m, 166)]))


# ----------------------------------------------------------------------------------------------------------------- the line
def the_line(t, w, h):
    """A man walking down the middle of the road towards the car: to either side of him it heaves, and he hardly moves."""
    m = full(t, 24, 0.8, 0.2)
    cam = aim((452, 0.0, 70), (250, 0, 55), t, 15 - 0.10 * t, 0.05)
    x = CAR + 44 - 1.35 * t
    return light(view(cam, w, h, 500 + t, m, extra=[ride(OLD, motor_car(BLACK), CAR, 1.6, m, 166), ride(OLD, walker(21, t, 1.5), x, 0.05, m, 180)]))


def at_the_car(t, w, h):
    """He has reached it."""
    m = full(t, 20, 0.8, 0.9)
    cam = riding(m, CAR + 21, -4.2, 2.3, (CAR, 0.8, 0.95), 25 - 0.3 * t, t, 0.06)
    bend = "bend" if t > 1.2 else "stand"
    return light(view(cam, w, h, 540 + t, m, extra=[ride(OLD, motor_car(BLACK, door=True), CAR, 1.6, m, 166), ride(OLD, folk(21, 0.0, bend), CAR + 0.35, 0.05, m, 84)]))


# ----------------------------------------------------------------------------------------------------------------- the fall
BREAK = (-305.0, -122.0)                                        # 600 feet about the west quarter point


def _drop(t):
    """Metres fallen after ``t`` seconds, a little slowed by the ropes at first."""
    t = max(0.0, t)
    return 0.5 * 9.0 * t * t * (0.55 + 0.45 * min(1.0, t / 1.5))


def _spray(img, cam, x0, x1, since, high=38.0, n=16, seed=0, y=0.0):
    if since <= 0 or since > 9:
        return
    rng = np.random.default_rng(seed)
    for k in range(n):
        x = x0 + (x1 - x0) * (k + rng.uniform(0.1, 0.9)) / n
        v, d = rng.uniform(0.35, 1.25), rng.uniform(0, 0.55)
        s = since - d
        if s <= 0:
            continue
        T = 2 * np.sqrt(2 * high * v / 9.8)
        for j in range(7):
            u = (j + 1) / 7
            z = high * v * u * max(0.0, 1 - (2 * s / T - 1) ** 2) if s < T else 0
            if z > 0.4:
                puff(img, cam, (x + rng.uniform(-3, 3) * (0.5 + u), y + rng.uniform(-3, 3) + 2.2 * s * u, z), 2.6 + 2.6 * u + 1.2 * s, (0.80, 0.84, 0.86), 0.62 * (1 - 0.5 * u) * min(1, s * 3) * max(0.0, 1 - s / (T + 1)))
        puff(img, cam, (x, y + 6 * s, 3 + 2 * s), 8 + 5 * s, (0.72, 0.76, 0.78), 0.20 * max(0.0, 1 - s / 9))


def _crumbs(t, x0, x1, seed, rate=5.0, size=0.6):
    """Bits of the roadway on their way down."""
    out, rng = [], np.random.default_rng(seed)
    for k in range(int(rate * 40)):
        born, x, y = k / rate + rng.uniform(0, 0.1) - 3.5, rng.uniform(x0, x1), rng.uniform(-3.5, 3.5)
        s = t - born
        q = size * rng.uniform(0.4, 1.7)
        spin = rng.uniform(-200, 200, 3)
        if 0 < s < 3.6:
            z = 56 - 4.9 * s * s
            if z > 0:
                out.append(box((q, 0.8 * q, 0.35 * q), (0, 0, 0), (0.32, 0.315, 0.30)).moved(rotation(*(spin * s)), (x, y + 1.2 * s, z)))
    return out


def under(t, w, h):
    """The cutter goes through, and pieces of the road come down about her."""
    m = full(t, 36, 1.0, 0.6)
    y = -95 + 8.2 * t
    boat = cutter().moved(rotation(84, 1.1 * np.sin(0.9 * t), 4.5 * np.sin(0.75 * t + 1)), (22, y, -0.25 + 0.35 * np.sin(0.9 * t)))
    cam = aim((-52, -168, 7.5 + 0.4 * np.sin(0.8 * t)), (12, 0, 34), t, 58, 0.7)
    foam = [(22 - 2, y - 30, 16, 0.75), (22, y - 12, 9, 0.7)]
    img = view(cam, w, h, 600 + t, m, extra=[boat, *_crumbs(t, -26, 16, 5, 4.0, 0.9)], foam=foam)
    rng = np.random.default_rng(5)
    for k in range(int(4.0 * 40)):                                       # and the small splash of each
        born, x, yy = k / 4.0 + rng.uniform(0, 0.1) - 3.5, rng.uniform(-26, 16), rng.uniform(-3.5, 3.5)
        q = 0.9 * rng.uniform(0.4, 1.7)
        rng.uniform(-200, 200, 3)
        s = t - born - 3.38
        if 0 < s < 1.6:
            for j in range(3):
                puff(img, cam, (x, yy + 4, 7 * q * (j + 1) / 3 * (1 - (s / 0.8 - 1) ** 2)), 0.8 + 0.9 * s, (0.8, 0.84, 0.86), 0.5 * max(0, 1 - s / 1.6))
    return light(img)


def first_fall(t, w, h):
    """Six hundred feet of the road near the western side break away."""
    t0 = 3.0
    s = t - t0
    m0 = full(t, 40 if s < 0 else 40 - 30 * float(ease(0, 7, s)), 1.0, 1.9)
    cam = aim((-20 - 0.8 * t, -365, 20), (-190, 0, 47 - 14 * float(ease(t0, t0 + 2.5, t))), t, 54, 0.6 + 0.8 * float(np.exp(-abs(s - 3.6))))
    if s < 0:
        return light(view(cam, w, h, 700 + t, m0, extra=_crumbs(t, -230, -200, 7, 5.0, 1.2)))
    pieces, spray = [], []
    for k in range(4):                                                    # it goes in four pieces, the middle first
        a = BREAK[0] + (BREAK[1] - BREAK[0]) * k / 4
        b = a + (BREAK[1] - BREAK[0]) / 4
        late = (0.45, 0.0, 0.10, 0.70)[k]
        d = _drop(s - late)
        turn = np.radians(-36 - (26, 40, 34, 22)[k] * max(0.0, s - late))
        if d < 64:
            pieces.append((a + 0.3, b - 0.3, d, np.radians((9, 2, -3, -10)[k]) * min(1.5, max(0.0, s - late)), turn))
        hit = late + 3.62
        spray.append((a, b, s - hit, 20 + k))
    foam = [(x, 6 + 1.5 * q, 24 + 5 * q, 0.95 * max(0, 1 - q / 14)) for a, b, q, _ in spray if q > 0 for x in ((a + b) / 2,)]
    img = view(cam, w, h, 700 + t, m0, gone=[BREAK], fallen=pieces, extra=_crumbs(t, -290, -140, 9, 9.0, 1.4), foam=foam)
    for a, b, q, seed in spray:
        _spray(img, cam, a, b, q, 44, 12, seed)
    return light(img)


def waiting(t, w, h):
    """A gap in the bridge, and what is left almost still."""
    m = full(t, 4 + 12 * float(ease(4, 13, t)), 0.5, 0.4)
    cam = aim((392 - 1.2 * t, -14, 98), (-90, 0, 48), t, 34, 0.12)
    return light(view(cam, w, h, 760 + t, m, gone=[BREAK], extra=[ride(OLD, motor_car(BLACK), CAR, 1.6, m, 166)]))


def last_fall(t, w, h):
    """The rest lets go, piece after piece, towards both towers."""
    m = full(t, 24, 1.0, 1.2)
    edges = [BREAK[1] + k * (H - 6 - BREAK[1]) / 12 for k in range(13)]
    west = [BREAK[0] - k * (H - 6 + BREAK[0]) / 3 for k in range(4)]
    order = [(edges[k], edges[k + 1], 0.8 + 0.62 * k) for k in range(12)] + [(west[k + 1], west[k], 1.6 + 1.1 * k) for k in range(3)]
    gone, pieces, spray = [BREAK], [], []
    for k, (a, b, at) in enumerate(order):
        s = t - at
        if s <= 0:
            continue
        gone.append((a, b))
        d = _drop(s)
        if d < 64:
            pieces.append((a + 0.3, b - 0.3, d, np.radians(-7 if a > BREAK[1] else 7) * min(1.6, s), np.radians(18 + (14 + 7 * (k % 3)) * s) * (1 if k % 2 else -1)))
        spray.append((a, b, s - 3.62, 40 + k))
    merged = []
    for a, b in sorted(gone):
        if merged and a <= merged[-1][1] + 0.5:
            merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
        else:
            merged.append((a, b))
    ex = [ride(OLD, motor_car(BLACK), CAR, 1.6, m, 166)] if not any(a <= CAR <= b for a, b in merged) else []
    k = float(ease(3, 11, t))
    foam = [((a + b) / 2, 6 + 1.5 * q, 24 + 5 * q, 0.9 * max(0, 1 - q / 14)) for a, b, q, _ in spray if q > 0]
    cam = aim((150 + 1.0 * t, -520, 24), (70 + 170 * float(ease(3.5, 12, t)), 0, 58 - 14 * k), t, 58, 0.7)
    img = view(cam, w, h, 820 + t, m, gone=merged, fallen=pieces, foam=foam, lean=3.7 * k, slack=9.0 * k, extra=ex)
    for a, b, q, seed in spray:
        _spray(img, cam, a, b, q, 44, 9, seed)
    return light(img)


def ruin(t, w, h):
    """Afterwards: the cables with nothing to carry, the side spans hanging, the towers drawn back."""
    m = lambda x: (0.12 * np.sin(0.7 * t) * np.ones_like(np.asarray(x, float)), np.zeros_like(np.asarray(x, float)))
    cam = aim((560 - 1.2 * t, -430, 46), (60, 0, 62), t, 52, 0.25)
    return light(view(cam, w, h, 900 + 0.6 * t, m, gone=[(-H + 3, H - 3)], lean=3.7, slack=9.0, rough=0.7))


def new_bridge(t, w, h):
    """The bridge of 1950, on the old piers."""
    cars = [ride(NEW, motor_car(c), x + s * 14 * t, y * s * -1, still, 0 if s > 0 else 180) for x, s, y, c in ((-300, 1, 2.2, BLACK), (-80, 1, 5.6, TAN), (40, -1, 2.2, GREEN_CAR), (150, -1, 5.6, BLUE_CAR), (230, 1, 2.2, (0.30, 0.06, 0.05)))]
    cam = aim((270 - 1.4 * t, -96, 47), (60, 0, 62), t, 58)
    return view(cam, w, h, 30 + t, still, NEW, JULY, rough=0.4, extra=cars)


def last_drive(t, w, h):
    """Over it, towards evening."""
    x = -300 + 11.0 * t
    cam = aim((x, -2.0, float(NEW.level(x)) + 1.75), (x + 100, -1.4, float(NEW.level(x + 100)) + 2.8), t, 46)
    cars = [ride(NEW, motor_car(BLACK), x + 60, -2.2, still, 0), ride(NEW, motor_car(TAN), x + 380 - 24 * t, 2.2, still, 180)]
    from dataclasses import replace
    return view(cam, w, h, 60 + t, still, NEW, replace(DUSK, sun=(0.93, 0.25, 0.11)), rough=0.4, extra=cars)


# ----------------------------------------------------------------------------------------------------------- the computed wind
def smoke_still(t, w, h):
    """A computed wind past the section, held still."""
    from explainer.lastten.windflow import picture
    return picture(C.flow(False), min(t, 13.9), w, h, 0.0)


def smoke_turning(t, w, h):
    """The same wind, and the deck turning as the bridge's did."""
    from explainer.lastten.windflow import picture
    return picture(C.flow(True), min(t, 39.9), w, h, float(C.turning_deck(min(t, 39.9))))


ALL = {f.__name__: f for f in (ribbon, along, left_behind, far_side, narrows, plan_state, plan_built, slender, driver, evening, early, last_cars, ties, ten_oclock, crawling, the_line, at_the_car, under, first_fall, waiting, last_fall, ruin, new_bridge, last_drive, smoke_still, smoke_turning)}
