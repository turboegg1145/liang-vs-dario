"""Bent ink, scraps pulled into the slipstream, and details in the bruised cels."""
from ink import *
def rag(a,b,c,d,width,seed=0,t=0,light=True,f=None,k=None,st=1):
    """Windblown torn streamers. Folds travel from the fixed point out to the tip."""
    g=rnd(seed*9277+171)
    if f==None:f=W if light else K
    if k==None:k=K if light else W
    n=32
    tw=g.uniform(-.37,.43)
    freq=g.uniform(1.6,2.57)
    dx=dist(a,d)
    def pos(s):
        p=bez(a,b,c,d,s)
        norm=perp(unit(bez(a,b,c,d,s-.03),bez(a,b,c,d,s+.03)))
        h=(sin(tau*(freq*s+tw-t))*.47+sin(tau*(s*4.3+tw*.3-t*.71))*.23)*width
        return plus(p,norm,h*min(1,s*3.8))
    left=[];right=[];mid=[]
    for i in range(n+1):
        u=i/n
        p=pos(u)
        normal=perp(unit(pos(u-.035),pos(u+.035)))
        frac=g.uniform(.76,1.33)*width*max(0,1-u)**.74*(1+.33*sin(16*u-t*6))
        left.append(plus(p,normal,-frac*(1+g.uniform(-.21,.3))))
        right.append(plus(p,normal,frac*g.uniform(.65,1.16)))
        mid.append(p)
    shape(polyarc(left+right[::-1],.85),f,K,st*1.7)
    shadow=G if light else D
    organic(right+mid[::-1],shadow,None,0,.81)
    brush(left[4:26],2.4*st,K)
    brush([L(i,j,.25) for i,j in zip(left[5:18],mid[5:18])],1.51*st,k)
    brush([L(i,j,.32) for i,j in zip(right[3:25],mid[3:25])],1.5*st,k)
    brush(right[19:],1.52*st,K)
    if width>8:
        blade(left[7],mid[10],1.54*st,k)
        blade(right[16],mid[19],1.31*st,k)
        for i in (10,22):
            x,y=L(mid[i],right[i],.42)
            E(x,y,width*.19,width*.103,k)
    return mid
def scrap(x,y,s=1,r=0,f=K):
    with at(x,y,s,r):
        P("M-19 -1 Q-8 -7 2 -7 L-3 -4 Q4 -7 14 -5 Q26 -3 33 -12 L30 -6 33 -5 23 1 26 -2 18 2 Q8 6 1 3 L-1 7 -5 3 -13 6 -11 2Z",f,K,1.61)
        blade((-10,0),(16,-4),1.49,K if f==W else H)
def curling(x,y,w=150,h=42,angle=0,seed=0,t=0,light=True):
    # Thin split ribbons with a torn calligraphic tip
    with at(x,y,w/160,angle,h/50):
        rag((0,0),(43,-15),(80,32),(174,17),12,seed,t,light,st=1.95)
        rag((2,12),(73,13),(49,45),(132,48),5,seed+1,t,light,st=1.46)
        scrap(148,37,.74,-14+sin(t)*22,W if light else K)
        blade((85,12),(155,15),2.6,K if light else H)
def tendon(x,y,scale=1,r=0,flip=1):
    with at(x,y,scale,r,flip*scale):
        F("M-69 28 Q-54 12 -38 14 L-29 10 -31 15 -17 10 -7 10 4 -1 17 -3 42 -20 54 -18 78 -35 56 -14 50 -12 44 -14 34 -5 19 -1 11 5 6 5 3 15 -9 23 -18 36 -14 21 0 6 -6 16 -22 13 -34 21 -52 20Z",H)
        brush([(-61,22),(-53,17),(-32,16),(-26,11),(-17,9),(-8,12),(7,-3),(20,-5),(31,-11)],2.41)
        brush([(13,3),(17,-1),(27,-3),(43,-16),(51,-15),(63,-21),(81,-40)],1.72)
        feather([(-13,32),(-11,22),(4,12),(4,7),(11,3)],1.54)
        brush([(8,-1),(10,-15),(17,-28),(29,-36)],1.4)
        brush([(3,6),(-3,14),(-16,24),(-17,34)],1.04)
        blade((-14,10),(-31,18),2.27)
        blade((45,-17),(55,-17),2)
        I("M-9 13 L-17 12 -23 14 M2 -1 L9 -11 7 -19 M-30 9 L-41 8 -48 10 M12 -19 L16 -22 M39 -18 L53 -23",.95)
        nib(23,-3,-12,10,1.03,4,1.89)
        nib(-45,17,24,9,.9,4,1.82)

