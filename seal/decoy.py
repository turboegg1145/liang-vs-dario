"""A silent witness breaks cover with its eyes."""
from arena import *
@recorded
def plush(squash):
    # Rear half of the shell and the folded arms.
    P("M-87 -116 Q-145 -196 -49 -216 L8 -215 Q99 -220 103 -120Z",COAL,K,3)
    for j in [-1,1]:
        with at(j*-8,-121,j,0,1):
            P("M35 8 Q51 -35 13 -80 L31 -98 Q94 -84 115 -19 L104 23Z",M,K,2.71)
            F("M26 -88 L52 -85 81 -66 59 -75 36 -77Z",G)
            F("M44 -77 Q60 -21 107 -30 L93 13 52 24Z",D)
            E(25,-91,15,10,K,M,2.47)
            nib(63,-65,39,19,1.61,6,3.61,COAL)
@recorded
def shell():
    E(-7,-157,63,33,W,K,1.97)
    F("M-70 -159 Q-35 -123 49 -164 L51 -130 -51 -87Z",G)
    p="M-104 -164 C-73 -194 -19 -89 61 -163 Q98 -188 109 -125 C130 -41 90 5 4 3 Q-97 9 -109 -74 Q-118 -137 -104 -164Z"
    P(p,M,K,3.31)
    with clip(p):
        F("M-101 -171 Q-102 -85 -67 -46 Q-12 21 82 -32 Q121 -67 110 -119 L146 -15 3 32 -105 7 -131 -105Z",COAL)
        F("M-107 -107 C-96 -23 -19 13 84 -23 L66 -3 -46 22 -119 -20Z")
        F("M-97 -147 Q-92 -167 -73 -157 Q-50 -148 -81 -144 L-91 -134Z M101 -128 Q118 -86 88 -51 Q101 -78 101 -128Z",G)
        for j in range(26):
            y=j*7-164
            for i in range(32):
                x=i*7-107+3*(j%2)
                s=.46+.71*sat((y+92)/89)+.24*cos(i*1.2)
                E(x,y,s,s,D if y< -44 else G)
        nib(-91,-156,27,31,1.41,8,4.34,H)
        nib(-104,-101,68,35,1.17,6,3.4,G)
    I("M-98 -174 Q-65 -178 -37 -150 M55 -159 Q75 -186 97 -159",2.76)
    with at(18,-89,.94,12):rosette()
def smallface(look,d):
    with at(-22,-221+20*d,1.05,-9+5*d):
        P("M-46 35 Q-48 -31 -9 -35 Q34 -43 39 25 L27 39Z",G,K,2.72)
        g=rnd(77)
        for i in range(14):
            z=radians(155+i*15.93)
            x,y=43*cos(z)-4,29*sin(z)-4
            E(x,y,11,9.5,K,D,1.47)
            pts=[pol(x,y,(9-.67*j),g.random()*.21+j*.844) for j in range(11)]
            brush(pts,1.58,ASH)
        for x in [-13,14]:
            E(x,-3,9.6,9.52,W,D,1.31)
            E(x+5*look,-1,5.4,6,K)
            E(x+5*look-1.8,-3,1.79,1.84,W)
            ring(x,-3,12,10.36,K,2.3)
        I("M-2 -8 L3 -8 M-25 -8 L-37 -8 M26 -6 L31 -8",2.16)
        with at(2,10,1,0,1-.77*d):
            P("M-12 -1 L14 -1 Q12 14 1 14 Q-9 13 -12 -1Z",K,K,2)
            F("M-6 10 Q0 4 8 10 L4 13 0 13Z",W)
def sub(p,z,d,look=0,slant=0):
    """Return the point on the top of the curls, keeping the base fixed."""
    sx=z*(1+.161*d)
    sy=z*(1-.208*d)
    with at(*p,sx,slant,sy):
        plush(0)
        smallface(look,d)
        shell()
    return add(p,rot((-19*sx,(-259+20*d)*sy),slant))
