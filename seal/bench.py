"""The six trials share the same recesses, one chain and one line of action."""
from arena import *
from witness import portrait
from writ import device
from caskets import aisle, row, chest, seat, writ_seal, block, splinters, BAYS
from regalia import seal

def victim(q,x=640,y=361,z=1,r=0,**opts):
    kw=dict(broken=1,level=3,turn=1,wind=(-254,118),gear=('claw','fist'))
    return Actor(1,x,y,q,z,-1,r,True,**(kw|opts))

@recorded
def tray():
    P("M-281 -3 Q0 241 282 -3 L291 -27 -295 -31Z",D,K,4.72)
    F("M-261 2 L-34 66 -94 44 177 29 96 60 238 20 Q20 174 -204 63Z",M)
    E(0,-26,294,39,G,K,4.19)
    E(0,-31,261,27,COAL,K,3.86)
    I("M-199 44 Q67 149 217 27",5.77,H)
    nib(-219,31,23,66,3.1,6,5,M)
    with at(0,68,.51):device(1,W)

@recorded
def chip():
    poly([(-51,-61),(47,-59),(61,-45),(61,53),(52,61),(-46,61),(-62,50),(-62,-46)],K,G,2)
    rect(-41,-39,41,42,COAL,G,1.5)
    with at(0,0,.62):device(2,W)
    for j in range(4):
        with at(0,0,1,90*j):
            for n in range(11):
                x=-44+n*8
                rect(x,-54,x+4,-47,G)
                blade((x,-70),(x,-52),1.31,W)


def signs(p,z=1,rot0=0,night=.17):
    st=aisle(0,.71*z,613,306,rot0)
    row(st)
    return st

def paper(a,b,c,d,w=39,ink=W):
    pts=cubic(a,b,c,d,19)
    brush(pts,w+7,K)
    brush(pts,w,ink)
    brush([shift(q,0,-w*.31) for q in pts],1.83,M if ink!=K else W)
    for i in (2,6,13,15):
        blade(pts[i],pts[i+2],w*.103,D if ink!=K else H)

def witness(i,p,z,u,orient=1,r=0,lean=0,side=0,pants=False):
    """Head pivot at p. Legs have soles at y=848. Roll only the upper body."""
    if pants:
        with at(*p,z):
            for m in (-1,1):
                with at(0,0,m,0,1):
                    P("M-24 391 L168 387 136 461 158 554 144 606 163 614 144 688 176 786 124 809 58 796 41 692 29 661 44 607 9 486 -13 464Z",D,K,5)
                    F("M137 500 L142 586 125 621 144 618 126 684 166 768 118 737 120 674 91 583Z M22 444 L76 480 55 564 85 604 50 681 83 718 52 770 34 671 43 610Z",K)
                    with at(115,790,2.05,-3):shoe(0)
                    blade((127,442),(141,582),4.4,M)
                    blade((47,648),(53,739),4.7,H)
    portrait(i,*p,z,r,u,orient,False,lean,side)

def sleeve(p,z,m,wrist,elbow,kind='open',pitch=None,flip=1,depth=1,tilt=0):
    shoulder=add(p,rot((151*m*z,181*z),tilt))
    limb((shoulder,elbow,wrist),0,1.86*z,0,kind,(1.12,1.16,1.17*depth),flip,pitch)

def shackle(x,y,z,charge,flip=0):
    """Four ivory catches in a sliding steel sleeve on the signet chain."""
    with at(x,y,z,flip):
        P("M-132 -31 L-95 -45 109 -42 134 -18 131 23 108 41 -106 43 -133 22Z",COAL,K,6)
        P("M-121 -26 L108 -33 123 -13 115 18 103 30 -118 31Z",K,G,2.5)
        for j in range(4):
            with at(51*j-78,-1):
                rect(-22,-24,21,25,D,ASH,2)
                lit=S(charge,j,j+.63)
                rect(-18,-21,17,21,K)
                if lit>0:
                    rect(-17,-20,15,20,alpha(W,lit))
                    blade((-16,21),(12,-19),5.6,G)
                blade((-14,-18),(8,-19),2.67,G)
                E(0,34,3.1,3.2,K,H,1.3)
        for m in (-1,1):
            with at(145*m,0,m,0,1):
                ring(0,0,24,15,K,13)
                qink((-18,-3),(-11,-23),(19,-9),3,W)
                blade((-55,-40),(-7,-13),5.6,W)
        nib(-96,-45,116,13,2,8,5,H)

def latch(p,z,charge,a,b,angle=0):
    left=add(p,rot((-152*z,0),angle));right=add(p,rot((152*z,0),angle))
    chainlink(a,left,19*z,45*z,1)
    chainlink(right,b,19*z,37*z,1)
    shackle(*p,z,charge,angle)

def break_seal(u):
    # Keep the portal, hip and palm from the previous dolly. Press the lid home.
    k=S(u,-.1,.47)
    cam=S(u,-.06,.61)
    st=aisle(-335-106*cam,1.21+.58*cam,637+275*cam,312,-4.7+6*k)
    row(st,skip=(0,),level=.13)
    x,y,z=st.cam.foot(*BAYS[0])
    with at(x,y,z):
        chest(0,.39*(1-k),True)
        if u>.33:
            for m in (-1,1):
                with at(107*m,-348+m*72,m,-4*m,1):
                    E(0,0,19,42,K)
                    for j in range(4):
                        start=(9,j*16-26)
                        length=(29+21*B(j,-.15,3.52))*S(u,.3+j*.026,.61+j*.02)
                        digit([start,(-4,start[1]-1),(-length*.78,start[1]),(-length,start[1]+6)],7.7,False)
    a=st.guy(1,-233+59*S(u,0,.61),between(u,.02,.31,HOOK,STRETCH),r=-1,
             turn=2,level=3,wind=(-298,-86),broken=True,gear=('guard','open'),far_first=True)
    edge=(x+(44-5*k)*z,y-341*z)
    a.lock(1,shift(edge,68*a.s,-5*a.s),1)
    a.draw()
    latch(shift(a.wrist(0),102,144),.78,4,a.wrist(0),(1396,649),-9)
    jerk(u,.293,edge,.97,176,.42)
    if .28<u<.73:bleed(edge,u-.28,1.05,-29,K,400,34)
    v.etch=1.31+v.etch*.2

