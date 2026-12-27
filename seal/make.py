"""Silent picture renderer. Use finish.py for soundtrack editing."""

import os
from pathlib import Path

if hasattr(os, "sched_setaffinity"):
    os.sched_setaffinity(0, {sorted(os.sched_getaffinity(0))[min(1, len(os.sched_getaffinity(0)) - 1)]})
    os.nice(12)
if Path("/dev/dxg").exists():
    os.environ.update(
        MESA_D3D12_DEFAULT_ADAPTER_NAME="NVIDIA",
        GALLIUM_DRIVER="d3d12",
        MESA_LOADER_DRIVER_OVERRIDE="d3d12",
    )
from ink import *
import moderngl as gl, glfw, time, subprocess as sp, argparse
from PIL import Image
import scene
from epithet import lettering
from asides import aside,marginal
from beats import *
from rostrum import offset, OVERSCAN

parser = argparse.ArgumentParser()
parser.add_argument("--mono",action="store_true",default=True)
parser.add_argument("--cq",type=int,default=16)
parser.add_argument("--ids",nargs="+",type=int,help="frame indices for testing")
parser.add_argument("--lo",type=int)
parser.add_argument("--hi",type=int)
parser.add_argument("--folder",type=Path,default=Path(".work/proof"))
parser.add_argument("--png",action="store_true")
parser.add_argument("--frames", nargs="+", type=float, help="save stills at these seconds")
parser.add_argument("--out", default="封号-无声.mp4")
parser.add_argument("--start", type=float, default=0)
parser.add_argument("--end", type=float, default=LENGTH / FPS)
parser.add_argument("--width", type=int, default=1920)
parser.add_argument("--silent", action="store_true", help="silent picture (default)")
parser.add_argument("--budget", type=float, default=0.43, help="max renderer CPU seconds per wall second")
parser.add_argument('--icon',type=Path,help='Export the blue pen drawing at 4x without camera grading')
args = parser.parse_args()
w = args.width
h = w * 9 // 16
if args.icon:w,h=1912,1672
if not args.icon and (w < 128 or w % 32):
    parser.error("Width must be a positive multiple of 32 (at least 128).")
if not 0 < args.budget <= 1:
    parser.error("Choose a CPU budget between 0 and 1.")
first=args.lo if args.lo is not None else round(args.start*FPS)
last=args.hi if args.hi is not None else round(args.end*FPS)
if not args.frames and not args.ids:
    if not 0<=first<last<=LENGTH:
        parser.error("Invalid frame range")
if not glfw.init():
    raise SystemExit("A working GL display (WSLg or X11) is required.")
glfw.window_hint(glfw.VISIBLE, 0)
glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
win = glfw.create_window(64, 64, "Seal", None, None)
glfw.make_context_current(win)
ctx = gl.create_context()
renderer = ctx.info["GL_RENDERER"]
print(renderer, ctx.info["GL_VERSION"], flush=True)
if "nvidia" not in renderer.lower():
    raise SystemExit("NVIDIA GPU required. Software rendering disabled.")
gpu = sk.GrDirectContext.MakeGL()
gpu.setResourceCacheLimit(125 * 1024 * 1024)


def target():
    a = ctx.texture((w, h), 4)
    a.repeat_x = a.repeat_y = False
    return a, ctx.framebuffer([a])


ink, fb = target()
set_ink, back = target()
stage, mid = target()
out, screen = target()
fb.use()
rt = sk.GrBackendRenderTarget(w, h, 0, 0, sk.GrGLFramebufferInfo(fb.glo, 0x8058))
surf = sk.Surface.MakeFromBackendRenderTarget(
    gpu, rt, sk.kBottomLeft_GrSurfaceOrigin, sk.kRGBA_8888_ColorType, None
)
if surf is None:
    raise SystemExit("Could not create the Skia GPU surface.")
c = surf.getCanvas()
set_rt = sk.GrBackendRenderTarget(w,h,0,0,sk.GrGLFramebufferInfo(back.glo,0x8058))
back_surface = sk.Surface.MakeFromBackendRenderTarget(
    gpu,set_rt,sk.kBottomLeft_GrSurfaceOrigin,sk.kRGBA_8888_ColorType,None)
if back_surface is None:raise SystemExit('Second Skia GL surface unavailable')
back_c=back_surface.getCanvas()
back_c.scale(w/1280,h/720)
noise = ctx.texture(
    (256, 256), 2, np.random.default_rng(37).integers(0, 256, (256, 256, 2), dtype="uint8").tobytes()
)


def program(name):
    prog = ctx.program(
        vertex_shader="""#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}""",
        fragment_shader=(R / (name + ".glsl")).read_text().replace("// #impact",(R/"impact.glsl").read_text()),
    )
    return prog, ctx.vertex_array(prog, [])


