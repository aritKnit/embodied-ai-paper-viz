PY ?= python
# QUALITY: l=480p15, m=720p30, h=1080p60, k=4K
QUALITY ?= l

.PHONY: setup charter validate verify render film render-all new

setup:            ## create .venv and install manim + pyyaml
	$(PY) -m venv .venv && .venv/bin/pip install -U pip && .venv/bin/pip install -r requirements.txt

charter:          ## validate YAML and regenerate CHARTER.md + charter/charter.json
	$(PY) tools/build_charter.py

validate:         ## validate only
	$(PY) tools/build_charter.py --check

verify:           ## check every arXiv id resolves to the right title (needs internet)
	$(PY) tools/verify_arxiv.py

render:           ## make render PAPER=diffusion-policy [QUALITY=h]
	$(PY) tools/render.py $(PAPER) -q $(QUALITY)

film:             ## make film PAPER=diffusion-policy [QUALITY=h]
	$(PY) tools/build_film.py $(PAPER) -q $(QUALITY)

render-all:       ## render every scene listed in the charter
	$(PY) tools/render.py --all -q $(QUALITY)