def rip(u):
    # Half the stamped paper in each fist. Finger creases point into the tear.
    t=u-.64
    r=S(t,.23,.98)
    p=(527-87*r,191+46*r)
    z=1.78-.58*r
    f=S(t,-.06,.53)
    st=aisle(-363,.86,675,277,-12+9*r)
    row(st,skip=(0,1),level=.53)
    with at(471,1345,2.29):
        chest(0,min(.999,.36+f*.64),False)
    witness(0,p,z,t*.77,1,7-11*r,3-8*B(t,.25,1.19))
    for m in (-1,1):
        # White torn obverse and the still recognizable black infinity.
        cx=524+m*(31+235*r)
        cy=463-51*r+52*m*r
        end=(cx+m*93,cy-43*m)
        if r>.01:
            a=shift(end,m*32,21)
            paper(a,shift(a,331*m,-224*m),shift(a,486*m,214),shift(a,1061*m,-257*m),48)
        with at(cx,cy,1.86,-26*m*r):
            with at(0,0,m,0,1):
                P("M4 -107 L63 -107 78 -56 64 56 45 83 58 136 -2 128 6 65 -7 43 5 21 -10 2 2 -9 -4 -48 10 -81Z",W,K,3.76)
            with at(0,0,1.04):
                with clip("M-2 -76 L139 -71 143 83 -4 101Z" if m>0 else "M4 -72 L-122 -73 -132 71 3 83Z"):
                    device(0,K)
        wrist=shift(end,45*m,48)
        elbow=shift(p,z*m*(224+31*r),z*(311-77*r))
        sleeve(p,z,m,wrist,elbow,'fist',-144 if m==1 else -29,-m,1.04)
    if t<.48:
        # The glove follows its wrist out to camera right.
        a=1514+749*f
        limb(((a,898),(a-363,601),(a-695,461)),1,3.87,1,'claw',(1.17,1.41,1.23),1,-156)
    if .21<t<1.03:
        bleed((516,437),t-.21,1.12,75,W,891,39)
        shower((516,451),(t-.21)*PERIOD,.73,34,1.31,174,-67,153,953,3)
    glare(p[0]+z*19,p[1],S(t,.31,.74),1.12,-11)
    v.center=p;v.blur=.056*B(t,.19,.66)
    leaves(v.t,18,421,51)
    v.fury=.48
    v.etch=1.44

def infinite(u):
    # Restrain the same two wrists in the bights of an infinity-shaped writ.
    t=u-1.73
    tighten=S(t,.06,.71)
    recoil=S(t,.8,1.35)
    fling=sat((t-1.32)/.96)
    release=S(t,1.29,1.67)
    face=1.54-.76*S(t,.6,1.46)
    st=aisle(-40+137*release,face,816-221*S(t,.43,1.42),334,8-13*recoil)
    for i in [6,5,4,3,2,1,0]:
        h=t-.47-i*.076
        if i==0:seat(st,i,1-S(t,1.34,1.68),False,.25)
        elif i==6:seat(st,i,0,True,.81)
        else:seat(st,i,.12*S(h,.12,.67),h<.05,.33)
        if i in (1,2,3,4,5) and .05<=h<1.53:
            x,y,z=st.cam.foot(*BAYS[i])
            side=1 if i%2 else -1
            tip=shift((x,y),side*(53+274*h)*z,-(314+181*h)*z)
            paper(tip,shift(tip,-side*101,-157*h),shift(tip,-side*276,134*h),
                  shift(tip,-side*(81+423*h),114*h),z*35,G)
            shower((x,y-331*z),h*.37,z*.53,9,1.14,317+i,-75,86,1144,3)
    if t<1.68:
        x,y,z=st.cam.foot(*BAYS[0])
        p=(x+23*z,y-412*z)
        witness(0,p,.478*z,.67,pants=True)
        for m in (-1,1):
            sleeve(p,.468*z,m,shift(p,(137*m+82)*z,93*z),shift(p,113*m*z,164*z),'open',-54 if m==1 else -135)
    x=45-113*recoil+831*fling**1.35
    y=82*B(t,1.15,2.8)-382*fling-109*sin(pi*fling)
    q=key(t,(0,WAIT),(.53,BREAK),(.99,BLOCK),(1.44,BACK),(2.24,FLUNG))
    d=st.guy(1,x,q,y=y,r=-3+13*recoil-19*fling,shade=1-.91*release,
         level=3,turn=0 if t<.75 else 2,broken=1,gear=('claw','open'),
         wind=(-148+521*release,-81-61*recoil),shout=tighten,anger=1,armover=True)
    z=d.s
    mid=d.ribs()
    points=[]
    for j in range(2):
        m=2*j-1
        wrist=shift(mid,(m*(201-64*tighten)-74*recoil)*z,(-6+m*(52-107*tighten)-48*recoil)*z)
        d.lock(j,L(wrist,d.wrist(j),release),m)
        tip=d.wrist(j)
        points.append(tip)
        wide=245*(1-tighten)+36+514*release
        ctrl1=shift(tip,m*wide*z,-238*z)
        ctrl2=shift(tip,m*wide*z,195*z)
        if release>.17:
            paper(mid,ctrl1,ctrl2,shift(mid,-124*release,237*release),max(2,28*z*(1-release)),H)
        if t<1.7:
            paper(tip,shift(tip,-231*z,-109*m*z),(-176,548-114*m),(-318-697*release,493+75*m),21*z,G)
    d.draw(far_first=False)
    # The two loops cross cleanly in front of the breastplate, then unravel.
    for m in [-1,1]:
        h=251-119*tighten+132*release
        w=352-91*tighten+772*release
        start=shift(mid,-434*release*z,51*release*z)
        end=shift(mid,-453*release*z,153*release*z)
        if release<1:
            paper(start,shift(start,w*m*z,-m*h*z),shift(end,w*m*z,m*h*z),end,(25-14*release)*z,W)
    for j,p in enumerate(points):
        if release<1:
            with at(*p,z*(1-release*.85),-24+44*j):
                ring(0,0,43,25,K,21)
                ring(0,0,43,25,W,12)
                blade((-47,4),(39,26),4)
            q=shift(mid,13,-9)
            paper(p,shift(p,12,61*z),shift(q,(j-.51)*71,-39*z),q,24*z,SALT)
    a=points[0]
    latch(shift(a,211*z,186*z),z*.64,4-S(t,1.21,1.54),a,shift(a,738*z,471*z),9)
    if t>1.34:
        dashlines(-9,67,1.18,W)
        v.drag=(23*B(t,1.44,2.68),0)
    jerk(t,.51,mid,.75,22,.53)
    jerk(t,1.42,mid,.85,21,.37)
    leaves(v.t,41,450,887)
    v.fury+=.21
    v.etch+=.19


def bench(b):
    t=max(0,b-168)
    if t<.64:break_seal(t)
    elif t<1.73:rip(t)
    elif t<4:infinite(t)
    elif t<8:balance(t-4)
    elif t<12:shutter(t-8)
    elif t<16:crossing(t-12)
    elif t<20:restore(t-16)
    else:embrace(t-20)


@recorded
def throne():
    for m in [-1,1]:
        with at(0,0,m,0,1):
            P("M-1 -86 L138 -86 163 -375 203 -485 129 -445 95 -502 42 -451 -2 -556Z",D,K,6)
            P("M-1 -129 L122 -124 132 -421 93 -394 66 -418 38 -394 -1 -463Z",K,H,4)
            for j in range(7):
                with at(0,-355,1,j*12):
                    blade((0,7),(4,-137+j*5),9,G)
                    blade((2,1),(5,-126+j*6),5,W)
            P("M107 -8 L163 -9 178 -228 139 -219 131 -133Z",COAL,K,6)
            blade((148,-18),(175,-201),6,H)
            E(161,-218,24,24,M,K,5)
            E(157,-228,9,10,H)
    with at(0,-351,1.1):rosette(12,SALT)
    P("M-163 -128 L148 -125 173 -92 152 -76 -157 -76 -178 -96Z",K,G,4)
    F("M-161 -121 L149 -116 167 -96 -40 -101 -169 -98Z",ASH)
    for j in range(9):E(j*38-150,-86,5,4,G)
    I("M-164 -90 L-175 -96 -164 -116 M-121 -37 L-104 -97 117 -98 117 -51",4.3,G)

