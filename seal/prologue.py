"""Opening exchange. The podium index will return in the last cut."""
from arena import *
from icon import podium
def hush(b):
    t=v.t
    z=720/418*(1+.025*S(t,.06,.62)+1.24*S(t,.63,1.19))
    v.mode=2;v.etch=.67
    v.dark=.085
    with at(621+18*S(t,.16,.86),295+113*S(t,.55,1.17),z):
        with at(-211,-170):
            icon(t,-3.2*(1-S(t,.0,.24)),.64*(1-S(t,.13,.58)))
    glare(626+25*z,295-72*z,.94*S(t,.31,.74),.61,-11)
    v.blur=.055*B(t,.67,1.22)
    if t>.73:
        racing((631,291),88,K,1.22,.84)
        wipe(uat(t,.83,1.14),23)
def firstmark(b):
    u=b-.5
    if b<1.22:
        near_desk(b,.5,1,-22)
        if -.14<u<0:v.fury=.82
        if u>.32:wipe(uat(u,.32,.84),11)
    else:
        u=uat(b,1.22,1.89)
        abstract((635,362),81,False,1.1,71)
        imprint((640,380),1.18+4.34*u*u,u+.28,21-38*u)
        v.blur=.12+.16*u
        bleed((540,389),u*.73,1.18,173,K,31)
        bleed((731,303),u*.73,1.48,-22,K,10)

def jaw(b):
    t=b-1.89
    sky_shot(0,t,0,.17)
    z=2.28-.65*punch(t/1.86)
    v.center=(655,329)
    v.focus=.63
    v.etch=.86
    y=239+43*B(t,.0,1.34)
    with at(645,y,z,-9+13*S(t,.02,1.67),z):
        k=1-(1-sat(t/.9))**3
        with at(0,0,.91+.15*k,0,.96+.04*k):
            bust(0,0,0,1,0,0,1,look=1+6*S(t,.83,1.48),anger=.61,shine=.91*(1-S(t,.31,.82)),lid=1-S(t,.21,.65))
    for j in (-1,1):
        with at(645+j*386,y+190,j,0,1):
            for i in range(3):rag((0,32*i),(83,-41+i*33),(218,-30+44*i),(421,-185+i*81),9,11+i,t*1.3,False)
    if t<1.2:
        surge=1-sat(t/.86)
        v.fury=.65*surge
        v.blur=.21*surge**2
        arcshock((657,329),.21+t*.83,584,-7,.71,K,1)
    leaves(v.t,18,276)
    glare(645-37*z,y,.96*S(t,.57,1.02),.76,-12)
def emperor(b):
    u=b-3.5;z=1.6+.29*S(u,.1,2)
    court(-276,1.82,850,490,-6,0,.29)
    x,y=786-58*S(u,0,2),289-26*S(u,0,2)
    halo(x,y,271+23*u,u,-6*u,W,1)
    bust(1,x,y,z,-5+4*S(u,.38,1.33),1,2,smirk=.14+.55*S(u,.71,1.49),anger=.17,look=2+5*S(u,.35,.91),shine=.52*(1-S(u,0,1.23)))
    k=S(u,1.14,2.05)
    # The forearm travels from the right sleeve to the raised signet.
    with at(355-106*k,545-209*k,1.71,-19+17*k):
        with cone((249,172),(0,-92),2.14,1.57):gauntlet()
        hold_seal(0,0)
    v.dark=.13;v.focus=.18;v.center=(653,257)
    leaves(v.t,26,-231,13)
    v.tilt=9*sin(u*2.11)
    if u>1.71:v.drag=(-21*S(u,1.71,2),5)

def dawn(b):
    u=b-5.5
    r=S(u,.36,2.63)
    z=.79-.18*punch(u/2.67)+.12*S(u,1.86,2.66)
    stage=Stage(41-88*r,z,581+60*r,408+58*r,6-13*r)
    a=stage.guy(0,-509,between(u,.7,2.4,WAIT,BEND),level=1,turn=2,wind=(-172,-66))
    d=stage.guy(1,448,breathe(ORDER,u),level=1,turn=1,gear=('fist','point'),roll=(None,-2),wind=(-245,-35))
    with stage.flat():desk(-9,-143,.44,1)
    a.draw();d.draw()
    if u<1.85:
        with stage.flat():
            from beasts import cameo
            with at(799,0,1):cameo(u)
    leaves(u,26,-155,22)
    if u>1.71:
        dashlines(-4,90,.64)
        steam(stage.pt(-637),u-1.79,.79,58)
        v.center=a.head()
        v.blur=.071*B(u,1.86,2.67)
    if u>2.24:jerk(u,2.24,a.foot(1),.5)
