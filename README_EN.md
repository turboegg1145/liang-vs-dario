# Liang Wenfeng vs. God Emperor Dario — *Canonization: Seven Coffins* (V2 · WIP)

> **🚧 WIP / Work In Progress**: This repository is a **V2 milestone snapshot** open-sourced early while newer cuts are still actively in production.
>
> **⚡ Built with GPT-6.3 Astra (OpenAI Codex)**: Full disclosure—the author is a complete outsider to animation and graphics programming. Almost everything technical here (vector ink art, storyboarding & camera choreography, inverse kinematics (IK), GLSL shader compositing, procedural foley DSP, and automated frame QA) was built by **GPT-6.3 Astra** itself; the human only supplied ideas, memes, and review feedback. For the author's *actual* animation skill level, see [BV14QuwzZErT](https://www.bilibili.com/video/BV14QuwzZErT).
>
> 🌐 [**中文 README**](README.md) | **English** · [**Complete Meme & Lore Guide (English)**](MEMES_EN.md) · [**全片梗与出处大全（中文）**](梗与出处.md)

> *"I told you to **ban his account**—who told you to **canonize him as a saint**?!"*  
> 我让你封他的号，谁让你给他封圣了？  
> アカウントを凍結しろって言ったんだ。誰が聖人にしろって言った？

A black-and-white parody action short **drawn entirely in Python, Skia paths, inverse kinematics, and OpenGL/GLSL shaders**—zero video-generation models, zero bitmap rigs. "God Emperor" Dario Amodei tries five times to slam a ban seal onto DeepSeek founder Liang Wenfeng, only to accidentally canonize him as a Saint (playing on the Chinese pun `封号`: *ban an account* vs. *bestow an imperial title*).

- **Runtime**: `1m 55.80s` (`3,474` frames, `1920 × 1080`, `30 fps`, monochrome ink)
- **Content note**: Contains rapid cuts and brief high-contrast black-and-white impact flashes.
- **Want to get every joke?**: Read [**MEMES_EN.md**](MEMES_EN.md) for a full, fact-checked breakdown of every Chinese AI meme, December 2026 `#DeClaude` cameo, animal joke, and anime Easter egg.

[Timeline Entry (`seal/scene.py`)](seal/scene.py) · [English Meme Guide (`MEMES_EN.md`)](MEMES_EN.md) · [External Assets (`EXTERNAL_ASSETS.md`)](EXTERNAL_ASSETS.md) · [Verification Baseline (`checks.json`)](checks.json) · [Env Preflight (`scripts/check_env.py`)](scripts/check_env.py) · [MITNC-1.0](LICENSE)

## Preview Stills (Pure Source-Code Renders)

| Ultimate Splash Card (`#1812`) | tibo Reveals `GPT-Ada` (`#2416`) |
| :---: | :---: |
| ![Ultimate Splash Card](docs/previews/bw1812.jpg) | ![tibo Reveals GPT-Ada](docs/previews/bw2416.jpg) |
| **5th Seal · "Saint" (`#3389`)** | **Finale · Canonization (`#3444`)** |
| ![5th Seal](docs/previews/bw3389.jpg) | ![Finale](docs/previews/bw3444.jpg) |

## Reproducible Environment & Requirements

### Verified Baseline

| Component | Tested Baseline |
| --- | --- |
| OS | Ubuntu 24.04.5 LTS (WSL2 + WSLg, or native Linux with X11/Wayland) |
| GPU | NVIDIA GPU (produced on GTX 1060; OpenGL 3.3 Core + NVENC/NVDEC required) |
| Python | `3.12` (tested on `3.12.3`) |
| FFmpeg | `6.1.1` with `h264_nvenc`, `h264_cuvid`, and `ffprobe` |
| Core Python deps | `skia-python==144.1`, `moderngl==5.13.0`, `glfw==2.11.1`, `numpy==2.5.4`, `Pillow==12.3.0` |
| Optional verifier | `opencv-python==5.1.0.95` (used by `seal/check.py` & `seal/measure.py`) |
| Fonts | Simplified Chinese + Japanese fonts (auto-reads Windows fonts on WSL2, or `fonts-noto-cjk` on native Linux) |

> `seal/make.py` intentionally exits if no NVIDIA OpenGL renderer is detected (software rasterization is disabled). On WSL2 (`/dev/dxg`), Mesa D3D12 NVIDIA overrides are applied automatically.

### Option 1: One-Command Setup (Ubuntu 24.04 / WSL2)

```sh
# Install apt dependencies (FFmpeg, Noto CJK fonts, OpenGL/EGL/X11 libs), create .venv, and run preflight checks
bash scripts/setup_env.sh --install-apt

# If system packages are already installed:
bash scripts/setup_env.sh

# Or pin exact transitive Python wheels (requirements-lock.txt):
bash scripts/setup_env.sh --lock
```

### Option 2: Manual Setup

```sh
sudo apt-get update
grep -vE '^\s*(#|$)' environment/apt-packages.txt | xargs sudo apt-get install -y --no-install-recommends

python3 -m venv .venv
.venv/bin/python -m pip install -r seal/requirements.txt
.venv/bin/python scripts/check_env.py
```

