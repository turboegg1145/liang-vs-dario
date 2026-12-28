#!/usr/bin/env python3
"""Preflight environment checker for 《封号 · 七棺篇》V2."""

from __future__ import annotations

import importlib
import os
import platform
import shutil
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "seal"))


def status(tag: str, msg: str) -> None:
    print(f"[{tag}] {msg}")


def check_python() -> bool:
    ver = sys.version_info
    ok = ver >= (3, 12)
    status("OK" if ok else "FAIL", f"Python {platform.python_version()} ({sys.executable})")
    if not ok:
        status("HINT", "请使用 Python 3.12（原片测试环境为 Ubuntu 24.04 + Python 3.12.3）")
    return ok


def check_packages() -> tuple[bool, dict[str, object]]:
    required = [
        ("skia", "skia-python==144.1"),
        ("moderngl", "moderngl==5.13.0"),
        ("glfw", "glfw==2.11.1"),
        ("numpy", "numpy==2.5.4"),
        ("PIL", "Pillow==12.3.0"),
    ]
    optional = [
        ("cv2", "opencv-python==5.1.0.95 (seal/check.py & seal/measure.py 需要)"),
    ]
    loaded: dict[str, object] = {}
    ok = True
    for mod_name, hint in required:
        try:
            mod = importlib.import_module(mod_name)
            ver = getattr(mod, "__version__", "installed")
            loaded[mod_name] = mod
            status("OK", f"Python 包 {mod_name} ({ver})")
        except Exception as exc:
            ok = False
            status("FAIL", f"缺少依赖 {mod_name}: {exc} -> pip install {hint}")
    for mod_name, hint in optional:
        try:
            mod = importlib.import_module(mod_name)
            ver = getattr(mod, "__version__", "installed")
            loaded[mod_name] = mod
            status("OK", f"可选校验包 {mod_name} ({ver})")
        except Exception as exc:
            status("WARN", f"未安装可选包 {mod_name}: {exc} ({hint})")
    return ok, loaded


def check_ffmpeg() -> bool:
    ok = True
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        status("FAIL", f"未找到 ffmpeg/ffprobe（ffmpeg={ffmpeg}, ffprobe={ffprobe}）")
        status("HINT", "Ubuntu/Debian: sudo apt-get install -y ffmpeg")
        return False

    ver_line = sp.check_output([ffmpeg, "-version"], text=True, stderr=sp.STDOUT).splitlines()[0]
    status("OK", ver_line)

    encoders = sp.check_output([ffmpeg, "-hide_banner", "-encoders"], text=True, stderr=sp.STDOUT)
    decoders = sp.check_output([ffmpeg, "-hide_banner", "-decoders"], text=True, stderr=sp.STDOUT)
    has_nvenc = "h264_nvenc" in encoders
    has_cuvid = "h264_cuvid" in decoders
    status("OK" if has_nvenc else "FAIL", f"FFmpeg h264_nvenc: {'支持' if has_nvenc else '不支持'}")
    status("OK" if has_cuvid else "WARN", f"FFmpeg h264_cuvid: {'支持' if has_cuvid else '不支持（仅 check.py 硬件解码验收需要）'}")
    if not has_nvenc:
        ok = False
        status("HINT", "请安装带 NVENC 支持的 FFmpeg 及 NVIDIA 显卡驱动")
    return ok


