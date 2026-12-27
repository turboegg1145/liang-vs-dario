"""Six oaths and an unclaimed seat. All seven recesses are fixed in court space.
The soles of a standing figure share y=0 with the base of the corresponding box.
"""
from arena import *
from writ import device, page3

BAYS=((-565,-201),(565,-201),(-471,176),(471,176),(-348,640),(348,640),(0,923))
HEWN='M-80 2 L-138 -436 -89 -603 86 -609 142 -446 78 0Z'
LIP='M-66 -14 L-121 -435 -78 -588 75 -592 125 -442 65 -14Z'
HOLLOW='M-51 -28 L-106 -431 -66 -568 61 -574 110 -438 51 -30Z'

@recorded
def planks(i):
    """Taper, wood relief and old iron straps. There is no flat pillar underneath."""
    g=rnd(798+i)
    P(HEWN,COAL,K,7)
    P(LIP,D,K,5)
    with clip(LIP):
        for k in range(6):
            x=-129+42*k
            poly([(x+1,-606),(x+45,-608),(x+33,-2),(x-5,1)],g.choice((K,'1b1a20','101216',D)),K,4)
            blade((x+4,-571),(x-5,-51),g.uniform(1,4),ASH)
        for k in range(38):
            x=g.uniform(-114,117)
            y=g.uniform(-594,-41)
            cut((x,y),(x-g.uniform(1,8),y+g.uniform(18,278)),g.uniform(1.2,6),g,g.choice([K,K,COAL,ASH]))
        for k in range(3):
            x,y=g.uniform(-56,65),g.uniform(-488,-167)
            with at(x,y,1,g.uniform(-8,5)):
                I("M-4 -67 Q-3 -24 -10 -1 Q-7 12 -5 15 Q4 36 3 68 M7 -25 Q11 17 -1 21 Q-10 7 2 -14",1.3,ASH)
                F("M4 -9 L9 -1 -2 20 -5 3Z")
    I("M-71 -15 L-125 -433 -78 -591 79 -594 125 -454 M-135 -437 L-90 -602 84 -608",3.4,H)
    I("M79 -13 L142 -446 87 -603 M-70 -16 L-52 -3 78 0",6,K)
    for y,w in [(-543,115),(-497,125),(-125,106),(-70,99)]:
        with at(0,y,w/121,-1,1):
            P("M-120 -13 L126 -14 122 10 42 13 12 12 -119 14Z",D,K,4.7)
            F("M-117 -10 L-72 -11 -83 7 -115 10Z M-45 -10 L-22 -11 -46 6 -69 8Z",ASH)
            blade((-113,-10),(123,-11),5.2,W)
            for x in range(-98,120,49):
                E(x,0,6,6,K,M,1.6)
                blade((x-3,-1),(x+4,-3),4.22,H)
    for x,y in [(-113,-404),(-96,-209),(117,-417),(91,-211)]:
        with at(x,y,.97,9 if x>0 else -9):
            P("M-11 -35 L13 -33 15 -20 12 40 -15 38 -17 -11Z",M,K,5)
            rect(-11,-21,11,22,K)
            I("M-13 -26 L14 -27 M-13 -19 L14 -20 M-14 22 L14 23",2.3,H)
            ring(3,25,13,27,K,12)
            I("M-8 35 Q-13 8 3 0 M3 54 L9 50 14 39",2.75,H)
    nib(63,-138,115,54,1.7,6,3.1,G)
    nib(-75,-590,-22,61,1.75,8,3.3,K)

