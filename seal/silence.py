"""Payoff. The outside hand is the same drawing as at the microphones."""
from arena import *
from signet import block
from beats import FIFTH,HALO
from investiture import impression
from congregation import congregation, YIELD, shroud

def familiar(u):
    t=S(u,.14,1.23)
    v.mode=3
    y=266-18*t
    x=618+29*t
    z=1.86+.64*t
    for m in (-1,1):
        with at(x,y,m,0,1):
            for i in range(7):
                a=(60,39*i)
                rag(a,(283,-204+i*27),(479,68*i-135),(913,-237+122*i+25*sin(u*5.8+i)),18+9*sin(i*3),103+i,u,i%3==1)
    E(x,y,316+35*t,316+35*t,BONE,K,5)
    ring(x,y,324+35*t,324+35*t,W,3)
    bust(0,x,y,z,-4+6*t,0,4,look=-7+8*S(u,.32,1.06),anger=.21,lid=.31*(1-t),smirk=.32+.15*t,clothes=2,arm=True,beast=.59,shine=.39*(1-t))
    # The index approaches his lips at the same register as in the opening.
    with at(x+7,y+103+117*(1-t),3.06+.31*t,-17+17*t):
        with at(-215,-134):hushhand()
    glare(x-92,y-22,uat(u,.57,1.54),.8,-11)
    v.center=(x,y);v.etch=1.18;v.fury=.29
    if u>1.49:
        v.blur=.083*S(u,1.47,1.97)
        v.drag=(5,19*S(u,1.58,2.1))
def strain(f):
    # Back along the taut links, to the eye behind the cracked lens.
    t=uat(f,3339,3352)
    sky_shot(1,.71,-4,.13)
    k=S(t,.01,.86)
    x=813-121*k;y=302+64*k
    z=2.35+1.84*k
    bust(1,x,y,z,16-3*k,1,3,look=17,anger=.93,lid=.07,shout=.32+.46*k,
        smirk=-1.94,broken=1,arm=False,wind=(-337,24),bite=.92)
    chainlink((-67,702),(1450,529-52*k),22,21*(1-k),1,local_space=True)
    for i in range(14):
        p=shift((x,y),154+16*i,11+42*sin(5*i))
        with at(*shift(p,k*(182+6*i),-125*k+338*k*k+95*sin(i*3)),1.88,47-39*k):
            P("M-2 -14 Q12 4 3 10 Q-5 12 -6 1Z",G,K,1.77)
            blade((-3,-4),(-1,5),2.21,W)
    v.center=(x-134,y-15)
    racing(v.center,95,K,1.16,.89)
    v.etch=1.34
    v.blur=.071*B(t,.45,1.23)
    v.fury=.81
    glare(x-112,y-42,t,.91,4)

def press(f):
    # The camera cuts away and back to the same grip. Force comes only after contact.
    k=S(f,3324,3338)
    reach=S(f,3324,3335)
    force=S(f,3356,FIFTH)
    dt=(f-FIFTH)/12.77
    st=Stage(0,3.14,1095,347,-6+6*reach,4,.75,close=True)
    x=659-13*k
    y=625+19*k
    resist=B(f,3335,3358)
    gap=(141+9*sin(f*.97)*resist)*(1-force)
    p=(x+3.6*sin(f*1.2)*resist,y-gap)
    z=2.08+.19*k
    desk(x,y+19,2.07,1)
    floor_shadow(x,y+6,z,88,6,.49+.44*force)
    with at(*p,z):
        chainlink((291,49+gap/z),(27,-98),6.75,18*(1-k),1,local_space=True)
        with cone((329,-159-48*force),(14,-101),2.24,1.65):gauntlet(1)
        block(5,7,True,True)
    touch=shift(p,-21*z,-123.3*z)
    tip=shift(touch,-274*(1-reach),-207*(1-reach))
    with at(*tip,-2.85,142+22*reach+8*force,2.85):
        with at(-215,-134):hushhand()
    v.center=touch
    if f<3336:leaves(v.t,6,-77,614)
    if f>=3335:
        glare(*touch,uat(f,3334,3340),.58,-21)
        for j in (-1,1):
            for i in range(3):
                a=shift(touch,j*(117+17*i),26*i-21)
                qink(a,shift(a,j*(21+7*i),14),shift(a,j*17,32),2.66,K)
    jerk(f/12.77,3335/12.77,touch,.53,63,.32)
    if f>3354:
        v.drag=(0,12*B(f,3355,3363))
        dashlines(89,67,.69)
    if dt>=0:
        v.center=p
        buckle(p,dt,1.03,80,463,.11,0)
        v.flatten=.54 if f==FIFTH else .14
        for m in [-1,1]:bleed(shift(p,162*m,0),.05+dt*2.4,1.9,90-84*m,K,523+m)

