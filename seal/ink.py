"""Ink, cel paint, perspective and camera primitives. Artwork is in 1280 x 720 units."""

import os

for key in ["OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"]:
    os.environ[key] = "1"
import skia as sk, random, re
from math import *
from functools import lru_cache, wraps
from contextlib import contextmanager
from types import SimpleNamespace
from pathlib import Path
from itertools import chain
import numpy as np


def sat(a):
    return max(0, min(a, 1))


def mix(a, b, f):
    return a + (b - a) * f


def sm(a):
    a = sat(a)
    return a * a * (3 - 2 * a)


def S(x, a, b):
    return sm((x - a) / (b - a))


def B(x, a, b):
    return sin(pi * sat((x - a) / (b - a)))


def rnd(n):
    return random.Random(int(n))


def pol(x, y, r, t):
    return x + r * cos(t), y + r * sin(t)


def step(x, rate=15):
    return floor(x * rate + 0.01) / rate


def L(a, b, t):
    return mix(a[0], b[0], t), mix(a[1], b[1], t)


def add(p, q):
    return p[0] + q[0], p[1] + q[1]


def shift(p, x, y):
    return p[0] + x, p[1] + y


def clamp(x, a, b):
    return max(a, min(b, x))


def pulse(t, *ts, s=0.08):
    return max(max(0, 1 - abs(t - a) / s) ** 2 for a in ts)


R = Path(__file__).resolve().parent
K="08090d"
W="fffefd"
# Ink values on warm white paper. Colour is reserved for the world.
D="232631"
M="5d6774"
G="b8c1cc"
H="dde2e8"
BONE="f6f5f0"
ICE="99edff"
AZ="188cef"
HOT="ff3421"
v=SimpleNamespace()

def reset(canvas,t):
    v.__dict__.clear()
    v.__dict__.update(c=canvas,t=t,mode=0,h=490.,sky=0.,road=0.,side=0.,vanish=640.,grade=0.,
       hasSet=0,street=(0.,0.,0.,0.),basis=(0.,1.),surfaceKind=0,paintSet=None,
       center=(640,360),shake=(0.,0.),blur=0.,drag=(0.,0.),shock=(0.,0.,0.,0.),tilt=0.,
       flash=0.,fade=1.,rime=0.,dark=0.,haze=0.,glow=.16,etch=1.,bloom=0.,
       deep=0.,focus=0.,negative=0.,rim=0.,firelight=0.,whirl=(0.,0.,0.,0.),sun=(925.,150.,0.),field=(0.,0.,0.,0.),still=0.,fury=0.,
       basin=(0.,0.,0.,0.),tide=0.,high=0.,dust=0.,flatten=0.,night=0.)
@lru_cache(4096)
def col(a):
    if type(a) == int:
        return a
    return int(a, 16) | (0xFF000000 if len(a) == 6 else 0)


def alpha(a, f):
    return (int(255 * sat(f)) << 24) | (col(a) & 0xFFFFFF)


@lru_cache(4096)
def paint(a, w=0):
    return sk.Paint(
        AntiAlias=True,
        Color=col(a),
        Style=sk.Paint.kStroke_Style if w else sk.Paint.kFill_Style,
        StrokeWidth=w,
        StrokeCap=sk.Paint.kRound_Cap,
        StrokeJoin=sk.Paint.kRound_Join,
    )


@contextmanager
def at(x=0, y=0, s=1, r=0, sy=None):
    c = v.c
    c.save()
    if x or y:
        c.translate(x, y)
    if r:
        c.rotate(r)
    if s != 1 or sy is not None:
        c.scale(s, s if sy is None else sy)
    yield
    c.restore()

@contextmanager
def scenery():
    """Solid objects use a second GPU target. It only gets paper texture, no cel boil."""
    previous=v.c
    if v.paintSet is None:
        yield
        return
    if not v.hasSet:
        v.paintSet.clear(0)
        v.hasSet=1
    try:
        v.c=v.paintSet
        yield
    finally:
        v.c=previous


@lru_cache(8192)
def path(a):
    p = sk.Path()
    it = iter(re.findall("[MLCQZ]|-?(?:[0-9]+(?:[.][0-9]*)?|[.][0-9]+)", a))
    ops = {
        "M": (2, p.moveTo),
        "L": (2, p.lineTo),
        "C": (6, p.cubicTo),
        "Q": (4, p.quadTo),
        "Z": (0, p.close),
    }
    for op in it:
        if op in ops:
            n, func = ops[op]
            func(*(float(next(it)) for i in range(n)))
        else:
            p.lineTo(float(op), float(next(it)))
    return p


