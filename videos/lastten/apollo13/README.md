# Apollo 13

On the evening of 13 April 1970, on the way to the Moon, an oxygen tank in the side of Apollo 13 failed and took the ship's air, water and power with it. Three
men came home in the lander that had been meant for the Moon. The film asks what had been done to that tank before it ever left the ground, and how one comes
home in half a ship.

| | Scene | What it shows |
|---|---|---|
| | `s01_hook` | A broadcast that no network carried, a switch, a bang; two questions |
| 1 | `s02_ships` | *Odyssey* and *Aquarius*, the two tanks, and what is inside one |
| 2 | `s03_inches` | October 1968: a bolt left in, a shelf that falls two inches |
| 3 | `s04_hours` | March 1970: the tank that will not empty; eight hours at 65 volts; a switch welded shut |
| 4 | `s05_stir` | The seventh stir, and the 93 seconds after it |
| 5 | `s06_funnies` | "It must be the gauges"; and what Lovell saw from the window |
| 6 | `s07_lifeboat` | Fifteen minutes of power left; the arithmetic; Odyssey dark; back on a road that leads home |
| 7 | `s08_moon` | Behind the Moon, the long burn, the cold |
| 8 | `s09_peg` | Square canisters, round holes |
| 9 | `s10_side` | The side that was missing; the lamps; *Aquarius* let go |
| 10 | `s11_blackout` | A silence that should have ended at 3:38 |
| 11 | `s12_after` | What the board found, and when it might have happened |

## Sources

Read directly: **[B]** the [*Report of Apollo 13 Review Board*](https://ntrs.nasa.gov/citations/20170000913), 15 June 1970; **[M]** the
[*Apollo 13 Mission Report*](https://ntrs.nasa.gov/citations/19710003598), MSC-02680, September 1970; **[A]** the Manned Spacecraft Center's
[anomaly report on the cryogenic oxygen tank](https://ntrs.nasa.gov/citations/19710001140); **[J]** the transcript in NASA's
[*Apollo 13 Flight Journal*](https://www.nasa.gov/history/afj/ap13fj/); **[L]** James Lovell, "Houston, We've Had a Problem", chapter 13 of
[*Apollo Expeditions to the Moon*](https://www.nasa.gov/history/SP-350/toc.html), NASA SP-350, 1975.

| In the film | Where |
|---|---|
| The broadcast that ended minutes before, and that no network carried it | [J]; [L] |
| "We'd like you to stir up your cryo tanks"; fans on at 55:53:20, first short at 55:53:22.7, the bang at 55:54:53.2 (93 seconds) | [J]; [B] |
| "Houston, we've had a problem"; "we are venting something out into space", 14 minutes later | [J] |
| The two tanks, what they gave; layers; fans, heater, the Teflon that burns in oxygen | [B] |
| The shelf meant for Apollo 10; the bolt; the two-inch drop on 21 October 1968; the tests that showed nothing; the loose filling tube | [B] |
| The rehearsal of March 1970; tank 1 emptied to about half, tank 2 to 92 per cent; the shelf would take 45 hours or more to change | [B]; [A] |
| Eight hours of heating; switches that open at 80 °F, made for 30 volts, given 65; the changed specification that nobody passed on or checked | [B]; [L] |
| The gauge at the top of its scale; the heater tube at some 1,000 °F; the wires' insulation ruined | [B] |
| "The truth is, I went along" | [L] |
| "Bored to tears"; the fans run six times before | [J]; [A] |
| The alarm kept silent by a warning already lit; the panel blown off | [B] |
| "Instrumentation funnies"; Kranz's "Let's solve the problem, but let's not make it any worse by guessing" | [J] and the flight director's loop as transcribed there |
| Tank 1 leaking away; about two hours | [B]; [J] |
| *Aquarius* built for two men for two days; the lifeboat; about 15 minutes of power; Lovell's sums and "your arithmetic looks good" | [B]; [J] |
| A burn of 31 seconds back to a path that returns; one of 4 minutes 24 seconds two hours after the closest approach, ten hours saved | [B]; [J] |
| "If we don't get home, you won't get your pictures developed"; "you've been here before, and we haven't" | [L] |
| 350 to 400 watts; 43 °F; six ounces of water a man a day | [M]; [L] |
| The canisters, the adapter, about an hour to build; carbon dioxide from 7.5 to 0.1 mm of mercury; "it worked" | [B]; [J]; [L] |
| "There's one whole side of that spacecraft missing"; "It's really a mess" | [J] |
| Three months' work on a checklist done in three days; the damp panels; "it rained" | [L] |
| "Farewell, Aquarius, and we thank you" | [J] |
| The blackout expected from 19 seconds to 3:38 after the first air; Kerwin's call at 142:46:03, Swigert's "Okay, Joe" at 142:46:08, that is 5:22 | [J] |
| Splashdown at 18:07 GMT, 12:07 in Houston, 17 April | [M] |
| "An unusual combination of mistakes, coupled with a somewhat deficient and unforgiving design" | [B] |
| No fans, wires in steel, a third tank in another bay, for Apollo 14 | [B]; [M]; [L] |
| "A beautiful landing in a blue-ink ocean on a lovely, lovely planet" | [L] |

### Where the sources disagree, or leave room

- **How cold.** Lovell remembered 38 °F; [M] gives 43 °F as the lowest in *Odyssey*'s cabin. The film uses [M].
- **How hot.** The heater tube was not measured. Tests for [B] gave about 1,000 °F in places. The film says "probably".
- **The drop.** [B] calls the loosened tube probable, not proved: the fitting was loose by its tolerances, and the fall may have moved it. The film says "probably" here too.
- **What the spark lit** first is not known either; [B] takes the insulation of the fan wires as the most probable.
- **Why the silence lasted longer** than it should has been put down to the shallower path. It is not settled, and the film says so.
- **Who spoke first.** Swigert said "Okay, Houston, we've had a problem here", and Lovell, asked to repeat it, "Houston, we've had a problem". The film gives Lovell's.
- **How far away.** 200,000 statute miles or a little more, some 330,000 kilometres.

Left out: Ken Mattingly and the German measles, the centre engine that stopped early in the launch, Fred Haise's illness, the smaller corrections of the path,
the helium disc, and the names of nearly everyone in Houston who worked on it.

## What is reconstructed

- **The pictures.** All of them are computed (`explainer/lastten/heavens.py`, `apollo.py`). The Moon's hills are real, from NASA's laser altimeter (LOLA), its
  colours from the Lunar Reconnaissance Orbiter's camera, and the Earth's ground from NASA's Blue Marble; the clouds are invented. The ships are drawn to their published
  measures, with much left out. What is made up is listed in `GUESSED` in `world.py`: where the ships pointed, where the Sun stood, how the gas looked
  from outside, how the panel flew, the control room's people and the words on its screens. The Earth is drawn larger than it was in several pictures.
- **The road round the Moon** is worked out from the pull of the Earth and the Moon (`compute.path`), in a picture that turns with the Moon. The road that would
  have missed the Earth is drawn for its shape only, and misses by far more than it would have.
- **The tank and the switch** are diagrams, not to scale. The fire in the tank is drawn; nobody saw it.
- **The sounds.** Nothing is a recording. In the pictures from outside, one hears what those inside might have.
- **The people.** No likeness is used or claimed. Quotations are spoken by the narrator, and shortened where the picture shows an ellipsis.
