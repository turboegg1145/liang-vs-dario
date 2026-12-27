"""Warhorse. The reins, stirrup and planted hooves share Calypso's frame."""
from arena import *
from calypso import warhorse,hoof,cannon
def charge(b):
    u=b-98.5
    r=1.04-.19*S(u,0,1.53)+.058*S(u,2.21,3.85)
    phase=u*.63+.33
    x=2410-792*phase
    st=Stage(x-91-323*(1-punch(u/1.84)),r,655,325,7-19*S(u,1.17,3.87),2,.27,close=1)
    floor_shadow(*st.pt(x),r,284,22,.86)
    # Each burst stays on the paving stone struck by its hoof.
    for i in range(4):
        for offset,h in ((.02,-296),(.47,62)):
            d=phase-(i+offset)
            if -.02<d<.91:
                w=st.pt(2410-792*(i+offset)+h)
                chips(w,d/.63,.61,432+i,16)
                steam(w,d*.54,1.11,142,300+i,6,118)
                if h<0:jerk(d,0,w,.34,154,.38)
    warhorse(*st.pt(x),r,phase,rage=.13+.44*S(u,1.4,3.41),attack=S(u,2.69,4.2))
    leaves(v.t,42,426,843)
    dashlines(-3,75,1.3,W)
    v.drag=(-10*(1-S(u,.43,1.21))-8*S(u,2.9,4.25),0)
    v.etch=1.17
    if u>3.56:foreplane()
def thunder(b):
    u=b-102.63
    phase=2.937+.67*u
    x=2410-792*phase
    r=2.32-.29*u
    st=Stage(x-166+306*S(u,.5,1.03),r,578,137,-17,2,.14,close=1)
    floor_shadow(*st.pt(x),r,291,14,.74)
    warhorse(*st.pt(x),r,phase,rider=0)
    for i,w0,h in ((3,.02,-296),(3,.47,62),(3,.32,62)):
        d=phase-(i+w0)
        w=st.pt(2410-792*(i+w0)+h)
        chips(w,d/.67,1.47,536+i+round(w0*100),25)
        buckle(w,d/.67,.74,161,637,.41)
    dashlines(0,61,1.11)
    v.drag=(-11,0)
    v.center=(491,452)
def reflection(b):
    u=b-104.28
    z=5.8+10.7*punch((u+.18)*.54)
    p=(630,341)
    v.mode=2
    v.tilt=-15*u
    with at(*p,z,8-6*u):
        with at(38,-1):head(0,0,2,7,1,.17,0,0,.1)
        window="M-35 -10 Q-32 -16 2 -14 L28 -10 Q31 -7 27 7 L23 13 Q3 17 -19 15 Q-33 14 -35 -10Z"
        with clip(window):
            rect(-41,-31,36,26,alpha(H,.62))
            k=S(u,-.15,1.73)
            with at(0,0,.051):
                warhorse(351-405*k,217,.43+.277*k,u*.61,rage=.6)
            F("M-35 31 L-16 -25 -10 -25 -25 31Z M4 21 L22 -20 24 -20 11 21Z",alpha(W,.51))
        I(window,1.63)
    glare(688,356,S(u,.63,1.91),1.38,-9)
    v.blur=.14*B(u,-.22,.76)+.09*S(u,1.53,2.04)
    v.center=p;v.focus=.36
def stop(b):
    u=b-106.13
    t=uat(u,0,3.24)
    speed=1-(1-t)**1.55
    x=1537-1630*speed
    phase=3.987+(1537-x)/792
    z=.56+.235*S(t,.52,1.01)
    x0=-426-69*S(u,2.1,3.01)
    st=Stage((x+x0)*.41,z,624+41*t,349-82*t,8-19*t,2,.12)
    a=st.guy(0,x0,brace(key(u,(0,KNEEL),(.52,WAIT),(1.71,BLOCK),(2.21,BACK),(3.21,BEND)),165),level=2,stage=1,gear=('claw','guard'),arms=(1.22,1.43),turn=2,wind=(-331,72))
    p=st.pt(x0+228,-313+49*B(u,2,3.47))
    y=-154*B(u,.66,3.11)
    floor_shadow(*st.pt(x),z,215,19,.67)
    q=warhorse(*st.pt(x),z,phase,lift=y,tuck=B(u,.71,3.01),rear=.43*B(u,.48,2.81),face=2,rage=.55,attack=.5,pin=(p,S(u,1.46,2.24)),brace=S(u,2.03,2.88))
    a.lock(1,L(a.wrist(1),shift(p,-46,69),S(u,1.14,2.16)))
    a.lock(0,L(a.wrist(0),shift(p,-34,41),S(u,1.21,2.12)))
    a.draw()
    buckle(p,u-2.27,1.21,166,805,1.22)
    chips(st.pt(x0-147),u-2.29,.85,317,28)
    if u<1.67:v.drag=(-8,1)
    if u>2.1:dashlines(-6,87,.98,W)
    leaves(v.t,36,343)
