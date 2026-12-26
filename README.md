# Explainer Videos

Math, physics, ML and markets explainers in the style of 3Blue1Brown, built entirely in code with
[Manim Community](https://www.manim.community/) and narrated by a local neural voice. Only the code is stored here;
every video builds from source. Each video lives in `videos/<series>/<name>/` with its own README (outline and sources); the series are
`ai`, `analysis`, `cs`, `economics`, `industry`, `lastten`, `philosophy`, `physics`, `math`, `ml`, `markets` and `quant`. Videos are always addressed by name (`tools/build.py quantum`).

| Video | Length | Build |
|---|---|---|
| The Navier–Stokes Equations, Derived and Visualized | 28 min | `python -m videos.physics.navier_stokes.simulate && python tools/build.py navier_stokes` |
| How Large Language Models Work | 37 min | `python -m videos.ml.llm.analyze && python tools/build.py llm` |
| Opposing Forces: Earnings vs. the Cost of Money | 37 min | `python tools/build.py opposing_forces` |
| The Riemann Hypothesis, Visualized | 39 min | `python -m videos.math.riemann.compute && python tools/build.py riemann` |
| Inside the Open Frontier (MiMo, GLM, Kimi) | 33 min | `python tools/build.py open_models` |
| How Frontier AI Models Are Trained | 60 min | `python -m videos.ml.frontier.compute && python tools/build.py frontier` |
| Reinforcement Learning for LLMs, Derived | 46 min | `python -m videos.ml.rl.compute && python tools/build.py rl` |
| Stochastic Calculus, Visualized | 49 min | `python -m videos.math.stochastic.compute && python tools/build.py stochastic` |
| Building a Real-Time Trading System | 43 min | `python tools/build.py trading` |
| Quantum Mechanics, Visualized | 64 min | `python -m videos.physics.quantum.compute && python tools/build.py quantum` |
| General Relativity, Derived | 69 min | `python -m videos.physics.relativity.compute && python tools/build.py relativity` |
| General Relativity, Part 2 | 56 min | `python -m videos.physics.relativity2.compute && python tools/build.py relativity2` |
| Quantum Mechanics, Part 2 | 57 min | `python -m videos.physics.quantum2.compute && python tools/build.py quantum2` |
| Analysis, Built (10 parts: real, complex and functional analysis; English and Chinese) | 5 h 20 min | `python -m videos.analysis.analysisN.compute && python tools/build.py analysisN` |
| AI, Built (31 parts: [the plan](videos/ai/README.md); English and Chinese) | 30–60 min each | `python tools/make.py ai1` … `ai31`, or `--series ai` |
| Statistics, Built (65 parts, BSc to PhD: [the plan](videos/stats/README.md), [syllabus](videos/stats/SYLLABUS.md); Parts 1–65 written, English; a prediction in every chapter, checkpoints, and a computed score of its own) | 50–80 min each | `python -m videos.stats.stats65.compute && python tools/build.py stats65` |
| Philosophy, Built (42 parts, from logic to ethics: [the plan](videos/philosophy/README.md); English and Chinese) | 50–65 min each | `python -m videos.philosophy.philosophyN.compute && python tools/build.py philosophyN` |
| Quant, Built (43 parts: [the plan](videos/quant/README.md), [syllabus](videos/quant/SYLLABUS.md), [reading](videos/quant/READING.md), [progress](videos/quant/PROGRESS.md); a [course site](videos/quant/README.md#the-course-tracks-labs-and-the-site) with a page and a runnable lab per part; English and Chinese) | 50–65 min each | `python -m videos.quant.quantN.compute && python tools/make.py quantN`, or `--series quant`; labs: `python -m videos.quant.labs N`; site: `python tools/course_site.py` |
| Computer Science, Built (61 parts: [the plan](videos/cs/README.md); English and Chinese) | 50–60 min each | `python -m videos.cs.csN.compute && python tools/make.py csN`, or `--series cs` |
| Music, Built (68 parts planned, from one string to generative audio: [the plan](videos/music/README.md), [syllabus](videos/music/SYLLABUS.md); Parts 1–26 built, English; films with a computed soundtrack of their own) | 30–60 min each | `python -m videos.music.musicN.compute && python tools/build.py musicN` |
| Psychology, Built (62 parts, from a first course to the research frontier and industry practice: [the plan](videos/psychology/README.md), [syllabus](videos/psychology/SYLLABUS.md); all sixty-two parts, *Kant's Wager*, *The Experiment*, *The Measure*, *The Evidence*, *The Neuron*, *Synapses and Circuits*, *The Brain*, *Reading the Brain*, *Genes and Evolution*, *Chemistry and Clocks*, *The Threshold*, *Signal and Noise*, *The Eye and the Code*, *Seeing as Inference*, *The Other Senses*, *Conditioning*, *Reward and Prediction*, *Attention*, *Working Memory*, *Memory I: Storing and Finding*, *Memory II: Forgetting and Inventing*, *Concepts and Categories*, *Language* and *Reasoning and Problem Solving*, *Deciding in Time*, *Judgment and Choice*, *Consciousness*, *Motivation*, *Emotion*, *The Infant Mind*, *The Lifespan*, *Intelligence*, *Personality*, *Social Influence*, *Social Cognition*, *Us and Them*, *Bonds and Bargains*, *Culture and Morals*, *What Is a Disorder?*, *Fear and Sadness*, *Psychosis, Addiction and Development*, *Does Therapy Work?*, *The Replication*, *Latent Variables*, *Item Response Theory*, *Scaling, Surveys and Choice*, *People over Time*, *Modelling Behaviour*, *Modelling the Brain's Data*, *The Weight of Evidence*, *Human Factors*, *Designing for Minds*, *People at Work*, *The Science of Learning*, *Behaviour Change at Scale*, *Psychology and Law*, *Health and Care*, *The Efficient, Predictive Brain*, *Computational Psychiatry*, *Minds and Machines*, *The Next Psychology*, *The Dissertation*, are built; English and Chinese) | 30–60 min each | `python -m videos.psychology.psychN.compute && python tools/make.py psychN` |
| Economics, Built (68 parts planned, from a first course to the research frontier and industry practice: [the plan](videos/economics/README.md), [syllabus](videos/economics/SYLLABUS.md); all 68 parts built, English; films with a computed score) | 30–60 min each | `python -m videos.economics.econN.compute && python tools/build.py econN` |
| Industry, Built (64 parts planned, how each industry works, for a general audience: [the plan](videos/industry/README.md), [syllabus](videos/industry/SYLLABUS.md); Parts 1–64 built (complete), English; every figure sourced and dated in a Register) | 30–60 min each | `python -m videos.industry.industry1.compute && python tools/build.py industry1` |
| The Last Ten Minutes (true stories of the minutes before a disaster or a near miss; not a course: [the season](videos/lastten/README.md)); six films, *The Gimli Glider*, *The Vasa*, *Lake Peigneur*, *The Molasses Flood*, *The Tower at Citicorp Center* and *The Tacoma Narrows Bridge*, built, English and Chinese, with computed 3D pictures and sound | 10–18 min each | `python tools/build.py gimli` (`--lang zh`) |

**Course sites (GitHub Pages).** `python tools/course_site.py` builds `_site/`: a landing page and, for every
series, a course page and one page of course material per part (chapters with their lengths, what the part covers,
chapter notes, problems with solutions, glossary, sources, the Chinese notes, and how to build the film).
Every course also has four tracks through its chapters, a runnable lab and an interactive for every part:
*Quant, Built* from its own course table (`videos/quant/course`), the others (`ai`, `stats`, `cs`, `philosophy`,
`analysis`) from `videos/<series>/course` and `videos/<series>/labs` on the shared kit in `videos/coursekit`
(209 parts; `python -m videos.stats.labs 12` runs a lab; `python tools/check_course.py stats 12` checks a part end to
end; [how to write one](videos/coursekit/AUTHORING.md)). The rest of each
page is generated by `tools/series_site.py` from the manifests, READMEs and syllabi, so it cannot drift from the films. `python tools/series_site.py
--series stats` rebuilds one course in seconds; `.github/workflows/course-site.yml` publishes on every push to main.

## Layout

```
explainer/   shared toolkit: style, TTS, voiceover, language tables, paths (explainer/paths.py finds a video by name)
videos/      one package per video, grouped by series: ai/ analysis/ philosophy/ physics/ math/ ml/ markets/ quant/
tools/       build, narration, QA, publishing scripts (run from the repo root)
docs/        CREDITS.md, QA records
_site/       the course sites for GitHub Pages: Quant, Built (tools/course_site.py) and every other series
             (tools/series_site.py), with a landing page; generated, git-ignored
renders/ published/ media/ .cache/   generated, git-ignored
```

## Setup

```bash
# macOS
brew install ffmpeg pango pkg-config espeak-ng mactex
# Linux (Debian/Ubuntu)
sudo apt install ffmpeg libcairo2-dev libpango1.0-dev pkg-config espeak-ng texlive-latex-extra texlive-fonts-recommended \
    texlive-science texlive-xetex texlive-lang-chinese dvisvgm fonts-dejavu fonts-liberation fonts-noto-cjk

uv venv --python 3.12 .venv && source .venv/bin/activate
uv pip install --index-url https://download.pytorch.org/whl/cpu torch && uv pip install -e .
# or exactly the versions the series was built with (on Linux, CPU torch first as above, then):
#   uv pip install -r requirements-lock.txt && uv pip install -e . --no-deps
```

The same code renders on both: Chinese TeX uses xelatex with Fandol (part of TeX Live everywhere), and Chinese plain
text uses Songti SC on macOS, Noto Serif CJK SC (or AR PL UMing) on Linux (`explainer/zh_text.py: cjk_font`).

## Build

```bash
python tools/build.py <video> -q l                 # 480p preview
python tools/build.py <video>                      # 1080p30 -> renders/<video>.mp4, .srt, chapters
python tools/build.py <video> -q k --fps 60        # 2160p60
```

Narration and animations are cached, so rebuilds redo only what changed. `EXPLAINER_TTS=silent` skips speech.
QA: `tools/contact_sheet.py` (layout), `tools/dead_air.py` (empty screen under narration).

## Analysis, Built and AI, Built in English and Chinese

```bash
uv venv --python 3.12 .venv-tts && uv pip install --python .venv-tts/bin/python mlx-audio soundfile pypinyin
.venv-tts/bin/python tools/tts_server.py --voice qwen3-calm-a      # Qwen3-TTS on Apple Silicon (MLX)
# Linux: the same model and voice in PyTorch. On a CUDA GPU it is quick; on a CPU it works (16 GB of RAM is
# enough) but runs 10-30x slower than real time, so narrate whole videos on a GPU or Colab instead.
#   uv pip install --python .venv-tts/bin/python torch qwen-tts soundfile pypinyin
#   uv pip install --python .venv-tts/bin/python qwen-asr     # after qwen-tts: they pin different transformers
#   CPU-only torch: install torch and torchaudio from https://download.pytorch.org/whl/cpu (matching builds)
#   .venv-tts/bin/python tools/tts_server.py --voice qwen3-calm-a --engine torch
# or narrate whole videos on a Colab GPU: tools/colab_narrate.py
export EXPLAINER_TTS=server EXPLAINER_VOICE=qwen3-calm-a
python tools/narrate.py analysis1 --lang en                        # then --lang zh
python tools/build.py analysis1 -q k --fps 60 --crf 16 [--lang zh]
python tools/package_uploads.py                                    # YouTube / Bilibili kits in renders/upload/
python tools/release_kit.py econ26                                 # an unreleased film's title, thumbnail and description
```

Chinese narration lives in `videos/analysis/analysisN/narration_zh.json`, on-screen text in `videos/analysis/analysis_text_zh.json`
(`tools/collect_text.py --check`); terms in `videos/analysis/ANALYSIS_ZH_GUIDE.md`. *AI, Built* works the same way (`aiN`,
`videos/ai/ai_text_zh.json`, `videos/ai/AI_ZH_GUIDE.md`; `tools/package_uploads.py --series ai`). *Philosophy, Built*
(`philosophyN`) keeps its Chinese narration table in `videos/philosophy/philosophyN/zh_lines.py`, on-screen text in
`videos/philosophy/philosophy_text_zh.json`, and terms in `videos/philosophy/PHILOSOPHY_ZH_GUIDE.md`.

## Rebuilding everything on your own computer

Everything regenerates from this repo: the numbers (`.cache/`), the narration and the films. One command per video
runs the whole chain, and every step resumes where it stopped:

```bash
.venv-tts/bin/python tools/tts_server.py --voice qwen3-calm-a      # narration server, in its own terminal (above)
python tools/make.py ai26                     # Part 26: its computations, then the narrated cut in English and Chinese
python tools/make.py ai26 -q k --fps 60 --crf 16                   # 4K60 upload masters
python tools/make.py --series ai              # all of AI, Built, in order (each part computes what it builds on)
python tools/make.py ai27 --silent -q l --lang en                  # a quick silent preview
```

* **Resumable.** Interrupted (laptop closed, crash, power)? Run the same command again. Each computed result is saved
  to `.cache/<video>/` the moment it is finished, and only then; the long jobs checkpoint as they go (AlphaZero in
  Part 26 after every generation, the series' language models every 100 steps); narration and animation are cached
  by content, so a rebuild redoes only what's missing.
* **Reproducible.** Every computation is seeded, and `requirements-lock.txt` pins the versions the series was built
  with (Python 3.12). The same machine gives the same numbers. Another machine's floating point can move the last
  digits of a result; the narration is written over the data, in English and in Chinese (each part's
  `zh_lines.py` translates computed lines as templates), so it says what your run measured. Before each Chinese
  build, `tools/zh_lines.py <video> --verify` checks that every line will translate.
* **Dependencies between parts** are found from the code: Part 30 reuses Part 13's transformer, Parts 14, 27 and 31
  the novels model (`python -m explainer.ai.novels`), so `make.py` computes those first.
* **Time.** Most parts compute in under an hour on a laptop. The long ones: Part 26's AlphaZero (about 5 hours on 4
  CPU cores; `python -m videos.ai.ai26.alphazero` trains it alone), the novels model (about an hour), Part 27's
  post-training experiments (about 2 hours). Rendering a 50-minute part at 1080p takes a few hours; `-q l` previews
  take minutes per chapter (`tools/qa_scene.py <video> <Scene>` renders one chapter with a contact sheet).
* Logs go to `renders/make/`, films to `renders/`.

## Credits

See [`docs/CREDITS.md`](docs/CREDITS.md).
