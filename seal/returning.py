"""Hard landing, the discarded seal, and the one task carried out perfectly."""
from arena import *
from retrieve import dogside,run_dog,headon,dogbody,canine_leg
from bench import victim
from deluge import tide

def rescue(b):
    u=b-236.62
    if u<2.19:
        j=1.08
        down=S(u,.04,.93)
        back=S(u,1.14,2.25)
        z=2.07+.11*down
        st=Stage(565+53*back,z,591,350,3-5*back,4,.47,close=1)
        x,y=st.pt(522)
        with st.flat():
            rent((458,0),143,21,8,aspect=.24)
            floor_shadow(520,4,1,85,11,.92-.62*back)
        steam((x,y),.49+.42*u,.65,-51,39,6)
        # The jaw closes over the upper lug, then lifts it.
        grab=S(u,.78,1.09)
        # The dog first steps over the cracked tile. Both front paws stay
        # planted as it raises its head, with the neck following the shoulder.
        with at(x,y,z):
            xx=188+388*(1-down)-7*back
            h=(xx,-129-27*back)
            floor_shadow(xx+36,0,1,126,13,.82)
            canine_leg(h,(xx-73+37*back,-13-27*B(u,.22,.98)),False,False)
            with at(*h,.97,-9+9*back):dogbody()
            canine_leg(shift(h,35,4),(xx+44,-12),False,True)
            with cone(shift(h,27,0),(121+370*(1-down)-50*back,-106-96*(1-down)-94*back),2.8,2.6):
                P("M-15 -21 L18 -27 31 -24 35 -29 65 -26 62 -30 88 -24 109 -16 105 23 80 26 83 30 60 23 48 29 51 24 26 26 30 23 6 22Z",G,K,1.23)
                F("M-6 -20 L61 -19 46 -16 85 -17 94 -5 48 4Z",H)
                nib(8,16,-9,11,1.04,5,2.1,ASH)
        if grab<.93:
            with at(x,y,z):seal(1)
        with at(x+817*(1-down)-104*back,y-207*(1-down)-205*back,z,6*(1-down)-7*back):
            dogside(u,grab,B(u,.92,1.27),-4+16*B(u,.06,.94)-11*back,.55+.45*back)
        if u>1.08:shower((x,y-8),.42*(u-1.08),.41,19,.51,119,-86,116,719,0)
        leaves(v.t,11,-41,4341)
        v.focus=.14
        v.center=(594,369)
        v.drag=(-11*B(u,.24,.86),6*B(u,.34,.81))
    elif u<4.52:
        k=u-2.19
        phase=.32+k*1.29
        x=544-369*phase
        st=Stage(x-138+k*118,1.42+.43*S(k,0,2.93),592,321,-9+4*k,4,.47)
        with st.flat():
            for j in range(-3,4):
                xx=385*j
                rent((xx,1),94+17*(j%3),57+j,8,aspect=.34)
            floor_shadow(x+76,1,1,196,19,.8)
            run_dog(x,0,1,phase)
        # Puffs remain fixed to their take-off points on the floor.
        for j in range(8):
            p0=.44+.5*j
            if p0>phase or p0<phase-1.36:continue
            p=st.pt(544-369*p0+76,-8)
            steam(p,(phase-p0)*.31,.41,84,j+45,5)
            shower(p,(phase-p0)*.36,.57,9,.73,52+j,-26,71,865)
        leaves(v.t,12,257,13)
        dashlines(-7,33,.63,W)
        v.center=(493,316);v.blur=.043*B(k,.16,2.45)
    else:
        k=u-4.52
        x=649-34*sin(k*2)
        y=321+32*sin(9*k)*(1-S(k,0,.98))-44*S(k,1.23,2.37)
        z=1.25+1.21*punch(k*.69)
        st=Stage(-749-80*k,z,873,277,-5,4,.48,close=1)
        leaves(v.t,19,104,41)
        with at(x,y,z,0):
            tilt=6*sin(k*5)*(1-S(k,.27,1.2))-8*S(k,.82,1.47)+16*S(k,1.68,2.64)
            headon(k,tilt,B(k,.62,.92))
        v.center=(636,y);v.blur=.025*(1-S(k,.12,.72))
        v.etch=.92
        # A little reflection in each eye, directed at the offscreen hand.
        for m in [-1,1]:
            p=add((x,y),rot((m*35*z,-3*z),tilt))
            glare(*p,uat(k,1.38+.18*m,2.27+.18*m),.33,-32)
