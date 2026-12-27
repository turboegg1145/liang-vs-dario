"""Film grammar shared by the individual fights. Time measured in beats."""
from court import *
from figures import *
from action import *
from quill import cut,burr,stones
from icon import icon,hushhand
from grips import clench,punch_side,openhand,digit

def uat(b,a,z):return sat((b-a)/(z-a))
def between(b,a,z,q,r,ease=sm):
    return interpolate(q,r,ease(uat(b,a,z)))

def stamp_num(b):return sum(b>=j for j in STAMPS)
def jerk(b,at,p=(640,360),power=1,angle=4,duration=.69):
    t=b-at
    if -.16<t<0:
        v.center=p
        v.blur+=power*.044*B(t,-.16,0)
    if t<0 or t>duration:return
    z=1-t/duration
    hit(t,power,angle,max(4,round(duration*11)))
    pop(t,p,power*.73,duration)
    v.etch+=.24*power*z
    v.fury+=.76*power*z
def tears(x,y,r=100,tilt=0,n=60,seed=139,c=K,distort=1):
    g=rnd(seed)
    with at(x,y,r/100,tilt):
        for i in range(n):
            a=g.uniform(-1,1)
            b=g.uniform(.6,2.8)
            u=g.uniform(-.12,.42)
            p=(u*154,a*24)
            q=(170*b,a*62*b*distort+85*g.uniform(-1,1))
            w=g.uniform(1,6)
            cut(p,q,w,g,c,2,False)
            if i%3==0:stones(g,*q,64,23,6,c)

def bleed(p,u,s=1,angle=0,c=K,seed=3,count=51):
    if not 0<=u<2.6:return
    g=rnd(seed)
    with at(*p,s,angle):
        for i in range(count):
            a=g.gauss(0,.43)
            r=g.uniform(140,1410)
            t=u*g.uniform(.73,1.17)
            dy=g.uniform(-75,62)
            def ball(t):return pol(0,dy+153*t*t,r*t,a)
            k=g.uniform(.97,7.8)*(1-u/2.6)
            q=ball(t)
            brush([ball(max(0,t-z)) for z in (.21,.11,.047,.017,0)],k,c)
            inkdot(*q,.67*k,c)
            if i%4==0:
                for j in range(4):
                    px=shift(q,g.uniform(-22,17),g.uniform(-13,18))
                    inkdot(*px,k*g.uniform(.14,.51),c)
def buckle(p,u,power=1,angle=0,seed=2,ink=0,hard=0,spall=False):
    # First cel is a compressed white cut; after it, only the raking streaks remain.
    if not -.15<u<1.8:return
    jerk(u,0,p,power,angle)
    if u<0:return
    if u<.48:
        strike(p,u/.48,143*power,angle,W,seed)
        if hard:racing(p,int(107*hard),K,.81,1.31,keyfr=seed+int(u*12))
    if u<.74:arcshock(p,u/.74,343*power,angle+77,.61,W,.73*power,seed)
    if ink:bleed(p,u,ink,angle,K,seed,38)
    if spall:shower(p,u*PERIOD,power,40,power*1.6,seed,angle,98,1130,3)
    if hard and u<.142:
        if u<.072:v.flatten=.96;v.negative=.78
        else:v.negative=.28
        v.flash=.044
def dashlines(ang0=0,n=92,size=1,colr=K,side=0,h=495):
    score(640+side,360,h,ang0,n,size,colr,113)
def skyfield(t=0,contrast=0,tilt=0):
    v.mode=0;v.sky=683*t;v.h=891
    v.sun=(937+144*sin(.34*t),218+91*sin(.44*t),103)
    v.night=contrast;v.tilt+=tilt
def abstract(p=(640,333),seed=1,negative=False,d=.9,n=176,angle=0):
    v.mode=3 if negative else 2
    c=W if negative else K
    g=rnd(seed)
    if n:racing(p,n,c,d,1.24,(1,.83),seed)
    for i in range(9):
        a=g.uniform(-3.15,3.15)
        z=g.uniform(.54,1.21)
        pt=pol(*p,z*800,a)
        with at(*pt,1,degrees(a)+180+angle):
            burr(0,0,g.uniform(63,241),31,6,g,3.6,c)
    v.fury=.56