@recorded
def crown():
    # Deliberately absurd size. These fleurons are different from the final mianguan.
    E(0,-22,174,42,K,H,4)
    P("M-170 -16 L-214 -221 -128 -129 -97 -266 -53 -172 -3 -309 49 -171 99 -261 127 -121 224 -225 163 -17 Q0 35 -170 -16Z",K,K,8)
    for m in (-1,1):
        with at(0,0,m,0,1):
            F("M-4 -290 L53 -143 84 -215 72 -133 92 -83 126 -71 168 -115 207 -203 164 -34 85 -36 -2 -28Z",ASH)
            P("M1 -287 L13 -154 43 -107 28 -72 86 -88 106 -61 16 -44 -1 -48Z",G,K,4)
            F("M94 -237 L123 -115 94 -135 107 -91 61 -119 75 -145Z M174 -103 L211 -212 171 -168 142 -146Z",H)
            blade((2,-284),(57,-142),8,W)
            I("M13 -51 L106 -64 142 -88 183 -145 M93 -250 L124 -125",4,W)
            for x,y in [(96,-259),(218,-218)]:
                E(x,y,17,17,G,K,4)
                E(x-3,y-5,6,7,W)
            with at(99,-63,1,-13):
                P("M-26 2 L0 -36 24 5 3 32Z",D,W,4.3)
                blade((-13,0),(1,-23),9,W)
    E(-3,-302,21,24,D,K,5)
    E(-5,-311,9,9,H)
    P("M-176 -63 Q2 -34 175 -56 L165 -13 Q-3 17 -170 -12Z",D,K,5)
    qink((-173,-56),(7,-31),(171,-51),8,H)
    qink((-168,-22),(-9,9),(167,-22),5,W)
    for j in range(9):E(j*35-141,-22-(j-4)**2*.65,7,7,G,K,2.8)
    with at(0,-104,1.02):
        E(0,0,52,52,K,H,3.4)
        rosette()

def arch(a,b):
    pts=[add(a,rot((0,-16),ang(a,b))),add(b,rot((0,-17),ang(a,b))),add(b,rot((0,17),ang(a,b))),add(a,rot((0,17),ang(a,b)))]
    poly(pts,D,K,7)
    blade(pts[0],pts[1],6,H)
    for j in range(21):
        p=L(a,b,j/20)
        E(*p,6,6,ASH,K,2.2)
        blade(p,shift(p,0,-6),3,H)

ROYAL=pose((-13,-158),(-6,-246,-3),(72,-143,135,-75,157,-105),(-77,-153,-140,-73,-170,-94),
           (106,-13,131,92,1),(-106,-9,-127,91,-3),119)
def balance(u):
    # One rigid beam. Vertical chains keep both bowls horizontal even at full pitch.
    launch=S(u,2.89,3.53)
    tilt=-11*S(u,.29,.86)+29*launch+2*B(u,.5,1.35)-4*B(u,3.38,4.1)
    wide=S(u,1.12,2.39)
    lift=S(u,3.24,4.06)
    z=1.59-.64*wide+.24*lift
    st=aisle(-174+181*wide-298*lift,z,1049-374*wide+392*lift,308,-5+5*wide-4*launch)
    row(st,skip=(0,1),start=2,level=.49)
    # Left throne, right crown, transverse pivot behind the saluting witness.
    left=add((0,-593),rot((-356,0),tilt))
    right=add((0,-593),rot((356,0),tilt))
    a,b=shift(left,0,357),shift(right,0,357)
    x,y=a; xr,yr=b
    with st.flat():
        P("M-68 12 L-41 -93 -12 -583 1 -642 18 -582 41 -90 79 12Z",D,K,6)
        I("M-23 -54 L0 -586 M16 -61 L7 -528",5.1,ASH)
        arch(left,right)
        E(0,-593,45,45,K,G,5)
        with at(0,-593,.61):device(1,W)
        for hook,bowl in [(left,a),(right,b)]:
            E(*hook,23,23,D,G,4)
            for m in [-1,1]:
                chainlink(hook,shift(bowl,197*m,-19),9,12,1,14,True)
            with at(*bowl,.714):tray()
        with at(*a):throne()
        # The right pan takes the weight after Sacks lets the line slip.
        flight=sat((u-1.71)/1.2)
        weight=shift(b,7,-14-1042*(1-flight**2)-43*B(u,2.92,3.4))
        with at(*weight,.89,-13+12*flight+5*B(u,2.92,3.52)):crown()
    # Step back to clear the throne, then bow from the hip, legs still planted.
    bow=S(u,1.11,2.22)
    p=st.pt(38-130*bow,-461+143*bow-17*B(u,.16,.72))
    s=.568*z
    if bow>.01:
        with at(*st.pt(38,-227),s):
            for m in [-1,1]:
                with at(0,0,m,0,1):
                    P("M-21 -34 L113 -52 139 404 63 401 18 149Z",K,D,5)
                    blade((91,9),(123,279),6,M)
                    with at(94,368,2,-3):shoe(0)
    witness(1,p,s,u*.5,-1,-5-29*bow,-16*bow,pants=bow<.01)
    wrist=st.pt(-48-48*bow,-326+141*bow)
    linehand=st.pt(147+34*bow,-352+91*bow+151*S(u,1.53,2.37))
    hook=st.pt(*shift(weight,23,-272))
    # Slack advances from his hand upwards as the weight is released.
    if u>1.08:
        chainlink(hook,(hook[0],-231),9,17,1)
        chainlink((st.pt(196)[0],-55),shift(linehand,41,0-395*S(u,1.84,2.79)),9,41,1)
    sleeve(p,s,-1,wrist,st.pt(-96,-183),'guard',-14+17*bow,1,1,-5-29*bow)
    sleeve(p,s,1,linehand,st.pt(128,-201),'fist' if u<1.85 else 'open',-49+39*bow,-1,1,-5-29*bow)
    # Sit, reach for the fur collar and get launched, in that order.
    land=1-S(u,-.22,.57)
    air=sat((u-3.39)/.82)
    q=key(u,(0,FLUNG),(.43,ROCK),(.78,ROYAL),(2.76,ROYAL),(3.26,BACK),(3.92,ROCK))
    hip=st.pt(x-501*land+62*air,y-133-107*B(u,-.34,.54)+18*B(u,.4,.83)-437*air)
    a=victim(q,*hip,z,-13*land+20*air,turn=0 if .42<u<3.32 else 1,shout=launch,wind=(-118,-54+414*air),armover=True,far_first=False)
    coll=B(u,.66,1.69)
    target=a.point((-59,-184))
    a.lock(1,L(a.wrist(1),target,coll),-1,a.point((-152,-75+21*coll)) if coll>.02 else None)
    a.draw()
    latch(shift(a.wrist(0),22*z,151*z),.62*z,3-S(u,3.19,3.48),a.wrist(0),st.pt(-728,43),-17)
    if u<1.4:chips(st.pt(x,y-72),u-.43,.72,415,21)
    else:chips(st.pt(xr,yr-39),u-2.89,.96,417,31)
    jerk(u,.47,hip,.71,91,.36)
    jerk(u,2.91,st.pt(xr,yr),1.02,101,.51)
    if air>0:
        dashlines(-87,63,1.09,H)
        v.drag=(1,-24*air)
    leaves(v.t,19,-111,47)