def sole(b):
    u=b-109.37
    abstract((731,352),632,False,1.4,137)
    p=694+33*cos(u*3.1),394+49*B(u,0,1.36)-227*S(u,1.21,2.14)
    with at(*p,1.,-23+38*B(u,0,2.51)):
        limb(((-896,624),(-491,334),(-141,146)),0,4.7,1,'claw',(1.31,1.04,1.22),1,-43)
        with cone((208,-626),(14,-59),6.78,6.17):cannon(False)
        with at(12,-55,4.92,19):hoof()
        P("M-151 103 L-158 51 Q-159 -17 -113 -35 L-103 -64 Q-73 -80 -66 -50 L-77 -14 Q-92 2 -89 58 L-105 87",W,K,6)
        P("M-115 -36 L-97 -55 -85 -58 -91 -33 -112 -13Z",H,K,2.73)
        nib(-141,77,-48,33,2.9,7,5,M)
        tendon(-323,269,1.19,-21,1)
        for i in range(6):
            blade((-490,336+17*i),(-116,137+9*i),3.1,W)
    for j in [-1,1]:
        bleed(p,u*.53,1.11,-98+j*111,K,939+j)
    if u<.47:buckle(p,u,.83,49,820,.51)
    if u>1.34:
        v.drag=(5,-17*B(u,1.29,2.36))
        v.blur=.074*S(u,1.48,2.7)
    v.etch=1.38;v.fury=.62
def unseat(b):
    u=b-111.44
    t=uat(u,0,3.06)
    z=.79-.29*B(t,0,1.53)
    st=Stage(-161-349*t,z,599+343*S(t,.31,1),302,-9+28*t,2,.19)
    x=-35+329*t**2
    # Calypso breaks away to the right as the two men rise to meet.
    q=key(u,(0,SIT),(.65,UP),(1.24,SPRING),(2,JUMP),(3,HOOK))
    a=st.guy(0,-503+123*t,q,y=-615*S(u,.56,2.82),level=2,stage=1,gear=('guard','fist'),turn=2,wind=(-288,183),shade=1-t)
    p=shift(a.wrist(),36,-52)
    f=S(u,.04,1.1)
    warhorse(*st.pt(x),z,5.79+.34*t,bank=6,lift=-173*f,tuck=f,rear=f,rider=0,pin=(p,1-S(u,.27,1.17)),brace=1-S(u,.31,1.39))
    if u<.74:a.lock(1,shift(p,-22,46),1)
    a.draw()
    u1=sat((u-.2)/2.95)
    d=Actor(1,*st.pt(-55-505*u1,-389-2192*u1+1471*u1*u1),between(t,.1,.97,JUMP,KICK),z,-1,287*u1,True,level=2,turn=2,gear=('claw','fist'),wind=(-229,136))
    d.draw()
    swing(p,224,71,-102,uat(u,.17,1.5),29,.77,-21,738)
    chips(st.pt(-601),u-.53,1.21,473,36)
    jerk(u,.52,p,.96,-54)
    v.center=L(a.head(),d.head(),.5)
    v.blur=.038+.077*S(u,2.47,3.06)
    leaves(v.t,41,-225,545)
def ride(b):
    if b<102.63:charge(b)
    elif b<104.28:thunder(b)
    elif b<106.13:reflection(b)
    elif b<109.37:stop(b)
    elif b<111.44:sole(b)
    else:unseat(b)

