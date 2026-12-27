"""The last appeal. Once the stamp is returned, the same hand tries to keep it off the page."""
from arena import *
from retrieve import dogside,headon,canine_leg,dogbody
from bench import victim
from iconostasis import aureole

def return_to_sender(u):
    z=1.96+.23*S(u,.22,2.37)
    p=(719-53*u,457+45*B(u,.0,1.34))
    t=S(u,.93,2.43)
    a=S(u,.12,1.18)
    st=Stage(-1418+29*u,z,681,322,-3,4,.5,close=True)
    leaves(v.t,12,122,728)
    # Shoulder, brisket, forelegs. The weight stays on the nearer paw.
    with at(p[0]+104*t,681,z):
        py=(p[1]-681)/z
        h=(168,py-74-14*t)
        floor_shadow(248,2,1,163,16,.92)
        canine_leg(h,(141-104*t/z,-15),False,False)
        with at(*h,1.08,6):dogbody()
        canine_leg(shift(h,39,11),(229-104*t/z,-15),False,True)
    # The seal is in the dog's mouth up to the instant the fingers close.
    with at(*shift(p,104*t,7*t),z,-3+11*t):
        dogside(u,.0 if u>=1.04 else 1,B(u,1.16,1.61),-11+9*sin(3*u))
    # Plate beyond the dog, continued out of frame by the torn sleeve.
    r=-4-33*t
    sp=shift(p,-252*t,-211*t*t)
    hand=add(sp,rot((0,-102*z),r))
    wp=shift(hand,-446*(1-a)-117*(1-S(u,.74,.91)),109*(1-a))
    limb(((-132,23),(71,525-98*a),wp),1,3.82,1,'open' if u<.86 else 'none',(1.35,1.12,.91),1,-11)
    if u>=1.04:hold_seal(*sp,z,r,1)
    elif u>=.86:
        with at(*sp,z,r):grasp()
    v.center=hand
    if u>1.05:swing((161,581),485,4,-83,uat(u,1.09,2.51),16,.68)
    jerk(u,.998,hand,.32,16,.53)
    if u>1.84:wipe(uat(u,1.87,2.61),22,K,422)
def disbelief(u):
    # "A job well done." Reverse eyeline onto the recipient through his cracked lens.
    sky_shot(1,.63,8,.18)
    k=S(u,.13,1.93)
    x=810-86*k
    y=241+47*k
    bust(1,x,y,2.23+1.16*k,9-4*k,1,3,look=-18+28*S(u,.7,1.16),anger=.05+.96*S(u,.94,1.79),shout=.31-.25*k,smirk=-1.9,broken=1,arm=False,wind=(-338,41))
    z=2.26-.4*k
    p=(297+71*k,639+167*k)
    with at(*p,z,-8):
        with cone((137,166),(13,-99),2.6,1.78):gauntlet(1)
        hold_seal(0,0,1,0,1)
    for j in range(6):
        y0=y-79+j*62+32*sin(7*j)+u*(45+5*j)
        with at(917+35*j-7*u,y0,2.42-.22*j,14):
            P("M1 -19 Q18 4 4 10 Q-6 13 -5 5Z",G,K,2.01)
            blade((-2,-8),(2,7),2.64,W)
    glare(x-81,y-13,uat(u,1.04,1.91),1.74,13)
    v.fury+=.22+.5*k
    racing((701,211),79,K,1.71,1)
    v.center=(656,y)
    v.blur=.091*B(u,1.49,2.32)
