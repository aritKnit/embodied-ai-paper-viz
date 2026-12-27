# Rendering scenes

There are two kinds of animation:

- **Scenes** (`scene.py`): short, silent, `Text` only. No LaTeX needed.
- **Films** (`film.py`): the full narrated script, with equations. These need
  LaTeX, and optionally a voice. See [Films](#films).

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

## Films

A film has one Scene class per section of the paper's script (`S01`, `S02`, ...).

### 1. Install LaTeX
- Ubuntu: `sudo apt-get install -y texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended cm-super dvisvgm fonts-jetbrains-mono`
- macOS: `brew install --cask mactex-no-gui font-jetbrains-mono`

### 2. Generate the voice (optional)
Without this step the film still renders with the right timing, but silent,
because the length of every paragraph is stored in `timing.json`.

The voice is [Kokoro](https://github.com/thewh1teagle/kokoro-onnx), an open
text-to-speech model that runs on the CPU. The model files are about 340 MB.

```bash
python3 -m venv .venv-voice && .venv-voice/bin/pip install -r requirements-voice.txt
mkdir -p ~/kokoro && cd ~/kokoro
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
cd - && KOKORO_DIR=~/kokoro .venv-voice/bin/python tools/narrate.py diffusion-policy
```

Run it again after editing a script: only changed paragraphs are regenerated.

### 3. Render
```bash
python tools/build_film.py diffusion-policy -q d      # quick draft, low frame rate
python tools/build_film.py diffusion-policy           # 480p check
python tools/build_film.py diffusion-policy -q h      # 1080p30
python tools/build_film.py diffusion-policy -s 4 6    # only sections 4 and 6
python tools/build_film.py diffusion-policy -q h -s 4 --join   # redo section 4 of a finished film
```

Output: `media/films/<number>-<id>-<height>p.mp4`, with subtitles inside and as `.srt`.