@recorded
def writ_seal(i,full=True):
    if full:
        for s in [-1,1]:
            with at(-5,-330,1,38*s):
                P("M-19 -155 L25 -153 22 -21 25 146 -21 154 -17 -43Z",G,K,4)
                blade((-14,-145),(-13,151),5,W)
                for j in [-1,1]:blade((13,j*81),(14,j*151),3.4,K)
        P("M-42 -526 L56 -517 55 -444 75 -401 70 -242 42 -224 44 -105 15 -120 -8 -107 -22 -121 -43 -103 -39 -233 -73 -260 -78 -407 -44 -429Z",SALT,K,4.45)
        I("M-35 -514 L46 -506 43 -439 M34 -224 L34 -133 -31 -128 -30 -214 M-69 -394 L-53 -409 M61 -393 L66 -266",2.7,M)
        for j in range(6):
            y=-482+j*8
            blade((-27,y),(35-7*(j%3),y+4),3+(j%2),D)
        for j in range(4):
            blade((-26,-149-17*j),(26,-157-17*j),6,K)
            blade((-18,-156-17*j),(33,-170-17*j),2,M)
    with at(-2,-332,1,-2):
        E(0,0,78,78,K if not full else BONE,K,5.6)
        ring(0,0,68,68,D if full else ASH,2.2)
        device(i,K if full else SALT)
        for j in range(12):
            with at(0,0,1,30*j):blade((0,-74),(1,-65),2,D if full else W)

@recorded
def empty(i):
    P(HEWN,D,K,8)
    P(LIP,K,ASH,4.5)
    P(HOLLOW,COAL,K,3)
    with clip(HOLLOW):
        g=rnd(703+i)
        for j in range(11):
            y=10-63*j
            P(f"M-120 {y} L-15 {y-26} 3 {y+2} 104 {y-17} 119 {y+28} 41 {y+42} 13 {y+19} -68 {y+60} -125 {y+39}Z",D,None)
            blade((-131,y-6),(-15,y-26),g.uniform(1.8,5.4),G)
        for k in [-1,1]:
            with at(0,0,k,0,1):
                P("M49 -593 L132 -443 73 -8 42 -27 Q48 -118 41 -148 L51 -157 47 -212 68 -329 65 -397 89 -424 Q51 -454 47 -519 L22 -570Z",G,K,3)
                for j in range(16):
                    y=-543+j*34
                    x=83-.136*abs(y+438)
                    blade((x+34,y-23),(x-9,y+8),g.uniform(3,13),D)
                    blade((x+26,y-8),(x-1,y+8),g.uniform(1,6),W)
        P("M-42 -550 L-54 -506 -3 -471 55 -487 35 -558 -19 -546Z",ASH,K,4)
        I("M-50 -493 Q-6 -505 -4 -531 M44 -521 L21 -500 -34 -494",2.7,H)
        # A dark impression where a head, shoulders and two legs should be.
        F("M-6 -520 C-51 -516 -45 -443 -28 -438 L-74 -409 -61 -316 -26 -254 -38 -181 -28 -97 -49 -58 -2 -57 2 -188 9 -57 53 -59 25 -104 47 -304 74 -391 52 -433 26 -439 Q49 -521 -6 -520Z",K)
    if i==6:
        with at(0,-359,1.43):
            rosette(12,SALT)
            for j in range(12):
                with at(0,0,1,j*30):blade((0,-48),(0,-99),1.37,G)
    I("M-81 -16 L-138 -435 -88 -603 86 -609 138 -450 M-116 -438 L-66 -19 62 -17",4,H)
    for side in (-1,1):
        for j in range(5):
            y=-56-92*j
            E(side*(71+11*j),y,4,5,K,G,1.64)

def chest(i,ajar=0,strip=True,m=1,shade=0):
    """Door pivot on the outside post. Right-hand recesses open to the right."""
    with at(0,0,m,0,1):
        P("M-75 0 L-136 -434 -79 -608 -42 -620 122 -619 179 -461 115 -19 79 2Z",K,K,6)
        F("M87 -609 L123 -616 178 -462 144 -448Z",M)
        I("M-79 -606 L-42 -619 122 -618 177 -459 114 -20 77 2 M145 -442 L177 -458",3,G)
        for j in range(4):
            y=-448+111*j
            x=142-16*j
            I(f"M{x} {y} L{x+31} {y-13} {x+30} {y-3} {x} {y+11}Z",2.13,ASH)
        if ajar>.001:
            empty(i)
        if ajar<.997:
            w=max(.033,cos(ajar*1.56))
            with at(-131*(1-w)-14*ajar,9*ajar,w,-3*ajar,1):
                planks(i)
                if i!=6:
                    with at(0,0,m,0,1):writ_seal(i,strip)
                if shade>0:P(HEWN,alpha(K,shade),None)