def cross(b):
    u=b-8.05
    # Two quick strides, a plant, then vault the desk.
    p=1.91*u
    z=1.32-.3*S(u,.73,1.96)
    a=Stage(-594+u*327,z,657,425+67*S(u,1.11,1.93),-17)
    q=between(u,.91,1.59,sprint(p),JUMP)
    guy=a.guy(0,a.x-107+u*68,q,y=-203*S(u,.97,1.93),level=1,turn=2,gear=('fist','claw'),shade=1-.59*S(u,.95,1.76))
    for j in range(4):
        t=j*.259
        steam(a.pt(-604+t*327),u-t,.65,-131,73+j,5,76)
    with a.flat():desk(0,-143,.44,1)
    dashlines(-3,95,1.05)
    guy.draw(arms=(.91,(1,1.12,1.27)))
    leaves(v.t,12,-340)
    v.drag=(8+6*B(u,0,1.4),-5)
    if u>1:comet(guy.foot(1),-25,.74,u)
    if u>1.47:v.tilt+=35*B(u,1.47,2.3)
def surprise(b):
    u=b-9.9
    # Cropped profile. The first crease in the cheek happens before the fist arrives.
    p=(501,372)
    sky_shot(1,u,3)
    eye=S(u,.53,1.39)
    z=2.38+.77*u
    bust(1,822+25*eye,337,z,-12*eye,2,1,look=9*eye,anger=.33+.36*eye,beast=eye,shine=.55*B(u,.24,.82),smirk=.25-.67*eye)
    v.center=(674,349);v.focus=.35
    dashlines(-13,75,.86)
    if u>.45:
        k=punch(uat(u,.51,1.28))
        with at(-139+418*k,510-142*k,3.76,-13):
            limb(((-287,39),(-123,0),(0,0)),0,1,0,'fist',(1.21,1.13,1.06),1,3)
        v.drag=(29*B(u,.72,1.45),-3)
def skim(b):
    u=b-11.2;k=uat(u,0,2.23)
    # Attacker passes over the ducking judge. No face contact here.
    z=1.11-.18*punch(k)
    st=Stage(292+429*k,z,648,441,-18+35*k)
    d=st.guy(1,458,key(k,(0,WAIT),(.26,SIT),(.54,SIT),(.79,HOOK),(1,UP)),level=1,turn=2 if k<.48 else 1,wind=(-281,13))
    l=st.guy(0,72+791*k,between(k,.16,.97,STRETCH,FOLD),y=-141-134*bell(k),r=51*k,level=1,turn=2,shade=.54)
    swing(d.head(),239,-138,53,k,29,.87,-17)
    dashlines(2,103,.92)
    d.draw(gear=('claw','open'),arms=(1,1.29))
    l.draw(arms=(1,(1,1.2,1.31)),armover=False)
    leaves(v.t,24,489)
    v.drag=(12*bell(k),0)
    v.blur=.018
def latch(b):
    u=b-13.43
    # Same crossing hand and ankle, enlarged. Fingers close above the thumb.
    sky_shot(1,u,-16,.13)
    p=(651+87*u,362-65*B(u,0,1.3))
    with at(*p,1,-13+16*u):
        with cone((810,-46),(21,8),3.49,2.84):
            from bones import shin
            shin(True,0)
        with at(0,0,-2.94,-25,2.94):shoe(True)
        k=1-S(u,.0,.42)
        limb(((-763,703),(-363,429),(-88-118*k,91+215*k)),1,3.02,0,'none',(1.59,1.31,1.14))
        with at(-89-118*k,95+215*k,3.29,-68):
            openhand(True,0,1,1-k)
    v.center=p;v.focus=.47
    if u>.26:buckle(p,u-.34,.71,-56)
    if u>.64:v.tilt+=16*B(u,.64,1.51)
def hammerturn(b):
    u=b-14.5
    k=uat(u,0,2.01)
    st=Stage(502+104*cos(pi*k),.81-.319*bell(k**.79),598+44*bell(k**.76),332+145*bell(k),14*bell(k))
    q=key(k,(0,UP),(.42,AXE),(.66,ARMED),(1,SLAM))
    d=st.guy(1,512,q,level=1,turn=1 if k>.21 else -1,arms=(1,1.11),gear=('claw','claw'),wind=(-388,-61))
    hx,hy=key(k,(0,(188,-451)),(.32,(103,-520)),(.59,(-59,-540)),(.81,(-218,-384)),(1,(-319,-98)))
    hold=st.pt(512+hx,hy)
    q=interpolate(FLUNG,ROCK,sm(k))
    theta=key(k,(0,16),(.35,-86),(.69,-160),(1,-184))
    a=Actor(0,0,0,q,st.z,1,theta-ang(q[5][1],q[1]),True,level=1,turn=2,gear=('open','open'))
    target=a.foot(1);a.x=hold[0]-target[0];a.y=hold[1]-target[1]
    for j in [0,1]:
        contact(d,j,shift(hold,5*j,0),.64,1 if j else -1)
    swing(d.ribs(),390,45,-208,k,39,.97,-19)
    a.draw();d.draw()
    leaves(v.t,26,402);v.center=hold;v.blur=.026*bell(k)
    if k>.91:jerk(k,.95,hold,.82)
def start(b):
    if b<-.47:hush(b)
    elif b<1.89:firstmark(b)
    elif b<3.5:jaw(b)
    elif b<5.5:emperor(b)
    elif b<8.05:dawn(b)
    elif b<9.9:cross(b)
    elif b<11.2:surprise(b)
    elif b<13.43:skim(b)
    elif b<14.5:latch(b)
    else:hammerturn(b)

