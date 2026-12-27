"""The fall is a chain of throws joined by the two-handed lock."""
from arena import *
from stone import planview
def air(b):
    u=b-114.5
    h=uat(u,0,3.14)
    skyfield(.3*u,.18,-17+31*h)
    v.sun=(638,331,175)
    z=.79+.23*B(h,0,1)
    spin=39*sin(u*1.76)
    p=(623,382)
    with at(*p,z,spin):
        # Heels pass on either side. The second contact closes the gap.
        q=key(u,(0,JUMP),(.43,BLOCK),(.94,BACK),(1.41,KICK),(1.98,BLOCK),(2.71,BEND),(3,JUMP))
        zq=key(u,(0,KICK),(.56,KICK),(1.19,FOLD),(1.81,WAIT),(2.3,STRETCH),(3,BACK))
        x=187+42*B(u,1.45,2.44)
        a=Actor(0,-x,55+68*cos(u*2),q,1,1,-22+23*h,True,level=2,stage=1,turn=2,wind=(-309,61),frontleg=0,legs=(1.24,1),gear=('open','fist'))
        d=Actor(1,187,-63+86*sin(u*2),zq,1,-1,36-76*h,True,turn=2,wind=(-215,-139),level=2,arms=(1,1.24),frontleg=0,gear=('claw','fist'))
        l0=L(a.head(),a.wrist(),.83)
        l1=shift(d.ribs(),-41,-37)
        if u<1.02:
            d.plant(0,L(d.foot(),l0,B(u,-.29,.97)),1,9)
        if .92<u<1.95:
            a.plant(0,L(a.foot(),l1,B(u,.93,1.92)),1,-18)
        pt=(6,5-78*S(u,2.19,3.04))
        if u>1.71:
            a.lock(1,L(a.wrist(),(-49,3),S(u,1.83,2.25)),1)
            d.lock(1,L(d.wrist(),(50,8),S(u,1.8,2.27)),1)
            a.lock(0,L(a.wrist(0),shift(pt,19,22),S(u,2.02,2.74)),1)
        d.draw();a.draw()
        swing((5,8),303,211,-97,uat(u,.43,1.66),18,.97,-43)
    for j,(t,local0) in enumerate([(.32,l0),(1.37,l1),(2.27,(0,5))]):
        pos=add(p,rot((local0[0]*z,local0[1]*z),spin))
        buckle(pos,u-t,.98,158-j*69,634+j,.72)
    leaves(v.t,44,-245)
    v.blur+=.122*S(u,2.72,3.22)
def take(b):
    u=b-117.62
    # Dario's chain is wound around the resisting sleeve. The lighter
    # hand turns it over and pulls on the slack just behind his elbow.
    abstract((618,376),145,False,1.25,127)
    s=S(u,.19,1.42)
    p=(734-336*s,313+153*s)
    roll=-12+32*s
    with at(*p,1,roll):
        limb(((1301,-312),(635,-127),(31,3)),1,4.52,0,'fist',(1.17,1.28,1.15),-1,172)
        chainlink((476,-218),(92,39),24,12+123*(1-s),1)
        limb(((-820,782),(-414,332),(-72,149)),0,3.65,1,'claw',(1.42,1.18,1.29),1,-42)
        for i in range(2):
            x=i*133-101*s
            chainlink((x-163,103),(x+96,-151),21,61,1,9)
    chainlink(shift(p,49,-22),(1424,-139),17,351*(1-s),1,28)
    jerk(u,.78,p,.86,159)
    glare(p[0]+24,p[1]+21,S(u,.05,.81),1.3,-11)
    v.drag=(-24*B(u,.53,1.65),9*B(u,.67,1.55))
    dashlines(-24,62,.73)
def wheel(b):
    t=b-119.33
    u=uat(t,0,3.05)
    z=.94-.3*B(u,0,.87)
    p=(592+84*u,301+65*u)
    planview((-122,-106),-12+17*u,.61+.19*u,(591,352),.22)
    a0=99-299*u-68*u*u
    g0=pol(*p,241*z,radians(a0+180))
    h0=pol(*p,284*z,radians(a0))
    a=Actor(0,*g0,between(t,0,2.82,BACK,STRETCH),z,1,a0+20,True,turn=2,stage=1,level=2,gear=('claw','fist'),wind=(-318,12))
    d=Actor(1,*h0,between(t,0,2.34,HOOK,ROCK),z,-1,a0+11,True,turn=1,level=2,wind=(-141,-252),shout=.75,gear=('open','fist'))
    ww=S(u,.67,1)
    a.lock(1,L(p,a.wrist(),ww),1)
    d.lock(1,L(p,d.wrist(),ww),1)
    chainlink(a.wrist(),d.wrist(),11,121*ww,1)
    swing(p,297*z,125,-453,uat(u,-.2,1.17),42,.86,7)
    d.draw();a.draw()
    leaves(v.t,37,-143,152)
    v.fury=.49;v.center=p
    if t>1.79:
        jerk(t,1.91,p,1.01,73)
        v.blur+=.174*S(u,.77,.99)
        v.drag=(0,18*S(u,.74,1))
    wipe(uat(u,.81,1.21),88,W)