def swing(p,r,a0,a1,u,w=32,sy=.65,tilt=0,seed=41):
    if not 0<u<1:return
    g=rnd(seed)
    with at(*p,1,tilt,sy):
        for i in range(14):
            rad=r+g.uniform(-.23,.25)*w*4
            a= mix(a0,a1,1-(1-u)**2)
            start=mix(a0,a1,u**2)
            l=arcpts(0,0,rad,radians(start+g.uniform(-19,17)),radians(a+g.uniform(-7,16)),25)
            brush(l,g.uniform(2,6) if i else w*1.5,K if i%3==0 else W)
            if i==0:brush(l,w,W)
def chips(p,u,s=1,seed=1,n=43):
    if not 0<=u<3.36:return
    shower(p,u*PERIOD,s,n,1.57*s,seed,-93,92,1370,0)
    if u<2:steam(p,u*PERIOD,s*.73,36,seed,7,123)
def ripples(p,u,s=1):
    if not 0<=u<2.07:return
    arcshock(p,u/2,662*s,0,.209,W,1.67,33)
    if u<1:arcshock(p,u,722*s,0,.18,K,1.23,338)
def rings(x,y,r,t,n=4,seed=0,c=K):
    g=rnd(seed)
    with at(x,y,1,27*t):
        for j in range(n):
            a=g.random()*tau
            k=r*(1+g.uniform(-.17,.19))
            pts=arcpts(0,0,k,a,a+g.uniform(.8,4.9),45)
            brush(pts,g.uniform(1,19),c)
            brush([L((0,0),q,1.02) for q in pts],1.6,c)

def imprint(p,z,t,slant=0,n=1):
    # Flypast of the struck page, registered to its pivot.
    s=z*(.39+.61*punch(t/.24))
    with at(*p,s,slant, s*(1-.76*sm(t/2))):
        rect(-159,-187,167,195,W,K,3.41)
        for i in range(n):
            a=(i-.5*(n-1))*.43
            mark(104*sin(a),126*cos(a)-131,.52+.49*(i==n-1),degrees(a),.38)
def sky_shot(d,t,ang0=0,hot=0):
    skyfield(t*.16,hot)
    v.tilt+=ang0
    v.sky=120 if d else 840
    v.sun=(340 if d else 957,213,102)
    v.focus=.23
def wipe(u,r=-21,c=K,width=192):
    if not 0<u<1:return
    g=rnd(215)
    with at(mix(-667,2040,u),360,1,r):
        rect(-width,-970,width,970,c)
        for m in (-1,1):
            for j in range(31):
                y=g.uniform(-630,797)
                blade((width*m*.95,y),(m*(width+g.uniform(0,193)),y+g.uniform(-580,360)),g.uniform(6,48),c)
def blacksun(x,y,r,t):
    E(x,y,r*1.05,r*1.05,W)
    E(x,y,r,r,K)
    ring(x,y,r*.84,r*.84,D,7)
    rings(x,y,r,t,7,2,K)
    with at(x,y,.0095*r,-t*23):halo(0,0,92,t,0,K,1)
