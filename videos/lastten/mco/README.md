# Mars Climate Orbiter

On 23 September 1999 a spacecraft turned its engine forwards to go into orbit round Mars, went behind the planet 49 seconds too soon, and was never heard again.
One program had written its numbers in pounds, and the people who read them took them for newtons. The film asks where the ship was, and how so many clever people
could have the answer in front of them for nine months.

| | Scene | What it shows |
|---|---|---|
| | `s01_hook` | The burn, the silence that came 49 seconds early, and the one that did not end; two questions |
| 1 | `s02_weather` | What it was for, what it cost, and the two rooms 1,300 km apart |
| 2 | `s03_wing` | One wing, sunlight, wheels, and the small thrusters |
| 3 | `s04_forces` | A file called *Small Forces*: apples, newtons and pounds |
| 4 | `s05_buried` | The 4.45 that went out with an old formula, and the tests that passed |
| 5 | `s06_months` | Four months without files; "that looks wrong"; a form nobody filled in |
| 6 | `s07_radio` | What Doppler can hear and what it cannot |
| 7 | `s08_weeks` | A wing joint, six weeks, the fourth correction |
| 8 | `s09_low` | 164, 173, 161, and at worst 140 |
| 9 | `s10_night` | 110 kilometres an hour before; the last night |
| 10 | `s11_fifty` | 57, and what may have happened |
| 11 | `s12_found` | The two columns; what would have caught it |
| 12 | `s13_report` | The ship that did the work in the end |

## Sources

Read directly: **[1]** the Mishap Investigation Board's [*Phase I Report*](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf), 10 November 1999; **[2]** the Board's
[*Report on Project Management in NASA*](https://discovery.larc.nasa.gov/PDF_FILES/mars_climate_orbiter_phaseII.pdf), 13 March 2000; **[O]** James Oberg,
["Why the Mars Probe Went off Course"](https://spectrum.ieee.org/why-the-mars-probe-went-off-course), *IEEE Spectrum*, December 1999; **[E]** E. Euler, S. Jolly and H. Curtis,
["The Failures of the Mars Climate Orbiter and Mars Polar Lander: A Perspective from the People Involved"](http://web.mit.edu/16.070/www/readings/Failures_MCO_MPL.pdf), AAS 01-074, 2001;
**[K]** NASA's [arrival press kit](https://www.jpl.nasa.gov/news/press_kits/mcoarrivehq.pdf), September 1999; **[P]** NASA's press release of 30 September 1999;
**[R]** the [press kit for the arrival of Mars Reconnaissance Orbiter](https://www.jpl.nasa.gov/news/press_kits/mro-arrival.pdf), March 2006.

| In the film | Where |
|---|---|
| Ignition heard at 09:00:46 UTC (2:00:46 in California), silence at 09:04:52, 49 seconds before the planned moment; 16 minutes 23 seconds of burn; 21 minutes behind Mars | [1]; [K] |
| 669 million km; "the first interplanetary weather satellite"; one Martian year of work; $193.1 million to develop both craft; the launch | [K] |
| Built and flown from Denver, navigated from Pasadena | [1]; [K] |
| One wing on one side; wheels slowed about every 17 hours; ten to fourteen times as often as expected; the daily turn that was dropped | [1]; [E] |
| *Small Forces*; pounds where the agreement asked for newtons; the factor of 4.45 | [1] |
| The factor in the older program, not explained there; the new thruster's formula without it; the hand-worked test with the same mistake; the test that only moved the file | [E] |
| The ship did the sum rightly itself and sent it home; the navigators did not know until long after launch | [1] |
| Files unusable for four months, e-mail instead; within days of April's repair the pushes looked too small | [1]; [E] |
| The meeting in Denver, the e-mails, the form (an "Incident, Surprise, Anomaly" report) never filled in | [1]; [O]; [E] |
| Doppler hears only the motion towards us or away; most of the push lay across it; radio alone gave a path nearer Mars | [1]; [E] |
| Safe mode after the third correction, six weeks' work, a path already looking low | [O]; [E] |
| The fourth correction, aimed at 226 km; 80 km as the least it could survive | [1] |
| 164, 173, 161 km; at worst 140; the fifth correction talked over and not made; 110 an hour before; 95 and 57 while waiting | [E]; [1] |
| "Should have people screaming down the halls", from a navigation expert whom Oberg does not name | [O] |
| "Orbiting Mars is routine" | [1], Observation 8 |
| Asked on 27 September, found on the 29th | [E] |
| "People sometimes make errors. The problem here was not the error, it was the failure of NASA's systems engineering, and the checks and balances in our processes to detect the error." | Edward Weiler, [P] |
| The lander lost on 3 December 1999, for another reason | [2]; [E] |
| A camera "essentially a copy" of the lost one, and an instrument for the goals of the other, at Mars in March 2006 | [R] |
| Weekly weather reports from that camera, for years | [Malin Space Science Systems](https://www.msss.com/msss_images/2018/09/05) |

Worked out here (`compute.py`): an apple of about 100 grams for a newton; a teaspoonful of fuel for each firing (7 grams a day, one firing in 17 hours: 5 grams);
226 km after 669 million is 3.4 cm after 100 km.

### Where the sources disagree, or leave room

- **How early.** [1] gives 49 seconds, [E] 39. The film uses the Board's.
- **How low it could have lived.** 80 km in [1]; 85 and 98 in [E], by what is taken to fail first.
- **The third correction** is dated 27 July by the project and 23 July by [O]: "at the end of July".
- **When the fifth was dropped**: the weekend of 18 and 19 September. The film says Saturday, with [E].
- **Which way the mistake went.** [O] has the pushes made too large; [1] and [E] have them too small by 4.45, as the film does.
- **Why the radio stopped early.** That a lower path goes behind the planet sooner is geometry. Whether the voice was cut off by the planet's edge or by the ship's
  losing its aim in the air, nobody can say.
- **The end.** Burned up, broken up, or gone past Mars: unknown. [E] thinks the wing went first.
- **"Any one of them would have been enough"** is the film's judgement on the five chances, not a sentence of the Board's. The Board lists eight contributing causes.
- **The ship's own numbers** needed some care in the comparing; the example with 10 and 44.5 is made up to show the factor and no more.

Left out: the change of managers and the handover between teams, the staffing, the electronics of the thrusters' records, the loss of the two probes that flew with the lander.

## What is reconstructed

- **The pictures.** All are computed. Mars has its real hills (MOLA, NASA's laser altimeter) and the colours of [Solar System Scope's map](https://www.solarsystemscope.com/textures/)
  (CC BY 4.0), toned and lightly clouded by us (`explainer/lastten/mars.py`). The ship (`orbiter.py`) follows the press kit's drawing and measures. What is made up is in `GUESSED`
  in `world.py`: where the Sun and the Earth stood, how the flame and the hot air looked, the rooms and everybody in them, which dish was listening.
- **The ladder of heights** is to scale against the ground, over a true-scale edge of Mars. The roads past Mars in the drawn pages are not.
- **The formula** is an invention with the right number in the right sort of place; the real one is not printed in the reports.
- **The sounds.** Nothing is a recording. The spacecraft's "voice" is one thin note in hiss.
- **The people.** No likeness is used or claimed.