def first_drop(b):
    u=b-122.31
    p=(656,573)
    if .21<u<.33:
        flarepaint(p,83,770)
        return
    st=Stage(-60,1.19-.51*B(u,-.24,2.7),572,280,-23+33*S(u,0,2.96),3,.27)
    with st.flat():
        if u>.14:
            crater((-23,-7),388*punch((u-.11)/1.26),.38,64)
            rent((-79,1),660,594)
    d=Actor(1,*st.pt(5,-79-740*(1-sat((u+.1)/.42)**2)-138*B(u,.33,1.26)),key(u,(0,FLUNG),(.48,FOLD),(.91,ROCK),(1.6,DOWN),(2.5,KNEEL)),st.z,-1,39*(1-S(u,.15,1.32)),True,turn=1,level=2,wind=(-384,-158),blink=1-S(u,.49,1.53),gear=('claw','open'))
    d.draw()
    chips(p,u-.21,1.43,765,64)
    ripples(p,u-.23,1.27)
    jerk(u,.24,p,1.27,91,1.04)
    if u>1.61:
        v.center=d.head()
        v.etch+=.46*S(u,1.57,2.6)
        v.blur=.08*S(u,1.78,2.59)
        for j in range(5):
            q=shift(d.head(),-71+31*j,31)
            rag(q,shift(q,313,134),shift(q,324,-166),shift(q,772,231*sin(6*u+j)),12+j,38+j,u,False)
    leaves(v.t,34,417)
def incoming(b):
    u=b-124.72
    z=1.84+1.41*punch(u/2.55)
    p=(722-191*S(u,0,1.86),348-61*u)
    sky_shot(1,u*.41,-9,.43)
    bust(1,*p,z,19-41*S(u,.36,1.82),1,2,wind=(-183,133),anger=1-S(u,.36,1.14),lid=B(u,.29,.83),smirk=S(u,.72,1.4),look=4+4*S(u,.23,.86),broken=1)
    eye=shift(p,-63,23)
    glare(*eye,S(u,.68,1.41),1.38,-15)
    leaves(v.t,21,-311,131)
    # The mantle cuts across the opening as the smile appears.
    k=S(u,1.18,2.1)
    if k:
        with at(0,773-473*k):
            for j in range(8):
                rag((1451,122+j*51),(863,-201+31*j),(326,11+j*49),(-312,-141+64*j),98-j*5,411+j,u,False)
        v.drag=(-31*k,11*k)
def plummet(b):
    u=b-126.57
    k=uat(u,0,2.43)
    if k<.49:sky_shot(0,u,-21,.16)
    else:sky_shot(0,u,-21+57*S(k,.49,.98),.16)
    v.sun=(571,192,187)
    z=.58+.93*k+1.19*k**4
    q=between(k,.18,1,AXE,SLAM)
    pp=(561-266*k,458-36*k+74*cos(3*k))
    a=Actor(0,*pp,q,z,1,7+13*k,True,turn=1,level=2,stage=1,arms=(1.16,(1.21,1.26,1.63)),gear=('guard','front'),rage=.96,shout=.53,wind=(-244,-192))
    p=(527+212*k,-1+341*k+174*k**3)
    a.lock(1,p,-1)
    a.lock(0,shift(p,-62*z,-33*z),-1)
    for j in range(3):
        pt=a.head()
        rag(shift(pt,-13*j,-22),shift(pt,-115,-71-j*37),shift(pt,-214,-221-41*j),shift(pt,-621,-411-71*j),17-j*3,321+j,u,1)
    a.draw()
    racing(p,174,K,1.03,1.34)
    v.center=p
    v.blur=.037+.113*k*k
    if k>.84:v.drag=(6,31*S(k,.84,1))
    leaves(v.t,36,-331)
def falling(b):
    if b<117.62:air(b)
    elif b<119.33:take(b)
    elif b<122.31:wheel(b)
    elif b<124.72:first_drop(b)
    elif b<126.57:incoming(b)
    else:plummet(b)