def shape(p, f, k, w):
    if f:
        v.c.drawPath(p, paint(f))
    if k and w:
        v.c.drawPath(p, paint(k, w))
    return p


def P(a, f=None, k=K, w=1.6):
    return shape(path(a), f, k, w)


def I(a, w=1.3, k=K):
    return P(a, None, k, w)


def F(a, f=K):
    return P(a, f, None, 0)


def poly(points, f=None, k=K, w=1.4):
    p = sk.Path()
    p.addPoly(points, True)
    return shape(p, f, k, w)


def line(points, k=K, w=1.3):
    p = sk.Path()
    p.addPoly(points, False)
    v.c.drawPath(p, paint(k, w))


def seg(x, y, x2, y2, k=K, w=1.3):
    v.c.drawLine(x, y, x2, y2, paint(k, w))


def rect(x, y, x2, y2, f, k=None, w=1):
    o = sk.Rect.MakeLTRB(min(x, x2), min(y, y2), max(x, x2), max(y, y2))
    if f:
        v.c.drawRect(o, paint(f))
    if k:
        v.c.drawRect(o, paint(k, w))


def E(x, y, a, b, f, k=None, w=1.2):
    o = sk.Rect.MakeXYWH(x - a, y - b, a * 2, b * 2)
    if f:
        v.c.drawOval(o, paint(f))
    if k:
        v.c.drawOval(o, paint(k, w))


def ring(x, y, a, b, k, w=1.2):
    E(x, y, a, b, None, k, w)


def grad(x, y, x2, y2, a, b, cs):
    shader = sk.GradientShader.MakeLinear([(x, y), (x2, y2)], list(map(col, cs)))
    v.c.drawRect(sk.Rect.MakeXYWH(x, y, a, b), sk.Paint(Shader=shader))


def blade(p, q, w, f=K):
    x, y = p
    a, b = q
    n = atan2(b - y, a - x)
    dx, dy = -sin(n) * w / 2, cos(n) * w / 2
    poly([(x + dx, y + dy), (x - dx, y - dy), q], f, None)


def brush(points, w=2, k=K):
    aa = []
    bb = []
    for j, (x, y) in enumerate(points):
        a, b = points[max(0, j - 1)]
        c, d = points[min(j + 1, len(points) - 1)]
        s = atan2(d - b, c - a)
        u = w * 0.5 * (max(0.0, sin(j * pi / (len(points) - 1))) ** 0.65 + 0.035)
        aa.append((x + u * sin(s), y - u * cos(s)))
        bb.append((x - u * sin(s), y + u * cos(s)))
    poly(aa + bb[::-1], k, None)


def hatch(x, y, dx, dy, l, n=5, k=K, w=1.05):
    h = hypot(dx, dy) or 1
    for j in range(n):
        a = x - dy * l * j / h
        b = y + dx * l * j / h
        blade((a, b), (a + dx * (1 - 0.55 * j / n), b + dy * (1 - 0.55 * j / n)), w, k)


def on(p, q, width=100):
    return at(*p, hypot(q[0] - p[0], q[1] - p[1]) / width, degrees(atan2(q[1] - p[1], q[0] - p[0])))


def sparks(x, y, r, count, seed, f=W, length=1):
    g = rnd(seed)
    for i in range(count):
        a = g.random() * tau
        u = g.uniform(0.28, 1.2) * r
        blade(
            pol(x, y, u, a),
            pol(x, y, u + g.uniform(8, 55) * length, a + g.uniform(-0.02, 0.02)),
            g.uniform(1, 5) * length,
            f,
        )


def rush(x, y, n=130, seed=1, d=1, f=K):
    g = rnd(seed)
    for i in range(n):
        a = g.random() * tau
        u = g.uniform(0.51, 1.25) * d
        z = u + g.uniform(0.08, 0.67)
        blade(
            (x + 900 * z * cos(a), y + 510 * z * sin(a)),
            (x + 900 * u * cos(a), y + 510 * u * sin(a)),
            g.uniform(0.5, 6),
            alpha(f, g.uniform(0.13, 0.88)),
        )