def returning(b):
    if b>=236.62:rescue(b)
    else:precipice(b)


def undertow(u):
    k=punch((u-1.193)*.76)
    a=uat(u,.04,1.23)
    fall=-752*(1-a*a)
    st=Stage(-23+24*k,.734+.387*a-.378*k,525+68*a+fall*-.42,301,23-36*a,4,.68,air=min(340,-fall*.48))
    if a<1:tide(720+330*a,u*.54,8,0,-1)
    with st.flat():
        p=(30,-36)
        if k>0:
            crater((0,0),469*k,.33,411)
            rent(p,809*k,37,19,aspect=.41)
        # The rotation resolves into a throw over Liang's right shoulder.
        ang0=-187*(1-a)
        with at(0,fall-209,1,ang0):
            d=victim(between(a,.08,.95,ROCK,DOWN),222,19+58*a,1,11-29*(1-a),turn=2,gear=('claw','fist'))
            l=Actor(0,-278,21,between(a,0,.95,UP,SLAM),1.06,1,-6,True,level=4,turn=2,gear=('open','claw'),rage=1,wind=(-172,-134))
            c=(16,9+112*a)
            d.lock(1,(16,111*a),1)
            l.lock(1,shift(c,-48,-16),1)
            d.draw(shout=.84);l.draw(bite=.93)
            if a<.87:swing(c,489,-46,182,a,46,.88,43)
    p=st.pt(15,-71)
    if u<1.21:
        dashlines(84,94,.96,K)
        v.center=p;v.drag=(1,41*B(u,.38,1.224))
    else:
        t=u-1.218
        buckle(p,t,1.64,87,147,.82,1.03,True)
        for j in [-1,1]:
            shower(p,max(.0,t)*PERIOD,1.24,49,1.81,541+j,-93+53*j,74,1185,2)
            bleed(p,t,1.31,-86+83*j,K,413+j)
            steam(p,max(0,t)*PERIOD,1.3,j*663,71+j,13)
        if t<.65:racing(p,127,K,.78+t*.7)
    leaves(v.t,13,-248,922,1)
def recoil(u):
    # Front-on staccato left, duck and counter; the other hand holds the seal.
    z=1.16+.36*B(u,.29,1.91)
    aim=282+106*S(u,.05,.61)+91*S(u,1.44,2.07)
    st=Stage(27+55*S(u,1.6,2.4),z,232+aim*z,376,-13+29*S(u,.18,1.92),4,.53,close=True)
    left=key(u,(0,SLAM),(.36,BLOCK),(.76,STRETCH),(1.19,HOOK),(1.49,KNEEL),(1.94,UP),(2.91,WAIT))
    right=key(u,(0,FOLD),(.42,HOOK),(.73,BLOCK),(1.14,STRETCH),(1.42,HOOK),(1.79,HOOK),(2.057,ROCK),(2.56,BACK))
    j=S(u,1.798,2.26)
    with st.flat():
        a=Actor(0,-266,0,left,1.04,level=4,turn=1,wind=(-338,29),arms=(1.07,1.23),gear=('guard','fist'),armover=False,rage=.8,bite=.7)
        d=Actor(1,226+132*j,-141*j,right,1.01,r=15*j,level=3,turn=1,broken=True,wind=(-329,21),gear=('guard','fist'),armover=False,shout=.48+.43*j)
        # Hits are positioned by the opponent's moving head, not a fixed mark in space.
        ht=shift(d.head(),-39,37)
        mid=shift(a.head(),51,-16-86*B(u,1.21,1.81))
        i0=B(u,.19,1.18);i1=B(u,.86,1.68);i2=B(u,1.36,2.29)
        target=shift(ht,17,-42)
        a.lock(1,L(a.wrist(),shift(target,-80,-5),i0),1)
        d.lock(1,L(d.wrist(),shift(mid,58,-19),i1),1)
        if u>1.36:
            a.lock(1,L(a.wrist(),(84,-343-217*S(u,1.78,2.12)),i2),1)
        if u<.97:d.draw();a.draw()
        else:a.draw();d.draw()
    for t,c,pi0,seed in [(.67,target,2,645),(1.28,mid,179,317),(1.791,(97,-367),-64,211)]:
        p=st.pt(*c)
        buckle(p,u-t,1.08 if t<1.3 else 1.37,pi0,seed,1.18 if t>1.3 else .46,.92 if t>1.3 else 0)
    if u>1.3:
        swing(st.pt(-156,-134),356,41,-86,uat(u,1.27,2.57),31,.83,9)
    else:
        swing(st.pt(233,-184),466,18,-142,uat(u,.64,1.84),24,.39,1)
    leaves(v.t,28,189,54)
    v.fury+=.47;v.etch=1.29;v.blur*=.62
