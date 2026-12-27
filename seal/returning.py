"""Hard landing, the discarded seal, and the one task carried out perfectly."""
from arena import *
import clawd
from stone import planview
from uika import pool
from deluge import shoulder_throw

def reflection(f):
    # Cut on the lion, matching the previous and next stamp in screen space.
    planview((-103,74),-3,1.19,(640,326),.22)
    rent((450,583),257,21,8,aspect=.48)
    pool(f)
    near=B(f,7,23)
    x,y=591,601
    floor_shadow(x,y,1,163,25,.8)
    with at(x,y,2.06,-1):seal(1)
    for m in (-1,1):
        x=639+536*m
        y=38-56*(1-S(f,6,12)) if m==-1 else 113
        floor_shadow(x+25*m,y+154,1,98,28,.86)
        clawd.mitten(x,y,1.86,False,7*m)
    v.etch=1.07
    v.center=(684,311)
    v.focus=.21
    v.shake=(-13*near,7*near)
    v.tilt+=3*(1-near)

def collect(f):
    lower=S(f,-.5,7)
    back=S(f,25,34)
    # The two close shots on either side of the insert share the same plate.
    z=mix(2.1,1.26,back)
    Stage(540,z,591+52*back,350+3*back,3-12*back,4,.47+.13*back,close=True)
    a=mix(602.2,628.4,back)
    b=mix(591,500.33,back)
    size=mix(2.1,1.12*1.22/1.83,back)
    clawd.stain(a,b,size)
    floor_shadow(a,b+5,size,85,11,.95*(1-back))
    steam((a,b),.25+.033*f,.53,-51,39,6)
    if back>0:
        rubble(106,599,.67*back,140,17,91,2,.13)
        rubble(1064,702,.9*back,287,14,84,2,.21)
    leaves(v.t,11,-41,4341)
    crouch=1-lower
    jump=B(f,25,34)
    scale=size/1.12
    x=a-5*scale+1202*crouch
    y=b-156*scale-50*back-254*crouch-51*jump
    floor=mix(598,500.33,back)
    with at(x,y,scale):
        clawd.feather_tail(11-6*jump,1)
        for m in (-1,1):
            onset=S(f,-3+m,4+m)
            px=m*166
            py=(floor-y)/scale-76*(1-onset)
            floor_shadow(px,py,1,63,10,onset*.87)
            clawd.mitten(px,py-91,1.05,False,-6*m)
    closed=f>=25
    tilt=-13*crouch+3*jump
    with at(x,y,scale,tilt):
        clawd.velvet(B(f,23,29))
        for m in (-1,1):
            clawd.velvet_ear(m,-13*B(f,-1,9)+11*jump-tilt*m*.68)
    if not closed:
        with at(a,b,z):seal(1)
    with at(x,y,scale,tilt):
        clawd.muzzle(tilt,True if closed else None,-3*(1-back)-6*jump)
    if f>=25:
        shower((a,b-6),(f-25)/30,.44,14,.45,119,-86,116,719,0)
    v.focus=.14
    v.center=(596,372)
    v.drag=(-9*B(f,-1,6),4*B(f,-1,6))
    v.blur=.026*jump

def returning(b):
    f=frame(v.t)-tick(236.62)
    if f<0:precipice(b)
    elif 7<=f<24:reflection(f)
    elif f<34:collect(f)
    else:clawd.returning(f-34)


def undertow(u):
    st=shoulder_throw(u)
    p=st.pt(17,-73)
    if u>=1.21:
        t=u-1.218
        buckle(p,t,1.64,87,147,.82,1.03,True)
        for j in [-1,1]:
            shower(p,max(.0,t)*PERIOD,1.24,49,1.81,541+j,-93+53*j,74,1185,2)
            bleed(p,t,1.31,-86+83*j,K,413+j)
            steam(p,max(0,t)*PERIOD,1.3,j*663,71+j,13)
        if t<.65:racing(p,127,K,.78+t*.7)
    # Continue the same depth plane and seed on both sides of the chunk boundary.
    leaves(v.t,15,-248,922)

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
        def loaded(i,p):
            if i==0:
                with at(*p,.95,17-36*j):hold_seal(0,92,1,0,1)
        d=Actor(1,226+132*j,-141*j,right,1.01,r=15*j,level=3,turn=1,broken=True,
                wind=(-329,21),gear=('none','fist'),armover=False,shout=.48+.43*j,attach=loaded)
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
        if dt>0:clawd.stain(522,0,1,punch(dt/.26))
        floor_shadow(x,3,1,85,11,.95*t)
        with at(x,y,1,r):seal(1)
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

