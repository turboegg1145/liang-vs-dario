# 封号 · 七棺篇 V2（WIP）

> **🚧 WIP / Work In Progress**：本仓库目前公开的是 **V2 阶段性完整源码与可复现渲染环境**，后续版本仍在持续制作与迭代中。
>
> **⚡ 制作说明**：本片由 **GPT-6.3 Astra（OpenAI Codex）** 制作。作者本人是个动画与图形学外行，全片的矢量作画、分镜机位、逆运动学（IK）骨骼动作、GLSL 着色器合成、物理拟音（Foley）以及逐帧品控脚本基本全由 GPT 自己写出来的，人类只负责提供想法、塞梗和看片提修改意见；作者本人的真实动画水平详见 [BV14QuwzZErT](https://www.bilibili.com/video/BV14QuwzZErT)。
>
> 🌐 **中文** | [**English README**](README_EN.md) · [**全片梗与出处大全（中文）**](梗与出处.md) · [**Complete Meme & Lore Guide (English, for X)**](MEMES_EN.md)

> 我让你封他的号，谁让你给他封圣了？
>
> アカウントを凍結しろって言ったんだ。誰が聖人にしろって言った？

《梁武锋 vs 神皇达里奥》是一部黑白恶搞动画。达里奥要封梁子的号，一次次压下去，却把对手封成了圣人。全片 1 分 55.80 秒，3474 帧，1920 × 1080，30 fps。片中有快切和短暂的黑白冲击画面。

本版从首版 `v1.0.0` 分出，保留第一版的节拍和关键姿势。动画以 Skia 路径、手绘关键姿势、关节逆运动学和 OpenGL 着色器绘制，NVIDIA GPU 完成光栅化、合成和 NVENC 编码，CPU 负责构造绘图指令、物理拟音合成和混音。

[分镜入口](seal/scene.py) · [全片梗与出处大全](梗与出处.md) · [English Meme Guide](MEMES_EN.md) · [外部资源清单](外部资源.md) · [验收基线数据](checks.json) · [环境自检脚本](scripts/check_env.py) · [MITNC-1.0](LICENSE)

## 画面预览（纯源码渲染抽帧）

| 奥义图（#1812） | tibo 亮牌 GPT-Ada（#2416） |
| :---: | :---: |
| ![奥义图](docs/previews/bw1812.jpg) | ![tibo 亮牌 GPT-Ada](docs/previews/bw2416.jpg) |
| **第五印 · 聖字落印（#3389）** | **片尾封圣（#3444）** |
| ![第五印](docs/previews/bw3389.jpg) | ![片尾封圣](docs/previews/bw3444.jpg) |

## 环境要求与完整配置

### 已验证基线环境

| 项目 | 基线版本 / 规格 |
| --- | --- |
| 操作系统 | Ubuntu 24.04.5 LTS（WSL2 + WSLg，或原生 Linux X11/Wayland） |
| 显卡与驱动 | NVIDIA GPU（原片为 GTX 1060，支持 OpenGL 3.3 Core 与 NVENC/NVDEC） |
| Python | 3.12（实测 `3.12.3`） |
| FFmpeg | 6.1.1（需启用 `h264_nvenc`、`h264_cuvid` 并提供 `ffprobe`） |
| 核心 Python 依赖 | `skia-python==144.1`、`moderngl==5.13.0`、`glfw==2.11.1`、`numpy==2.5.4`、`Pillow==12.3.0` |
| 校验依赖（可选） | `opencv-python==5.1.0.95`（`seal/check.py` 与 `seal/measure.py` 使用） |
| 字体 | 简体中文楷体/宋体 + 日文字体（WSL 下自动读取 Windows 字体，纯 Linux 安装 `fonts-noto-cjk`） |

> 渲染器（`seal/make.py`）检测到非 NVIDIA OpenGL 设备时会主动退出，禁用 CPU 软件光栅化。WSL2 下检测到 `/dev/dxg` 时会自动启用 Mesa D3D12 NVIDIA 适配参数。

### 方式一：Ubuntu 24.04 / WSL2 一键初始化（推荐）

在仓库根目录执行：

```sh
# 1. 安装系统依赖（FFmpeg、Noto CJK 字体、OpenGL/EGL/X11 运行库）并创建 .venv + 运行环境自检
bash scripts/setup_env.sh --install-apt

# 如系统依赖已齐备，只建 Python 环境并自检：
bash scripts/setup_env.sh

# 如需完全锁定传递依赖版本（requirements-lock.txt）：
bash scripts/setup_env.sh --lock
```

### 方式二：手动配置环境

```sh
# 系统依赖（清单见 environment/apt-packages.txt）
sudo apt-get update
grep -vE '^\s*(#|$)' environment/apt-packages.txt | xargs sudo apt-get install -y --no-install-recommends

# Python 3.12 虚拟环境与依赖
python3 -m venv .venv
.venv/bin/python -m pip install -r seal/requirements.txt

# 运行环境自检（检查 Python、依赖包、OpenGL/Skia GPU、FFmpeg NVENC/CUVID 与中日文字体）
.venv/bin/python scripts/check_env.py
```

### 方式三：Docker（原生 Linux + NVIDIA Container Toolkit）

仓库提供 [`environment/Dockerfile`](environment/Dockerfile)，预装 Ubuntu 24.04、全部 apt 运行库、Noto CJK 字体和锁定版本的 Python 虚拟环境：

```sh
docker build -f environment/Dockerfile -t liang-vs-dario-v2 .

# 自检
docker run --rm --gpus all \
  -e DISPLAY="$DISPLAY" \
  -e NVIDIA_DRIVER_CAPABILITIES=all \
  -v /tmp/.X11-unix:/tmp/.X11-unix:ro \
  liang-vs-dario-v2

# 渲染抽帧到宿主机 .work/proof
docker run --rm --gpus all \
  -e DISPLAY="$DISPLAY" \
  -e NVIDIA_DRIVER_CAPABILITIES=all \
  -v /tmp/.X11-unix:/tmp/.X11-unix:ro \
  -v "$PWD/.work:/app/.work" \
  liang-vs-dario-v2 \
  .venv/bin/python seal/make.py --ids 1812 2416 3389 3444 --width 1920 --folder .work/proof --png
```

### 字体与环境变量

`seal/epithet.py` 按如下顺序查找字体：

- **中文**：`SEAL_ZH_FONT` → `/mnt/c/Windows/Fonts/simkai.ttf` → `/mnt/c/Windows/Fonts/STKAITI.TTF` → `/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc`（字体索引 `2`，即 Noto Serif CJK SC）
- **日文**：`SEAL_JA_FONT` → `/mnt/c/Windows/Fonts/YuGothB.ttc` → `/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc`

完整环境变量说明见 [`.env.example`](.env.example)。设置 `SEAL_NO_NOTES=1` 可关闭左下角角注。

## 复现与渲染

在仓库根目录执行（混音命令中的路径按你本地音频路径填写）：

```sh
# 1. 环境自检
.venv/bin/python scripts/check_env.py

# 2. 抽取 4 帧关键画面验证（输出到 .work/proof/）
.venv/bin/python seal/make.py --ids 1812 2416 3389 3444 --width 1920 --folder .work/proof --png

# 3. 角色设定/试稿单帧
.venv/bin/python studies/dafeiyu.py --ids 1 --width 2560 --folder .work/proof --png

# 4. 分段渲染 1080p 完整无声画面（输出 .work/seven/ink1920/picture.mp4）
.venv/bin/python seal/build.py --width 1920 --budget 0.44

# 5. 合成物理拟音、混入本地配乐并封装最终成片（梁武锋vs神皇达里奥-封号-七棺篇V2.mp4）
.venv/bin/python seal/finish.py --music "/path/to/冬乃桜 - ILLEXECUTION.mp3"

# 6. 全片硬解与奥义图镜头稳定性验收
.venv/bin/python seal/check.py
```

本片为纯代码动画，仓库只包含源码与文档。未随仓库上传的外部资源（配乐、字体、唯一一张画面外部资源 `refs/04_uika_golden_retriever/uika_saki_chan_meme.jpg` 及前期参考图）详见 [**外部资源清单（外部资源.md）**](外部资源.md)（[English](EXTERNAL_ASSETS.md)）。

- 配乐由 `seal/finish.py --music` 指定，从 149.500 秒起按原速截取 115.1 秒，结尾留 21 帧给断链落地与混响；不混音时直接运行 `seal/build.py` 输出无声成片（`.work/seven/ink1920/picture.mp4`）。
- 全部动作拟音由 `seal/foley.py` 合成；除 `01:39` 墨池倒影外，全片所有人物与场景均为纯代码路径绘制。

## 镜头索引

帧号从 0 开始。时间轴入口为 `seal/scene.py`。第 0 拍落在 1.25 秒，画面和音效共享 `seal/beats.py` 的 141 BPM 标尺。五次落印与七个出场位置分别计时。

| 时间 | 段号 | 文件 | 动作 |
| --- | --- | --- | --- |
| 00:00 | 0–2 | `icon`、`prologue`、`stone`、`lever`、`signet` | 双话筒与噤声手势，第一、二印 |
| 00:22 | 3 | `summon`、`clawd` | 巨型 Clawd 与缰链 |
| 00:37 | 5–6 | `vault`、`menagerie`、`dafeiyu`、`ride` | 水豚、大肥鱼吃饭、四鸡、卡吕普索 |
| 00:50 | 7–8 | `falling`、`decoy` | 扣腕、踩梁、借力翻身，肥美达里奥替身与第三印 |
| 01:00.40 | 9 | `iconostasis`、`epithet`、`rostrum` | 同一张奥义画轻缓移动，字幕单独固定 |
| 01:03.17 | 10–12 | `petition`、`bench`、`seventh`、`asides` | 七棺，依次出场的小传，tibo 翻牌 |
| 01:26 | 13–14 | `reversal`、`deluge` | 破棺、第四印与墨浪 |
| 01:39 | 15 | `returning`、`uika`、`clawd` | 水中倒影，金毛拾印 |
| 01:45 | 16 | `lastwrit`、`investiture` | 接印、四格闪回、掌托玺底，转正 |
| 01:51 | 17 | `silence`、`signet`、`investiture`、`congregation` | 一指按玺，断链跪地，聖字、鲸子与金毛 |

## 仓库结构

```text
.
├── seal/                  # V2 完整动画引擎、GLSL 着色器、镜头脚本、物理拟音、分段构建与验收
│   ├── requirements.txt   # 核心 Python 依赖清单
│   ├── scene.py           # 主时间轴与分镜调度入口
│   ├── make.py            # Skia + ModernGL + NVENC 渲染器
│   ├── build.py           # 分段断点续渲与无损拼接
│   ├── finish.py          # 拟音生成、配乐混音与最终封装
│   └── check.py           # 逐帧硬解、色度与奥义图相机轨迹验收
├── studies/               # 角色造型与动作试稿脚本（Clawd、大肥鱼）
├── scripts/
│   ├── setup_env.sh       # Ubuntu 24.04 / WSL2 一键建环境与自检
│   └── check_env.py       # Python / GPU / OpenGL / Skia / NVENC / 字体综合自检
├── environment/
│   ├── apt-packages.txt   # Ubuntu 24.04 系统级依赖清单
│   └── Dockerfile         # NVIDIA Linux 容器化复现环境
├── docs/previews/         # 纯源码渲染抽帧预览
├── README.md              # 中文说明（WIP）
├── README_EN.md           # English README (WIP)
├── 梗与出处.md            # 全片梗与出处大全（中文）
├── MEMES_EN.md            # Complete Meme & Reference Guide (English)
├── 外部资源.md            # 未随仓库上传的外部资源清单（中文）
├── EXTERNAL_ASSETS.md     # Unuploaded External Assets Manifest (English)
├── requirements.txt       # 根目录依赖入口（引用 seal/requirements.txt）
├── requirements-lock.txt  # 完整传递依赖锁定（Python 3.12）
├── pyproject.toml         # 项目元数据与依赖声明
├── .env.example           # 字体与显示会话环境变量模板
├── checks.json            # V2 成片交付实测验收报告
└── 《达里奥》阅读题参考答案.md  # 作者另作的独立玩梗彩蛋（与本片剧情无关）
```

## 重渲与验收

`seal/build.py` 根据帧数、分辨率和时长跳过已有分段。改过画面后用 `--force --chunks 16 17` 指定受影响的分段；分段齐备后会自动合并。仅改画面时，若已有匹配的混音，可用 `seal/finish.py --reuse-audio`。若改动时长或节拍，需重新混音。

`seal/check.py` 逐包核对视频时间戳，检查封装前后的音轨是否一致，通过 NVIDIA 硬件解码复核全片帧数、色度和异常空帧，并跟踪奥义图中四处画面特征及两行字幕。交付实测结果见 [`checks.json`](checks.json)，重新运行时写入 `.work/seven/ink1920/`。

## 许可协议

本项目采用 **[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)**（`LicenseRef-MITNC-1.0`）。