### Option 3: Docker (Native Linux + NVIDIA Container Toolkit)

```sh
docker build -f environment/Dockerfile -t liang-vs-dario-v2 .

# Run environment preflight
docker run --rm --gpus all \
  -e DISPLAY="$DISPLAY" \
  -e NVIDIA_DRIVER_CAPABILITIES=all \
  -v /tmp/.X11-unix:/tmp/.X11-unix:ro \
  liang-vs-dario-v2

# Render proof stills to host .work/proof
docker run --rm --gpus all \
  -e DISPLAY="$DISPLAY" \
  -e NVIDIA_DRIVER_CAPABILITIES=all \
  -v /tmp/.X11-unix:/tmp/.X11-unix:ro \
  -v "$PWD/.work:/app/.work" \
  liang-vs-dario-v2 \
  .venv/bin/python seal/make.py --ids 1812 2416 3389 3444 --width 1920 --folder .work/proof --png
```

### Fonts & Environment Variables

See [`.env.example`](.env.example). You can override CJK fonts via `SEAL_ZH_FONT` and `SEAL_JA_FONT`, or hide the corner marginalia notes with `SEAL_NO_NOTES=1`.

## Rendering & Verification

```sh
# 1. Verify GPU, OpenGL/Skia, FFmpeg NVENC/CUVID, and CJK fonts
.venv/bin/python scripts/check_env.py

# 2. Render 4 key proof frames to .work/proof/
.venv/bin/python seal/make.py --ids 1812 2416 3389 3444 --width 1920 --folder .work/proof --png

# 3. Render standalone Dafeiyu character study
.venv/bin/python studies/dafeiyu.py --ids 1 --width 2560 --folder .work/proof --png

# 4. Batch-render the full 1080p silent master (.work/seven/ink1920/picture.mp4)
.venv/bin/python seal/build.py --width 1920 --budget 0.44

# 5. Synthesize procedural foley, mix with your local music track, and mux final MP4
.venv/bin/python seal/finish.py --music "/path/to/冬乃桜 - ILLEXECUTION.mp3"

# 6. Run full NVDEC frame, chroma, PTS, and rostrum-camera verification
.venv/bin/python seal/check.py
```

Because this is a pure-code animation, the repository contains source code and docs only. See [**EXTERNAL_ASSETS.md**](EXTERNAL_ASSETS.md) ([中文](外部资源.md)) for the full list of unuploaded external assets (music track, system fonts, the single visual external asset `refs/04_uika_golden_retriever/uika_saki_chan_meme.jpg`, and pre-production design references).

- Pass your local music file to `seal/finish.py --music`, or run `seal/build.py` directly for the silent 1080p master.
- All sound effects (`seal/foley.py`) and every shot other than the `01:39` ink-pool insert are drawn purely in code.

## Shot Index

Frame indices start at `0` (`seal/scene.py`). Beat `0` lands at `1.25s` on a shared `141 BPM` clock (`seal/beats.py`).

| Time | Chunks | Modules | Action |
| --- | --- | --- | --- |
| `00:00` | 0–2 | `icon`, `prologue`, `stone`, `lever`, `signet` | Dual-mic podium & shush gesture; 1st & 2nd seals |
| `00:22` | 3 | `summon`, `clawd` | Giant Clawd mount & chained reins vs. whale crest |
| `00:37` | 5–6 | `vault`, `menagerie`, `dafeiyu`, `ride` | Vault capybara, Dafeiyu eating rice, 4-chicken tie vote, Calypso |
| `00:50` | 7–8 | `falling`, `decoy` | Wrist-lock vault, "Plump Dario" (`肥美达里奥`) squishy decoy & 3rd seal |
| `01:00.40` | 9 | `iconostasis`, `epithet`, `rostrum` | Locked Ultimate Splash Card with subpixel rostrum drift & fixed bilingual subs |
| `01:03.17` | 10–12 | `petition`, `bench`, `seventh`, `asides` | Seven Coffins & `#DeClaude` six-witness relay (LeCun, Sacks, Huang, Musk, tibo, Delangue) |
| `01:26` | 13–14 | `reversal`, `deluge` | Coffin breach, 4th seal & ink flood |
| `01:39` | 15 | `returning`, `uika`, `clawd` | Ink-pool Uika reflection; puppy Golden Retriever Clawd fetches the discarded seal |
| `01:45` | 16 | `lastwrit`, `investiture` | Seal returned, 4-pane flashback, palm under the seal base |
| `01:51` | 17 | `silence`, `signet`, `investiture`, `congregation` | One-finger 5th seal ("聖"), snapped chain, kneeling Emperor, Saint Liang, stamped whales & wagging Clawd |

## Re-rendering & QA

`seal/build.py` skips valid cached chunks; pass `--force --chunks 16 17` to re-render edited segments only. `seal/check.py` audits packet timestamps, audio SHA-256 integrity, NVDEC full-length frame count, zero-chroma compliance, and subpixel rostrum/subtitle stability (baseline results in [`checks.json`](checks.json)).

## License

Released under the **[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)** (`LicenseRef-MITNC-1.0`).