world = program("stage")
world[0]["architecture"].value=3
lens = program("lens")
camera = program("rostrum")
camera[0]["art"].value=0
camera[0]["words"].value=2
camera[0]["scale"].value=OVERSCAN
cached_cel=False
pack = program("pack")
rawsurf=ctx.texture((w//4,h*3//2),4)
packet=ctx.framebuffer([rawsurf])
pack[0]["height"].value=h
pack[0]["src"].value=0


def paint_layers(t,note=None):
    """Skia renders the cels. GL composes the sky, terrain, lighting and camera on the same device."""
    gpu.resetContext()
    c.clear(0)
    c.save()
    c.scale(w / 1280, h / 720)
    reset(c, t)
    v.paintSet=back_c
    v.grayfilm=float(args.mono)
    scene.story(t)
    c.restore()
    if v.hasSet:back_surface.flushAndSubmit()
    surf.flushAndSubmit()
    v.res = (w, h)
    v.drawing = 0
    v.tex = 1
    v.src = 0
    ctx.enable_only(gl.NOTHING)
    ctx.clear_samplers(0,12)
    ctx.scissor = None
    noise.use(1)
    noise.use(2)
    set_ink.use(3)
    for (pr, va), target, src in [(world, mid, ink), (lens, screen, stage)]:
        target.use()
        src.use(0)
        for k in pr:
            if k in v.__dict__:
                pr[k].value = getattr(v, k)
        va.render(gl.TRIANGLES, vertices=3)
        if target is mid:
            stage.build_mipmaps(max_level=5)
            if v.still or note:
                # The drawing is in the stage texture now. Reuse the cel surface
                # for the caption, keeping all lens distortion off the glyphs.
                gpu.resetContext()
                if v.still:lettering(c,w,h)
                else:marginal(c,w,h,note)
                surf.flushAndSubmit()
                ctx.enable_only(gl.NOTHING)
                ctx.clear_samplers(0,12)
                ctx.scissor=None
                noise.use(1)
                ink.use(2)
def draw(i):
    global cached_cel
    card=HOLD<=i<RELEASE
    note=aside(i)
    if not card or not cached_cel:
        paint_layers(film_time(i),note)
        cached_cel=card
    if card or note:
        camera[0]['scale'].value=OVERSCAN if card else 1.
        # Hold the plate in 'out' and its lettering between HOLD and RELEASE.
        # The stage scratch target can be reused after the first lens pass.
        mid.use()
        out.use(0)
        ink.use(2)
        camera[0]['shift'].value=offset(i)
        camera[1].render(gl.TRIANGLES, vertices=3)
    if args.frames or args.ids:
        return (mid if (card or note) else screen).read(components=4, alignment=1)
    packet.use()
    (stage if (card or note) else out).use(0)
    pack[1].render(gl.TRIANGLES, vertices=3)
    return packet.read(components=4,alignment=1)


def main():
    if args.icon:
        from icon import icon
        gpu.resetContext()
        c.clear(0);c.save();c.scale(4,4);reset(c,0);icon();c.restore()
        surf.flushAndSubmit()
        data=fb.read(components=4,alignment=1)
        im=Image.frombytes('RGB',(w,h),data,'raw','RGBX',0,-1)
        im.save(args.icon,compress_level=3)
        return
    start = time.monotonic()
    if args.frames or args.ids:
        args.folder.mkdir(parents=True,exist_ok=True)
        for tag in (args.ids or args.frames):
            t=tag/FPS if args.ids else tag
            a=draw(frame(t))
            im=Image.frombytes('RGB',(w,h),a,'raw','RGBX')
            prefix='bw' if args.mono else 'k'
            name=f'{prefix}{tag:g}'
            if args.png: im.save(args.folder/(name+'.png'),compress_level=2)
            else:im.save(args.folder/(name+'.jpg'),quality=97,subsampling=0)
            time.sleep(.045)
        return
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-loglevel",
        "warning",
        "-y",
        "-filter_threads",
        "1",
        "-threads",
        "1",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "nv12",
        "-s",
        f"{w}x{h}",
        "-framerate",
        str(FPS),
        "-thread_queue_size",
        "4",
        "-i",
        "-",
    ]
    cmd += [
        "-threads",
        "1",
        "-c:v",
        "h264_nvenc",
        "-preset",
        "p4",
        "-surfaces",
        "6",
        "-delay", "0",
        "-tune", "ll",
        "-colorspace","bt709",
        "-color_primaries","bt709",
        "-color_trc","bt709",
        "-rc",
        "vbr",
        "-b:v",
        "0",
        "-cq",
        str(args.cq),
        "-g",
        "60",
        "-bf",
        "0",
        "-movflags",
        "+faststart",
        args.out,
    ]
    print("NVIDIA NVENC", first, last, w, h, flush=True)
    with sp.Popen(cmd, stdin=sp.PIPE) as enc:
        for i in range(first, last):
            ts = time.monotonic()
            cpu = time.process_time()
            enc.stdin.write(draw(i))
            if (i - first) % 15 == 0 or i == last - 1:
                print(i, "%.2f fps" % ((i - first + 1) / (time.monotonic() - start)), flush=True)
            delay = (time.process_time() - cpu) / args.budget - (time.monotonic() - ts)
            time.sleep(max(0.012, min(0.4, delay)))
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("NVENC failed")
    if hasattr(os,"posix_fadvise"):
        with open(args.out,"rb") as f:
            os.posix_fadvise(f.fileno(),0,0,os.POSIX_FADV_DONTNEED)


if __name__ == "__main__":
    try:
        main()
    finally:
        layer.cache_clear()