def four(u):
    # Recurrence of the four earlier impressions inside four chipped planes of glass.
    v.mode=3
    c=(583,317)
    k=S(u,.16,1.93)
    sparks=[[(0,0),(398,0),(223,736),(-107,740)],[(407,-6),(759,-11),(563,736),(235,737)],[(770,-9),(1093,-13),(913,735),(582,735)],[(1108,-10),(1327,2),(1370,763),(929,732)]]
    for i,pts in enumerate(sparks):
        px=168+316*i
        t=S(u,i*.31,i*.31+.42)
        py=302+8*sin(4*i)-37*t
        if t<=0:
            with at(px,343,.64,15):mark(0,0,1.54,0,.05,G)
            continue
        with clip('M'+' L'.join(f'{x} {y}' for x,y in pts)+'Z'):
            rect(-32,-11,1326,766,H)
            z=1.75+.37*t+.14*k
            with at(px,py,z,7-11*i/3):
                E(0,0,147,191,D)
                head(0,0,i+1,1,.47+.15*i,.09,.1,0,.09,0,.24*i,0)
            bleed((px,py),u-i*.31,.61,74,COAL,53+i)
            with at(px-16,537,1.13+.96*(1-t),9+18*(1-t)):
                E(0,0,76,82,SALT)
                mark(0,0,.93,-1,.086)
            if t<.86:racing((px,531),63,K,.68,.68)
        for j in range(3):
            blade(shift(pts[1],-j*2,33*j),shift(pts[2],-2.4*j,-25*j),3.3,W)
        jerk(u,i*.31+.21,(px,py+66),.36,95,.31)
    # Sweep of a splinter of glass, not another stamp.
    for j in range(34):
        g=rnd(400+j)
        x=g.uniform(-60,1344)-216*u
        y=g.uniform(0,751)+123*u*u
        with at(x,y,1,47*u*j):
            poly([(-3,-7),(34,5),(-22,7)],G,K,1.05)
            blade((-22,7),(-3,-7),4.66,W)
    v.center=c;v.blur=.073*S(u,1.49,2.19)
    v.etch=1.32;v.fury=.46


def no_return(u):
    # Sprint back along the portico. The bench remains planted 720 units from origin.
    t=uat(u,0,3.98)
    k0=S(u,.92,1.58)
    k1=S(u,1.75,3.27)
    k2=S(u,3.07,3.96)
    x=-818+651*punch(min(.7,t)*1.6)+569*k1+76*k2
    y=264+37*k0+589*k1+236*k2
    tr=(x+y)*.5
    z=.899+.32*k0-.39*k1+.18*k2
    st=Stage(tr,z,620+25*k0+82*B(u,1.49,3.25),358,7-19*k0+18*k2,4,.64)
    p=st.pt(768,-167)
    with st.flat():
        rent((84,6),587,871,13,aspect=.34)
        rent((903,-7),387,451,12,aspect=.38)
        crater((134,-8),158,.33,624)
    phase=(x+847)/291
    q0=interpolate(sprint(phase),key(u,(.61,RUN),(1.03,HOOK),(1.42,STRETCH),(1.94,AXE),(2.47,KICK),(2.91,RUN),(3.43,JUMP),(3.93,SLAM)),S(u,.41,1.04))
    q1=key(u,(0,WAIT),(.79,BACK),(1.26,BLOCK),(1.59,ROCK),(1.92,HOOK),(2.29,BLOCK),(2.69,FLUNG),(3.32,ROCK),(3.87,KNEEL))
    a=st.guy(0,x,q0,y=-159*B(u,1.73,2.82)-224*B(u,2.94,3.93),level=4,turn=2,stage=2,gear=('fist','claw'),arms=(1.11,1.2),frontleg=0 if u>2.03 else -1,armover=False,wind=(-441,-113),rage=.84,bite=.97)
    d=st.guy(1,y,q1,y=-236*B(u,2.35,3.81),level=3,broken=True,turn=2,gear=('guard','none'),armover=False,wind=(-462,39),shout=.74)
    hand=key(u,(0,(-153,-388)),(.92,(-116,-356)),(1.91,(-61,-464)),(2.69,(87,-351)),(3.52,(-193,-497)),(4.06,(-326,-304)))
    w=shift((d.x,d.y),hand[0]*z,(hand[1]+q1[6])*z)
    angle=key(u,(0,14),(1.17,-34),(1.64,29),(2.85,53),(3.88,7))
    d.lock(1,w,-1)
    target=shift(d.head(),-43*z,7*z)
    if 1<u<1.76:
        a.lock(1,L(a.wrist(),shift(target,-71*z,10*z),B(u,1.0,1.77)),1)
    slant=shift(d.ribs(),-86*z,41*z)
    if 2.1<u<2.73:
        a.plant(0,L(a.foot(0),slant,B(u,2.1,2.73)),-1,-18)
    if u>3.23:a.lock(1,L(a.wrist(),shift(w,-76*z,-37*z),S(u,3.25,3.85)),1)
    d.draw()
    with at(*w,z,angle):
        hold_seal(0,98,1,0,1)
    a.draw()
    for p0,t0,s0,ang0,s1 in [(target,1.37,1.05,12,141),(slant,2.377,1.31,-9,178),(w,3.74,1.13,86,19)]:
        buckle(p0,u-t0,s0,ang0,s1,.76,0)
    # Slab held level to the same ground plane. It is in front of their legs.
    if p[0]-486*z<1310:desk(*p,z,1)
    if u<1:
        steam(st.pt(x-81),u*.19,.72,-486,318,7)
        dashlines(-7,77,.91)
    elif u<2.88:
        swing(st.pt(x-21,-264),396*z,183,399,uat(u,1.69,2.94),33,.38,-39)
    else:
        swing(a.head(),364,263,378,uat(u,3.03,4.1),27,.92,17)
        v.center=w
        v.blur+=.057*S(u,3.37,3.97)
    leaves(v.t,22,277,1318)
    v.fury=.56;v.blur*=.69