@lru_cache(48)
def layer(fn, x, y, w, h, s, params):
    parent = v.c
    buf = parent.makeSurface(sk.ImageInfo.MakeN32Premul(ceil(w * s), ceil(h * s)))
    v.c = buf.getCanvas()
    v.c.clear(0)
    v.c.scale(s, s)
    v.c.translate(-x, -y)
    try:
        fn(*params)
    finally:
        v.c = parent
    return buf.makeImageSnapshot()


def cached(fn, box, s, *params):
    x, y, w, h = box
    im = layer(fn, x, y, w, h, s, params)
    with at(x, y, 1 / s):
        v.c.drawImage(im, 0, 0, sk.SamplingOptions(sk.FilterMode.kLinear))


def rake(pts, w=2, count=4, gap=3, ink=K, seed=0):
    """Parallel tapered strokes. Each quill has its own start and end."""
    g = rnd(seed + len(pts) * 791)
    a, b = pts[0], pts[-1]
    h = max(0.001, dist(a, b))
    dx, dy = (a[1] - b[1]) / h, (b[0] - a[0]) / h
    for i in range(count):
        off = gap * i
        q = [shift(p, dx * off + g.uniform(-0.8, 0.8), dy * off + g.uniform(-0.8, 0.8)) for p in pts]
        q[0] = L(q[0], q[1], g.uniform(0.01, 0.72))
        q[-1] = L(q[-1], q[-2], g.uniform(0.06, 0.72))
        brush(q, w * (1.45 if not i else g.uniform(0.38, 0.83)), ink)


def scuff(x, y, angle, size, seed=12):
    g = rnd(seed)
    with at(x, y, size, angle):
        for j in range(13):
            p = g.uniform(-16, 16)
            q = g.uniform(-7, 7)
            blade((p, q), (p + g.uniform(1, 17), q - g.uniform(0.1, 3)), g.uniform(0.5, 2.25))

def xy(x,y):return x,y
def dxy(a,b):return b[0]-a[0],b[1]-a[1]
def plus(a,b,s=1):return a[0]+s*b[0],a[1]+s*b[1]
def perp(a):return -a[1],a[0]
def radians_at(a,b):return atan2(b[1]-a[1],b[0]-a[0])
def ang(a,b):return degrees(radians_at(a,b))
def rot(p,r):
    x,y=p; r=radians(r)
    return x*cos(r)-y*sin(r),x*sin(r)+y*cos(r)
def unit(a,b):
    x,y=dxy(a,b);q=hypot(x,y) or .001
    return x/q,y/q
def local(a,b,l=1,h=1):
    return at(*a,dist(a,b)/l,ang(a,b),h)
def bez(a,b,c,d,t):
    return L(L(L(a,b,t),L(b,c,t),t),L(L(b,c,t),L(c,d,t),t),t)
def arcpts(x,y,r,a,b,n=19):
    return [pol(x,y,r,mix(a,b,i/(n-1))) for i in range(n)]
def quadpts(a,b,c,n=12):
    return [L(L(a,b,i/n),L(b,c,i/n),i/n) for i in range(n+1)]
def qink(a,b,c,w=2,k=K):
    brush(quadpts(a,b,c,10),w,k)
def polyarc(p,s=1.0,closed=True):
    # Catmull-Rom arc through samples.
    shape=sk.Path()
    shape.moveTo(*p[0])
    def get(i):return p[i%len(p)] if closed else p[min(max(i,0),len(p)-1)]
    for j in range(len(p) if closed else len(p)-1):
        a,b,c,d=[get(j+i) for i in (-1,0,1,2)]
        u=plus(b,dxy(a,c),s/6)
        z=plus(c,dxy(d,b),s/6)
        shape.cubicTo(*u,*z,*c)
    if closed:shape.close()
    return shape
def organic(p,f=W,k=K,w=1.85,s=.86):
    return shape(polyarc(p,s),f,k,w)
def feather(p,w=1.5,k=K,s=.77):
    return shape(polyarc(p,s,False),None,k,w)
@contextmanager
def clip(p):
    v.c.save()
    v.c.clipPath(path(p) if isinstance(p,str) else p,doAntiAlias=True)
    yield
    v.c.restore()
def nib(x,y,a,l,w,num,sep=2.7,c=K,seed=11):
    """A tapered bank of slightly fanned hatching."""
    g=rnd(seed)
    with at(x,y,1,a):
        for i in range(num):
            b=i/max(num-1,1)
            t=g.uniform(.68,1.18)
            qink((l*g.uniform(-.13,.05),i*sep),(.31*l,(i+g.uniform(-.5,1))*sep),(l*t*(1-b*.34),i*sep+b*l*.13),w*g.uniform(.52,1.28),c)