@recorded
def processor():
    # Dark accelerator board, hand-etched traces and a raised chip carrier.
    P("M-131 -96 L119 -96 139 -79 142 85 128 95 -125 94 -141 69 -142 -79Z",D,K,6)
    rect(-130,-85,131,82,K,ASH,2)
    P("M-117 93 L-109 112 -53 112 -49 106 -42 112 95 111 103 96Z",G,K,2)
    for j in range(27):
        blade((-102+7*j,95),(-100+7*j,107),2.8,K)
    for m in [-1,1]:
        with at(0,0,m,0,1):
            for j in range(6):
                y=-68+j*25
                rect(94,y-4,119,y+12,COAL,ASH,1.8)
                blade((95,y-2),(111,y-4),4,H)
                line([(57,y*.64),(76,y*.61),(83,y),(91,y)],G,1.5)
                E(84,y,2,2,W)
            rect(122,-77,129,70,M)
            for j in [-1,1]:
                E(126,75*j,5,5,D,H,1.8)
    chip()

def showcard(u,broken=False):
    side=-S(u,.03,.44) if broken else 0
    back=S(u,.01,.69)
    st=aisle(-156,1.28,893,293,-8+5*back)
    row(st,(0,1,2),start=3,level=.61)
    p=(398+46*back,212-14*back)
    z=1.41+.24*(1-back)
    with at(p[0]-27,1640,2.37):chest(2,1,False)
    # A hand turns its polished edge until the picture in it is visible.
    p0=(858,343 if broken else 667-326*back)
    size=1.38+.41*back
    tilt=-13+17*back
    if broken:tilt=5+8*back;size=1.79
    wrist=(p0[0]+64,p0[1]+130)
    witness(2,p,z,.49 if broken else u*.62,1,-6,7*side,side)
    sleeve(p,z,1,wrist,(802,759),'none',-56,-1,1.03)
    sleeve(p,z,-1,shift(p,97,356),(71,636),'open',-44,-1,.81)
    with at(*p0,size,tilt):
        P("M23 71 L32 96 60 104 103 76 124 48 132 69 116 103 84 128 50 146 4 123 -7 103Z",H,K,3.1)
        if broken:
            with clip("M-48 130 L52 -4 38 22 106 -31 91 -8 154 -62 154 138Z"):
                processor()
            I("M-34 107 L52 -4 38 22 106 -31 91 -8 140 -51",5.3,W)
            # The cut section is still falling out of his grasp.
            with at(-121*back,-51*back+592*u*u,1,-84*u):
                with clip("M-50 127 L41 -8 28 14 98 -39 81 -16 149 -65 148 -130 -163 -120 -145 133Z"):processor()
                blade((-41,98),(61,-35),5,H)
        else:
            processor()
            if u>.76:
                # A small moving glint across the manufacturer's logo.
                with clip("M-58 -57 L57 -57 57 55 -58 55Z"):
                    f=202*S(u,.76,1.21)
                    blade((-85+f,-68),(-149+f,102),24,alpha(W,.75))
        digit([(21,115),(23,85),(31,71),(46,59)],10,False)
        digit([(99,101),(124,49),(124,32),(113,30)],8,False)
        digit([(108,85),(131,62),(132,55),(122,50)],7,False)
    if broken:
        splinters((848,392),u,.53,73,17,-1)
        if u>.33:blade((480,183),(598,162),3.7,W)
        return
    if u<.46:
        # The pan kicks Dario up through the foreground. His next appearance
        # will be as the specular reflection in this very same piece of glass.
        k=u/.46
        d=victim(ROCK,153+261*k,671-1253*k,1.19,16+22*k,wind=(-116,327))
        chainlink(d.wrist(),(-67,1324-926*k),15,105,1)
        d.draw()
        v.drag=(0,-18*(1-k))
    if u>1.04:
        f=S(u,1.04,1.63)
        with at(*p0,size*(1+7.8*f),tilt*(1-f)):
            chip()
            with clip("M-39 -38 L39 -38 40 40 -39 41Z"):
                with at(0,-3,.29,-5):
                    mirror_ink(round(u*9),1)
                blade((-23,62),(35,-75),11,alpha(W,.49))
            I("M-43 -39 L41 -41 41 42 -43 42Z",1.8,G)
        v.blur=.067*B(u,1.14,1.68);v.center=p0
    else:glare(p[0]+22,p[1]-2,S(u,.56,1.07),1.19,-5)
    v.etch+=.21;v.fury=.31
    leaves(v.t,11,-187,93)

@recorded
def mirror_ink(frame,faceleft):
    u=frame/9.
    # Only the moving face, shoulders and cape. The chain on the real hand is unique.
    rect(-208,-195,205,200,ASH)
    bust(1,11*sin(3*u),-1+8*sin(4*u),1.09,14*cos(u*3.),1,3,look=-9*cos(u*2),
         arm=False,broken=True,anger=1,shout=.26+.74*B(u,1.72,3.35),body=-7,
         wind=(0,0),lid=.76*B(u,2.49,2.7),flip=-1 if faceleft else 1)

# Eight panels in a shallow octagon. The middle stays open for the prisoner.
MIRRORS=((-466,-177,-21),(-228,-244,-8),(99,-263,3),(337,-205,12),
         (476,-14,16),(311,228,9),(-296,214,-11),(-503,31,-24))

def wafer(u,j,center=(640,350),shatter=0,split=0):
    x,y,angle=MIRRORS[j]
    n=S(u,1.36+.032*j,2.23+.032*j)
    jerk0=B(u,2.21+.04*j,3.13+.023*j)
    slant=.82+.12*cos(j*1.6)
    parts=sat((shatter-.035*j)*.96)
    if j==4 and u>=3.18:parts=max(parts,S(u,3.18,3.82))
    s=1.01+1.47*(1-n)+.08*jerk0-.32*parts
    a=angle*(.84+.17*n)+(-139 if j%2 else 161)*parts
    p=shift(center,x*(1+1.7*(1-n)+parts*.8),y*(1+2.48*(1-n)+parts*.4)+187*parts**2)
    if out(p,211*s,220*s):return
    with at(*p,s*slant,a,s):
        # Chassis thickness and the opposed contact fingers give every mirror depth.
        P("M-136 -97 L124 -100 150 -71 153 101 -128 111 -142 88Z",K,K,6)
        rect(-136,-98,135,96,D,G,3)
        for m in [-1,1]:
            with at(0,0,1,0,m):
                for i in range(13):
                    xx=-119+19*i
                    blade((xx,88),(xx+3,112),6,M)
                    blade((xx,90),(xx+1,104),2,H)
        with clip("M-123 -83 L119 -83 123 82 -119 83Z"):
            with at(0,2,.84,-.6*angle):
                mirror_ink(round(u*9),1)
            # As the camera passes, a white ribbon slides across the glass.
            q=73*sin(u*2+j)
            blade((45+q,-146),(-118+q,124),47,alpha(W,.45))
            blade((83+q,-146),(-77+q,124),11,alpha(W,.63))
            blade((-131,-65),(-92,95),9,alpha(K,.25))
            if j==4 and u>=3.14:
                rent((-52,15),318,24,18,aspect=.73,white=True)
            if shatter>0:
                for m in (-1,1):
                    if m==1 and split<=0:continue
                    blade((-151,-104*m),(163,m*127),17,K)
                    blade((-151,-109*m),(163,m*126),7,H)
        I("M-125 -85 L121 -86 122 82 -120 85Z",2.5,H)
        with at(98,61,.38):
            rect(-55,-51,61,43,K)
            device(2,W)

