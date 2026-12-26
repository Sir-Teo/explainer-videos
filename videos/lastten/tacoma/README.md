# The Tacoma Narrows Bridge

On 7 November 1940 the third-longest bridge in the world, four months old, twisted itself to pieces in a wind of 42 miles an hour. It had been designed for a
hundred. A professor had already seen that motion, on a model, and had said what it would mean. The film asks why the bridge came down, and why he was too late.

| | Scene | What it shows |
|---|---|---|
| | `s01_hook` | The road turning over like a ribbon; a car, and a dog in it |
| 1 | `s02_price` | A 25-foot truss for eleven million dollars, or 8-foot plates for seven; how slender it was |
| 2 | `s03_gertie` | The waves, the lemons, the sightseers, the advertisement, three cures that failed |
| 3 | `s04_model` | The 54-foot model that twisted; the cure agreed on 6 November |
| 4 | `s05_thursday` | The wind from five o'clock; the last cars; the collar at mid-span |
| 5 | `s06_ten` | The change at about 10:03; the crawl; the telephone |
| 6 | `s07_line` | Why the middle of the road hardly moves; the walk to the car |
| 7 | `s08_eleven` | 600 feet at once, a lull, and the rest; what Coatsworth wrote |
| 8 | `s09_wind` | Not resonance: how each turn feeds the next; bridges that had been forgotten |
| 9 | `s10_after` | The agent, Moisseiff, Eldridge on Guam, and the bridge of 1950 |

## Sources

Read directly: **[R]** O. H. Ammann, T. von Kármán and G. B. Woodruff, [*The Failure of the Tacoma Narrows Bridge*](https://authors.library.caltech.edu/45680),
report to the Federal Works Agency, 28 March 1941, with its appendices; **[W]** the Washington State Department of Transportation's
[history of the bridge](https://wsdot.wa.gov/TNBhistory/) (collapse, eyewitnesses, creating, people, failure, aftermath, "weird facts"); **[G]** D. Green and W. G. Unruh,
"The Failure of the Tacoma Bridge: A Physical Model", *American Journal of Physics* 74, 706 (2006), which follows A. Larsen's vortex model of 2000.
K. Y. Billah and R. H. Scanlan, *American Journal of Physics* 59, 118 (1991), made the case against the resonance story; [G] discusses it.

| In the film | Where |
|---|---|
| Centre span 2,800 feet, third-longest; opened 1 July, fell 7 November 1940; wind 42 mph; designed for 100 mph; one edge up to 28 feet over the other; about 12 turns a minute | [R] |
| Eldridge's plan, a 25-foot truss, $11 million; seven million from New York; "most beautiful" | [W] |
| Moisseiff's plates 8 feet deep; the deflection theory; his standing | [R]; [W] |
| Condron, September 1938: the width without precedent, 1:72 against 1:46.7; advice to widen to 52 feet; "I hesitate to make any criticism" | [R], appendix IV |
| Motion from May 1940; lemons; cars sinking out of sight; three times the traffic; "Galloping Gertie"; the bank's advertisement | [W] |
| Ties at mid-span, buffers at the towers, tie-downs on the side spans, and that they did not stop it | [R]; [W] |
| Farquharson's 1:200 model, 54 feet long; "it would be the end of the bridge"; streamlining agreed on 6 November, enough of it in ten days | [W] |
| Arkin at five and at 7:30, 38 mph, waves of about 3 feet; Eldridge across at 8:30 | [W]; [R] |
| Farquharson filming; the van; the student's ten cents; Coatsworth and Tubby | [W] |
| The slack ties, the north cable band that slipped | [R] |
| Coatsworth's words | [W], from the *Tacoma News Tribune* |
| The two workmen with the truck; the call to Eldridge; the Weather Bureau; the cables he tried to order | [W] |
| Clifford's try, Farquharson's walk along the centre line, the bite | [W] |
| Concrete falling from about 10:30; the cutter; 600 feet; the lull; the rest; 60 feet twice | [R]; [W] |
| "Resonance" improbable; eddies about once a second against one turn in five; it would have failed in the end, well below its design wind | [R]; [G] |
| The great eddy that crosses the deck and adds to each turn above a certain wind | [G] |
| Brighton 1833 and 1836, Wheeling 1854, Niagara–Clifton 1889; "they had simply been forgotten" (J. K. Finch, 1941) | [R]; [W] |
| The covered advertisement; the agent; Moisseiff "completely at a loss", died 1943; the report blames no one person | [W] |
| Eldridge on Guam, the officer, "Tacoma Bridge!"; the piers of 1940 under the bridge of 1950; 33-foot truss, wind tunnel; "It was my bridge" | [W] |

### Where the sources disagree

- **The minute.** The change to twisting is put at 10:03 or 10:04, and by 10:07 it was violent, and the first great fall at 11:00 or 11:02. The film uses 10:03 and 11:02.
- **How much fell first.** 600 feet in [R]; one witness said 700.
- **How far he crawled.** Coatsworth wrote of 500 yards or more. His car stood some 450 feet past the tower [W], so the film says 150 yards.
- **The cutter** is *Atalanta* or *Atlanta*, and the man in the van Arthur or Walter Hagen. The film names neither.
- **What started the twist.** [R] thinks that the slipping of the cable band probably did. The film shows the one after the other and does not say more.
- **Why light winds made it bounce** is a separate question, on which the literature is not agreed. The film explains only the twist.

Left out: the lawsuits, the salvage and the towers' damage, and the student's name.

## What is reconstructed

- **The pictures.** They are computed, not filmed (`explainer/lastten/bridge.py`). The bridge has the dimensions of [R]; the shores, trees, weather and light are
  guesses. See `GUESSED` in `world.py`. The bridge drawn for Eldridge's plan and the one of 1950 are simplified.
- **The motion.** Its shape, rate and greatest angle follow [R]; how it grew from minute to minute is ours. In `driver` and `evening` the waves
  are drawn at the height that a few witnesses gave, not the usual two or three feet.
- **How the pieces fell**, in what order and how they turned.
- **The wind** in "A wind it was built for" is a small lattice Boltzmann model in two dimensions at a far lower Reynolds number than the real one
  (`explainer/lastten/windflow.py`). It is given the deck's motion and shows the eddies. In it the air did work *on* the deck in every one of its eight turns. It illustrates [G];
  it is not evidence of its own.
- **The old papers** that the engineer leafs through are drawn, not copies of real pages, and the telephone is a generic one.
- **The people.** No likeness is used or claimed. Quotations are spoken by the narrator.