def block(x,y,z,r=0,shade=0):
    with at(x,y,z,r):
        P("M-57 -8 L45 -16 59 -7 57 8 13 17 -54 7 -65 -1Z",D,K,3.8)
        P("M-59 -13 L-12 -31 42 -27 59 -9 16 4 -52 -3Z",G if not shade else M,K,3)
        F("M-55 -10 L-8 -24 -21 -11 15 -16 39 -8 13 -1Z",H if not shade else ASH)
        I("M18 2 L13 17 M-9 -26 L5 -17 2 -14 21 -10 M41 -24 L27 -22",2.24)

def emergence(i,p,z,u,ajar=0,strip=True):
    """u is measured from the paper's impact. Detritus falls back onto the sill."""
    x,y=p
    m=1 if not i%2 else -1
    a=S(u,.04,.84)
    h=S(u,.09,.98)
    if u<.2:
        pos=(x-183*m*z*(1-S(u,-.63,0)),y-(46+754*(1-S(u,-.74,0)))*z)
        page3(pos,.71*z,i,1.6*max(-u,0),m*(8+116*max(-u,0)))
    if u<0:return
    if a>0:floor_shadow(x,y,z*a,206,27)
    with at(x,y,z):
        crater((0,0),163*max(.1,a),.16,i+388)
        if h>0:
            with clip("M-301 -841 L293 -841 301 0 76 9 17 -4 -137 3 -305 -9Z"):
                with at(0,603*(1-h),1,m*(-7*B(u,.13,1.11)+1.4*B(u,.99,1.44))):
                    chest(i,ajar,strip,m)
        for s in [-1,1]:
            t=sat((u-.05)*.72)
            v0=(.99-.05*i if s==1 else .82)
            lift=max(0,4*t*(v0-t))
            block(s*(71+129*t),13-263*lift,1.13-.18*s,(-4-173*min(t/v0,1))*s,i%2)
        if u<1.17:
            g=rnd(i+740)
            for j in range(9):
                xx=g.uniform(-154,154)
                blade((xx,0),(xx+g.uniform(-32,15),-g.uniform(31,689)*B(u,0,1.19)),g.uniform(1.5,11),H if j%3 else K)
    if u<1.9:chips(p,u-.06,z*.93,524+i,23)
    if 0<=u<1.07:jerk(u,.12,p,.43,87,.31)


def aisle(track=0,z=.78,f=591,hor=304,bank=0,moon=1):
    """In the cavern left by the two falling shelves. Blown-out far arch."""
    st=Stage(track,z,f,hor,bank,4,.65,close=1)
    # Interior walls obscure the exterior except at the collapsed roof.
    yy=st.cam.pixel(0,0,1721)[1]
    x=st.cam.pixel(0,0,3198)[0]
    with scenery():
        grad(0,-45,0,yy+41,1370,yy+79,['df040509','8504070c','4104090b'] if moon else ['75040509','2604070c','0804090b'])
        if moon:
            r=st.cam.ratio(0,2580)*567
            cy=st.cam.pixel(0,1164,2580)[1]
            E(x,cy,r,r,H)
            ring(x,cy,r*1.08,r*1.08,alpha(W,.5),1.5)
            for j in [-1,1]:
                with at(x,cy,r*j/118,0,r/118):
                    blade((31,12),(401,2),2.1,ASH)
                    blade((57,-27),(249,-23),6,H)
        g=rnd(842)
        for s in [-1,1]:
            for k in [4,3,2,1]:
                q=st.cam.pixel(s*(773+25*k),0,344*k+113)
                z1=st.cam.ratio(0,344*k+113)
                if out(q,z1*394,1000):continue
                with at(*q,s*z1,0,z1):
                    P("M-142 2 L-163 -63 -145 -241 -98 -271 -73 -510 -97 -530 -48 -886 99 -912 319 -827 292 -40Z",D,K,6)
                    for j in range(6):
                        y=-173*j
                        rect(-112,y-82,282,y-13,K)
                        blade((-152,y-10),(211,y-26),6,H)
                        for l in range(6):
                            xx=-114+l*36
                            blade((xx,y-112),(xx+g.uniform(-45,19),y-21),12,g.choice((ASH,COAL,M)))
                    I("M-141 8 L-156 -67 -147 -244 -96 -273 -71 -509 -96 -530 -46 -891",5,G)
        rect(-36,-44,1372,yy+47,alpha(H,.096))
    return st