def fragments(p,t,n=27,scale=1,seed=58,direction=1):
    g=rnd(seed)
    if not 0<t<2.89:return
    t*=PERIOD
    for j in range(n):
        x=p[0]+direction*(g.uniform(-36,29)+g.uniform(-62,1326)*t)
        y=p[1]+g.uniform(-63,48)+g.uniform(-1044,442)*t+1166*t*t
        a=g.uniform(-76,234)+t*g.uniform(-337,347)
        k=scale*g.uniform(.38,1.57)
        with at(x,y,k,a):
            P("M-26 -1 L12 -17 42 -4 -9 17 -13 4Z",G if j%2 else K,K,2.1)
            F("M-9 14 L4 -4 30 -2Z M-22 -1 L11 -15 4 -7Z",W)
            blade((-32,-1),(29,-11),2.4,H)

def corridor(u,duck=0,broken=0):
    z=1.14+.21*S(u,2.3,3.18)-.14*duck
    st=aisle(43,.71,599,304,-4+7*S(u,2,3.49))
    row(st,(0,1),start=3,level=.63)
    for i in (0,1,2,3,4,5,6,7):wafer(u,i,shatter=broken,split=broken-.51)
    # The chain and forearm never appear in a mirror.
    press=S(u,2.43,3.23)
    d=Actor(1,586+71*press+69*duck,440+109*duck+33*B(u,1.4,2.5),
            key(u,(1.38,BACK),(2.27,BLOCK),(2.71,ARMED),(3.21,STRETCH),(4.41,BACK)) if duck<=0 else between(duck,0,1,BACK,KNEEL),
            z,1,-11+12*press-9*duck,True,turn=1 if press<.42 else 2,
            arms=(1,1.21),gear=('claw','fist'),wind=(-223,-71+161*duck),broken=True,level=3,shout=press)
    hitpoint=(1019,338)
    if 2.5<=u<4.4 and not duck:
        contact(d,1,L(d.wrist(),hitpoint,B(u,2.51,3.96)**.7),1.3)
    a=d.wrist(0)
    latch(shift(a,-337,271-133*press),.69,2-S(u,3.41,3.91),(-93,711),a,-19+11*press)
    d.draw()
    if 3.07<u<4.4:
        buckle(hitpoint,u-3.19,1.02,-27,551,.66,.61)
        fragments(hitpoint,u-3.14,31)
        if u>3.27:
            for i in [-1,1]:
                with at(0,0,1):
                    cut((978,370),(1341,349+143*i),7,rnd(66+i),H)
    v.etch+=.32;v.fury+=.31

def shutter(u):
    if u<1.58:showcard(u)
    else:corridor(u)


def razor(base,theta,extend,q):
    # An improvised blade, made of the broken bevel from the preceding mirror.
    with at(*base,extend,theta):
        P("M-51 -12 L68 -16 152 -39 258 -36 395 -50 479 -40 571 -49 516 -14 237 16 249 9 119 22 59 13 -52 11Z",H,K,6)
        F("M-48 -8 L82 -11 155 -36 270 -30 541 -43 485 -21 239 -8 155 5 77 3 -45 7Z",D)
        blade((68,10),(476,-31),12,W)
        blade((51,15),(223,7),4,K)
        for j in range(7):
            x=112+20*j
            blade((x,-18),(x+54,-32),6,ASH)
        if q<.8:
            with clip("M210 -27 L393 -41 349 -9 219 -1Z"):
                with at(282,-17,.38,-theta):
                    mirror_ink(32,1)
        blade((215,-31),(504,-53),6,H)
        P("M-38 -18 L27 -17 48 -19 53 20 -42 17Z",D,K,4)
        for j in range(6):blade((-36+j*13,16),(-29+j*13,-18),3,M)
        for x in (46,82):blade((x,-17),(x+6,17),7,W)

def shears(u):
    st=aisle(188,1.12,739,286,9-13*u)
    row(st,(0,1,2,3),start=3,level=.52)
    t=S(u,.08,.68)
    s=S(u,.74,1.54)
    p=(789-163*t,195+13*t-27*s)
    z=1.49-.32*s
    with at(650,1380,2.06):chest(3,.97,False,-1)
    witness(3,p,z,.4+u*.31,-1,11-12*t,7-18*t)
    for m in [-1,1]:
        k=S(u,.68+.15*m,1.43+.15*m)
        q=shift(p,m*(219-417*t+544*k),422-138*t+102*k+21*m)
        elbow=shift(p,m*(312-143*t+56*k),422+62*m*k)
        # Opposite forearms cross, both slivers remain attached at the hilt.
        turn=-71*t+138*k
        theta=(-59+turn) if m>0 else (-121-turn)
        tip=add(q,rot((89,4),theta))
        razor(tip,theta,.91+.43*k,u)
        sleeve(p,z,m,q,elbow,'fist',theta,m,.93)
    if u<.63:
        fragments((113,391),u+.062,26,.81,43,1)
        if u<.44:
            with at(273+1429*u,396-609*u,2.3-3*u,244*u):
                P("M-132 -32 L-13 -104 144 -30 27 58 -49 23Z",ASH,K,5)
                with clip("M-131 -29 L-12 -97 140 -30 23 53 -46 22Z"):
                    mirror_ink(33,0)
                blade((-134,-36),(21,-99),13,W)
    else:
        glare(p[0]-68,p[1]-6,S(u,.77,1.12),.82,-9)
        for m in [-1,1]:
            swing(shift(p,14,372),459,-94+31*m,-92+108*m,uat(u,.78+.09*m,1.51+.09*m),26,.99,11*m)
    v.fury=.45+.36*s;v.etch+=.39
    leaves(v.t,23,377,739)
    if u>1.09:v.blur=.081*s;v.center=(630,456)

def slash(i,u,y=331):
    """A leading edge cuts the panels. The second stroke intersects it."""
    if u<-.37 or u>1.29:return
    m=1 if not i else -1
    t=sat((u+.24)/.61)
    a=(648+994*m*(1-2*t),y-584*(1-2*t))
    g=rnd(459+i)
    if u<.9:
        with at(647,y,1,-31*m):
            w=48*(1-S(u,.07,.89))+3
            end=1200*m*(1-2*t)
            for j in range(13):
                off=g.uniform(-1,1)*w*1.16
                cut((1352*m,off),(end+g.uniform(-167,176),g.uniform(-7,7)),g.uniform(2,17),g,H if j%2 else K)
            blade((1140*m,1),(end,0),w*2.21,K)
            blade((1140*m,0),(end,0),w*.89,W)
            blade((end,0),(1161*m,0),w*.5,W)
            blade((end,0),(-140*m,0),w*.16,K)
        if u<.33:
            strike(a,t*.44,136,-28*m,W,42+i)
    if 0<=u<1.23:
        fragments((649,341),u,27,.94,i+711,m)
        bleed((643,311),u,.88,161 if m==1 else 31,W,171+i,34)
        jerk(u,0,(660,311),.97,31*m,.39)

def crossing(u):
    if u<1.33:
        shears(u)
    elif u<2.96:
        t=u-1.33
        duck=S(t,-.04,.41)
        corridor(4.13+t,duck,max(0,t-.24))
        slash(0,t-.26)
        slash(1,t-.85)
        if .74<t<1.52:
            # Crisp afterimages hold the intersection as the prisoner slips through.
            for m in (-1,1):
                a=(348,353-164*m);b=(925,353+164*m)
                blade(a,b,23,K)
                blade(a,b,13,W)
                blade(shift(b,0,8),shift(a,0,8),4.4,W)
            v.blur*=.36
            v.center=(637,322)
        if t>.83:
            with at(631+84*t,227,1.91-.43*t,3):
                if t>1.27:
                    s=S(t,1.27,1.71)
                    with at(477-275*s,142-53*s,.47+.56*s,-25+34*s):
                        processor()
                    blade((-84,-128),(377,146),12,W)
    else:
        t=u-2.96
        showcard(t,True)
        if t<.32:slash(1,2.22*t+.04,282)
        if t>.64:
            # Pull the darkened catches through the cut instead of wiping to a fresh logo.
            k=S(t,.62,1.22)
            x,y=1562-1088*k,839-357*k
            latch((x,y),1.56,1-S(t,.59,.86),(x-1512,y-592),(x+612,y+151),17)
            v.drag=(-21*k,-11*k)


