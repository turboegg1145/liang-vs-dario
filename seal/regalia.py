"""The carved signet and the two silhouettes. Both robes are built around sternum -164."""
from ink import *
from feral import *
from quill import cut,burr
from bones import grip
ASH='8d9094'
COAL='3d414a'
SALT='eff1ec'
SLATE='484d59'

@recorded
def rosette(n=12,c=W):
    g=rnd(333)
    for i in range(n):
        with at(0,0,1,360*i/n+g.uniform(-2.2,2.2)):
            q=g.uniform(38,47)
            poly([(-3,-3),(q-4,-g.uniform(4,6)),(q,0),(q-2,g.uniform(3.5,5)),(0,4)],c,None)
    E(0,0,9,9,c)
@recorded
def fish(c=W):
    F("M-50 -10 Q-40 -28 -21 -23 Q-2 -19 17 4 Q31 -4 29 -11 Q16 -16 14 -33 L23 -31 32 -24 Q36 -34 51 -32 Q50 -16 39 -12 Q47 14 25 24 L28 31 18 27 Q-13 37 -34 21 Q-49 11 -50 -10Z",c)
    P("M-44 -8 Q-23 -22 -3 4 L16 19 Q-21 25 -30 0 Q-24 1 -20 1 Q-32 -12 -44 -8Z",K if c==W else W,None)
    E(-13,-6,2.43,2.43,K if c==W else W)
@recorded
def lion():
    # Pair of guardian beasts carved back to back on the handle.
    P("M-44 -4 L-43 -19 -35 -29 -30 -41 -46 -44 -43 -57 -32 -55 -23 -66 -10 -62 -5 -70 18 -64 34 -50 36 -29 49 -41 50 -22 33 -10 35 -1Z",COAL,K,3)
    for m in [-1,1]:
        with at(0,0,m,0,1):
            poly([(2,-64),(22,-72),(28,-56),(38,-50),(32,-42),(40,-36),(32,-16),(45,-14),(43,-6),(4,-8)],D,H,1.58)
            F("M9 -59 L22 -66 20 -51 31 -45 23 -45 22 -37 30 -28 21 -18 21 -14 14 -21 17 -7 9 -20Z",G)
            I("M24 -57 L14 -58 19 -52 M34 -32 Q21 -40 18 -30 Q16 -24 23 -24 L25 -30 M39 -12 L30 -12 29 -6 M26 -17 L24 -10",1.22,W)
            blade((1,-55),(24,-42),5.4,W)
            E(10,-44,5.1,4.2,W,K,1.23)
            E(11,-45,2,2,K)
            qink((16,-36),(34,-11),(6,-13),1.95,W)
    P("M-15 -38 L-6 -45 1 -43 5 -45 17 -37 15 -27 0 -22 -14 -29Z",G,K,2.4)
    F("M-11 -36 L-3 -36 0 -34 10 -36 4 -30 0 -31 -4 -29Z")
    for i in [-1,1]:
        poly([(i*10,-26),(i*15,-31),(i*16,-17)],W,None)
@recorded
def seal(broken=False):
    # Local origin at centre of the printing surface. It sits at y=0.
    P("M-81 -51 L-51 -71 53 -71 83 -50 81 -15 58 0 -80 -2Z",G,K,3)
    with at(-4,-58,.96):lion()
    P("M-71 -49 L-50 -64 44 -64 66 -45Z",K,H,1.61)
    P("M-52 -51 L-41 -60 31 -60 55 -49 51 -40 -49 -41Z",G,K,2.34)
    P("M-80 -53 L51 -53 81 -48 82 -15 59 -2 -78 -2 -83 -8Z",SALT,K,2.84)
    F("M56 -47 L81 -49 80 -15 58 -2Z M-78 -43 L55 -43 54 -9 -78 -9Z")
    F("M-77 -52 L47 -51 55 -47 -55 -47 -75 -41Z M-78 -7 L50 -6 60 -11 55 -4 -75 -4Z",ASH)
    for i in range(7):
        with at(-74+17*i,-41,.93):
            I("M0 27 L0 0 16 0 16 24 6 24 6 8 10 8 10 17",2.18,H)
    with at(-13,-25):
        poly([(-23,0),(0,-23),(23,0),(0,21)],K,H,1.92)
        with at(0,0,.35):rosette()
    I("M57 -48 L56 -2 M59 -42 L82 -45 M61 -12 L79 -20 M-20 -51 L-43 -51",1.4,W)
    for i in range(3):
        x=61+i*6;seg(x,-39,x+1,-15-i*2,G,2.25)
    nib(-76,-50,20,7,1.34,4,1.5)
    if broken:
        I("M32 -56 L28 -43 36 -35 26 -21 32 -15 21 -4 M32 -34 L14 -31 7 -24",4,W)
        I("M32 -56 L28 -43 36 -35 26 -21 32 -15 21 -4 M32 -34 L14 -31 7 -24",2,K)
