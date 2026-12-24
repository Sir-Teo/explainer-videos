"""The numbers of the Gimli film: the inquiry's fuel arithmetic, the glide, the evening sun and the runway.

    python -m videos.lastten.gimli.compute

Everything marked [L] is from the Final Report of the Board of Inquiry (Mr Justice George H. Lockwood, April 1985); the README lists
the pages.  Nothing here is fetched: it is arithmetic on the report's figures."""

from __future__ import annotations

import math

LB_PER_KG = 2.2046

# --- the fuel, as the inquiry reconstructed it ----------------------------------------------------------------- [L] 41-43
STICKS_CM = (62, 64)                    # the two dripsticks at Montreal
LITRES_IN_TANKS = (3758, 3924)          # what the tables made of them
FACTOR = 1.77                           # pounds in a litre; everyone took the answer for kilograms
FACTOR_OTTAWA = 1.78
NEEDED_KG = 22_300                      # the flight plan's minimum, Montreal to Edmonton
ADDED_L = 5_000                         # "4900 litres was rounded to 5000"
OTTAWA_L = 11_430
SHOULD_ADD_L = 20_036                   # the report's own correct sum
SHOULD_HAVE_KG = 6_180


def fuel() -> dict:
    on_board = sum(LITRES_IN_TANKS)
    thought = round(on_board * FACTOR)
    to_add = NEEDED_KG - thought
    add_l = round(to_add / FACTOR, 0)
    after_l = on_board + ADDED_L
    ott = OTTAWA_L * FACTOR_OTTAWA
    return {"on_board_l": on_board, "thought_kg": thought, "to_add": to_add, "add_l": int(add_l),
            "true_on_board_kg": on_board * FACTOR / LB_PER_KG,
            "montreal_thought": after_l * FACTOR, "montreal_true": after_l * FACTOR / LB_PER_KG,
            "ottawa_thought": ott, "ottawa_true": ott / LB_PER_KG,
            "phantom": ott - ott / LB_PER_KG}       # what the paperwork still showed when the tanks were dry


# --- the glide ------------------------------------------------------------------------------------------------------------
FT, NM = 0.3048, 1852.0
START_FT, TO_WINNIPEG, TO_GIMLI = 35_000, 65, 45    # when the second engine stopped                                 [L] 29
TURN_TO_GIMLI = 12                                  # miles from Gimli at 8:32 pm, when the captain turned            [L] 29
LOST_FT, OVER_NM = 5_000, 10                        # First Officer Quintal's measurement in the glide (Wikipedia, after Nelson)
RUNWAY_FT, TOUCH_FT = 7_200, 800                    #                                                             [L] 29
KNOTS = 220                                         # the captain's best guess at the gliding speed (Wikipedia)


def glide_ratio() -> float:
    return OVER_NM * NM / (LOST_FT * FT)


def reach_nm(feet: float) -> float:
    """How far the aircraft could still go from ``feet``, at the measured ratio, in still air and in a straight line."""
    return feet * FT * glide_ratio() / NM


def sigma(feet: float) -> float:
    """Density of the standard atmosphere against sea level."""
    h = feet * FT
    if h < 11_000:
        return (1 - 2.25577e-5 * h) ** 4.2559
    return 0.29708 * math.exp(-(h - 11_000) / 6341.6)


def glide(feet: float = START_FT, ratio: float | None = None, dt: float = 1.0):
    """[(seconds, feet, miles flown)] of a steady glide at ``KNOTS`` indicated."""
    ratio = ratio or glide_ratio()
    t, d, out = 0.0, 0.0, [(0.0, feet, 0.0)]
    while feet > 0:
        v = KNOTS * NM / 3600 / math.sqrt(sigma(feet))      # true airspeed, m/s
        g = math.atan(1 / ratio)
        feet -= v * math.sin(g) * dt / FT
        d += v * math.cos(g) * dt / NM
        t += dt
        out.append((t, max(0.0, feet), d))
    return out


# --- the evening sun -------------------------------------------------------------------------------------------------------
GIMLI = (50.628, -97.044)               # the airfield
WINNIPEG = (49.910, -97.240)
RED_LAKE = (51.02, -93.83)
RUNWAY_HEADING = 320.0                  # they landed on 32 left; magnetic and true differ by about 5 degrees there


def sun(lat: float, lon: float, hour_cdt: float, day: int = 204) -> tuple[float, float]:
    """(elevation, azimuth from north) in degrees on day ``day`` of the year (23 July is 204), at ``hour_cdt`` o'clock."""
    g = 2 * math.pi / 365 * (day - 1 + (hour_cdt + 5 - 12) / 24)
    eot = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g) - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    dec = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g)
           - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    minutes = (hour_cdt + 5) * 60 + eot + 4 * lon
    ha = math.radians(minutes / 4 - 180)
    p = math.radians(lat)
    el = math.asin(math.sin(p) * math.sin(dec) + math.cos(p) * math.cos(dec) * math.cos(ha))
    az = math.atan2(-math.sin(ha), math.tan(dec) * math.cos(p) - math.sin(p) * math.cos(ha))
    return math.degrees(el), math.degrees(az) % 360


def distance_nm(a, b) -> float:
    la, lb = math.radians(a[0]), math.radians(b[0])
    dl = math.radians(b[1] - a[1])
    c = math.sin(la) * math.sin(lb) + math.cos(la) * math.cos(lb) * math.cos(dl)
    return 3440.065 * math.acos(min(1, c))


def main() -> None:
    for k, v in fuel().items():
        print(f"{k:18s} {v:10,.0f}")
    print(f"glide ratio        {glide_ratio():10.1f}")
    print(f"reach from {START_FT:,} ft {reach_nm(START_FT):.0f} nm; Winnipeg was {TO_WINNIPEG}, Gimli {TO_GIMLI}")
    g = glide()
    print(f"steady glide       {g[-1][0] / 60:.1f} min, {g[-1][2]:.0f} nm")
    print("sun at Red Lake 8:10 pm  elevation %.1f azimuth %.0f" % sun(*RED_LAKE, 20.17))
    print("sun at Gimli 8:38 pm     elevation %.1f azimuth %.0f" % sun(*GIMLI, 20.63))
    print(f"Gimli to Winnipeg  {distance_nm(GIMLI, WINNIPEG):.0f} nm")


if __name__ == "__main__":
    main()
