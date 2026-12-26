# Rendering scenes

Scenes use only `Text`/`MarkupText`, so **LaTeX is not required**. If you add
`MathTex`/`Tex`, install a TeX distribution too (see the end).

## Locally

### macOS
```bash
brew install py3cairo ffmpeg pango pkg-config
make setup && source .venv/bin/activate
```

### Ubuntu / Debian / WSL
```bash
sudo apt-get update
sudo apt-get install -y build-essential python3-dev python3-venv libcairo2-dev libpango1.0-dev pkg-config ffmpeg
make setup && source .venv/bin/activate
```

### Windows (native)
Use WSL, or follow https://docs.manim.community/en/stable/installation.html.

## In a sandbox / container / CI

The same Ubuntu commands work in a fresh container. Always use a virtualenv:
on Debian-based images, a system-wide `pip install manim` can fail while
building the `srt` dependency because of the Debian-patched setuptools.

```bash
python3 -m venv /tmp/mvenv
/tmp/mvenv/bin/pip install -U pip setuptools wheel
/tmp/mvenv/bin/pip install -r requirements.txt
PATH=/tmp/mvenv/bin:$PATH python tools/render.py diffusion-policy -q l
```

Or with Docker (official image, no local install):
```bash
docker run --rm -it -v "$PWD":/manim manimcommunity/manim \
  manim -ql animations/embodied-ai/imitation-learning/diffusion-policy/scene.py DiffusionPolicyScene
```

## Commands

```bash
python tools/render.py <paper-id>            # 480p15 preview
python tools/render.py <paper-id> -q m       # 720p30
python tools/render.py <paper-id> -q h -p    # 1080p60, open when done
python tools/render.py --all -q l            # every scene registered in the charter
```

Or call Manim directly from the repo root:
```bash
manim -pql animations/<domain>/<cluster>/<id>/scene.py <SceneClass>
```

Output goes to `media/videos/scene/<quality>/<SceneClass>.mp4` (git-ignored).

## Optional: LaTeX for MathTex
- Ubuntu: `sudo apt-get install -y texlive texlive-latex-extra texlive-fonts-extra dvisvgm`
- macOS: `brew install --cask mactex-no-gui`