def shirtsleeve(p,z,m,elbow,wrist,kind='open',pitch=None,handed=1,magnify=1,bank=0,folded=False):
    shoulder=add(p,rot((152*m*z,181*z),bank))
    # End the black sleeve above the elbow. Remaining forearm is articulated.
    if folded:
        w1,w2,w3=1.71*z*1.05,1.71*z*1.04,1.71*z*1.24*magnify
        with cone(shoulder,elbow,w1*handed,w2*handed):
            upper(1)
    else:
        limb((shoulder,elbow,wrist),0,1.71*z,1,kind,(1.05,1.04,1.24*magnify),handed,pitch)
    with cone(shoulder,elbow,z*handed,z*handed):
        P("M-35 -53 Q-12 -104 38 -86 L74 -85 61 -37 66 -10 63 33 72 83 40 72 27 76 -8 66 -42 41Z",K,K,4.51)
        F("M-27 -39 L14 -78 52 -69 7 -66 57 -52 30 -51 54 -39 12 -54Z M57 12 L33 42 60 35 54 58 13 39Z",COAL)
        qink((58,-81),(51,-27),(65,63),2.8,ASH)
        blade((-17,-65),(23,-87),4.1,H)
    if folded:
        # The near forearm cuts in front of the sleeve when the elbow bends back.
        with cone(elbow,wrist,w2*handed,w3*handed):
            fore(1)
        grip(kind,False,elbow,wrist,w3,handed,pitch)

@recorded
def ada_die():
    # White lettering on a soot-black brass slide. It fits the four ivory windows.
    p="M-98 -22 L90 -22 98 -13 98 19 93 23 -89 23 -98 18Z"
    P(p,D,K,2.93)
    I("M-94 15 L-94 -18 88 -18 94 -13 94 17 63 19",1.37,H)
    blade((-93,19),(73,19),1.85,G)
    for m in (-1,1):
        E(87*m,0,3.41,3.41,K,ASH,1.12)
        seg(87*m-1.9,0,87*m+2,0,H,1.2)
    with at(0,0,1,-.64):
        # Engrave the counterforms too, so the label degrades with the metal.
        I("M-58 -8 L-63 -12 -72 -12 -77 -7 -77 6 -73 11 -61 11 -58 9 -58 1 -67 1 M-49 11 L-49 -12 -37 -12 -33 -9 -33 -3 -37 0 -49 0 M-25 -12 L-7 -12 M-16 -12 L-16 11 M-3 2 L5 2",4.75,BONE)
        I("M11 11 L19 -12 22 -12 30 11 M14 4 L27 4 M52 -13 L52 11 M51 -2 Q36 -10 36 4 Q36 15 51 9 M61 -4 Q76 -10 76 0 L76 11 M75 2 Q58 -1 61 8 Q63 14 76 8",4.5,BONE)
        nib(34,-12,-13,6,.77,3,2.3,M)

def open_die(pos,size,angle,t):
    # A concealed slide throws from left to right only after the fourth click.
    if t<=0:return
    with at(*pos,size,angle):
        with clip("M-102 -25 L103 -25 103 26 -102 26Z"):
            with at(-202*(1-t),0):
                ada_die()
                if t<1:blade((88,-23),(94,27),4.85,W)

def click(clock):
    u=min(2.08,clock*1.22)
    reveal=S(clock,1.65,2.04)
    release=S(clock,1.86,2.62)
    arrive=S(u,-.12,.54)
    roll=S(u,.25,1.05)
    press=S(u,1.33,1.7)
    zoom=S(u,1.07,1.53)
    st=aisle(-224,1.08,688,331,1-6*arrive)
    row(st,(0,1,4),start=5,level=.62)
    with at(889,1512,2.41):chest(4,1,False,1)
    p=(970-119*arrive+206*zoom,271-42*arrive-123*zoom)
    z=1.54+.048*roll+.26*zoom
    witness(4,p,z,.36+u*.39,1,-4+5*roll,4+13*roll-3*press)
    # Both of his hands stay on the shackle. The thumb works the spring tab.
    k=(611+94*arrive-4*zoom-37*release,591-46*arrive-152*zoom+12*release)
    s=1.44+.45*arrive+1.14*zoom+.151*release
    ang0=16-22*arrive+7*press-4.2*release
    def point(x,y):
        return add(k,rot((x*s,y*s),ang0))
    left=point(-127,45);right=point(132,34)
    shirtsleeve(p,z,-1,shift(p,-381,546),left,'none',0,1,1.07)
    shirtsleeve(p,z,1,shift(p,321,512),right,'none',180,-1,1.06)
    toggle=(67-46*press,-83+31*press)
    with at(*k,s,ang0):
        P("M60 -22 L99 -25 105 -51 88 -62 78 -58 75 -39Z",H,K,5)
        for m in (-1,1):
            with at(119*m,26,m,0,1):
                P("M0 13 L-24 7 -26 -35 -7 -61 15 -53 19 -29 24 -4 23 29 -8 39Z",H,K,2.41)
                nib(-4,9,-41,16,1.12,5,2.7,M)
    charge=4*S(u,1.58,2.04)
    latch(k,s,charge,(-316,284-75*arrive),(1632,692-329*arrive),ang0)
    open_die(k,s,ang0,reveal)
    with at(*k,s,ang0):
        with at(69,-38,1,-7-72*press):
            P("M-12 4 L-12 -36 -21 -42 -21 -55 19 -55 17 -42 9 -39 11 6Z",K,H,2.62)
            blade((-15,-49),(15,-50),5.13,H)
        # The thenar masses wrap the steel. Chain goes behind the palms.
        for m in (-1,1):
            with at(120*m,4,m,0,1):
                P("M-12 26 Q-2 20 1 -14 L-5 -21 6 -40 15 -45 33 -28 43 -5 50 21 50 46 37 52 31 43 16 48 -6 46 -23 37Z",H,K,3.2)
                F("M-2 38 Q21 33 19 8 L16 -13 32 -22 23 4 27 19 45 20 33 31 40 43 20 34 8 42Z",ASH)
                F("M7 -13 L18 -36 32 -18 23 -22 12 -6 16 14Z",W)
                qink((3,24),(22,16),(11,-8),2.1)
                nib(44,14,154,12,1.19,4,2.9,D)
            with at(113*m,36,m,0,1):
                for j in range(3):
                    x=-15*j
                    digit([(4,15),(x+12,23),(x-2,15),(x-3,2)],7.8-j*.5,False)
        P("M127 18 L138 3 154 -12 150 -34 126 -66 122 -41 116 -39 112 -17 103 -12Z",W,K,2.5)
        digit([(128,-11),(109-29*press,-46+9*press),(97-41*press,-75+31*press),toggle],15.2,False)
        digit([(-123,-7),(-128,-38),(-106,-62),(-82,-46)],12.83,False)
        if press>.32:
            for j in range(4):
                g=charge-j
                if 0<g<1:
                    x=-77+51*j
                    blade((x,3),(x+31,-162*g),13,W)
                    E(x,0,17,17,W)
    if u>.71:
        # Just short. His index almost touches the descending switch.
        reach=S(u,.81,1.67)-.82*S(clock,1.51,2.22)
        tip=shift(point(*toggle),-478+412*reach,-59+56*reach)
        w=shift(tip,-258,17)
        limb(((-571,241),(-226,488),w),1,2.77,1,'point',(1.03,1.19,1.01),1,4)
        if u>1.53:bleed(tip,u-1.57,.41,-167,W,961,14)
    jerk(u,1.61,point(*toggle),.57,49,.28)
    v.center=k
    if u<.39:v.drag=(-14*(1-arrive),-4)
    v.etch+=.18;v.fury+=.17
    if clock>1.67:
        glare(*point(-78+137*reveal,-18),S(clock,1.72,2.31),.8,ang0)
    # Show the finished nameplate sharply while the black sleeve recoils.
    v.blur+=.041*B(clock,1.66,2.07)
    v.drag=(0,9*B(clock,2.53,2.76))

