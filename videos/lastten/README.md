# The Last Ten Minutes

True stories about the last few minutes before something went wrong, or nearly did. Each film takes one event, shows it
as it happened, goes back to find out how it could happen, and then plays the ending.

It is not a course. There are no chapters to study, no exercises and no lab. Every film is 10 to 18 minutes, stands alone,
and exists in English and Chinese, with its own computed music and sound.

## Season one

| | Film | What happened | Status |
|---|---|---|---|
| 1 | [The Gimli Glider](gimli/) | A new airliner runs out of fuel at 41,000 feet, 1983 | built, English and Chinese |
| 2 | [The Vasa](vasa/) | A new warship sinks on its first voyage, in sight of the harbour, 1628 | built, English and Chinese |
| 3 | [Lake Peigneur](peigneur/) | A drilling rig sinks and a whole lake follows it into a salt mine, 1980 | built, English and Chinese |
| 4 | [The Molasses Flood](molasses/) | A tank of molasses bursts beside a street in Boston, 1919 | built, English and Chinese |
| 5 | [The Tower at Citicorp Center](citicorp/) | A finished tower turns out to be weaker than its engineer thought, 1978 | built, English and Chinese |
| 6 | [The Tacoma Narrows Bridge](tacoma/) | A new bridge twists itself apart in an ordinary gale, 1940 | built, English and Chinese |
| 7 | [Apollo 13](apollo13/) | An oxygen tank bursts most of the way to the Moon, 1970 | built, English and Chinese |
| 8 | [Mars Climate Orbiter](mco/) | A spacecraft is lost because a number was in pounds and was read as newtons, 1999 | built, English and Chinese |

Season one is complete.

## The standard

1. **Start at the end.** The first minute is the event itself, already under way, and the two questions the film answers.
2. **One chain.** The middle goes back and follows one chain of causes, in order. A link that does not lead to the next is left out.
3. **Say what people saw.** Show what each person had in front of them at that moment, not what we know now.
4. **The official report is the source.** Every fact in the narration comes from the inquiry's report, or is listed in the film's
   README with where else it comes from. What the sources do not say is left out, or labelled as a reconstruction on screen.
5. **The dead and the injured are people.** No music over a death, and no jokes about one.
6. **Two colours mean the same in every film.** Blue is what they thought, red is what was so.
7. **Silence is part of the score.** When the engines stop, so does the sound.

## How a film is made

- `gimli/shots.py`: the moving pictures. Each is a function of time that returns a frame, ray by ray, from
  `explainer/lastten/render3d.py` (sky, cloud, ground and meshes in numpy and numba; no 3D package).
- `explainer/lastten/sea.py`, `ship.py`: water that mirrors what stands on it, and the *Vasa* herself, whole, cut open and as the wreck. The paints of
  solid things are `brush.py`, `paint_ship.py` and `paint_town.py`. A film's `shots.py` names the ones it uses in `DRAWN_WITH`, so that its
  stored frames are drawn again when one of them changes; `python -m videos.lastten.vasa.shots` draws a sheet of all of them.
- `explainer/lastten/basin.py`, `saltmine.py`: land and water as height maps, for a lake that turns, sinks and drains; and the inside of a salt mine, its
  lamps, its flood and its dark. The film's music and noises are in `score_lake.py`.
- `explainer/lastten/city.py`: a city of thousands of buildings, by day, by night and as a card model in a wind tunnel, with one tower whose skin can be
  taken off. The film's music and noises are in `score_citicorp.py`.
- `explainer/lastten/bridge.py`, `paint_road.py`, `windflow.py`: a suspension bridge that waves, twists and falls, with its cars and people over a
  rough sea; and the wind round its deck, computed on a grid and drawn as threads of smoke. The film's music and noises are in `score_tacoma.py`.
- `explainer/lastten/heavens.py`, `heavens_data.py`, `apollo.py`: the Earth, the Moon with her real hills (NASA's maps, fetched on first use) and the stars, from
  anywhere, with gas and sparks; and Apollo's two ships, the rocket on its pad and the control room. The film's music and noises are in `score_apollo.py`.
- `explainer/lastten/mars.py`, `orbiter.py`: Mars with its real hills and colours (fetched on first use), and the Mars Climate Orbiter, its rocket, a 70-metre dish and an
  office of 1999. The film's music and noises are in `score_units.py`.
- `explainer/lastten/kit.py`: `StoryScene`, which plays a shot behind the drawing (`self.film(shots.camp)`), lets it go
  dark and out of focus behind a drawn page (`self.hush()`) and lays chapter names over it (`self.chapter`), and `T(en, zh, size)`,
  the words on screen in the language being filmed.
- `explainer/lastten/draw.py`: gauges, breakers, tape, a cockpit whose needles never stand still, tanks, maps.
- `explainer/lastten/score.py`: the music and every noise. A scene leaves marks (`self.mark("music:glide")`, `"engine:off"`,
  `"hit:bong"`), and the score fills the time between them, so it fits both languages.
- `zh_lines.py` and `narration_zh.json` in each film: the Chinese narration, with the same bookmarks as the English.

```bash
python tools/lastten_walk.py gimli [--lang zh]     # a still at every spoken cue, in under a minute (renders/walk/lastten/)
python tools/build.py gimli                        # 1080p, English
python tools/build.py gimli --lang zh              # 1080p, Chinese; it reuses the rendered shots
```
