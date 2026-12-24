"""The paints of a wooden warship: planks, gilding, canvas (numbers 20 to 39 of ``render3d.PAINT``), worked out pixel by pixel.

What numba compiles is kept under a hash of this file and its neighbours (``explainer/lastten/__init__.py``); the first picture after an edit takes a minute or two."""

from __future__ import annotations

import numpy as np
from numba import njit

from .brush import _hash, _line, _mix, fbm, smooth

SHIP_PAINT = {"hull": 20, "deck": 21, "canvas sail": 22, "gilt": 23, "red side": 24, "frieze": 25, "spar": 26, "grating": 27, "glass": 28,
              "end grain": 29, "wreck": 30, "ballast": 31, "lid": 32, "arms": 33, "flag": 34, "shingle": 35, "clinker": 36, "carving": 37,
              "stave": 38, "inside": 39}


# ---------------------------------------------------------------------------------- the carved figures, and their colours from close by
_RED, _GREEN, _BLUE, _GOLD, _SKIN, _PALE = (.31, .075, .055), (.115, .19, .12), (.10, .145, .23), (.56, .40, .165), (.50, .345, .235), (.50, .455, .37)
CARVINGS = [("warrior", k) for k in range(6)] + [("term", k) for k in range(4)] + [("emperor", k) for k in range(7)] + [("cherub", 0), ("cherub", 1), ("hercules", 0),
            ("king", 0), ("lion", 0), ("griffin", 0)]


