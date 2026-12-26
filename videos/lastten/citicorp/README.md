# The Tower at Citicorp Center

In the summer of 1978 the engineer of a new New York skyscraper worked out that a storm of a kind the city meets about every sixteen years could bring it down.
He told the people who had to know, and for weeks welders worked in the tower at night while the public was told that there was no danger. On 1 September a
hurricane was heading for the city. The film asks how a finished tower can be too weak, and whom you tell.

| | Scene | What it shows |
|---|---|---|
| | `s01_hook` | The tower before dawn, the hurricane, the welding, "there is no danger" |
| 1 | `s02_stilts` | The church on the corner, the legs in the middle, 48 hidden braces, the block at the top |
| 2 | `s03_call` | A student's question, and a sum done for pleasure |
| 3 | `s04_corner` | Wind on a flat side and on a corner: +40% in four braces out of eight |
| 4 | `s05_bolts` | Bolts for welds, and why 40% became 160% |
| 5 | `s06_sixteen` | The wind tunnel, the island, the thirtieth floor, once in sixteen years |
| 6 | `s07_telling` | Lawyers, architect, bank, city; a press release; a strike |
| 7 | `s08_nights` | Carpenters, welders, cleaners; the evacuation plan; the view from the plane |
| 8 | `s09_ella` | The hurricane's real track, and Saturday |
| 9 | `s10_after` | Seventeen years of silence, the student, and the calculation of 2019 |

## Sources

Read directly: **[M]** Joe Morgenstern, "The Fifty-Nine-Story Crisis", *The New Yorker*, 29 May 1995, pp. 45–53, on which nearly all of the story rests and which
rests in turn on LeMessurier's own account; **[L]** the New York City Landmarks Preservation Commission's designation report on Citicorp Center,
[LP-2582](http://s-media.nyc.gov/agencies/lpc/lp/2582.pdf), 2016; **[N]** Dat Duthinh, ["Blown Away: Revisiting a Famous Engineering Case"](https://www.nist.gov/blogs/taking-measure/blown-away-revisiting-famous-engineering-case),
NIST, 23 July 2019, on S. Park, D. Duthinh, E. Simiu and D. Yeo, *Journal of Structural Engineering*, 2019; **[H]** NOAA's best track of Hurricane Ella
(IBTrACS); **[P]** *99% Invisible*, "Structural Integrity", where Diane Hartley tells her side; **[E]** *Engineering News-Record* on Michael Greenburg's
*The Great Miscalculation* (2025), and **[W]** [Wikipedia](https://en.wikipedia.org/wiki/Citicorp_Center_engineering_crisis), for the students, Kremer's criticism and the strike.

| In the film | Where |
|---|---|
| 59 storeys, 915 feet, seventh-tallest in the world at completion; dedicated 12 October 1977; construction 1974–77; aluminium and reflective glass | [L] |
| The church of 1905, the bargain, the free-standing new church on the same corner; legs in the middle, over 100 feet high, corners 72 feet out | [M]; [L] |
| 48 braces in six tiers of eight; "seen by God"; hidden at the architect's wish | [L]; [M] |
| The damper: 400 tons of concrete on oil, powered by electricity | [L]; [M] (410 tons) |
| June 1978, the student, the wrong place, "doesn't know what the hell he's talking about", the Harvard class | [M] |
| The code asked only for wind square to a side; +40% in four braces of eight | [M] |
| May, the Pittsburgh towers, "Oh, didn't you know? They were changed"; bolts accepted on 1 August 1974 | [M] |
| +40% becomes +160% on the bolts; braces treated as trusses, exempt from the safety factor | [M] |
| 26 July, London, Ontario, "you have to tell me the truth"; 28 July, Sebago Lake, a twelve-acre island; the 30th floor; 16 and 55 years | [M] |
| "I had information that nobody else in the world had"; "no choice to make"; that he considered silence | [M] |
| 31 July lawyers; 1 August the architect, who "winced"; 2 August John Reed and Walter Wriston | [M] |
| Plates two inches thick over more than 200 joints; the press release of 8 August; the city told that afternoon | [M] |
| 6:02 p.m., a recording: the strike of the *Times* and the other big papers, 9 August to 5 November, 88 days | [M]; [W] |
| 5 to 8 carpenters, 8 to 4 welders, alarms off, cleaners before the secretaries; generators, four forecasts a day; up to 2,000 from the Red Cross | [M] |
| "Nobody knows what's going on, but we know and we can see it light up the sky" | [M] |
| Ella on 1 September: 700 miles from the tower, 125 mph; a day almost still; nearest 438 miles, on the night of 3 September | [H], worked out in `compute.py` |
| 6:30 a.m., "sweating blood"; 200 years with the damper; "the most beautiful day"; 13 September; October; 700 years | [M] |
| Two million dollars from the insurer, no lawsuit; the story printed in 1995 | [M] |
| Diane Hartley and Lee DeCarolis | [P]; [W]; [E] |
| Corner winds 20 to 30% *less* demanding than face winds on a tower of similar proportions; the tower's own wind-tunnel data confidential | [N] and the paper |

### Where the sources disagree

- **What Ella did on Friday.** [M] says that it turned away a few hours after the morning meeting and that Saturday was clear. The track [H] has it stalled off the
  Carolinas until Sunday and only then turning out to sea. The film's map follows the track; the lovely Saturday is LeMessurier's quotation.
- **Who the student was.** [M] has a young man from New Jersey whose name was lost. Hartley, at Princeton, had asked LeMessurier's New York office, and never spoke
  to him; DeCarolis, at the New Jersey Institute of Technology, came forward in 2022. The film names both and decides nothing.
- **Whether the repair was needed.** NIST's engineers think not, if the tower was sound against a wind square to its side. LeMessurier's figures came from the tower's own tests, which
  nobody outside can see. The film says "if they are right".
- **Whether he knew of the bolts.** Eugene Kremer (2002) reports a colleague's memory that the change had been shown to him. The film gives his account, from [M].
- **The bill.** [M] gives 4.3 or 8 million dollars for the repair. The film gives only the settlement.

Left out: how many would have been hurt if it fell, the wind speed that would have done it, and any "domino" of falling towers, which we could not trace to a calculation;
LeMessurier's remark that he had for a moment thought of suicide, which [M] prints.

## What is reconstructed

- **The pictures.** They are computed, not filmed (`explainer/lastten/city.py`). The tower, its church and the street grid follow [L]; nearly every other building is a guess of the
  right kind and height. See `GUESSED` in `world.py`.
- **The sum for the bolts.** [M] gives +40% and +160%. The pair 100 and 75 is ours: it is the only ratio of weight to wind that turns the one into the other.
- **Which windows were lit and where the welders were** on a given night; the inside of the plywood house; the machinery round the damper.
- **The frame in the drawings** has one face's braces, to scale; the green ones in "Ella" stand for "the most critical joints", not for a list of them.
- **The weather** round the hurricane is invented; its place, date and strength are not. Its size on the map is a guess.
- **The people.** No likeness is used or claimed. Quotations are spoken by the narrator.