def mark(x,y,s=1,rot=0,ripped=0,c=K):
    with at(x,y,s,rot):
        g=rnd(31)
        for i in range(4):
            with at(0,0,1,90*i):
                for j in range(5):cut((-66,-64+2*j),(64,-64+2*j),4,g,c)
                for j in range(7):
                    blade((g.uniform(-60,59),-64),(g.uniform(-60,59),-65),g.uniform(.2,2.53),c)
        with at(0,0,1.17):rosette(12,c)
        for i in range(97):
            pt=pol(0,0,g.uniform(33,104+109*ripped),g.random()*tau)
            inkdot(*pt,g.uniform(.27,2.86),c)
@recorded
def grasp():
    # Ulnar edge curled behind the handle, four articulated, staggered fingers.
    P("M-30 -110 Q-52 -100 -48 -80 L-36 -68 -19 -66 -7 -58 20 -59 35 -64 41 -72 44 -87 40 -109 26 -120Z",K,H,1.61)
    for j in range(4):
        with at(-27+j*16,-89+abs(j-1)*2,1,j*4-7):
            P("M-11 -20 L5 -22 8 -12 7 6 10 17 6 27 0 29 -7 25 -8 17 -11 6 -9 -10Z",D,K,2.24)
            F("M-9 -13 L-7 -18 4 -19 6 -15 -1 -15 3 -13 -3 -11 -9 -7Z M-8 3 L-6 0 4 -1 1 1 -5 3 -6 12Z",G)
            F("M7 -11 L5 6 7 14 4 21 -6 26 -3 17 3 15 -5 14 1 9 -1 5 4 2Z")
            blade((-7,21),(-6,11),1.05,W)
            I("M-6 -6 L2 -9 M3 11 L-6 12 M-4 24 L1 27 6 24",1.11,ASH)
    P("M-37 -113 Q-48 -106 -44 -91 L-36 -81 -18 -82 -5 -85 Q2 -95 -10 -97 L-26 -96 -22 -111Z",K,M,1.74)
    blade((-36,-84),(-14,-91),3.7,G)
    I("M-38 -109 L-41 -98 -34 -91 M-20 -95 L-18 -84",1.47,H)
def hold_seal(x,y,s=1,a=0,cracked=0):
    with at(x,y,s,a):
        seal(cracked)
        grasp()