def carving(kind: str, seed: int) -> list:
    """The limbs of a figure one unit tall, its feet at the origin: ``(x0, z0, r0, x1, z1, r1, lift, colour)`` each, round, from one end to the other."""
    g = np.random.default_rng([17, seed, len(kind)])
    RED, GREEN, BLUE, GOLD, SKIN, PALE = _RED, _GREEN, _BLUE, _GOLD, _SKIN, _PALE
    cloak = (RED, GREEN, BLUE, (.46, .30, .10), (.33, .10, .13), (.22, .27, .33))[seed % 6]
    coat = (GOLD, (.30, .33, .36), GOLD, PALE, (.34, .38, .40), GREEN)[(seed * 2 + 1) % 6]
    hair = ((.24, .13, .07), (.46, .31, .12), (.40, .38, .34))[seed % 3]
    s = 1 if seed % 2 else -1
    dark = (.07, .045, .03)
    P = []
    def face(z, r=.062, w=1.0):
        P.extend([(0, z, r, 0, z - .025, r * .84, .06, SKIN), (0, z + .002, .011, 0, z - .016, .013, .116, SKIN), (-.024 * w, z + .008, .0085, -.020 * w, z + .008, .0085, .121, dark), (.024 * w, z + .008, .0085, .020 * w, z + .008, .0085, .121, dark),
                  (-.014, z - .036, .0065, .014, z - .036, .0065, .118, (.36, .10, .08)), (-.030 * w, z + .026, .0065, -.012, z + .024, .006, .117, hair), (.030 * w, z + .026, .0065, .012, z + .024, .006, .117, hair)])
    if kind == "warrior":
        P += [(-.17, .74, .09, -.20, .12, .07, -.03, cloak), (.17, .74, .09, .20, .12, .07, -.03, cloak)]
        P += [(-.075, .42, .075, -.09, .20, .05, .0, SKIN), (.075, .42, .075, .10 + .03 * s, .20, .05, .0, SKIN),
              (-.09, .21, .053, -.10, .04, .045, .01, GOLD), (.10 + .03 * s, .21, .053, .12, .04, .045, .01, GOLD),
              (-.10, .025, .04, -.14, .02, .03, .03, hair), (.12, .025, .04, .16, .02, .03, .03, hair)]
        P += [(0, .72, .135, 0, .55, .105, .02, coat)] + [(x, .50, .034, 1.25 * x, .36, .030, .085 - 3 * x * x, cloak if j % 2 else GOLD) for j, x in enumerate(np.linspace(-.11, .11, 7))]
        P += [(-.085, .535, .022, .085, .535, .022, .115, GOLD), (-.05, .72, .055, -.05, .70, .055, .10, coat), (.05, .72, .055, .05, .70, .055, .10, coat), (0, .60, .03, 0, .57, .03, .115, GOLD)]
        P += [(s * .15, .75, .062, s * .25, .60, .045, .03, coat), (s * .25, .58, .045, s * .20, .47, .035, .06, SKIN), (-s * .15, .75, .062, -s * .26, .67, .045, .03, coat), (-s * .27, .66, .045, -s * .25, .82, .035, .06, SKIN)]
        P += [(s * .13, .79, .035, s * .19, .77, .035, .075, GOLD), (-s * .13, .79, .035, -s * .19, .77, .035, .075, GOLD)]
        P += [(-s * .25, 1.02, .0125, -s * .25, .05, .0125, .06, GOLD)] if seed % 3 else [(s * .20, .47, .020, s * .30, .16, .012, .08, PALE)]
        P += [(s * .21, .40, .115, s * .21, .30, .105, .05, GOLD), (s * .21, .39, .090, s * .21, .31, .085, .085, cloak), (s * .21, .35, .032, s * .21, .35, .032, .155, GOLD)]
        P += [(0, .82, .045, 0, .80, .05, .03, SKIN)]
        face(.885)
        P += [(0, .94, .064, 0, .935, .066, .058, GOLD), (-.062, .915, .014, .062, .915, .014, .112, GOLD), (0, 1.0, .022, -s * .03, 1.02, .022, .06, cloak), (-s * .03, 1.02, .03, -s * .10, .97, .028, .04, cloak)]
        P += [(0, .835, .040, 0, .795, .022, .092, hair)] if seed % 2 else []
    elif kind == "term":                                                           # a man or woman to the waist, on a tapering post
        flesh = SKIN if seed % 2 else coat
        P += [(0, .50, .115, 0, .10, .060, .0, cloak), (-.10, .525, .030, .10, .525, .030, .10, GOLD), (-.06, .08, .030, .06, .08, .030, .04, GOLD), (-.08, .03, .030, .08, .03, .030, .04, GOLD)]
        P += [(0, .43, .034, 0, .41, .034, .10, GOLD), (0, .33, .028, 0, .31, .028, .09, GOLD), (0, .24, .022, 0, .22, .022, .08, GOLD), (-.055, .48, .012, -.03, .14, .010, .095, GOLD), (.055, .48, .012, .03, .14, .010, .095, GOLD)]
        P += [(0, .74, .12, 0, .58, .095, .02, flesh), (-.05, .71, .054, -.05, .71, .054, .09, flesh), (.05, .71, .054, .05, .71, .054, .09, flesh), (-.09, .60, .028, .09, .57, .028, .10, cloak)]
        P += [(-.13, .76, .05, -.17, .63, .04, .02, SKIN), (-.17, .62, .04, -.05, .575, .033, .09, SKIN), (.13, .76, .05, .17, .63, .04, .02, SKIN), (.17, .62, .04, .05, .565, .033, .09, SKIN)]
        P += [(0, .82, .045, 0, .80, .05, .03, SKIN), (0, .91, .078, 0, .86, .084, .005, hair)]
        face(.885)
        P += [(0, .945, .055, 0, .94, .058, .055, hair), (-.10, .985, .028, .10, .985, .028, .05, GOLD), (-.115, 1.02, .022, .115, 1.02, .022, .07, GOLD)]
    elif kind == "emperor":                                                        # the beakhead's Roman emperors: standing, robed
        bare = seed % 4 == 1                                                       # some in armour with bare legs, some in a long robe
        P += [(0, .70, .13, 0, .10, .125, -.02, cloak), (0, .74, .125, 0, .55, .105, .03, coat), (s * .02, .73, .06, -s * .10, .30, .05, .075, cloak)]
        P += [(-.055, .42, .058, -.07, .10, .036, .07, SKIN if bare else PALE), (.06, .42, .058, .08, .10, .036, .07, SKIN if bare else PALE), (-.07, .06, .036, -.10, .045, .030, .10, GOLD), (.08, .06, .036, .11, .045, .030, .10, GOLD)]
        P += [(x, .52, .032, 1.2 * x, .37, .028, .095, GOLD if q % 2 else cloak) for q, x in enumerate((-.09, -.045, 0, .045, .09))] if bare else [(x, .48, .026, 1.25 * x, .11, .022, .09, PALE if q % 2 else cloak) for q, x in enumerate((-.085, -.03, .03, .085))]
        P += [(-.09, .54, .020, .09, .54, .020, .125, GOLD), (s * .13, .74, .055, s * .17, .58, .042, .04, coat), (s * .17, .57, .040, s * (.10 if seed % 3 else .19), .46 + .05 * (seed % 3), .032, .10, SKIN)]
        P += [(-s * .13, .75, .055, -s * .20, .64, .042, .04, coat), (-s * .20, .63, .040, -s * (.20 if seed % 2 else .10), .78 if seed % 2 else .60, .032, .10, SKIN)]
        P += [(-s * .20, .56, .013, -s * .20, 1.00, .013, .13, GOLD), (-s * .20, 1.00, .024, -s * .20, 1.00, .024, .13, GOLD)] if seed % 2 else [(s * .15, .50, .016, s * .22, .14, .012, .11, PALE), (s * .10, .47, .014, s * .20, .49, .014, .12, GOLD)]
        P += [(0, .855, .045, 0, .815, .026, .10, hair)] if seed % 3 == 0 else []
        P += [(-.13, .035, .032, .13, .035, .032, .03, GOLD)]
        face(.88)
        P += [(0, .93, .062, 0, .925, .063, .045, hair), (-.055, .925, .013, .055, .925, .013, .110, GOLD), (0, .82, .045, 0, .80, .05, .03, SKIN)]
    elif kind == "cherub":
        P += [(-.10, .70, .06, -.27, .84, .09, -.02, GOLD), (.10, .70, .06, .27, .84, .09, -.02, GOLD), (-.12, .66, .04, -.33, .74, .045, .0, (.50, .34, .12)), (.12, .66, .04, .33, .74, .045, .0, (.50, .34, .12)),
              (0, .62, .12, 0, .48, .13, .03, SKIN), (-.07, .40, .085, -.12, .18, .055, .03, SKIN), (.07, .40, .085, .14, .20, .055, .03, SKIN), (-.12, .14, .05, -.15, .05, .045, .03, SKIN), (.14, .16, .05, .12, .05, .045, .03, SKIN),
              (-.13, .66, .055, -.24, .54, .045, .04, SKIN), (.13, .66, .055, .24, .56, .045, .04, SKIN), (0, .91, .095, 0, .87, .10, .0, hair), (-.15, .44, .045, .15, .40, .045, .075, cloak), (.13, .41, .045, .20, .26, .03, .05, cloak)]
        face(.85, .085, 1.4)
        P += [(-.05, .935, .032, .05, .935, .032, .06, hair)]
    elif kind == "hercules":
        club, skinn = (.24, .15, .08), (.44, .29, .11)
        P += [(-.08, .46, .09, -.12, .26, .065, .02, SKIN), (.08, .46, .09, .13, .26, .065, .02, SKIN), (-.12, .22, .065, -.12, .06, .045, .02, SKIN), (.13, .22, .065, .14, .06, .045, .02, SKIN), (-.12, .025, .042, -.17, .02, .03, .03, SKIN), (.14, .025, .042, .19, .02, .03, .03, SKIN),
              (0, .72, .15, 0, .56, .12, .03, SKIN), (-.07, .735, .072, -.06, .73, .072, .105, SKIN), (.07, .735, .072, .06, .73, .072, .105, SKIN), (-.035, .62, .032, -.035, .60, .032, .125, SKIN), (.035, .62, .032, .035, .60, .032, .125, SKIN), (-.035, .555, .032, .035, .555, .032, .12, SKIN),
              (-.11, .49, .055, .11, .46, .055, .075, skinn), (.13, .47, .055, .20, .24, .04, .0, skinn), (-.12, .80, .05, .12, .79, .05, .06, skinn), (s * .18, .77, .07, s * .28, .62, .055, .03, SKIN), (s * .29, .60, .055, s * .25, .44, .042, .05, SKIN),
              (s * .25, .45, .030, s * .30, .07, .068, .07, club), (-s * .18, .77, .07, -s * .27, .63, .055, .03, SKIN), (-s * .28, .62, .055, -s * .12, .53, .042, .10, SKIN), (0, .91, .085, 0, .89, .088, .01, hair)]
        face(.89, .066)
        P += [(0, .95, .058, 0, .945, .060, .055, hair), (0, .835, .050, 0, .79, .030, .10, hair)]
    elif kind == "king":                                                           # the king as a boy, long-haired
        P += [(0, .60, .13, 0, .10, .16, .0, GOLD), (-.05, .55, .05, -.09, .06, .06, .10, RED), (.05, .55, .05, .09, .06, .06, .10, RED), (0, .66, .12, 0, .50, .11, .05, (.50, .37, .16)), (-.13, .66, .05, -.22, .46, .04, .05, GOLD), (.13, .66, .05, .22, .46, .04, .05, GOLD),
              (.22, .44, .05, .22, .44, .05, .09, GOLD), (-.22, .44, .014, -.26, .74, .014, .10, GOLD), (-.065, .82, .050, -.10, .66, .045, .04, (.50, .34, .12)), (.065, .82, .050, .10, .66, .045, .04, (.50, .34, .12))]
        face(.82, .070, 1.1)
        P += [(0, .89, .066, 0, .885, .066, .05, (.50, .34, .12)), (-.10, .965, .030, .10, .965, .030, .10, GOLD)] + [(x, 1.0, .018, x * 1.2, 1.055, .024, .10, GOLD) for x in (-.09, -.045, 0, .045, .09)]
    else:                                                                          # a lion, or a griffin, rearing towards +x
        c, dk = (.61, .45, .20), (.45, .30, .115)
        P += [(-.03, .34, .100, .00, .46, .085, .04, c), (.00, .46, .085, .06, .62, .115, .05, c), (-.07, .29, .115, -.03, .34, .11, .06, c), (-.06, .27, .095, .07, .20, .062, .09, c), (.07, .20, .055, .00, .09, .040, .09, c), (.0, .045, .040, .085, .03, .036, .10, c),
              (-.11, .25, .085, -.17, .16, .055, .0, dk), (-.17, .16, .048, -.11, .06, .036, .0, dk), (-.13, .035, .038, -.05, .03, .032, .02, dk),
              (.13, .63, .070, .27, .55, .046, .08, c), (.27, .55, .044, .36, .64, .038, .10, c), (.36, .64, .040, .42, .67, .040, .11, c), (.11, .53, .058, .25, .42, .040, .02, dk), (.25, .42, .038, .35, .46, .036, .04, dk), (.35, .46, .036, .40, .48, .036, .05, dk),
              (-.15, .26, .028, -.27, .24, .022, .0, c), (-.27, .24, .022, -.33, .38, .022, .0, c), (-.33, .38, .022, -.25, .50, .022, .0, c), (-.25, .50, .022, -.30, .62, .022, .0, c), (-.30, .62, .040, -.25, .72, .022, .01, dk), (-.30, .62, .036, -.34, .72, .018, .012, c)]
        P += [(x, z + .02, .008, x + .015, z - .025, .006, .135, dk) for x, z in ((.00, .50), (.02, .44), (-.02, .40), (.04, .54))]
        P += [(.425 + .02 * e, .672 + .022 * e, .010, .455, .665 + .028 * e, .005, .13, (.30, .19, .08)) for e in (-1, 0, 1)]
        if kind == "griffin":
            P += [(.10, .80, .075, .12, .74, .09, .10, c), (.16, .82, .046, .25, .76, .020, .12, dk), (.13, .83, .011, .135, .83, .011, .175, dark), (.05, .88, .02, .03, .95, .012, .06, c)]
            P += [(-.02, .66 - .02 * k, .05, -.30 - .012 * k * k, .95 - .075 * k, .040, .02 - .012 * k, c if k % 2 else dk) for k in range(6)]
        else:
            for ring, r, z0, w in ((13, .215, .015, .040), (11, .165, .045, .038), (9, .120, .075, .034)):      # the mane, lock by lock
                for k in range(ring):
                    a = .62 + 5.0 * k / (ring - 1) + .2 * (ring == 11)
                    P.append((.09 + .55 * r * np.cos(a), .775 + .55 * r * np.sin(a), w, .085 + r * np.cos(a + .25), .765 + 1.05 * r * np.sin(a + .25) - .012, .012, z0 + .012 * (k % 2), dk if (k + ring // 2) % 2 else c))
            P += [(.115, .800, .070, .125, .77, .066, .125, c), (.185, .770, .044, .235, .760, .034, .145, c), (.250, .772, .014, .258, .768, .014, .172, dark), (.185, .712, .026, .225, .708, .022, .13, c), (.19, .737, .012, .24, .733, .009, .150, (.30, .08, .06)),
                  (.155, .812, .010, .165, .812, .010, .192, dark), (.13, .836, .012, .175, .834, .010, .180, dk), (.06, .875, .026, .055, .90, .016, .15, c)]
    return P


_SIZE, _WIDE, _TALL = 108.0, 116, 120                                              # texels to a figure's height, and a cell of the atlas: x from -0.52, z from -0.01


def _atlas() -> np.ndarray:
    """Every figure's colours with the shade that lies in its folds, painted once: (figure, up, across, rgb)."""
    from scipy.ndimage import binary_erosion, distance_transform_edt, gaussian_filter
    out = np.zeros((len(CARVINGS), _TALL, _WIDE, 3), np.uint8)
    z, x = np.meshgrid(np.arange(_TALL) / _SIZE - 0.01, np.arange(_WIDE) / _SIZE - 0.52, indexing="ij")
    for i, (kind, seed) in enumerate(CARVINGS):
        P = carving(kind, seed)
        q, col = np.array([k[:7] for k in P], float), np.array([k[7] for k in P], float)
        ab = q[:, 3:5] - q[:, :2]
        p = np.stack([x, z], -1)[:, :, None]
        t = np.clip(((p - q[:, :2]) * ab).sum(-1) / np.maximum((ab * ab).sum(-1), 1e-9), 0, 1)
        r = q[:, 2] + t * (q[:, 5] - q[:, 2])
        d = np.linalg.norm(p - q[:, :2] - t[..., None] * ab, axis=-1)
        h = np.where(d < r, q[:, 6] + np.sqrt(np.maximum(r * r - d * d, 0)), -1)
        who, H = h.argmax(-1), h.max(-1)
        who = np.where(H < 0, (d - r).argmin(-1), who)
        c = col[who]
        H = np.where(H < 0, 0, H)
        hollow = np.clip((gaussian_filter(H, 5) - H) * 17, 0, 0.62) + np.clip((gaussian_filter(H, 1.6) - H) * 34, 0, 0.50)
        gz, gx = np.gradient(H * _SIZE)
        n = 1 / np.sqrt(1 + gx * gx + gz * gz)
        along = np.take_along_axis(t, who[..., None], -1)[..., 0]
        a = np.arctan2(ab[who, 1], ab[who, 0])
        across = (-np.sin(a) * (x - q[who, 0]) + np.cos(a) * (z - q[who, 1]))
        cut = np.sin(across * 250 + 5 * along + 5 * np.sin(17 * x + 23 * z)) * (1 - np.abs(n - 0.8)) * 0.035                 # the marks of the chisel, along each limb
        cloth = (np.abs(c - np.array(_SKIN)).sum(-1) > 0.05)
        k = (1 - 1.15 * hollow) * (0.86 + 0.20 * np.clip(-gz * n, -1, 1) + 0.16 * n + cut * cloth)
        c = 0.84 * c + 0.16 * np.array([.30, .20, .10])                                        # varnish and a year in the yard
        c = c * (1 + 0.16 * gaussian_filter(np.random.default_rng(i).normal(0, 1, H.shape), 1.2) * 2.2)[..., None]            # the brush, and dirt
        near = distance_transform_edt(~binary_erosion(H > 0, iterations=2), return_distances=False, return_indices=True)      # no dark rim round the outline
        out[i] = np.clip(c * k[..., None] * 255, 0, 255)[near[0], near[1]]
    return out


def _lion() -> np.ndarray:
    """The outline of the rearing lion, for the shield: 1 inside, on a cell of the atlas."""
    z, x = np.meshgrid(np.arange(_TALL) / _SIZE - 0.01, np.arange(_WIDE) / _SIZE - 0.52, indexing="ij")
    out = np.zeros(x.shape)
    for x0, z0, r0, x1, z1, r1, *_ in carving("lion", 0):
        t = np.clip(((x - x0) * (x1 - x0) + (z - z0) * (z1 - z0)) / max((x1 - x0) ** 2 + (z1 - z0) ** 2, 1e-9), 0, 1)
        out = np.maximum(out, np.clip((r0 + t * (r1 - r0) - np.hypot(x - x0 - t * (x1 - x0), z - z0 - t * (z1 - z0))) * _SIZE + 0.5, 0, 1))
    return (out * 255).astype(np.uint8)


FIGURES = _atlas()
LION = _lion()
# numba keeps the compiled renderer only while no table is over a megabyte
assert FIGURES.nbytes < 10 ** 6
SMALL = FIGURES.reshape(len(CARVINGS), _TALL // 4, 4, _WIDE // 4, 4, 3).mean((2, 4)).astype(np.uint8)


@njit(cache=True)
def _figure_colour(x, z, i, foot, c):
    """The colour of figure ``i`` at a point of it; ``foot``: how much of its height a pixel covers."""
    a, b = (x + 0.52) * _SIZE, (z + 0.01) * _SIZE
    if foot * _SIZE < 2.6:
        a, b = min(max(a, 0.0), _WIDE - 1.01), min(max(b, 0.0), _TALL - 1.01)
        p, q = int(a), int(b)
        u, v = a - p, b - q
        for k in range(3):
            c[k] = ((FIGURES[i, q, p, k] * (1 - u) + FIGURES[i, q, p + 1, k] * u) * (1 - v) + (FIGURES[i, q + 1, p, k] * (1 - u) + FIGURES[i, q + 1, p + 1, k] * u) * v) / 255.0
    else:
        a, b = min(max(a / 4 - 0.4, 0.0), _WIDE // 4 - 1.01), min(max(b / 4 - 0.4, 0.0), _TALL // 4 - 1.01)
        p, q = int(a), int(b)
        u, v = a - p, b - q
        for k in range(3):
            c[k] = ((SMALL[i, q, p, k] * (1 - u) + SMALL[i, q, p + 1, k] * u) * (1 - v) + (SMALL[i, q + 1, p, k] * (1 - u) + SMALL[i, q + 1, p + 1, k] * u) * v) / 255.0


@njit(cache=True, inline="always")
def _octs(size, foot):
    """How many octaves of a noise ``size`` metres long can be seen."""
    return max(0.0, min(5.0, np.log2(max(1.0, size / max(foot, 1e-4)))))


@njit(cache=True, inline="always")
def _times(c, k):
    c[0] *= k
    c[1] *= k
    c[2] *= k


@njit(cache=True)
def _planks(x, q, wide, long, foot, seam, c, seed):
    """Planks ``wide`` by ``long`` along x: each a little different, dark between them, the grain along them, nails at their ends."""
    row = int(np.floor(q / wide))
    off = _hash(row, 3, seed) * long
    col = int(np.floor((x + off) / long))
    own = _hash(row, col, seed + 1) - 0.5
    see = 1 - smooth(0.25 * wide, 1.1 * wide, foot)
    _times(c, 1 + 0.30 * own * see)
    g = fbm(x / 1.7 + 9 * own, q / 0.05, seed + 2, min(3.0, _octs(0.05, foot))) - 0.5 if foot < 0.05 else 0.0                # grain
    _times(c, 1 + 0.55 * g)
    v = q - wide * (row + 0.5)
    _mix(c, seam * _line(abs(v) - 0.5 * wide, 0.009, foot), 0.030, 0.022, 0.016)
    u = np.mod(x + off, long)
    _mix(c, seam * _line(min(u, long - u), 0.007, foot), 0.030, 0.022, 0.016)
    if foot < 0.03:                                                                    # the treenails, two to a frame
        a, b = np.mod(x, 0.56) - 0.28, abs(v) - 0.28 * wide
        d = np.sqrt(a * a + b * b)
        _mix(c, 0.38 * _line(d, 0.017, foot), 0.05, 0.035, 0.025)


@njit(cache=True)
def _scroll(s, v, foot, seed):
    """A carved vine in a band (``v`` from -1 to 1, ``s`` in band heights): how much is gold, and how lit that is."""
    w = np.sin(np.pi * s)
    d = abs(v - 0.45 * w) / 1.25
    k = 1 - smooth(0.09, 0.09 + 0.05 + foot, d)
    cell = np.floor(s)
    side = -1.0 if int(cell) % 2 else 1.0
    a, b = (s - cell - 0.5) * 2.0, v + 0.42 * side
    r = np.sqrt(a * a + b * b)
    th = np.arctan2(b, a) * side
    curl = abs(np.mod(r * 2.7 - th / (2 * np.pi), 1.0) - 0.5) * 0.37
    if r < 0.66:
        k = max(k, 1 - smooth(0.085, 0.085 + 0.05 + foot, curl))
    k = max(k, 1 - smooth(0.12, 0.17 + foot, r))
    return k, 0.80 + 0.5 * smooth(-0.6, 0.6, b * 0.8 + 0.3 * np.sin(7 * th))


@njit(cache=True)
def _charge(x, y, foot):
    """A crown about a unit wide."""
    k = 0.0
    if abs(x) < 0.55 and -0.36 < y < 0.45:
        top = 0.02 + 0.33 * abs(np.cos(np.pi * 2.0 * x)) if abs(x) < 0.5 else -1.0
        k = 1.0 if y < top and y > -0.30 else 0.0
        if abs(y + 0.12) < 0.03:
            k *= 0.4
    return k * (1 - smooth(0.25, 0.9, foot)) + 0.25 * smooth(0.25, 0.9, foot) * (1.0 if abs(x) < 0.5 and abs(y) < 0.4 else 0.0)


@njit(cache=True)
def _arms(x, y, foot, c):
    """The arms of Sweden with the sheaf of Vasa over them; ``x``, ``y`` run from -1 to 1 across the shield."""
    blue, gold = (0.075, 0.135, 0.285), (0.70, 0.50, 0.19)
    c[0], c[1], c[2] = blue
    if abs(x) < 0.09 + foot * 0.3 or abs(y - 0.12) < 0.075 + foot * 0.3:
        c[0], c[1], c[2] = gold
    elif x * (y - 0.12) < 0:                                               # three crowns
        u, v = abs(x) - 0.53, (y - 0.58 if y > 0.12 else y + 0.40)
        k = max(_charge((u + 0.20) / 0.33, (v - 0.17) / 0.33, foot * 3), _charge((u - 0.20) / 0.33, (v - 0.17) / 0.33, foot * 3), _charge(u / 0.33, (v + 0.20) / 0.33, foot * 3))
        _mix(c, k, gold[0], gold[1], gold[2])
    else:                                                                   # the lion over three slanting streams
        u, v = abs(x) - 0.53, (y - 0.58 if y > 0.12 else y + 0.40)
        _mix(c, 0.85 * (_line(np.mod(v + 0.55 * u, 0.27) - 0.135, 0.045, foot)), 0.68, 0.67, 0.62)
        u = x - (0.55 if x > 0 else -0.55)
        i, j = int((0.55 + v / 0.74) * _SIZE), int((0.50 + u / 0.72) * _SIZE)
        if 0 <= i < _TALL and 0 <= j < _WIDE:
            _mix(c, LION[i, j] / 255.0, gold[0], gold[1], gold[2])
    e = max(abs(x) / 0.34, abs(y - 0.12) / 0.36)                            # the small shield: a sheaf on blue, white and red
    if e < 1.12:
        c[0], c[1], c[2] = gold
        if e < 1:
            t = x / 0.34 + (y - 0.12) / 0.36
            if t < -0.45:
                c[0], c[1], c[2] = 0.42, 0.07, 0.055
            elif t < 0.45:
                c[0], c[1], c[2] = 0.70, 0.68, 0.62
            else:
                c[0], c[1], c[2] = blue
            u, v = x / 0.34, (y - 0.12) / 0.36
            half = 0.16 + 0.42 * abs(v + 0.05) ** 1.2
            if abs(u) < half and abs(v) < 0.75:
                c[0], c[1], c[2] = gold
                _times(c, 0.70 + 0.35 * abs(np.sin(17 * u / max(half * 2.2, 0.2))))
    edge = 1 - max(abs(x), abs(y))
    if edge < 0.06:
        c[0], c[1], c[2] = gold


@njit(cache=True)
def paint_ship(what, x, y, up, foot, c):
    """Change ``c``, the vertex's colour, at a point whose own coordinates are ``x``, ``y``, ``up``; ``foot``: metres to a pixel there."""
    if what == 20:                                                          # the tarred side: x along, y the height of the strake, up the height itself
        _planks(x, y, 0.29, 6.4, foot, 0.72, c, 11)
        n = fbm(x / 3.1, y / 1.3, 21, min(3.0, _octs(1.3, foot)))
        _times(c, 0.66 + 0.68 * n)
        worn = smooth(0.52, 0.80, fbm(x / 1.4 + 3, y / 0.16, 22, min(3.0, _octs(0.16, foot))))      # where the tar is thin and the oak shows
        _mix(c, 0.38 * worn * (1.0 if foot < 0.16 else 0.5), 1.55 * c[0] + 0.02, 1.65 * c[1] + 0.02, 1.8 * c[2] + 0.018)
        run = fbm(x / 0.16, y / 2.6, 24, min(2.0, _octs(0.16, foot))) if foot < 0.16 else 0.5       # what rain and tar have run down
        _times(c, 0.78 + 0.44 * run)
        k = 1 - smooth(0.10, 0.85 + 0.5 * n, up)                            # wet and dark near the water, a little weed at the line
        _mix(c, 0.62 * k, 0.050, 0.038, 0.026)
        _mix(c, 0.45 * (1 - smooth(0.0, 0.28 + 0.2 * run, up)), 0.050, 0.070, 0.030)
        if up < -0.15:                                                      # below the water: tallow and sulphur, gone dull
            _mix(c, 0.85 * smooth(0.15, 0.5, -up), 0.42 * (0.8 + 0.4 * n), 0.37 * (0.8 + 0.4 * n), 0.27 * (0.8 + 0.4 * n))
    elif what == 21:                                                        # a deck of pine
        _planks(x, y, 0.24, 7.5, foot, 0.62, c, 31)
        _times(c, 0.82 + 0.36 * fbm(x / 2.3, y / 1.1, 33, min(4.0, _octs(1.1, foot))))
    elif what == 22:                                                        # canvas: x across and y down from the head, in metres; up: the sail's own number
        lit = c[0] > 0.97                                                                       # the sun behind it: the cloth glows, and its dirt shows less
        dull = 0.45 if lit else 1.0
        n = fbm(x / 2.3 + 11 * up, y / 3.1, 41, min(4.0, _octs(2.3, foot)))
        _times(c, 1 + dull * 0.22 * (n - 0.5))
        cloth = 0.62
        i = int(np.floor(x / cloth))
        _times(c, 1 + dull * 0.11 * (_hash(i, int(up), 43) - 0.5) * (1 - smooth(0.3, 0.9, foot)))
        crease = fbm(x / 0.22 + 0.10 * y, y / 2.8 + up, 45, min(3.0, _octs(0.22, foot))) if foot < 0.22 else 0.5       # creases of a sail that has lain folded
        _times(c, 1 + dull * 0.16 * (crease - 0.5))
        fold = abs(np.mod(y + 0.05 * np.sin(1.9 * x), 1.55) - 0.775)
        _times(c, 1 - dull * 0.055 * _line(fold, 0.035, foot))
        u = x - cloth * (i + 0.5)
        k = _line(abs(u) - 0.5 * cloth, 0.013, foot)                                            # seams, each two cloths thick
        _mix(c, 0.34 * k, 0.78 * c[0], 0.68 * c[1], 0.52 * c[2])
        k = _line(abs(u) - 0.5 * cloth + 0.022, 0.022, foot)
        _times(c, 1 - 0.03 * k if lit else 1 + 0.03 * k)
        lace = 9.2 if int(up + 0.5) == 11 else 12.8 if int(up + 0.5) == 14 else -1.0            # the bonnet, laced to the foot of a course
        if lace > 0:
            _mix(c, 0.55 * _line(y - lace, 0.020, foot), 0.40, 0.31, 0.20)
            if foot < 0.05:
                _mix(c, 0.65 * _line(y - lace, 0.07, foot) * _line(np.mod(x, 0.31) - 0.155, 0.016, foot), 0.30, 0.22, 0.13)
        if foot < 0.02:
            _times(c, 1 + 0.05 * np.sin(x * 420) * np.sin(y * 420) * (1 - smooth(0.004, 0.012, foot)))
        _mix(c, dull * 0.09 * smooth(0.50, 0.80, fbm(x / 0.9, y / 5.0 + 3 * up, 47, min(3.0, _octs(0.9, foot)))), 0.52 * c[0], 0.45 * c[1], 0.34 * c[2])
    elif what == 23:                                                        # gilding over carving: hollows go dark
        n = fbm(x / 0.16 + 4 * up, y / 0.07 + 3 * up, 51, min(3.0, _octs(0.10, foot)))
        _mix(c, 0.38 * smooth(0.60, 0.24, n), 0.38 * c[0], 0.28 * c[1], 0.22 * c[2])
        _mix(c, 0.20 * smooth(0.52, 0.74, n), 1.35 * c[0], 1.45 * c[1], 1.7 * c[2])
        _times(c, 0.90 + 0.20 * fbm(x / 0.9, y / 0.9 + up, 53, 2.0))
    elif what == 37:                                                        # a carved figure: x across and y up as shares of its height, up: which
        s0, s1, s2 = c[0], c[1], c[2]
        _figure_colour(x, y, int(up + 0.5), foot / 1.6, c)
        c[0], c[1], c[2] = c[0] * s0, c[1] * s1, c[2] * s2
    elif what == 24:                                                        # the red upperworks: planks under paint
        _planks(x, y, 0.24, 5.2, foot, 0.45, c, 61)
        n = fbm(x / 1.9, y / 0.8, 63, min(3.0, _octs(0.8, foot)))
        _times(c, 0.66 + 0.46 * n)
        run = fbm(x / 0.11, y / 1.7, 64, min(2.0, _octs(0.11, foot))) if foot < 0.11 else 0.5
        _times(c, 0.84 + 0.32 * run)
        _mix(c, 0.14 + 0.20 * smooth(0.45, 0.75, fbm(x / 0.6, y / 2.6, 66, min(3.0, _octs(0.6, foot)))), 0.21, 0.125, 0.085)      # soot, salt and rain
        if foot < 0.03:                                                     # where the paint is thin
            _mix(c, 0.40 * smooth(0.56, 0.78, fbm(x / 0.5, y / 0.07, 65, min(3.0, _octs(0.07, foot)))), 0.20, 0.10, 0.065)
    elif what == 25:                                                        # a carved band: x in band heights, y from -1 to 1; up: metres to a band height
        f = foot / max(up, 0.05)
        far = smooth(0.18, 0.60, f)
        k, lit = _scroll(x, y, 1.2 * f, 7)
        k = k * (1 - far) + 0.42 * far
        lit = lit * (1 - far) + 0.95 * far
        _mix(c, 0.35 * (1 - far) * (1 - k), 0.6 * c[0], 0.6 * c[1], 0.6 * c[2])
        lit *= 0.84 + 0.32 * fbm(x * up / 0.12, y * up / 0.06, 58, min(3.0, _octs(0.08, foot)))
        _mix(c, k, 0.60 * lit, 0.42 * lit, 0.165 * lit)
        _mix(c, _line(abs(y) - 0.96, 0.05, 2 * f), 0.56, 0.39, 0.15)
    elif what == 26:                                                        # a pine spar: x along it, y round it (radians), up: metres between its rope bands
        g = fbm(x / 1.5, y / 0.16, 71, min(4.0, _octs(0.08, foot)))
        _times(c, 0.70 + 0.60 * g)
        if foot < 0.04:                                                     # long cracks, as the wood dried
            _mix(c, 0.45 * smooth(0.66, 0.76, fbm(x / 1.1 + 5, y / 0.035, 73, min(2.0, _octs(0.035, foot)))), 0.35 * c[0], 0.32 * c[1], 0.30 * c[2])
        if up > 0:
            e = np.mod(x, up) - 0.5 * up
            k = _line(e, 0.17, foot)
            t = 0.75 + 0.35 * np.sin(e / 0.022) * (1 - smooth(0.012, 0.03, foot))
            _mix(c, 0.90 * k, 0.33 * t, 0.25 * t, 0.15 * t)
            _mix(c, 0.6 * _line(abs(e) - 0.17, 0.02, foot), 0.10, 0.07, 0.04)
    elif what == 27:                                                        # a grating
        a, b = abs(np.mod(x, 0.15) - 0.075), abs(np.mod(y, 0.15) - 0.075)
        k = _line(a, 0.042, foot) * _line(b, 0.042, foot) if foot < 0.3 else 0.31
        _times(c, 0.85 + 0.3 * fbm(x / 0.6, y / 0.6, 75, 2.0))
        _mix(c, 0.94 * k, 0.018, 0.014, 0.012)
    elif what == 28:                                                        # leaded panes
        a, b = abs(np.mod(x + 0.62 * y, 0.17) - 0.085), abs(np.mod(x - 0.62 * y, 0.17) - 0.085)
        i, j = int(np.floor((x + 0.62 * y) / 0.17)), int(np.floor((x - 0.62 * y) / 0.17))
        t = 0.6 + 0.9 * _hash(i, j, 77) * (1 - smooth(0.05, 0.2, foot)) + 0.45 * smooth(0.05, 0.2, foot)
        _times(c, t)
        _mix(c, 0.85 * max(_line(a - 0.085, 0.013, foot), _line(b - 0.085, 0.013, foot)), 0.045, 0.045, 0.045)
    elif what == 29:                                                        # oak sawn across: rings, and the joints between timbers (x, y in metres)
        i, j = int(np.floor(x / 0.31)), int(np.floor(y / 0.27))
        u, v = np.mod(x, 0.31) - 0.155 + 0.3 * (_hash(i, j, 81) - 0.5), np.mod(y, 0.27) - 0.135 + 0.3 * (_hash(i, j, 82) - 0.5)
        r = np.sqrt(u * u + v * v)
        _times(c, 0.85 + 0.3 * _hash(i, j, 83))
        _times(c, 1 + 0.16 * np.sin(r / 0.0035) * (1 - smooth(0.0015, 0.006, foot)))
        _times(c, 0.75 + 0.5 * fbm(x / 0.05, y / 0.05, 84, min(3.0, _octs(0.05, foot))))
        a, b = abs(np.mod(x, 0.31) - 0.155), abs(np.mod(y, 0.27) - 0.135)
        _mix(c, 0.7 * max(_line(a - 0.155, 0.008, foot), _line(b - 0.135, 0.008, foot)), 0.05, 0.035, 0.02)
    elif what == 30:                                                        # oak from the bottom of the sea: x along, y the strake, up the height
        _planks(x, y, 0.29, 6.4, foot, 0.9, c, 11)
        n = fbm(x / 1.7, y / 0.9, 91, min(5.0, _octs(0.9, foot)))
        _times(c, 0.45 + 1.1 * n)
        wet = fbm(x / 0.35, y / 1.9, 92, min(4.0, _octs(0.35, foot)))
        _mix(c, 0.35 * smooth(0.50, 0.75, wet), 0.150, 0.140, 0.125)                        # water running down it
        m = smooth(0.50, 0.70, 0.7 * fbm(x / 2.6 + 5, y / 0.7, 94, min(5.0, _octs(0.7, foot))) + 0.3 * wet + 0.10 * (1 - smooth(-1.0, 4.0, up)))
        _mix(c, 0.80 * m, 0.200 * (0.7 + 0.6 * n), 0.185 * (0.7 + 0.6 * n), 0.150 * (0.7 + 0.6 * n))      # the grey clay that lay on it
        if foot < 0.08:                                                                     # holes where iron bolts have rusted away
            i, j = int(np.floor(x / 0.56)), int(np.floor(y / 0.29))
            a, b = np.mod(x, 0.56) - 0.28 + 0.1 * _hash(i, j, 95), np.mod(y, 0.29) - 0.145
            _mix(c, 0.85 * _line(np.sqrt(a * a + b * b), 0.024, foot), 0.008, 0.007, 0.006)
            _mix(c, 0.35 * _line(a, 0.02, foot) * smooth(0.02, -0.03, b) * _hash(i, j, 96), 0.16, 0.075, 0.03)
    elif what == 31:                                                        # stones, each its own grey
        n = fbm(x / 0.07, y / 0.07 + up / 0.07, 97, min(4.0, _octs(0.10, foot)))
        _times(c, 0.55 + 0.90 * n)
    elif what == 32:                                                        # the inside of a port's lid: a lion's mask on red; x, y from -1 to 1; up: half its width in metres
        f = foot / max(up, 0.05)
        y = y - 0.02
        r, th = np.sqrt(x * x + y * y), np.arctan2(y, x)
        near = 1 - smooth(0.05, 0.22, f)
        lock = np.sin(9 * th + 5 * r) * near
        k = 1 - smooth(-f, f + 0.02, r - (0.74 + 0.07 * lock))
        lit = 0.62 + 0.20 * smooth(-0.6, 0.7, y) + 0.22 * lock * smooth(0.36, 0.5, r)
        _mix(c, k, 0.60 * lit, 0.40 * lit, 0.14 * lit)                                      # the mane
        q = np.sqrt((x / 0.42) ** 2 + ((y - 0.02) / 0.46) ** 2)
        lit = 0.95 + 0.25 * y - 0.30 * smooth(0.65, 1.0, q)
        _mix(c, 1 - smooth(1 - 2 * f, 1 + 2 * f, q), 0.72 * lit, 0.52 * lit, 0.21 * lit)     # the face, the muzzle
        q = np.sqrt((x / 0.25) ** 2 + ((y + 0.17) / 0.17) ** 2)
        _mix(c, near * (1 - smooth(0.8, 1 + 2 * f, q)), 0.80, 0.60, 0.29)
        if near > 0:
            ax = abs(x)
            _mix(c, near * (1 - smooth(0.045, 0.07 + f, np.sqrt((ax - 0.17) ** 2 + (y - 0.13) ** 2))), 0.05, 0.03, 0.02)
            _mix(c, 0.7 * near * _line(y - 0.24 + 0.35 * abs(ax - 0.17), 0.030, f) * (1.0 if 0.04 < ax < 0.32 else 0.0), 0.24, 0.12, 0.04)
            _mix(c, 0.9 * near * (1 - smooth(0.0, 0.04 + f, max(ax - 0.10 - 0.5 * (y + 0.05), abs(y + 0.045) - 0.055))), 0.10, 0.05, 0.03)
            _mix(c, 0.8 * near * (1 - smooth(0.0, 0.03 + f, abs(y + 0.24 + 0.10 * np.cos(9 * x)) - 0.018)) * (1.0 if ax < 0.24 else 0.0), 0.20, 0.05, 0.03)
            _mix(c, 0.6 * near * _line(ax - 0.07 - 0.10 * (0.12 - y), 0.02, f) * (1.0 if -0.05 < y < 0.12 else 0.0), 0.30, 0.17, 0.05)
        e = max(abs(x), abs(y + 0.02))
        _mix(c, 0.8 * smooth(0.90 - f, 0.93, e), 0.16, 0.09, 0.05)
    elif what == 33:                                                        # the great shield; up: half its width in metres
        _arms(x, y, foot / max(up, 0.05), c)
        _times(c, 0.90 + 0.2 * fbm(x * 9, y * 9, 55, 2.0))
    elif what == 34:                                                        # the flag: x from the staff in metres, y across from -1 to 1; up: its half width in metres
        f = foot / max(up, 0.05)
        k = max(_line(y, 0.17, f), _line(x / max(up, 0.05) - 1.10, 0.17, f))
        _mix(c, k, 0.80, 0.57, 0.11)
        _times(c, 0.93 + 0.14 * fbm(x / 0.5, y * up / 0.5, 57, min(3.0, _octs(0.5, foot))))
        if foot < 0.03:
            _times(c, 1 - 0.18 * _line(np.mod(y * up, 0.55) - 0.275, 0.008, foot))
    elif what == 35:                                                        # a roof of scales (x, y in metres)
        j = int(np.floor(y / 0.20))
        s = x / 0.20 + 0.5 * (j % 2)
        i = int(np.floor(s))
        u, v = s - i - 0.5, y / 0.20 - j
        near = 1 - smooth(0.05, 0.16, foot)
        _times(c, 1 + near * (0.24 * (_hash(i, j, 87) - 0.5)))
        _mix(c, 0.65 * near * (1 - smooth(0.02, 0.12, abs(v - (0.22 - 0.22 * np.sqrt(max(0.0, 1 - 4 * u * u)))))), 0.10, 0.02, 0.015)
    elif what == 36:                                                        # a boat's lapped strakes: y counts metres down the side
        g = fbm(x / 1.1, y / 0.05, 101, _octs(0.05, foot))
        _times(c, 0.80 + 0.40 * g)
        v = np.mod(y, 0.19)
        _mix(c, 0.60 * _line(v - 0.012, 0.014, foot), 0.05, 0.035, 0.02)
        _times(c, 0.86 + 0.24 * fbm(x / 0.7, y / 0.4, 103, 3.0))
    elif what == 38:                                                        # staves and hoops: x along the barrel, y round it (radians)
        g = fbm(x / 0.5, y / 0.10, 105, min(3.0, _octs(0.06, foot)))
        _times(c, 0.75 + 0.5 * g)
        _mix(c, 0.45 * _line(np.mod(y, np.pi / 8) - np.pi / 16, 0.012, foot * 2.5), 0.06, 0.04, 0.03)
        for h in (0.12, 0.30, 0.62, 0.80):
            _mix(c, 0.75 * _line(x - h, 0.035, foot), 0.20, 0.145, 0.085)
    elif what == 39:                                                        # what is seen through a port: darkness with a little shape in it; up: metres in from the side
        _times(c, np.exp(-1.5 * max(0.0, up)) * (0.7 + 0.6 * fbm(x / 0.4, y / 0.25, 107, min(3.0, _octs(0.25, foot)))))