def downstroke(u):
    # The black glove breaks the fall with its own elbow.
    t=uat(u,.12,1.89)
    k=1-(1-t)**2.71
    z=1.26+.56*k
    st=Stage(743+31*k,z,841+47*k,314,-21+24*k,4,.63,close=1)
    p=st.pt(768,-167)
    b=key(u,(0,BACK),(.66,HOOK),(1.39,KNEEL),(2.33,BLOCK),(3.51,BEND))
    q=key(u,(0,JUMP),(.67,SLAM),(1.46,STRETCH),(2.28,BEND),(3.51,WAIT))
    d=st.guy(1,1064-62*k,b,y=-85+21*k,level=3,turn=1,broken=True,gear=('claw','none'),armover=False,wind=(-307,-114),shout=.71)
    a=st.guy(0,479+27*k,q,y=-131+91*k,level=4,turn=1,gear=('fist','open'),arms=(1,1.12),armover=False,wind=(-294,-114),rage=.67)
    g=shift(p,3+13*sin(4*u),-371*(1-k)-116+14*B(u,.86,2.02)-147*B(u,2.0,3.74))
    ang0=29*(1-k)-18*B(u,1.78,3.64)
    rz=z*1.21
    wp=add(g,rot((4,-102*rz),ang0))
    d.lock(1,wp,-1)
    a.lock(1,L(shift(wp,-78*z,-3),a.wrist(),S(u,1.5,2.52)),1)
    a.draw();d.draw()
    desk(*p,z,1)
    # Redraw just the front forearm over the near lip as the grasp comes down.
    with cone(d.point(d.q[3][1]),wp,1.23*z,1.17*z):gauntlet(1)
    hold_seal(*g,rz,ang0,1)
    if u<1.22:dashlines(76,75,.84)
    if u>1.24:
        q0=shift(p,216,7)
        chips(q0,u-1.32,.79,873,22)
        buckle(q0,u-1.31,.81,66,753,.21)
    if u>1.86:
        swing(d.ribs(),227,139,237,uat(u,1.79,3.57),26,.69,-5)
        jerk(u,2.32,d.ribs(),.93,43,.31)
    leaves(v.t,21,-188,1087)
    v.center=wp;v.blur+=.041*B(u,2.55,3.94)
def lastwrit(b):
    if b<246.29:return_to_sender(b-244)
    elif b<248.26:disbelief(b-246.29)
    elif b<250.54:four(b-248.26)
    elif b<254.51:no_return(b-250.54)
    else:downstroke(b-254.51)