def collapse(f):
    # Broken chain recoils. His left knee drops before his knuckles reach the flagstones.
    fall=S(f,3364,3372)
    recoil=B(f,3372,3378)
    settle=S(f,3372,3380)
    dx=261+158*fall+31*recoil+24*settle
    q=key(f,(3364,HOOK),(3368,BREAK),(3372,KNEEL),(3376,interpolate(KNEEL,YIELD,.74)),(3380,YIELD))
    z=1.39+.24*fall
    st=Stage(201+120*fall,z,666-27*fall,368,-5+7*fall,4,.65,close=True)
    with st.flat():
        floor_shadow(dx,0,1,208,18,.87)
        if f>=3371:crater((489,2),154,.33,111)
        d=Actor(1,dx,0,q,level=3,turn=1,armover=False,broken=1,anger=.32,blink=settle,smile=-3.24,
                wind=None,shout=.7*(1-fall),gear=('open','open'),headsize=1.26,frontleg=0)
        w=key(f,(3364,(43,-245)),(3367,(153,-268)),(3370,(196,-161)),(3375,(181,-54)),(3380,(178,-57)))
        d.lock(0,w,1,elbow=L((156,-189),(221,-157),fall))
        d.plant(0,(118+165*fall,-26-26*B(f,3364,3372)),1)
        d.plant(1,(421+236*fall,-32),1,22)
        shroud(dx,0,1)
        d.draw()
        # Left side of the frame contains the unmoved impression. A fissure splits the altar.
        with at(0,-158,.62,0,.659):
            desk(0,0,1,1)
            seg(227,10,289,54,W,5)
            blade((290,54),(234,167),7,H)
        sealx=-14*B(f,3364,3371)
        with at(sealx,-168,.87):block(8,6,True)
        fly=S(f,3364,3370);drop=S(f,3368,3379)
        end1=(54+73*fly,-220+154*drop)
        end2=shift(end1,135*fly,-63*B(f,3364,3377)+37*drop)
        chainlink((261,-119),end1,6.11,11+13*drop,1,local_space=True)
        chainlink(end2,w,6.12,22*fly,1,local_space=True)
    if f<3371:
        buckle(st.pt(*end1),(f-3365)/12.77,.79,11,630,.31)
        chips(st.pt(*end2),(f-3365)/13,.66,44,14)
    p=st.pt(492,-8)
    if f>=3372:
        buckle(p,(f-3372)/12.77,1.04,-124,83,.42)
        chips(p,(f-3372)/11,.85,441,32)
        steam(p,(f-3372)/30,.78,-61,523,9)
    v.drag=(5*B(f,3364,3372),11*B(f,3364,3372))
    v.etch=1.21;v.fury+=.35

def silence(b):
    f=frame(v.t)
    if f<3324:familiar((f-3306)*1.93/18)
    elif 3339<=f<3352:strain(f)
    elif f<=FIFTH+1:press(f)
    elif f<3380:collapse(f)
    elif f<3394:impression(f)
    else:congregation(f)

