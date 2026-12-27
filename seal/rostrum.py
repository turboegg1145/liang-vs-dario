"""A damped 2D camera path over one cel, measured in 1280 x 720 layout units."""
from math import sin, pi, hypot
from beats import HOLD, RELEASE

# Amplitude is adjustable independently of the ink, lens and subtitles.
STRENGTH = 1.0
OVERSCAN = 1 + .0089 * STRENGTH

def offset(i):
    """A pair of loose, settling swings. The return stroke lags on the y axis."""
    if not HOLD <= i < RELEASE:
        return (0., 0.)
    u = (i-HOLD) / (RELEASE-HOLD-1)
    envelope = STRENGTH * (1. - .67*u) * (1. - u**5)
    phase = 2*pi*(2.23*u + .23*u*(1-u))
    return (
        envelope * (3.92*sin(phase) + .23*sin(1.78*phase)),
        envelope * (-2.21*sin(phase*1.116 + .53) + .77*sin(.73*phase + .91)),
    )

if __name__ == '__main__':
    path = [tuple(v*1.5 for v in offset(i)) for i in range(HOLD,RELEASE)]
    d = [(a-x,b-y) for (a,b),(x,y) in zip(path[1:], path)]
    a = [(a-x,b-y) for (a,b),(x,y) in zip(d[1:], d)]
    print('1080p',[(min(k),max(k)) for k in zip(*path)])
    print('Max step',max(hypot(*k) for k in d),'max acceleration', max(hypot(*k) for k in a))
    print([tuple(round(v,2) for v in k) for k in path[::5]])
