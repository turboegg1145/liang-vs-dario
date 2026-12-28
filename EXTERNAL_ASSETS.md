# External Assets (Not Bundled in This Repository)

> 🌐 **中文版**: [外部资源.md](外部资源.md)

This is a pure-code animation, so this repository contains only source code, GLSL shaders, environment configs, and documentation. Below is the complete list of external files required to reproduce the final master—plus all local reference and build files omitted from Git.

Missing runtime assets fail loudly with no fake fallbacks—with the sole exception of the single visual external asset (`uika_saki_chan_meme.jpg`), which is the only external image read by the renderer across the entire film.

---

## 1. Runtime External Assets (3 Items Total)

| Category | Expected Path / File | Used By | Behavior When Missing |
| --- | --- | --- | --- |
| **Music Track** | `冬乃桜 - ILLEXECUTION.mp3` (full track covering ≥ `264.6s`; sliced from `149.500s` for `115.1s`) | `seal/finish.py --music <path>` | Raises `FileNotFoundError`. Run `seal/build.py` directly if you only want the silent video master. |
| **Chinese Font** | `/mnt/c/Windows/Fonts/simkai.ttf`, `STKAITI.TTF`, or `/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc` (or override via `SEAL_ZH_FONT`) | `seal/epithet.py` (splash card), `seal/asides.py` (corner notes) | Raises `FileNotFoundError`. |
| **Japanese Font** | `/mnt/c/Windows/Fonts/YuGothB.ttc` or `/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc` (or override via `SEAL_JA_FONT`) | `seal/epithet.py` (Japanese subtitle) | Raises `FileNotFoundError`. |
| **The Only Visual External Asset** | `refs/04_uika_golden_retriever/uika_saki_chan_meme.jpg` (`01:39` Uika ink-pool reflection) | `seal/uika.py` (composited via water-ripple shader & mask) | **The single external image read at render time across the whole film.** Only this shot contains a code-drawn substitute when absent; place the file locally for a 1:1 reproduction of the original cut. |

---

## 2. Pre-Production Design References (`refs/`, Never Read at Runtime)

Used strictly during drawing/proportion design. Every character and prop in the animation (Liang, Dario, Dafeiyu, whales, Clawd, capybara, four chickens, Calypso, Plump Dario, and the six `#DeClaude` witnesses) is rendered purely from procedural paths in `seal/*.py`:

- **`refs/01_liang/`** (7 files): `liang_gigachad_main.png`, `slider_00.webp` – `slider_30.webp` (6-tier Liang Slider design reference).
- **`refs/02_deepseek_dafeiyu/`** (9 files): DeepSeek logos (`deepseek_logo_*.png/.svg`), Dafeiyu full-body & rice-bowl meme drawings (`dafeiyu_*.png/.jpg/.webp`).
- **`refs/03_dario_and_clawd/`** (15 files): Dario portraits (`dario_real_*.jpg`, `dario_india_summit_fist.jpg`), Plump Dario toy / meme stills (`dario_cup_*.png/.jpg`), Clawd pixel & 3D refs (`clawd_*.png/.jpg`), Claude/Anthropic logos (`claude_logo_*`, `anthropic_logo.svg`).
- **`refs/04_uika_golden_retriever/`** (5 files): `uika_saki_chan_meme.jpg` (**the sole runtime visual external asset**, see Section 1), plus `uika_official_casual.png`, `uika_official_doloris.png`, `uika_golden_retriever_chibi.jpg`, `uika_golden_retriever_ears.jpg` (design ref only).
- **`refs/05_declaude_judgment/`** (15 files): Portraits of Yann LeCun, David Sacks, Jensen Huang, Elon Musk, tibo, Sam Altman (unused in cut), Clément Delangue, and 6 organization logos under `logos/`.

---

## 3. Unuploaded Local Renders & Build Artifacts

Generated locally from the source code and excluded via `.gitignore`:

- **Compiled V2 masters**: `梁武锋vs神皇达里奥-封号-七棺篇V2.mp4`, `梁武锋vs神皇达里奥-封号-七棺篇V2-压缩.mp4`
- **Audio timing test files**: `试听/ILLEXECUTION-1分55秒.mp3`, `试听/ILLEXECUTION-长短版对比.html`
- **Exported stills & study clips**: `七棺篇V2-原画/*.png` (6 stills), `Clawd-巨兽骑乘-试稿.png`, `Clawd-金毛叼印-试稿.png`, `Clawd-叼印求夸-动作试片.mp4`, character turnarounds & title stills
- **Render cache**: `.work/` (chunk MP4s, mixed `mix.m4a`, QA snapshots, `levels.csv`)
