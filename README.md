# 封号 · 七棺篇 V2

《梁武锋 vs 神皇达里奥》是一部黑白恶搞动画。达里奥要封梁子的号，一次次压下去，却把对手封成了圣人。全片 1 分 55.80 秒，3474 帧，1920 × 1080，30 fps。片中有快切和短暂的黑白冲击画面。

本版从首版 `v1.0.0` 分出，保留第一版的节拍和关键姿势。动画以 Skia 路径、手绘关键姿势、关节逆运动学和 OpenGL 着色器绘制，GTX 1060 完成光栅化、合成和 NVENC 编码。CPU 负责构造绘图指令和混音。

## 复现

使用 Ubuntu 24.04、Python 3.12、可创建 OpenGL 3.3 上下文的图形会话和 NVIDIA 显卡。原片使用 WSLg。检查 FFmpeg 支持 h264_nvenc 和 h264_cuvid，系统中可运行 ffprobe。渲染器检测不到 NVIDIA 时会退出。准备一个简体中文楷体和一个日文字体，WSL 下优先读取 Windows 的 simkai.ttf 和 YuGothB.ttc，也可指定 SEAL_ZH_FONT、SEAL_JA_FONT。

在包含 seal 目录的工程根目录执行。混音命令里的路径指向本地录音。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r seal/requirements.txt
.venv/bin/python seal/make.py --ids 1812 2416 3389 3444 --width 1920 --folder .work/proof --png
.venv/bin/python studies/dafeiyu.py --ids 1 --width 2560 --folder .work/proof --png
.venv/bin/python seal/build.py --width 1920 --budget 0.44
.venv/bin/python seal/finish.py --music "/path/to/冬乃桜 - ILLEXECUTION.mp3"
.venv/bin/python seal/check.py
```

源码包不含录音、字体、参考图或成片。三角初华的倒影使用委托方提供的 `refs/04_uika_golden_retriever/uika_saki_chan_meme.jpg`，通过遮罩与水波合成。缺少该文件时自动使用代码绘制的备用造型。大肥鱼和鲸子均由路径绘制，运行时不依赖参考图。

本地录音从 149.500 秒起按原速截取 115.1 秒，剩余 21 帧留给断链落地和混响。动作声由 `foley.py` 合成。没有配乐也可以用 build.py 生成完整无声画面，路径为 `.work/seven/ink1920/picture.mp4`。

## 镜头索引

帧号从 0 开始。时间轴入口为 `scene.py`。第 0 拍落在 1.25 秒，画面和音效共享 `beats.py` 的 141 BPM 标尺。五次落印与七个出场位置分别计时。

| 时间 | 段号 | 文件 | 动作 |
| --- | --- | --- | --- |
| 00:00 | 0–2 | icon、prologue、stone、lever、signet | 双话筒与噤声手势，第一、二印 |
| 00:22 | 3 | summon、clawd | 巨型 Clawd 与缰链 |
| 00:37 | 5–6 | vault、menagerie、dafeiyu、ride | 水豚、大肥鱼吃饭、四鸡、卡吕普索 |
| 00:50 | 7–8 | falling、decoy | 扣腕、踩梁、借力翻身，替身与第三印 |
| 01:00.40 | 9 | iconostasis、epithet、rostrum | 同一张奥义画轻缓移动，字幕单独固定 |
| 01:03.17 | 10–12 | petition、bench、seventh、asides | 七棺，依次出场的小传，tibo 翻牌 |
| 01:26 | 13–14 | reversal、deluge | 破棺、第四印与墨浪 |
| 01:39 | 15 | returning、uika、clawd | 水中倒影，金毛拾印 |
| 01:45 | 16 | lastwrit、investiture | 接印、四格闪回、掌托玺底，转正 |
| 01:51 | 17 | silence、signet、investiture、congregation | 一指按玺，断链跪地，聖字、鲸子与金毛 |

## 重渲与验收

`build.py` 根据帧数、分辨率和时长跳过已有分段。改过画面后用 `--force --chunks 16 17` 指定受影响的分段。分段齐备后会自动合并。仅改画面时，若已有匹配的混音，可用 `seal/finish.py --reuse-audio`。若改动时长或节拍，需重新混音。

`check.py` 逐包核对视频时间戳，检查封装前后的音轨是否一致，通过 NVIDIA 硬件解码复核全片帧数、色度和异常空帧，并跟踪奥义图中四处画面特征及两行字幕。交付实测结果见 `checks.json`，重新运行时写入 `.work/seven/ink1920/`。