def seat(st,i,ajar=0,strip=True,shade=0,base=True):
    x,y,z=st.cam.foot(*BAYS[i])
    if out((x,y),236*z,702*z):return
    if base:floor_shadow(x,y,z,198,23)
    with at(x,y,z):
        chest(i,ajar,strip,1 if i%2==0 else -1,shade)
        if base:
            for s in (-1,1):
                block(119*s,10,.79,7*s,i%2)

def row(st,skip=(),opened=(),start=0,level=.31):
    for i in (6,5,4,3,2,1,0):
        if i in skip:continue
        seat(st,i,.76 if i in opened else 0,(i>=start),0 if i in opened else level+(.42 if i==6 else 0))
        if i in opened:
            # Lit latch on an armed door.
            x,y,z=st.cam.foot(*BAYS[i])
            with at(x,y-322*z,z*.91):
                E(0,0,76,76,K,G,3)
                device(i,W)

def splinters(p,u,s=1,seed=89,n=24,dir=1,fall=0):
    """Dry, long grain fragments ejected from one breach. Time in beats."""
    if u<0 or u>4.7:return
    g=rnd(seed)
    with at(*p,s*dir,0,s):
        for j in range(n):
            t=u*PERIOD-g.uniform(0,.12)
            x0=g.uniform(-46,29)
            y0=g.uniform(-118,94)
            vx=g.uniform(121,1105)
            vy=g.uniform(-813,214)
            a=g.uniform(-64,74);r=g.uniform(-329,329)
            h=g.uniform(.26,1.38)
            x=x0+vx*t
            y=y0+vy*t+696*t*t
            if t<=0:continue
            if fall and y>fall:continue
            with at(x,y,h,a+r*t):
                P("M-77 -8 L14 -15 21 -7 87 -5 22 0 39 7 -69 11 -43 5Z",D if j%3 else M,K,3.41)
                blade((-68,-5),(71,-5),3.6,H)
                blade((-51,3),(51,-1),4.18,K)


@recorded
def loose(i=0,sign=False):
    """Splintered lid keeping two iron straps. Runs horizontally in x, top at y=-18."""
    g=rnd(732+i)
    P("M-196 -21 L-146 -14 -165 -22 -115 -17 -100 -23 152 -26 174 -14 221 -21 187 -9 204 2 159 7 149 22 -148 21 -187 12 -157 8 -210 -4 -144 -7Z",COAL,K,4.2)
    F("M-176 -16 L153 -22 176 -13 153 -4 -131 1 -161 -7 -101 -11Z",H)
    for j in range(11):
        x=g.uniform(-170,100)
        y=g.uniform(-17,13)
        cut((x,y),(x+g.uniform(13,94),y-3),g.uniform(1.73,4.76),g,K if j%2 else M)
    for m in [-1,1]:
        with at(m*123,-1,1,-m*2):
            P("M-13 -19 L-5 -28 9 -28 13 23 -11 22Z",K,G,1.36)
            E(0,9,4,4,H)
            blade((-6,-17),(-5,14),2.3,G)
    if sign:
        with at(4,0,.46):
            E(0,0,64,61,K,H,4)
            device(i,W)

def ruins(st):
    # Rubble and mortar are in world coordinates, shared by the fall and the flood.
    with scenery():
        for i in (5,4,3,2,1,0):
            x,z=BAYS[i]
            q=st.cam.pixel(x,0,z)
            f=st.cam.ratio(x,z)
            if out(q,361*f,192*f):continue
            with at(*q,f):
                rent((0,0),246,614+i,9,aspect=.22)
                floor_shadow(0,3,1,178,21,.82)
                block(74,-19,.81,-13)
                with at(-46,-28,.86+(.17 if i in (0,1) else 0),(-1 if i%2 else 1)*(5+i)):
                    loose(i,True)
                block(-139,9,.53,5)

