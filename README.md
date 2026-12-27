# Paper Visualisation: Embodied AI · Robot RL · TinyML

A living, data-driven **research charter** of notable work from 2015 to 2026,
plus **3Blue1Brown-style Manim scenes** that explain papers in a raw,
research-notebook style.

- **Charter:** [`CHARTER.md`](CHARTER.md) (generated tables per domain and cluster, lineage graph, timeline)
- **Data:** one YAML file per paper in `charter/papers/<domain>/<cluster>/<id>.yaml`
- **Taxonomy:** [`charter/taxonomy.yaml`](charter/taxonomy.yaml) declares domains and clusters
- **Scripts:** `scripts/<domain>/<cluster>/<paper-id>.md`, written and approved before each animation ([guide](scripts/README.md))
- **Animations:** `animations/<domain>/<cluster>/<paper-id>/`, with `film.py` (full narrated film) or `scene.py` (short silent scene)
- **Machine-readable export:** `charter/charter.json`

**Status:** all 80 papers have a script and a narrated film. Viewing order is the `No.` column in
[`CHARTER.md`](CHARTER.md): R01 to R22 (robot RL), E01 to E37 (embodied AI), T01 to T21 (TinyML).
Rendered films are in `videos/`; `make film PAPER=<id> QUALITY=h` renders one again.

## Layout

```
charter/
  taxonomy.yaml                      # domains -> clusters (edit to add branches)
  papers/
    embodied-ai/
      vla-foundation-models/rt-2.yaml
      imitation-learning/diffusion-policy.yaml
      ...
    robot-rl/...
    tinyml/...
  charter.json                       # generated
animations/
  common/style.py                    # shared look: palette, grid, ResearchScene base
  common/narrated.py                 # NarratedScene: keeps visuals in step with the voice
  embodied-ai/imitation-learning/diffusion-policy/{film,model,scene}.py
tools/
  build_charter.py                   # validate + generate CHARTER.md / charter.json
  new_paper.py                       # scaffold a paper (and scene stub)
  render.py                          # render a paper's scene by id
  narrate.py                         # script -> narration audio + timing.json
  build_film.py                      # render a film's sections and join them
  verify_arxiv.py                    # check arXiv ids resolve to the right titles
CHARTER.md                           # generated
```

## Quick start

```bash
make setup                               # .venv with manim + pyyaml (see docs/RENDERING.md for system deps)
source .venv/bin/activate
make charter                             # validate + regenerate CHARTER.md
make render PAPER=diffusion-policy       # 480p preview -> media/videos/...
make render PAPER=diffusion-policy QUALITY=h   # 1080p60
make film PAPER=diffusion-policy QUALITY=h     # full narrated film (needs LaTeX)
```

- Rendering locally or in a sandbox: [`docs/RENDERING.md`](docs/RENDERING.md)
- Adding papers, clusters, domains and scenes: [`docs/EXTENDING.md`](docs/EXTENDING.md)

## Domains

| Domain | Clusters |
|---|---|
| `embodied-ai` | vla-foundation-models, imitation-learning, llm-planning-grounding, navigation-and-simulators, world-models |
| `robot-rl` | rl-algorithms, sim-to-real, offline-rl, real-world-rl, reward-design |
| `tinyml` | efficient-architectures, compression-quantization, runtimes-benchmarks, on-device-learning, edge-robotics |

Cross-domain links live in each paper's `builds_on` field (e.g. `tinyvla` in
`tinyml/edge-robotics` builds on `openvla` in `embodied-ai`), so the lineage
graph crosses domain boundaries naturally.

## CI

Every push runs `.github/workflows/charter.yml`: validates the YAML, checks that
`CHARTER.md` is up to date, verifies every arXiv id against the arXiv API, and
renders all registered short scenes at 480p (downloadable as a workflow artifact).