@recorded
def suit(back=False,torn=0):
    hull="M-30 -210 L-57 -192 -104 -174 -120 -147 -107 -128 -87 -124 -70 -60 -66 -31 -81 20 -46 26 -13 10 3 -14 15 17 70 22 68 4 60 -36 62 -63 98 -122 109 -153 92 -174 47 -191 19 -207Z"
    P(hull,D,K,3)
    with clip(hull):
        F("M-108 -161 L-4 -153 79 -171 52 -142 63 -146 58 -112 38 -82 5 -67 -42 -90 -57 -101 -36 -70 -70 -87Z M-64 -39 L-47 -29 -24 -34 -65 -13 -73 19 -55 23 -32 -13 -38 -25 4 -30 22 -52Z",COAL)
        F("M-115 -175 L-70 -185 -46 -195 -82 -169 -78 -163 -93 -157 -81 -129 -95 -147 -110 -131Z M42 -190 L91 -175 101 -159 79 -165 89 -159 63 -161 51 -141Z M-69 -89 L-30 -63 -56 -72 -52 -67 -68 -75Z M-41 -46 L-18 -41 -2 -47 13 -48 -8 -44Z",M)
        F("M-112 -162 L-66 -126 -63 -102 -39 -88 -62 -91 -30 -65 -57 -78 -15 -45 -41 -57 -78 -39 -109 -111Z M-82 -14 L-70 -44 -8 -32 -54 -31Z M90 -186 L108 -163 75 -135 71 -118 47 -94 83 -115 57 -74 18 -60 29 -69 17 -66 40 -87 28 -81 47 -102 45 -126 67 -164Z M68 -62 L17 -39 46 -46 24 -36 79 -39 42 -24 19 -24 64 -10 52 -7 61 26 82 28Z")
        for j in (-1,1):
            with at(0,0,j,0,1):
                qink((34,-199),(64,-180),(96,-174),2.5,W)
                blade((85,-178),(102,-158),3.1,H)
                qink((97,-162),(76,-153),(68,-114),2.4,G)
                rake([(44,-28),(53,-21),(67,-17),(74,-16)],2.32,3,3.18,M)
                nib(66,-132,-72,32,1.31,6,2.82,ASH)
    if back:
        P("M-48 -187 L-35 -208 15 -217 44 -191 -5 -185Z",COAL,H,2)
        I("M-5 -185 L-3 -67 0 -16 M-93 -139 L-28 -126 0 -103 71 -141",2.1,M)
        return
    P("M-46 -191 L-30 -213 26 -213 52 -188 39 -129 0 -41 -36 -123Z",W,K,2.73)
    F("M-39 -197 L-35 -212 35 -211 37 -177 13 -154 2 -149 -22 -172Z",G)
    F("M-41 -180 L-19 -129 -2 -139 -14 -155 3 -148 33 -163 2 -112 4 -83 9 -75 1 -49 -10 -62 -35 -111Z",H)
    I("M-2 -144 L-1 -65 M4 -146 L3 -95 M14 -121 L35 -142 M-25 -104 L-12 -98 -3 -88 M-19 -145 L-8 -142",1.08,M)
    for i in [-1,1]:
        with at(0,0,i,0,1):
            P("M29 -207 L45 -193 62 -155 30 -173 6 -147 23 -179Z",W,K,2.1)
            F("M13 -159 L28 -177 51 -165 43 -175 26 -183Z",G)
            P("M35 -201 L76 -174 62 -160 74 -157 Q40 -72 0 -31 L34 -137 46 -181Z",COAL,K,2.38)
            F("M47 -184 L43 -166 56 -154 41 -149 12 -61 33 -143Z M56 -159 L71 -173 58 -158 71 -155 55 -154Z",G)
            blade((71,-152),(31,-72),2.83,H)
            blade((3,-38),(42,-133),1.92,M)
    E(0,-29,5,5,K,M,1.21)
    E(-1,-31,1,1,W)
    with at(-52,-144,.18,-12):fish()
    if torn:
        for x,y in [(-53,-91),(21,-107),(52,-91),(-42,-153)]:
            fleck(x,y,24,8,9,37,3,G)
        F("M-41 -165 L-69 -154 -65 -164 -86 -176 -82 -157 -114 -142 -90 -145 -81 -113 -63 -128 -66 -118 -38 -131 -33 -148 -19 -132 -29 -164Z",W)
        I("M-80 -154 L-61 -143 -41 -149 M-76 -162 L-49 -159 -35 -171 M-68 -144 L-61 -132",1.98)
        nib(-70,-142,-16,20,1.4,6,2.23)


@recorded
def fur(seed=2):
    g=rnd(seed)
    p=[(-40,-15),(-35,-29),(-20,-37),(6,-30),(23,-33),(43,-22),(58,-8),(67,0),(59,30),(34,40),(-3,29),(-28,17)]
    edge=[]
    for a,b in zip(p,p[1:]+p[:1]):
        num=g.randrange(2,6)
        for i in range(num):
            t=(i+g.uniform(-.21,.26))/num
            x,y=L(a,b,t)
            r=g.uniform(.046,.36)
            edge.extend([(x+g.uniform(-3,4),y+g.uniform(-4,3)),(x+g.uniform(-8,9)+x*r,y+y*r+g.uniform(-7,8))])
    poly(edge,SALT,K,1.71)
    with clip(polyarc(p)):
        for i in range(43):
            x,y=g.uniform(-47,64),g.uniform(-26,40)
            z=x+g.uniform(-5,17)
            brush([(x,y),(x+2,y+8),(z,y+g.uniform(11,28))],g.uniform(.7,7),g.choice([K,G,G,H]))
        for j in range(13):
            x,y=g.uniform(-36,32),g.uniform(-6,26)
            poly([(x,y),(x+9,y+11),(x+15,y+21),(x+8,y+17),(x+6,y+27)],K,None)
    for i in range(15):
        x,y=g.uniform(-24,56),g.uniform(-23,-6)
        blade((x,y),(x+g.uniform(-7,17),y-21),g.uniform(1.25,3),W)