def refusal(u):
    t=S(u,.14,1.48)
    # His broken eyeglass, a short look from the seal to the other man.
    skyfield(.37,.76,-7)
    for m in [0,1]:
        with at(1134,343,1,-21+m*26):
            rag((0,-137),(-222,-415),(13,-562),(-1103,-218),47,519+m,u)
    x=784-129*t
    y=256+31*sin(3*u)
    bust(1,x,y,2.51-.57*t,18-27*S(u,-.1,1.27),1,3,look=-21+25*S(u,.38,1.24),anger=.97,lid=.29*B(u,.57,.94),shout=.59+.37*t,smirk=-1.39,broken=True,arm=False,body=-16)
    # Wrapped hand leading into the foreground.
    z=2.88-.46*t
    q=(312+87*t,683-146*t)
    r=-16+24*t
    wp=add(q,rot((0,-103*z),r))
    limb(((1075,553),(755,843),wp),1,3.91,1,'none',(1.17,1.12,.91),-1)
    hold_seal(*q,z,r,1)
    racing((594,269),121,K,1.59,.89)
    for j in range(6):
        a=(int(x+109+j*26),252+41*sin(j*16)+u*(23+6*j))
        with at(*a,1.72,11):
            P("M0 -15 Q14 1 5 9 Q-1 13 -5 6Z",H,K,1.87)
    v.center=(723,329)
    v.etch=1.51
    v.blur=.06*B(u,.68,1.49)
def discard(u):
    # The gauntlet lets go before the stone follows its own ballistic path.
    st=Stage(0,1.28,682,379,-5,4,.49,close=1)
    floor_shadow(317,700,1.4,193,18,.81)
    m=S(u,0,.73)
    q=between(m,0,1,ARMED,STRETCH)
    d=Actor(1,282,701,q,1.17,1,0,False,gear=('open','none' if u<.615 else 'open'),turn=2,broken=1,wind=(-338,58),level=3,shout=.74)
    aa=S(u,.04,.63)
    wr=(157+623*aa,339-107*aa-108*B(u,.04,.63))
    d.lock(1,wr,1)
    d.draw(roll=(None,-19))
    if u<.615:
        a=-37+55*aa
        p=add(wr,rot((0,101*1.43),a))
        hold_seal(*p,1.43,a,1)
    else:
        t=u-.615
        p=(736+1284*t,375-935*t+1123*t*t)
        with at(*p,1.43,18+437*t):seal(1)
    swing((369,338),571,187,372,uat(u,-.08,1.13),24,.43,9)
    v.drag=(14*B(u,.22,.81),-3*B(u,.22,.81))
    leaves(v.t,34,493,338)
def tumble(u):
    st=Stage(540,2.1,591,350,3,4,.47,close=1)
    with st.flat():
        t=uat(u,0,.55)
        dt=max(0,u-.55)
        x=198+299*t+25*punch(dt/.44)
        y=-279*(1-t*t)-34*B(dt,0,.32)-8*B(dt,.32,.47)
        r=194+166*t+7*sin(16*dt)*sat(1-dt/.44)
        floor_shadow(x,3,1,85,11,.95*t)
        with at(x,y,1,r):seal(1)
        if dt>0:rent((458,0),143*punch(dt/.26),21,8,aspect=.24)
    p=st.pt(460,0)
    if u>.51:
        jerk(u,.55,p,.49,81,.4)
        chips(p,u-.55,.76,119,23)
        steam(p,dt*.42,.62,-51,39,6)
    leaves(v.t,11,-41,4341)
def precipice(b):
    if b<230.31:undertow(b-228)
    elif b<232.84:recoil(b-230.31)
    elif b<234.39:refusal(b-232.84)
    elif b<235.46:discard(b-234.39)
    else:tumble(b-235.46)