def reopened(u):
    f=S(u,.06,.68)
    run=S(u,.58,1.74)
    z=.744-.071*f+.27*run
    st=aisle(4+236*run,z,621+39*run,306,5-9*run)
    seat(st,6,0,False,.89)
    for i in (5,4,3,2,1,0):
        x,y,k=st.cam.foot(*BAYS[i])
        if i>3:
            seat(st,i,.99 if i==4 else .52*S(u,.78,1.66),False,.51)
            continue
        t=u-(3-i)*.056
        lift=S(t,-.06,.47)
        seat(st,i,.89*lift,False,.18)
        # Emergence is registered to the mouth of the same door.
        with at(x,y,k):
            if lift>.28:
                with clip("M-184 -661 L193 -648 184 7 -180 8Z"):
                    point=(53*(1-lift),-397-69*lift)
                    witness(i,point,.54,.33+lift*.41,1 if not i%2 else -1,3-6*lift,pants=True)
                    if i==2:
                        sleeve(point,.54,1,(59,-323),(88,-268),'pinch',-53)
                        with at(68,-344,.47,2):
                            with clip("M-101 126 L132 -66 153 129Z"):processor()
                    if i==3:
                        for m in [-1,1]:
                            sleeve(point,.54,m,(69*m,-301),(104*m,-213),'fist',-51 if m>0 else -133)
                            razor((82*m,-307),-67 if m==1 else -115,.25,1)
                blade((-134,-419),(-98,-657),7,H)
            for m in [-1,1]:
                q=L((42*m,-311),(191*m,-353+83*m),lift)
                blade((49*m,-211),q,7,W)
            if lift<.5:continue
            with at(0,-143,.81,-4):
                E(0,0,72,68,K,G,4)
                device(i,W)
        if t<.86:chips((x,y),t,k*.64,189+i,13)
    # The hand still has the full latch. He turns towards the only open arms.
    dx=-38+611*run
    q=key(u,(0,UP),(.47,BACK),(.81,BEND),(1.23,RUN),(1.89,RUN))
    if u>.77:
        move=sprint((dx-70)/657)
        q=interpolate(q,move,S(u,.77,1.16))
    d=st.guy(1,dx,q,flip=1,turn=0 if u<.5 else 2,broken=1,gear=('claw','open'),level=3,
             wind=(-247-113*run,73*sin(3*u)),shout=.9,gaze=9)
    tip=d.wrist(1)
    catch=shift(tip,-186*z,161*z)
    latch(catch,.67*z,4,st.pt(dx-714,18),tip,-21)
    open_die(catch,.67*z,-21,1)
    d.draw()
    if u>.72:
        chips(st.pt(dx-54),u-.72,z*.58,119,21)
        v.drag=(17*B(u,.7,1.87),-4)
    if u>1.27:
        # Two open palms reach out of frame before the reverse shot of the cap.
        for m in [-1,1]:
            x=1504-313*S(u,1.21,1.92)
            limb(((1589,389),(1468,334+m*127),(x,397+m*98)),0,1.23,1,'open',(1.08,1.13,1.17),m,179+17*m)
    if u<.64:
        jerk(u,.17,(609,352),.67,24,.37)
    leaves(v.t,24,223,723)
    v.fury+=.19

def restore(u):
    if u<2.68:click(u)
    else:reopened((u-2.68)*(1.87/1.32))


def welcome(u):
    f=S(u,-.05,.72)
    catch=S(u,.61,1.24)
    st=aisle(183,.95,623,312,6-8*f)
    row(st,(0,1,3,5),start=6,level=.46)
    with at(762,1339,2.12):chest(5,.96,False,-1)
    p=(776-142*f,224+14*catch)
    z=1.49+.26*catch
    witness(5,p,z,u*.79,-1,7-12*f,6-11*catch)
    for m in [-1,1]:
        w=shift(p,m*(661-202*f-219*catch),139+47*f+186*catch)
        e=shift(p,m*(397+122*f-169*catch),496-54*f)
        shirtsleeve(p,z,m,e,w,'open',-41 if m<0 else -139,-m,1.5+catch*.21)
    # Unbroken cap silhouette over the open arms.
    if u>.48:
        with at(1323-1620*(1-catch),867-173*catch,3.2,-19):
            rag((-86,24),(78,-88),(-122,-56),(-163,-136),27,47,u,.21)
        p1=(42+531*catch,960-383*catch)
        from face import coils
        with at(*p1,1.78+.81*catch,-7):
            E(0,1,91,109,K,K,3)
            coils()
            with at(0,18,.89,180,.85):coils(2)
            for j in (-1,1):
                with at(79*j,94,.93*j,-14*j,1):fur(3+j)
    v.center=p;v.fury=.36
    v.blur=.069*B(u,.27,1.19)
    leaves(v.t,24,-141,809)

def doorway(track,z,bottom,bank,open0=1,light=1):
    # Reverse long shot down the same aisle. The seventh bay now provides
    # the local floor plane. The split lid keeps its hinge on camera left.
    st=aisle(track,z,bottom,306,bank)
    with st.flat():
        for m in [-1,1]:
            with at(547*m,-26,.92):
                chest(4+(m==1),.76 if m>0 else .35,False,-m,.49)
            with at(333*m,21,.82):
                block(13*m,-23,.87,-11*m)
                block(-6,2,1.29,7*m)
        floor_shadow(0,6,1.08,217,32,.89)
        with at(0,0,1.14):
            chest(6,open0,False,1)
            if light<1:
                from caskets import LIP
                P(LIP,alpha(K,.98*(1-light)),None)
                blade((-123,-426),(-90,-589),7,H)
    return st

# Two standing contact poses. Keep his cheek just outside the white cap.
CATCH=pose((73,-144),(125,-210,13),(133,-117,187,-60,225,-124),(-1,-146,51,-67,196,-127),
           (121,53,149,176,0),(-83,98,-109,172,9),203)
CLASP=pose((58,-151),(93,-225,17),(129,-129,214,-70,223,-159),(-9,-151,57,-89,197,-120),
           (92,103,122,185,0),(-72,86,-141,184,0),212)

