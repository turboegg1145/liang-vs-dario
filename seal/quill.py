"""Contour strokes on the painted object. Anchor every knot in its own coordinates."""
from ink import *

# One loaded stroke with a split tip, a thin overshoot, and occasional dry gaps.
def cut(a,b,width,g,ink=K,lean=1,extra=True):
    l=dist(a,b)
    if l<2:return
    n=perp(unit(a,b))
    amp=min(l*.037,1.7*width)*lean
    dx=g.uniform(-1.1,1.05)*amp
    def spot(u,k=0.):
        return plus(L(a,b,u),n,k*width+dx*4*u*(1-u))
    v0=g.uniform(.19,.47);v1=g.uniform(.64,.89)
    p,q=spot(v0),spot(v1)
    poly([a,spot(v0,-.54),spot(v1,-.31),spot(1.046),spot(v1,.45),
          spot(v1-.057,.04),spot(v0,.66),spot(.1,.24)],ink,None)
    if extra:
        blade(spot(-.048,-.29),spot(v0+.19,-.99),max(.61,width*.273),ink)
        if g.random()>.54:blade(spot(.47,.76),spot(1.09,.34),max(.71,width*.25),ink)

def burr(x,y,dx,dy,count,g,w=2.2,ink=K,spacing=3.1):
    # A single burst of converging hatching, variable stroke lengths.
    n=perp(unit((0,0),(dx,dy)))
    for k in range(count):
        p=plus((x,y),n,spacing*k)
        a,b=g.uniform(-.24,.14),g.uniform(.36,1.38)
        blade(shift(p,a*dx,a*dy),shift(p,b*dx+k*.6,b*dy),g.uniform(.53,1.39)*w,ink)

def stones(g,x,y,rx,ry,n,c=K):
    for j in range(n):
        a=x+rx*g.uniform(-1,1);b=y+ry*g.uniform(-1,1);s=g.uniform(.42,1.84)
        poly([(a-3*s,b),(a+s,b-1.67*s),(a+5*s,b-s),(a+2*s,b+1.66*s)],c,None)

