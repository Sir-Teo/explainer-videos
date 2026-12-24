"""The film's moving pictures: each shot is a function of the time since it began (seconds) that returns a frame, linear colour,
``h`` by ``w`` by 3.  ``kit.StoryScene.film`` plays one behind whatever a scene draws.  Contact sheet: ``python -m
videos.lastten.vasa.shots``."""

from __future__ import annotations

import numpy as np

DRAWN_WITH = ("sea", "ship", "brush", "paint_ship", "paint_town")       # the frames kept in .cache are redrawn when one of these changes


def _stand_in(name, top, low):
    def shot(t, w, h, **kw):
        y = np.linspace(0, 1, h)[:, None, None]
        return np.broadcast_to((1 - y) * np.array(top) + y * np.array(low), (h, w, 3)).astype(np.float32).copy()
    shot.__name__ = shot.__qualname__ = name
    return shot


DAY, DUSK, DARK, DEEP = ((0.35, 0.5, 0.7), (0.05, 0.12, 0.16)), ((0.5, 0.32, 0.22), (0.05, 0.07, 0.1)), ((0.05, 0.035, 0.02), (0.02, 0.015, 0.01)), ((0.01, 0.05, 0.06), (0.0, 0.01, 0.015))
# --- Hook
quay_crowd = _stand_in("quay_crowd", *DAY)          # the crowd on the quay from behind, the castle, the ship beyond
along_hull = _stand_in("along_hull", *DAY)          # from a boat's height along her side to the carved stern
lion = _stand_in("lion", *DAY)                      # the figurehead, close
cliff_first = _stand_in("cliff_first", *DAY)        # from the south cliff: four sails; wind reaches her at t=2, she leans 7 degrees and is back at t=12
cliff_last = _stand_in("cliff_last", *DAY)          # the same place: she starts to lean at t=1.5 and does not stop
flags_under = _stand_in("flags_under", *DAY)        # her flags reach the water, close
masts_left = _stand_in("masts_left", *DAY)          # still water, two slanting mast tops, small boats
# --- Thirty, Stone
castle_quay = _stand_in("castle_quay", *DAY)        # the ship moored under the castle, men on her deck (people=True)
hold = _stand_in("hold", *DARK)                     # inside the hold by lantern light, stones between the timbers
# --- King, Shape
yard_winter = _stand_in("yard_winter", *DAY)        # the shipyard in snow, a keel on the slip
yard_frames = _stand_in("yard_frames", *DAY)        # the shipyard in summer, the ship in frames
afloat = _stand_in("afloat", *DAY)                  # the finished hull at the quay, riding high, a boat of stones beside her
# --- Voyage
casting_off = _stand_in("casting_off", *DAY)        # 10 August: she leaves the quay, people watching
hauled = _stand_in("hauled", *DAY)                  # no sails, a rope ahead, the cliffs beside her; she leans 3 degrees at t=6 and is back at t=11
sails_set = _stand_in("sails_set", *DAY)            # the topsails go up, the mizzen, the fore course falls and fills (t=0..12)
salute = _stand_in("salute", *DAY)                  # two guns, smoke drifting to port: shots at t=0.6 and t=2.0
under_sail = _stand_in("under_sail", *DAY)          # from astern and to port: a small gust at t=5, 7 degrees, back at t=14
open_ports = _stand_in("open_ports", *DAY)          # her lower ports, close, the water under them
# --- Gust
tegelviken = _stand_in("tegelviken", *DAY)          # the gust from the gap: 11 degrees at t=6, back to 6 at t=12, 12 at t=17, back to 9 at t=22, then held
gun_deck = _stand_in("gun_deck", *DARK)             # inside, the lower gun deck, sloping
ports_under = _stand_in("ports_under", *DAY)        # from a boat's height to port: one port reaches the water at t=4, then its neighbours
goes_down = _stand_in("goes_down", *DAY)            # on her side, sails on the water, settling, 0..30 s
# --- Inquest
castle_dusk = _stand_in("castle_dusk", *DUSK)       # the castle in the evening
# --- Deep
wreck = _stand_in("wreck", *DEEP)                   # the hull on the bottom in green darkness (bell=True: a diving bell comes down)
diver = _stand_in("diver", *DEEP)                   # a lamp and a hand's breadth of oak wall, two rows of square openings, climbing
raised = _stand_in("raised", *DAY)                  # 1961: timbers break the surface between two pontoons
docked = _stand_in("docked", *DAY)                  # 1961: the dark hull afloat, water streaming off
ladder = _stand_in("ladder", *DARK)                 # a ladder in the dark below decks