def pivot_feet(st,p,z,t,turn):
    # The outside foot steps round the fixed inside shoe. As weight changes,
    # the old pivot foot can swing through. No change of leg length with camera depth.
    for m in (1,-1):
        start,stop=(1.12,1.84) if m==1 else (1.58,2.19)
        tip=S(t,start,stop)
        step=B(t,start,stop)
        slide=S(t,2.35,2.84) if m==1 else S(t,2.67,3.07)
        heel=st.pt(mix(123+62*m,-203-61*m,tip)-156*slide,
                   -28-(52 if m==1 else 27)*step-37*B(slide,0,1))
        hip=shift(p,m*(31-62*turn)*z,214*z)
        knee=ik(hip,heel,114*z,118*z,-m*cos(pi*tip))
        for j,(a,b) in enumerate(((hip,knee),(knee,heel))):
            size=(.64 if j==0 else .54)*z
            with cone(a,b,size,.9*size):
                P("M-18 -42 Q10 -57 72 -40 L95 -43 113 -27 117 30 102 49 76 41 34 47 -19 41Z",D,K,5.2)
                F("M-5 -35 L34 -45 16 -36 92 -32 97 5 61 -10 74 1 35 6 87 24 39 37 -21 38Z",K)
                I("M24 39 L74 28 47 18 M91 -32 L75 -29",2.19,COAL)
                blade((91,-40),(48,-32),2.57,ASH)
        with at(*heel,-1.07*z if tip>.57 else 1.07*z,18*step*m,1.07*z):
            shoe(0)

def embrace(u):
    if u<1.14:
        welcome(u)
        return
    t=u-1.14
    # Shoulder catch, two pats, a half-turn around planted feet, then a parting tug.
    cushion=B(t,.14,.83)
    run=S(t,-.17,.52)
    turn=S(t,1.04,2.22)
    leave=S(t,2.39,2.98)
    bright=S(t,1.91,2.81)
    close=S(t,.17,.56)*(1-S(t,1.4,2.13))
    z=1.38-.29*run+.64*close+.08*turn
    st=doorway(-124+156*run-34*turn,z,753-72*run+263*close,5-8*turn,.85+.15*turn,bright)
    pivot=turn*pi
    cx=123*cos(pivot)-81*turn-146*leave
    czoom=z*.536
    cy=-454+16*cushion+12*sin(pivot)
    p=st.pt(cx,cy)
    # Stand, lean into the shoulder, close both arms, change weight and let go.
    press=S(t,.39,.74)*(1-S(t,1.19,1.62))
    offset=-457+342*run+29*press+110*turn
    q=key(t,(0,RUN),(.47,CATCH),(.75,CLASP),(1.25,CLASP),(1.63,CATCH),
          (2.08,ORDER),(2.56,WAIT),(2.96,BACK))
    d=st.guy(1,offset,q,y=-19*B(t,.02,.44),flip=1,turn=1 if t<1.53 else 0,
        r=-6*(1-run)-2*turn,broken=1,level=3,wind=(-316+171*turn,81*press),
        gear=('open','claw'),blink=.9*press,smile=.52*press,anger=.24+bright*.73,gaze=-8*turn)
    active=run*(1-S(t,1.32,1.86))
    for j,(fx,s) in enumerate(((29,-1),(-228,1))):
        shoe0=st.pt(fx,-27-24*B(t,.18,.51)*j)
        d.plant(j,L(d.foot(j),shoe0,active),s,d.q[4+j][-1]*(1-active))
    b1=d.point((4,-109))
    for i,(dx,dy) in enumerate(((41,144),(-33,191))):
        point=L(d.wrist(i),shift(p,dx*z,dy*z),active)
        a=d.point(d.q[i+2][0])
        if dist(a,point)>244*z:point=plus(a,unit(a,point),244*z)
        d.lock(i,point,1)
    pivot_feet(st,p,z,t,turn)
    bank=6-13*turn-15*active
    # Back arm passes behind him, near arm crosses in front of the mantle.
    def friend():
        witness(5,p,czoom,.71-.59*cushion,-1 if turn<.55 else 1,bank,-4+14*active+14*turn)
        if turn<.31:
            shirtsleeve(p,czoom,1,shift(p,135*z,201*z),shift(p,21*z,205*z),'guard',174,1,.85,bank)
        else:
            shirtsleeve(p,czoom,-1,shift(p,-129*z,184*z),shift(p,-111*z,270*z),'guard',94,1,.87,bank)
    if turn<.31 or turn>.66:friend()
    d.draw(armover=False)
    if .31<=turn<=.66:
        # For four frames the back of his black shirt turns through camera.
        with at(*p,czoom,bank):
            P("M-224 237 Q-208 151 -68 126 L-47 66 47 60 68 120 Q227 148 218 231 L145 483 11 466 -145 482Z",K,K,4)
            I("M-194 168 L-131 157 -96 166 M-64 128 Q-3 157 59 119 M-148 404 L36 364 18 383 102 363",4,COAL)
            P("M-86 -22 Q-77 -124 -1 -105 Q83 -117 94 -13 L81 36 45 96 27 71 -53 77 -81 40Z",D,K,3)
            P("M-91 7 Q-112 -101 -12 -117 Q80 -122 103 -34 L136 4 78 -2 61 -32 54 -2 18 1Z",SALT,K,4)
            qink((-62,-82),(1,-73),(74,-94),4,M)
    chainlink(d.wrist(0),st.pt(110*turn-87,0),9,67,1)
    paw=shift(b1,42*z*cos(pivot),18*z)
    # Pat, lift, pat. A final pinch straightens the collar on his way out.
    pat=B(t,.49,.89)+B(t,.89,1.28)
    paw=shift(paw,-21*pat*z,-37*pat*z)
    if turn>.53:
        paw=L(paw,shift(d.head(),-88*z,116*z),S(turn,.53,1))
    wrist=L(shift(p,-174*z,276*z),paw,S(t,.03,.44))
    wrist=shift(wrist,(-166*leave+83*leave*leave)*z,145*leave*z)
    m=-1 if turn<.49 else 1
    shoulder=add(p,rot((152*m*czoom,181*czoom),bank))
    span=233*czoom
    if dist(shoulder,wrist)>span*1.94:
        wrist=plus(shoulder,unit(shoulder,wrist),span*1.94)
    elbow=ik(shoulder,wrist,span,span*.98,m)
    if m>0:
        # Foreshortening as the elbow points towards the lens on the collar tug.
        elbow=shift(p,(83+54*leave)*z,(200+25*leave)*z)
    if .31<=turn<=.66:
        wrist=shift(p,144*m*z,245*z)
        elbow=shift(p,183*m*z,173*z)
    pitch=(196-23*pat) if m<0 else (-23+112*leave)
    shirtsleeve(p,czoom,m,elbow,wrist,'pinch' if turn>.84 and leave<.71 else 'guard',pitch,m,1.04,bank,folded=(m>0))
    if turn>.75 and leave<.54:
        q=shift(d.head(),-61*z,87*z)
        with at(*q,.63*z,11-25*B(t,2,2.65)):fur(17)
    if t<1.4:
        chips(st.pt(offset-61),t-.38,.75,729,18)
        for beat0 in (.47,.88,1.25):
            if beat0<t<beat0+.24:
                for m in (-1,1):
                    blade(shift(wrist,-62,0),shift(wrist,-148,36*m),8,W)
    v.drag=(21*B(t,1.17,2.11),0)
    v.fury=.29+turn*.11
    v.etch+=.16
    leaves(v.t,17,151,240)