def near_desk(b,event,level=1,angle=-6,side=1,lunge=1):
    u=b-event
    z=1+.22*S(u,-1.3,.15)+.22*S(u,.2,1.8)
    y=511+49*S(u,-2,0)-115*S(u,.2,1.5)
    court(0,z*2.07,720,291,3,level//2,.12*level)
    x=624+48*side*S(u,-1.8,0)
    desk(x,y,1.73*z,level>=2 or u>=0)
    p=(x,y-5)
    v.dark=.25
    t=S(u,-.58,.025)
    k=(1-t)*(340-67*u)*lunge
    a=angle*(1-t)+side*1.4*B(u,.04,.72)
    ss=2.05*z
    # Turn the engraved underside away from the lens before touching the paper.
    from signet import block
    bank=S(u,-.56,-.074)
    elevation=mix(-38,7,bank)
    yaw=side*(7+11*(1-bank))
    sweep=B(u,-.65,-.054)
    r=(x+k*.32*side-68*side*sweep,y-k-12*ss)
    with at(*r,ss,a):
        g=(11,-94*cos(radians(elevation)))
        with cone((side*(172+53*bank),-213-74*(1-bank)),g,1.84,1.49):
            gauntlet()
        block(elevation,yaw,level>=4,True)
    if u>=0:
        if u<1.35:
            for j in [-1,1]:
                with at(*p,j,0,1):
                    bleed((0,0),u,1.44,-13,K,421+j,78)
        with at(*p,1,0,.26):rent((0,0),416*punch(u/.68),784,15,aspect=.72)
        ripples(p,u)
        jerk(u,0,p,1.16+level*.093,90,.83)
        if u<.17:
            v.flatten=.36
            flares(p,450,47,W,12,.43,0,32)
    elif u>-.53:v.drag=(-4*side,12*B(u,-.53,.02))
    if u<-.05:score(x,360,693,85,65,1.25,K,167,23+int(15*u))
    leaves(v.t,16,147,500)
    return p

class Stage:
    """A shot in the plane z=0. Camera dolly and boom set the single pixel scale."""
    def __init__(self,track=0,z=1,f=619,h=385,bank=0,damage=0,night=0,roof=False,air=0,broken=(),drop=0,close=0):
        self.x=track;self.z=z;self.f=f
        self.cam=court(track,z,f,h,0,damage,night,roof,air,close)
        v.tilt+=bank
        if roof:ridge(track,z,f,broken,drop)
    def pt(self,x,y=0):
        return (640+(x-self.x)*self.z,self.f+self.z*y)
    def guy(self,d,x,q,s=1,y=0,r=0,shade=1,flip=None,**kw):
        aa=Actor(d,*self.pt(x,y),q,self.z*s,flip,r,**kw)
        if shade:
            floor_shadow(*self.pt(x),s*self.z,150*shade,18*shade,shade)
        return aa
    def flat(self):
        return at(640-self.x*self.z,self.f,self.z)
def foreplane(w=1):
    leaves(v.t,11,-310,8244,1)
def contact(a,i,p,fist=1,bend=1,aim=None):
    start=a.point(a.q[2+i][0])
    if aim==None:aim=unit(start,p)
    a.lock(i,plus(p,aim,-fist*63*a.s),bend)
    return a
def glare(x,y,u,size=1,slope=0,c=W):
    if not 0<u<1:return
    w=sin(pi*u)*size
    with at(x,y,w,slope,w):
        for j in [-1,1]:
            blade((0,0),(251*j,0),4,c)
            blade((0,0),(0,21*j),4,c)
        E(0,0,5,5,c)

def snap(q,alpha=1):
    x=frame(v.t)
    return alpha*(1-abs(q-(x%2))*.009)

def flarepaint(p,theta,seed=13,stamp=False):
    """Two-tone offset-litho rupture for rare impact drawings."""
    x,y=p
    seed+=int(v.t*22)%3
    v.mode=3;v.fury=1.15;v.etch=1.62
    g=rnd(seed)
    rect(-5,-5,1295,725,K)
    for j in range(34):
        a=tau*g.random()
        w=g.uniform(3,28) if j%4 else 57
        r=g.uniform(432,1061)
        end=pol(*p,r,a)
        start=pol(*p,g.uniform(0,104),a)
        cut(start,end,w,g,W,4)
        for k in range(2):blade(shift(end,k*7,6),shift(start,-6,k*3),w*.17,W)
    with at(*p,1,theta):
        for j in [-1,1]:
            with at(0,0,j,0,1):
                tears(0,0,163,0,67,seed*j,W,.69)
    rings(x,y,187,v.t,11,seed,W)
    if stamp:mark(x,y,2.19,theta,.7,K)

