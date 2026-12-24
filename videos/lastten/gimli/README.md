# The Gimli Glider

On 23 July 1983 an Air Canada Boeing 767, less than four months old, ran out of fuel halfway between Ottawa and Edmonton and
glided to an old air force runway, where a car race was being held. All sixty-nine people on board lived.

| | Scene | What it shows |
|---|---|---|
| | `s01_hook` | The camp at the end of the runway, and something large coming down without a sound |
| | `s02_warning` | Half an hour earlier: two warnings, two engines, the screens |
| 1 | `s03_tape` | Edmonton: a faulty computer, a breaker pulled, yellow tape |
| 2 | `s04_captain` | Montreal: three clues that agree with a wrong idea |
| 3 | `s05_factor` | 1.77 pounds to the litre, taken for kilograms |
| 4 | `s06_ottawa` | A second check that makes the same mistake |
| 5 | `s07_glide` | How far it can go, and the turn for Gimli |
| 6 | `s08_landing` | The wheels, the sideslip, the nose, the tents |
| 7 | `s09_after` | The chain, the judge's words, the last flight |

## Sources

**[L]** *Final Report of the Board of Inquiry into Air Canada Boeing 767 C-GAUN Accident, Gimli, Manitoba, July 23, 1983* (Mr. Justice
George H. Lockwood, Government of Canada, April 1985). Page numbers are the report's own.

| In the film | Where |
|---|---|
| The flight, the crew, 61 passengers and 8 crew | [L] 9 |
| Edmonton: blank gauges, the channel 2 breaker, both pieces of tape, the log book | [L] 25–26 |
| One spare processor for the fleet, and none to be had | [L] 89–90, 99–100 |
| The talk near the parking lot, and how each captain remembered it | [L] 26, 46–47 |
| Ouellet resets the breaker for a test, the fueller arrives, the breaker is forgotten | [L] 26–27 |
| At least two of three gauges; the clearance that was never given | [L] 27 |
| 62 and 64 cm, 7,682 litres, 13,597, 8,703, 5,000; 20,036 litres was right | [L] 41–42 |
| Four people at the sum; "mathematically correct" | [L] 39–41 |
| Ottawa: 11,430 litres × 1.78, no fuel added | [L] 42–43 |
| The warnings, 41,000 and 35,000 feet, 120, 65, 45 and 12 miles, 8:32 pm, the four instruments left | [L] 28–29, 100 |
| No flaps, one chance, the sideslip, 800 feet from the threshold, the nose, the camp, dry tanks | [L] 29, 101 |
| Smoke, steep slides, no significant injuries | [L] 101–102 |
| 65 days, 121 witnesses; "not simply to blame" and "a major disaster averted" | [L] 104 and the introduction |

From other accounts, not the report: the aircraft's age, the sound that nobody recalled hearing, no page in the handbook for both engines
stopping, 220 knots as a best guess, about 5,000 feet lost in 10 nautical miles (12 to 1), controls that weaken as it slows, the race
people with fire extinguishers, Quintal's service at Gimli (Wikipedia, *Gimli Glider*); Pearson and Quintal aboard the last flight in
January 2008 (press reports of the time).

## What is reconstructed

- **The pictures.** They are computed, not filmed. The aircraft is to scale and carries no airline's marks; the airfield's layout, the tents
  and the people are arranged, not surveyed, and so are the ramps at Edmonton, Montreal and Ottawa. The sun over Gimli is where it was
  that evening (`compute.py`).
- **The cockpit** is simplified. The warnings, the dark screens and the four instruments that were left are the report's; the other
  readings on the panel are only there to look like a panel.
- **The map.** The report's distances (65 miles from Winnipeg, 45 from Gimli, then 12 from Gimli) do not lie on one straight line, so
  the track between them is a guess. The film labels it so.
- **The landing.** The report gives where it touched down and that it stopped before the camp. The speeds and the stopping point are ours.
- **Quintal's plot** and the slip diagram are schematic, and say so. Which way the nose was turned in the slip is not in the report.
- **8,703 ÷ 1.77** is 4,917; the report rounds it to 4,916.

`python -m videos.lastten.gimli.thumbnail` draws the two thumbnails; `youtube.md` has the titles and descriptions to paste.

`compute.py` does the arithmetic; `tests/lastten/test_gimli.py` checks it against the report's figures.