def reveal(b):
    u=b-129
    v.mode=2
    t=S(u,-.07,.27)
    d=t+.063*B(u,.29,.61)
    p=(682+23*t,642+8*t)
    z=2.08+.34*B(u,.33,1.49)
    v.etch=.9
    grad(0,0,0,720,1280,720,[D,M,W])
    g=rnd(226)
    for i in range(16):
        x=g.uniform(-161,1231)
        burr(x,535+g.uniform(-41,133),192,3,3,g,1.7,ASH)
    floor_shadow(*p,1.23,244,16,.81)
    rent(p,434*t,43,14,aspect=.19)
    top=sub(p,z,d,1.13-2.59*S(u,.55,.97),-4+6*t)
    # The hand actually bears down on the crown. The sleeve is visible
    # above the wrist even when this cut is played frame by frame.
    wt=shift(top,-61,-177-64*(1-t))
    limb(((-742,-519),(-69,-223),wt),0,3.16,1,'fist',(1.23,1.04,1.03),1,76)
    if u<.58:
        t1=S(u,-.4,.62)
        for i in range(9):
            p0=(1681-2796*t1,48+i*84)
            rag(p0,shift(p0,-351,271),shift(p0,-913,-119),shift(p0,-1852,61),114,633+i,u,False)
        chips(shift(p,-186,-6),u,.46,166,12)
    if u>.73:
        for i in range(3):
            a=(485-6*i,249+39*i)
            blade(a,shift(a,-111*B(u,.73,1.57),-94+i*47),6,K)
    jerk(u,.09,p,.53,91,.33)
    v.dark=.11
def check(b):
    u=b-130.39
    k=S(u,.61,1.08)
    st=Stage(-197+128*S(u,.61,1.98),1.126-.2*S(u,.05,1.53),590,302,9-12*k,3,.14)
    with st.flat():
        crater((176,26),116,.23,475)
    p=st.pt(186,0)
    d=1-S(u,1.31,1.74)-.33*B(u,1.68,2.13)
    floor_shadow(*p,st.z,103,13,.72)
    top=sub(p,.62*st.z,d,-1+1.14*S(u,1.23,2.29),6*B(u,1.29,2.03))
    aa=key(u,(0,SLAM),(.53,KNEEL),(1.23,KNEEL),(2,WAIT),(2.47,BACK))
    a=st.guy(0,-133+134*S(u,1.44,2.37),aa,stage=1,level=2,turn=-1,wind=(205,-41),gear=('fist','guard'),roll=(71,-106),armover=False,arms=(1,(1.11,1.15,1.29)))
    a.lock(0,L(shift(top,-17,-52),a.wrist(0),S(u,1.21,2)))
    stop=st.pt(-245,-285)
    a.lock(1,L(a.wrist(),shift(stop,31,13),S(u,-.18,.5)*(1-S(u,1.5,2.17))),-1)
    d0=-1210+578*S(u,-.27,.54)-189*S(u,1.1,1.92)
    attacker=st.guy(1,d0,key(u,(0,RUN),(.49,STRETCH),(1,HOOK),(1.84,BACK),(2.4,WAIT)),flip=1,turn=2,arms=(1,1.21),gear=('claw','fist'),wind=(-371,-46))
    if .17<u<1.52:
        attacker.lock(1,L(attacker.wrist(),shift(stop,-61,0),S(u,.17,.55)*(1-S(u,.94,1.46))),1)
    attacker.draw();a.draw()
    buckle(stop,u-.56,1.14,-11,210,.85)
    if u>1.24:
        arcshock(p,uat(u,1.2,2.27),146,3,.36,W,.57)
        swing(a.head(),237,-189,-47,uat(u,1.15,2.33),29,.87,24)
    leaves(v.t,14,187,41)
def happy(b):
    u=b-132.48
    skyfield(.13,.09)
    v.h=367
    slack=.48*B(u,.23,.88)
    p=(644,662)
    floor_shadow(*p,1.37,204,20,.71)
    sub(p,2.21,slack-.06,-1+S(u,.0,.61),12*B(u,-.59,.78))
    for m in [-1,1]:
        xx=623+m*(383+722*S(u,-.12,.4))
        with at(xx,68-211*S(u,0,.5),3.32*m,20*m,3.32):
            with cone((245,31),(8,69),1.32,1.21):
                from bones import shin
                shin(bool(m==1))
            with at(3,74,1.2,92):shoe(bool(m==1))
    glare(791,315,S(u,.07,.84),.54,-7)
    if u>.55:wipe(uat(u,.49,1.32),-29)

