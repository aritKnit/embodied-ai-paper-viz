# Extending the charter

The charter is data. Everything in `CHARTER.md` is generated from YAML.

## Add a paper

```bash
python tools/new_paper.py --id rdt-1b \
  --title "RDT-1B: a Diffusion Foundation Model for Bimanual Manipulation" \
  --year 2024 --arxiv 2410.07864 --venue "ICLR 2025" \
  --domain embodied-ai --cluster vla-foundation-models \
  --tags diffusion,bimanual --builds-on diffusion-policy,octo \
  --why "..." --viz "..." --scene         # --scene also creates a scene stub
make charter
```

Or copy any YAML file and edit it. Fields:

| Field | Required | Notes |
|---|---|---|
| `id` | yes | kebab-case, must equal the filename |
| `title`, `year` | yes | year = first public release (usually arXiv v1) |
| `venue`, `authors`, `arxiv`, `url` | no | `url` defaults to the arXiv abs page |
| `domain`, `cluster` | yes | must exist in `charter/taxonomy.yaml`; file must live in `papers/<domain>/<cluster>/` |
| `tags` | yes | free-form, used for search and cross-cutting themes |
| `builds_on` | no | ids of earlier papers; drives the lineage graph, may cross domains |
| `why_it_matters` | yes | one sentence |
| `viz_idea` | no | the visual hook for a future scene |
| `script` | no | path to the approved script, see `scripts/README.md` |
| `scene` | no | path to `scene.py`, a short silent scene |
| `number` | no | viewing order in the domain, such as `E05`; it also starts the film's file name |
| `film` | no | path to `film.py`, the full narrated film |

## Add a cluster or a whole new branch

1. Add it to `charter/taxonomy.yaml`, e.g. a new domain `humanoids` with clusters
   `whole-body-control`, `teleoperation`.
2. Create `charter/papers/humanoids/whole-body-control/` and add papers.
3. `make charter`. The validator rejects papers that point to undeclared
   domains or clusters, so typos surface immediately.

To move a paper between clusters, change `cluster:` and move the file; the
validator tells you if they disagree.

## Add a script

Write the script before the scene, following [`scripts/README.md`](../scripts/README.md), and set `script:` in the paper's YAML.

## Add a scene

Put it at `animations/<domain>/<cluster>/<id>/scene.py`, subclass
`ResearchScene` from `animations/common/style.py`, and set `scene:` in the
paper's YAML. `python tools/render.py <id>` then finds and renders it. Keep one
paper per folder; extra assets (SVGs, data) go next to `scene.py`.

Style conventions (see `style.py`): dark canvas with a faint grid, domain
accent colour (blue embodied AI, yellow robot RL, teal TinyML), monospace
margin notes for the "live notebook" feel, a paper tag in the top-right
corner, and the citation on screen at the end.

## Add a film

A film follows an approved script section by section. Copy the structure of
[`diffusion-policy/film.py`](../animations/embodied-ai/imitation-learning/diffusion-policy/film.py):

1. `python tools/narrate.py <id>` turns the script's `>` paragraphs into audio and `timing.json`.
2. Write one class per section, `S01`, `S02`, ..., on top of `NarratedScene`
   from `animations/common/narrated.py`.
3. Wrap the visuals of paragraph *i* in `with self.beat(i):`. The beat plays the
   paragraph and waits for it to finish. Inside it, `self.until("some words")`
   waits until those words are about to be spoken.
   `animations/common/kit.py` has the building blocks the robot RL films use: plots, bars,
   flow charts, tables, arms, hands, quadrupeds and drones, and a `Film` base class whose
   `self.cue("some words", animation)` waits and plays in one call.
   [`ppo/film.py`](../animations/robot-rl/rl-algorithms/ppo/film.py) is a good example.
4. Put anything numerical in `model.py` (or a function in `film.py`), so that the curves are computed, not drawn by hand.
5. Run a quick draft with the layout check: `CHECK_LAYOUT=1 python tools/build_film.py <id> -q d`.
   It saves one still per paragraph in `media/stills/<id>/` and warns about text that overlaps
   or leaves the frame (see `media/sections/<id>-d/*.log`).
6. Set `film:` in the paper's YAML and run `python tools/build_film.py <id> -q h`.
