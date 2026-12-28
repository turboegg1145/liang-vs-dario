# Reproducible Ubuntu 24.04 + NVIDIA OpenGL/NVENC rendering environment
# for 《梁武锋 vs 神皇达里奥 · 封号 · 七棺篇》V2
#
# Build:
#   docker build -f environment/Dockerfile -t liang-vs-dario-v2 .
#
# Run (Linux host with NVIDIA Container Toolkit & X11 display):
#   docker run --rm --gpus all \
#     -e DISPLAY="$DISPLAY" \
#     -e NVIDIA_DRIVER_CAPABILITIES=all \
#     -v /tmp/.X11-unix:/tmp/.X11-unix:ro \
#     -v "$PWD/.work:/app/.work" \
#     liang-vs-dario-v2 \
#     .venv/bin/python scripts/check_env.py
#
# Render proof frames:
#   docker run --rm --gpus all \
#     -e DISPLAY="$DISPLAY" \
#     -e NVIDIA_DRIVER_CAPABILITIES=all \
#     -v /tmp/.X11-unix:/tmp/.X11-unix:ro \
#     -v "$PWD/.work:/app/.work" \
#     liang-vs-dario-v2 \
#     .venv/bin/python seal/make.py --ids 1812 2416 3389 3444 --width 1920 --folder .work/proof --png

FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    NVIDIA_VISIBLE_DEVICES=all \
    NVIDIA_DRIVER_CAPABILITIES=all

WORKDIR /app

COPY environment/apt-packages.txt /tmp/apt-packages.txt
RUN apt-get update && \
    grep -vE '^\s*(#|$)' /tmp/apt-packages.txt | xargs apt-get install -y --no-install-recommends && \
    rm -rf /var/lib/apt/lists/* /tmp/apt-packages.txt

COPY seal/requirements.txt /app/seal/requirements.txt
RUN python3 -m venv /app/.venv && \
    /app/.venv/bin/python -m pip install --no-cache-dir --upgrade pip && \
    /app/.venv/bin/python -m pip install --no-cache-dir -r /app/seal/requirements.txt

COPY . /app

ENV PATH="/app/.venv/bin:${PATH}"

CMD [".venv/bin/python", "scripts/check_env.py"]