def recoil(b):
    u=b-133.41
    st=Stage(-207+178*S(u,.26,1.71),.96-.24*B(u,-.3,2.04),594,307,-19+26*S(u,.06,1.87),3,.23)
    a=st.guy(0,157+368*S(u,.11,1.84),between(u,.03,1.71,STRETCH,BACK),level=2,stage=1,turn=2,flip=-1,wind=(-285,86),gear=('fist','claw'))
    d=st.guy(1,-400-79*S(u,.31,1.86),key(u,(0,STRETCH),(.37,BLOCK),(1.15,BACK),(1.84,ARMED)),turn=2,flip=1,gear=('fist','claw'),wind=(-281,-105),broken=1)
    meet=L(a.wrist(),d.wrist(),.53)
    if u<.61:
        contact(a,1,meet)
        contact(d,1,meet)
    d.draw();a.draw()
    a0=-318+239*S(u,.41,1.84)
    pp=pol(*d.wrist(0),317-46*S(u,.3,1.86),radians(a0))
    chainlink(d.wrist(0),pp,9,24,1)
    with at(*pp,1,a0+26):seal()
    swing(d.wrist(0),296,-318,-79,uat(u,.41,1.86),34,.87)
    buckle(meet,u-.28,1.08,26,816,.78)
    chips(st.pt(272),u-.49,.72,421,21)
    leaves(v.t,35,253)
def panic(b):
    u=b-135.28
    z=1.76+.36*u
    sky_shot(1,u,-15,.53)
    v.sun=(722,341,253)
    p=(808-28*u,351+.75*u)
    halo(*p,286+.4*u,u,-14,W,1)
    bust(1,*p,z,12-26*S(u,0,2.43),0,2,look=-6,broken=1,shout=S(u,.41,1.61),anger=1,wind=(-227,-224),arm=False,body=9,flip=1)
    xp,yp=key(u,(0,(54,657)),(.82,(285,265)),(1.58,(288,274)),(2.36,(522,818)))
    with at(xp,yp,2.12,8-9*S(u,0,1.61)+15*S(u,1.64,2.51)):
        with cone((133,297),(0,-94),2.19,1.63):gauntlet()
        hold_seal(0,0)
    v.etch=1.47
    v.center=p
    v.fury=.59
    v.drag=(0,22*B(u,-.12,.83)+54*S(u,1.69,2.28))
    if u>1.3:dashlines(85,94,1.12,W)
    leaves(v.t,29,-245)
def third(b):
    u=b-138.5
    p=near_desk(b,138.5,3,21,-1,.89)
    if u>0:
        for j in range(3):
            bleed(p,u,1.23,-177+76*j,W if j==1 else K,210+j,38)
    v.etch+=.38
    if u>.075:
        # The front edge of the writ is the white line thrown up by the impact.
        # The leading corner uncurls before the engraved face is seen.
        from iconostasis import woodcut
        f=sat((u-.08)/.416)
        n=1-(1-f)**1.4
        y=582-715*n
        curl=(1-n)*415+39
        h=49+42*B(f,0,.94)
        l,r=570-792*n,580+884*n
        edge=f"M{l} {y+curl} Q{213+300*(1-n)} {y-35} 574 {y} Q{876-256*(1-n)} {y+48} {r} {y+curl*1.84}"
        shape=edge+f" L{r+130} 833 {l-129} 833Z"
        P(shape,W,K,6)
        with clip(shape):
            z=.64+.36*n
            with at(576-576*z,y*(1-n),z,-12*(1-n)):
                woodcut()
        P(edge+f" Q{906-274*(1-n)} {y+h} 576 {y+h} Q{213+310*(1-n)} {y+h*.65} {l} {y+curl}Z",H,K,3.8)
        I(edge,3.7,K)
        qink((l,y+curl),(488,y+29),(581,y+14),4,W)
        v.drag=(0,-38*B(u,.08,.48))
        v.shake=tuple(q*(1-n) for q in v.shake)
        v.fury=mix(v.fury,.14,n)
        v.etch=mix(v.etch,1.1,n)
        v.tilt*=1-n
        v.blur*=1-n

def decoy(b):
    if b<130.39:reveal(b)
    elif b<132.48:check(b)
    elif b<133.41:happy(b)
    elif b<135.28:recoil(b)
    elif b<137.64:panic(b)
    else:third(b)