def fleck(x,y,width=22,height=8,n=8,angle=-28,seed=1,c=K):
    R=rnd(seed)
    with at(x,y,1,angle):
        for i in range(n):
            a=R.uniform(-width,width)
            b=R.uniform(-height,height)
            blade((a,b),(a+width*R.uniform(.08,.71),b+R.uniform(-2,2)),R.uniform(.5,2.3),c)
def zig(a,b,width,seed,n=12):
    g=rnd(seed)
    return [a]+[shift(L(a,b,i/n),g.uniform(-width,width),g.uniform(-width,width)) for i in range(1,n)]+[b]

@contextmanager
def project(points,src=((0,0),(1,0),(1,1),(0,1))):
    """Map a cel to a moving perspective plane."""
    m=sk.Matrix()
    v.c.save()
    if m.setPolyToPoly(src,points):v.c.concat(m)
    yield
    v.c.restore()

@contextmanager
def cone(a,b,wa=1.,wb=1.,h=100,length=100):
    """Align an anatomical segment in perspective; 0 and length are bone ends."""
    direction=ang(a,b)
    if abs(wa-wb)<.035 or abs(wa)<.001:
        with local(a,b,length,wa):yield
        return
    if abs(wa/wb)>2.19: wa=wb*2.19
    if abs(wb/wa)>2.19: wa=wb/2.19
    dy=perp(unit(a,b))
    source=[(0,-h),(length,-h),(length,h),(0,h)]
    dst=[plus(a,dy,-wa*h),plus(b,dy,-wb*h),plus(b,dy,wb*h),plus(a,dy,wa*h)]
    with project(dst,source):yield

def cubic(a,b,c,d,n=21):return [bez(a,b,c,d,i/(n-1)) for i in range(n)]
def cubicink(a,b,c,d,w=1.8,k=K):brush(cubic(a,b,c,d),w,k)
def inkdot(x,y,sz=1,c=K):
    poly([(x-1.13*sz,y+.2*sz),(x-.23*sz,y-1.38*sz),(x+1.23*sz,y+.24*sz),(x+.19*sz,y+1.37*sz)],c,None)
def raw(p,t):
    i=clamp(int(t),0,len(p)-2)
    return L(p[i],p[i+1],sat(t-i))
def propel(t,a=.5):return sat(t)**a
def punch(t):return 1-(1-sat(t))**4
def curl(t):return sat(t)*sat(t)*(2.66-1.66*sat(t))
def bell(t):return sin(pi*sat(t))
def interpolate(a,b,u):
    if type(a) in (int,float):return mix(a,b,u)
    return tuple(interpolate(x,y,u) for x,y in zip(a,b))
def key(x,*poses,ease=sm):
    if x<=poses[0][0]:return poses[0][1]
    for (a,va),(b,vb) in zip(poses,poses[1:]):
        if x<=b:return interpolate(va,vb,ease((x-a)/(b-a)))
    return poses[-1][1]
def fillet(a,b,r,flip=1):
    """Elbow/knee position at a given bent distance from the chord midpoint."""
    return plus(L(a,b,.5),perp(unit(a,b)),flip*r)
def ik(a,b,r1,r2,side=1):
    d=max(.01,dist(a,b))
    if d>=r1+r2:return L(a,b,r1/(r1+r2))
    h=clamp((r1*r1-r2*r2+d*d)/(2*d),-r1,r1)
    return plus(L(a,b,h/d),perp(unit(a,b)),side*sqrt(max(0,r1*r1-h*h)))
def cels(fn,*args,hi=.65,bounds=(-156,-154,312,318)):
    cached(fn,bounds,hi,*args)


def recorded(fn):
    """Cache Skia drawing commands, not bitmap puppets. Preserves sharp closeups."""
    @lru_cache(48)
    def record(a):
        parent=v.c
        rec=sk.PictureRecorder()
        v.c=rec.beginRecording(sk.Rect.MakeLTRB(-1024,-1024,1024,1024))
        try:fn(*a)
        finally:v.c=parent
        return rec.finishRecordingAsPicture()
    @wraps(fn)
    def replay(*a):
        v.c.drawPicture(record(a))
    return replay

