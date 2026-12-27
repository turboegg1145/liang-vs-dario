# 封号

《梁武锋 vs 神皇达里奥》首版的制作工程。正片时长 1 分 55.10 秒，共 3453 帧，1920 × 1080，30 fps。画面采用黑白线稿、逐镜关键姿势、关节逆运动学和程序化墨迹，人物、事件和打斗都是架空戏仿。形象按本项目收到的参考图手工重绘。

## 复现首版

使用 Ubuntu 24.04、Python 3.12 和 NVIDIA 显卡。本次在带 WSLg 的环境和 GeForce GTX 1060 上渲染。需要能建立 OpenGL 3.3 上下文的图形会话，以及带 h264_nvenc 编码和 h264_cuvid 解码的 FFmpeg 与 ffprobe。渲染器在检测不到 NVIDIA 时退出。准备一个简体中文楷体和一个日文字体，WSL 下默认读取 Windows 的 simkai.ttf 和 YuGothB.ttc。也可指定环境变量 SEAL_ZH_FONT、SEAL_JA_FONT，换字体会影响字形与行宽。

在包含 seal 目录的工程根目录执行下列命令。将最后一条混音命令里的音乐路径换成本地对应的录音。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r seal/requirements.txt
.venv/bin/python seal/make.py --ids 0 1812 3452 --width 1920 --folder .work/proof --png
.venv/bin/python seal/build.py --width 1920
.venv/bin/python seal/finish.py --music "/path/to/冬乃桜 - ILLEXECUTION.mp3"
.venv/bin/python seal/check.py
```

工程包只含代码、着色器、说明和质检结果。录音、字体、原始参考图和视频均另存。成片用本地录音从 149.500 秒到曲尾，原速剪取。混音保留四舍五入到整帧后的极短尾部补零。动作声由 foley.py 合成。没有对应录音时，build.py 仍能产出完整无声画面，路径为 `.work/seal/ink1920/picture.mp4`。

## 改镜头

时间基准位于 beats.py。画面和音效共用每分钟 141 拍的标尺，第 0 拍落在 1.25 秒。帧号从 0 开始，时间线入口为 scene.py。分段索引由 build.py 中的 LIST 生成。

| 位置 | 文件 | 当版内容 |
| --- | --- | --- |
| 开场 | icon.py、prologue.py | 蓝西装、双话筒、噤声手势 |
| 约 00:25 | summon.py、herald.py | 印兽与鲸，分段 3 |
| 约 00:37 | vault.py、ride.py、asides.py | 水豚、晨鸡、卡吕普索及角注 |
| 约 00:56 | decoy.py | 替身和第三印，分段 8 |
| 01:00.40 至 01:03.17 | iconostasis.py、epithet.py、rostrum.py | 奥义原画、双语台词及轻微镜移，分段 9 |
| 约 01:03 | petition.py、bench.py、seventh.py | 勾链与群像 |
| 约 01:31 | deluge.py、returning.py、retrieve.py | 第四印、墨浪与金毛 |
| 约 01:45 | lastwrit.py、silence.py | 接印、第五印和冕旒，分段 16、17 |

分段渲染会跳过帧数、分辨率、时长相符的缓存。改过画面后需对涉及的分段使用 --force。全段齐备时会自动合并。仅改变画面且本地已有对应的混音时可用 --reuse-audio。移动动作的时间点时还需同步修改 foley.py，再用原录音重混。

```sh
.venv/bin/python seal/build.py --chunks 3 8 9 10 --force
.venv/bin/python seal/finish.py --reuse-audio
.venv/bin/python seal/make.py --icon 梁武锋-噤声-蓝西装.png
```

## 检查

check.py 会逐包检查视频时间戳，通过 NVIDIA 硬件解码复核全片帧数、色度及异常空帧，并跟踪奥义图中四处画面特征和两行字幕的位置。首版的 checks.json 记录交付文件的实测结果。脚本执行时会把新结果放进 `.work/seal/ink1920/`。片中有快速剪辑和短促的黑白冲击画面。