@recorded
def gown(back=False,torn=0):
    p="M-103 -151 L-69 -189 -53 -222 -21 -210 -5 -228 23 -221 59 -196 91 -171 93 -141 62 -72 60 -38 78 25 67 22 76 73 49 52 6 63 -44 47 -77 72 -69 4 -87 43 -52 -36 -64 -78Z"
    P(p,K,K,3)
    F("M-81 -172 L-71 -180 -31 -172 21 -111 48 -171 65 -144 38 -101 60 -111 19 -51 39 -56 -17 -32 21 -21 0 61 -24 23 -56 50 -41 -33 -62 -79 -31 -65 -64 -95 -73 -123 -34 -95Z",D)
    if back:
        with at(0,-115,.87):rosette(12,H)
        I("M-60 -79 L-41 -53 -4 -36 34 -51 64 -103 M-61 -26 L23 1 61 -14",2.21,ASH)
    else:
        P("M-40 -190 L27 -212 34 -164 3 -128 -15 -121Z",G,K,2)
        F("M-25 -163 L-2 -157 21 -187 24 -143 -2 -115Z",W)
        I("M-65 -141 L-6 -62 15 -88 48 -135 M-60 -120 L-11 -45 40 -106 M-42 -4 L20 -15 57 -30",1.74,G)
        for side in [-1,1]:
            with at(0,0,side,0,1):
                for i in range(8):
                    a=i/7
                    with at(7+73*a,-94-67*a*a,.73,-26-37*a):E(0,0,8,5,D,W,2.32)
                blade((61,-69),(3,-46),2.25,G)
                I("M49 -47 L57 -30 17 -15 M48 -36 L28 -33 38 -40 M43 11 L62 8 40 30 49 40 38 41",1.9,M)
        with at(1,-97,.58):
            poly([(0,-63),(59,0),(0,67),(-58,0)],K,H,4.1)
            rosette()
    for i in (-1,1):
        with at(0,0,i,0,1):
            for j in range(3):
                qink((7+j*5,-15),(14+12*j,10),(11+23*j,56-7*j),2.3,G if not j else M)
            with at(54,-170,1.,27,1.05):fur(3+i)
            with at(34,-184,.52,26):fur(1)
            with at(77,-145,.42):rosette(12,K)

def train(p,c,wind,t,torn=0):
    # Heavy velvet. Root follows the torso, hem is always a few frames late.
    a=shift(c,0,-14)
    w,h=wind
    g=rnd(647)
    reach=max(50,abs(w))
    drift=min(1,abs(w)/260)
    up=38*drift
    tail=shift(p,w,122-drift*123+h+24*sin(4*t))
    b=shift(c,w*.38-22,-up+h*.35+21*sin(t*7))
    z=shift(tail,-w*.26,-49+24*sin(t*5))
    hem=shift(p,w*.44,172-62*drift+h*.66)
    edge=cubic(a,b,z,tail,15)
    q=[shift(L(tail,hem,j/17),g.uniform(-10,10),g.uniform(-19,12)+(j%2)*g.uniform(7,22)) for j in range(18)]
    aa=shift(p,52,21)
    poly(edge+q+[aa,shift(c,27,0)],K,K,2.68)
    brush(edge,6,G)
    for i in range(5):
        u=i/6
        d=q[i*3]
        l=cubic(a,L(b,p,u),L(z,shift(hem,5,17),u),d,12)
        brush(l,27-3*i,COAL if i==1 else D)
        brush([shift(r,1,3) for r in l],2.36,ASH if i%2 else W)
    if drift>.68:
        for j in range(2):
            rag(a,shift(b,-j*7,34-j*58),shift(z,0,j*54-77),shift(tail,-50+j*47,-130+j*114),12-j*5,76+j,t,False)
def halo(x,y,r,t=0,turn=0,c=K,many=0):
    with at(x,y,r/100,turn):
        for rad,w in [(78,1.8),(86,.87),(91,3.88),(95,.95)]:ring(0,0,rad,rad,c,w)
        for i in range(12):
            with at(0,0,1,i*30+6):
                poly([(0,-79),(-7,-101),(-4,-98),(-3,-114),(0,-143-12*(i%3==0)),(3,-114),(4,-99),(7,-102)],c,None)
                blade((-6,-94),(-9,-115),1.35,c)
                if many:
                    for j in range(4):
                        with at(0,0,1,5+j*5):blade((0,-91),(0,-112-9*(j%2)),1.23,c)