def check_gl_and_skia(loaded: dict[str, object]) -> bool:
    if not all(k in loaded for k in ("glfw", "moderngl", "skia")):
        status("SKIP", "跳过 OpenGL/Skia GPU 检查（缺少前置 Python 包）")
        return False

    if Path("/dev/dxg").exists():
        os.environ.setdefault("MESA_D3D12_DEFAULT_ADAPTER_NAME", "NVIDIA")
        os.environ.setdefault("GALLIUM_DRIVER", "d3d12")
        os.environ.setdefault("MESA_LOADER_DRIVER_OVERRIDE", "d3d12")
        status("INFO", "检测到 WSL2 /dev/dxg，已启用 Mesa D3D12 NVIDIA 适配参数")

    display = os.environ.get("DISPLAY")
    wayland = os.environ.get("WAYLAND_DISPLAY")
    status("INFO", f"图形会话环境变量: DISPLAY={display!r}, WAYLAND_DISPLAY={wayland!r}")

    glfw = loaded["glfw"]
    gl = loaded["moderngl"]
    sk = loaded["skia"]

    if not glfw.init():
        status("FAIL", "GLFW 初始化失败：需要可用的图形显示会话（WSLg / X11 / Wayland）")
        return False

    try:
        glfw.window_hint(glfw.VISIBLE, 0)
        glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
        glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
        glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
        win = glfw.create_window(64, 64, "SealEnvCheck", None, None)
        if not win:
            status("FAIL", "无法创建 OpenGL 3.3 Core 窗口上下文")
            return False
        glfw.make_context_current(win)
        ctx = gl.create_context()
        renderer = ctx.info.get("GL_RENDERER", "")
        version = ctx.info.get("GL_VERSION", "")
        is_nvidia = "nvidia" in renderer.lower()
        status("OK" if is_nvidia else "FAIL", f"OpenGL Renderer: {renderer} | Version: {version}")
        if not is_nvidia:
            status("HINT", "seal/make.py 要求 NVIDIA GPU（已禁用软件光栅化）。WSL2 请确认 Windows 端安装 NVIDIA 驱动并开启 WSLg。")
            return False

        gpu = sk.GrDirectContext.MakeGL()
        if gpu is None:
            status("FAIL", "Skia GrDirectContext.MakeGL() 返回 None")
            return False
        status("OK", "Skia OpenGL GPU 后端初始化成功")
        return True
    except Exception as exc:
        status("FAIL", f"OpenGL/Skia GPU 初始化异常: {exc}")
        return False
    finally:
        glfw.terminate()


def check_fonts(loaded: dict[str, object]) -> bool:
    if "skia" not in loaded:
        status("SKIP", "跳过字体检查（缺少 skia-python）")
        return False
    from epithet import JA, ZH, letterface  # type: ignore

    ok = True
    for lang, sample in [("zh", ZH + "达里奥置水豚之像于堂"), ("ja", JA)]:
        try:
            family, paths = letterface(lang, sample, 32.0)
            override = os.environ.get(f"SEAL_{lang.upper()}_FONT")
            src = f" (SEAL_{lang.upper()}_FONT={override})" if override else ""
            status("OK", f"字体 [{lang}]: {family}{src}（字形覆盖 {len(paths)}/{len(sample)}）")
        except Exception as exc:
            ok = False
            status("FAIL", f"字体 [{lang}] 缺失: {exc}")
            status(
                "HINT",
                f"安装 fonts-noto-cjk（sudo apt-get install -y fonts-noto-cjk）或设置 SEAL_{lang.upper()}_FONT",
            )
    return ok


def check_optional_assets() -> None:
    uika_ref = ROOT / "refs/04_uika_golden_retriever/uika_saki_chan_meme.jpg"
    if uika_ref.is_file():
        status("OK", f"已检测到唯一画面外部资源: {uika_ref.relative_to(ROOT)}")
    else:
        status(
            "WARN",
            "未放置唯一画面外部资源 refs/04_uika_golden_retriever/uika_saki_chan_meme.jpg（详见 外部资源.md；缺此文件时仅 01:39 墨池倒影改由 seal/uika.py 代码绘制）",
        )


def main() -> int:
    print("=== 《封号 · 七棺篇》V2 渲染环境自检 ===")
    ok_py = check_python()
    ok_pkg, loaded = check_packages()
    ok_ff = check_ffmpeg()
    ok_gl = check_gl_and_skia(loaded)
    ok_font = check_fonts(loaded)
    check_optional_assets()

    all_ok = ok_py and ok_pkg and ok_ff and ok_gl and ok_font
    print("---")
    if all_ok:
        print("环境检查通过：可以直接运行单帧抽检、全片渲染与校验。")
        return 0
    print("环境检查未完全通过：请根据上方 [FAIL] / [HINT] 提示补齐依赖。")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
