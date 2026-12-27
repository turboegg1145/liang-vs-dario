"""After the fifth impression. The seal is the only heraldry on the little whales."""
from arena import *
from iconostasis import aureole
from dafeiyu import figure_at
from beats import HALO
import clawd

# Deliberately different stances: one weight on both feet, the other on a hand and a knee.
ASCEND=pose((1,-169), (11,-261,4), (113,-146,119,-33,-23,-75),
            (-113,-147,-94,-43,56,-103), (64,114,94,237,1),(-61,119,-90,238,-2),265)
YIELD=pose((69,-114),(131,-143,41),(146,-109,221,-28,265,72),
           (7,-133,45,-17,149,49),(144,-16,164,112,0),(-96,90,-236,81,21),129)

@recorded
def brand():
    # The original square and the twelve uneven rays, including a break in the bottom rule.
    F("M-65 -65 L63 -67 65 64 -25 65 -28 62 -65 66Z",BONE)
    F("M-55 -53 L53 -54 54 54 -54 54Z")
    with at(0,0,1.06,2):rosette(12,W)
    blade((-70,-60),(-43,-69),3,W)
    blade((-16,69),(37,62),3,W)

@recorded
def calf_face(style):
    # A whale-shaped dumpling, high brow, paired fins and a pan of white belly.
    deep=COAL if style%3==2 else D if style%3 else K
    skin="M-50 0 Q-49 -25 -30 -34 Q-15 -44 7 -38 Q34 -33 39 -10 Q41 -3 48 -1 Q54 1 60 -7 Q65 32 18 38 Q-13 44 -31 36 Q-53 26 -50 0Z"
    P(skin,deep,K,3.42)
    with clip(skin):
        F("M-58 22 Q-33 6 -5 18 Q17 35 48 24 L28 46 -41 45Z",BONE)
        F("M-32 16 Q-22 16 -3 24 Q9 30 25 30 L17 40 -26 43 Q-10 36 -32 16Z",G)
        F("M-47 15 Q-50 -30 -5 -37 Q-38 -30 -47 15Z M-40 5 L-42 -6 -38 -15Z",M)
        I("M-46 19 Q-30 7 -7 18 Q17 34 46 25",1.83,K)
        for j in range(3):
            qink((-34+j*8,17),(-31+j*8,23),(-33+j*8,30),.87,ASH)
        for j in (-1,1):
            x=-14+j*18
            if style in (1,4):
                p=(x-4*j,3)
                blade((x+3*j,-2),p,3,W)
                blade(p,(x+4*j,5),3,W)
            else:
                E(x,1,3.46,4.76,W)
                E(x-.83,2,1.94,2.94,K)
                E(x-1.53,-.55,1.2,1.3,W)
            for i in range(3):
                blade((x+j*3+i*2,7),(x+j*3+i*2-1.74,10),1.19,G)
        if style==4:
            E(-14,8,4.3,4.9,H,K,1.1)
        elif style in (2,5):
            E(-14,6,2.2,1.7,H)
        else:
            qink((-20,4),(-15,9),(-9,4),1.73,H)
        with at(-14,-20,.163,-9+3*style):brand()
    I("M-49 9 Q-54 -29 -19 -37 Q1 -43 18 -33",1.78,H)
    I("M26 -27 Q37 -16 39 -7",1.68,G)
    blade((-54,-9),(-43,-23),1.4,K)
    blade((8,38),(36,32),1.7,K)

def calf(x,y,s,j,t,emerge):
    flip=-1 if j%9 else 1
    phase=j*3.71
    with at(x,y,s*flip,6*sin(phase)+3.5*sin(3.7*t+phase)-12*(1-emerge),s):
        with at(45,11,1,9*sin(4.8*t+phase)+31*(1-emerge)):
            P("M-10 4 Q17 -4 7 -18 Q0 -23 0 -36 Q21 -35 20 -22 Q25 -34 42 -29 Q39 -12 24 -10 Q21 10 5 16Z",D,K,2.78)
            qink((0,-35),(15,-35),(20,-23),1.73,H)
            qink((21,-22),(26,-34),(41,-29),1.48,H)
            qink((10,-13),(15,-2),(7,4),1.2,G)
        calf_face(j%6)
        with at(20,11,1,-17+27*sin(4.5*t+phase)):
            P("M-4 0 Q17 -2 20 16 Q2 22 -5 5",D,K,2.56)
            qink((-3,0),(9,-1),(16,10),1.4,G)
        if j%5==1:
            for col in (-1,1):
                qink((0,-38),(col*5,-57),(col*14,-50),2.56,M)
                E(col*19,-48,2.27,3.46,H,K,1.26)

def school(f):
    """Fixed rows cross one another by depth, not by z-order of a particle system."""
    g=rnd(812)
    t=(f-3393)/30
    # Stagger the witnesses in banks; leave a clear wedge above the two faces.
    rows=[(201,.42,-26,648,47),(241,.54,-41,623,62),(298,.66,-11,609,77),
          (352,.83,-44,653,96),(418,.97,-19,631,115),(487,1.19,-81,649,143)]
    j=0
    for row,(y,s,x0,x1,spacing) in enumerate(rows):
        for x in range(x0,x1,spacing):
            j+=1
            z=s*g.uniform(.93,1.14)
            x+=g.uniform(-9,8)
            dy=24*sin(x*.009-.77)+16*cos(.015*x)-.09*abs(361-x)
            delay=g.uniform(-4,1.6)+row*1.6
            rise=S(f,3386+delay,3403+delay)
            yy=y+dy*(1-.185*row)+g.uniform(-10,9)+36*S(x,453,607)*(1-row/5)
            yy+=184*(1-rise)-11*B(f,3397+delay,3407+delay)+4*z*sin(2.8*t+j)
            calf(x,yy,z,j,t,rise)


@recorded
def ruin():
    """Shared courtyard. The brush changes value down a single diagonal behind the pair."""
    g=rnd(277)
    # Cached in a 2048-square picture centred under the lens.
    with at(-640,-360):
        grad(-270,-210,1420,121,1850,1100,[W,BONE,H,COAL,K,K])
        for j in range(122):
            y=g.uniform(-110,460)
            x=716-y*.16+g.gauss(0,104)
            blade((x,y),(x+g.uniform(150,804),y-g.uniform(77,267)),g.uniform(1.2,23),g.choice([K,D,alpha(G,.26)]))
        for j in range(15):
            y=g.uniform(24,413)
            x=g.uniform(614,1478)
            blade((x,y),(x+g.uniform(143,425),y-4),g.uniform(.68,3.1),alpha(ASH,.46))
        for i in range(76):
            a=g.uniform(-pi,pi)
            p=pol(423,137,g.uniform(139,401),a)
            q=pol(423,137,g.uniform(517,959),a)
            blade(p,q,g.uniform(.93,4.6),alpha(g.choice([G,M,W,H]),.38))
        # The far coping has collapsed. Its silhouette is fixed, even during the pull-out.
        pts=[(-254,453)]
        for j in range(56):
            x=-202+j*33
            y=g.uniform(406,439)-10*cos(j*.41)
            pts.extend([(x-22,y),(x,y-2)])
        poly(pts+[(1691,913),(-263,914)],M,K,4.7)
        for j in range(99):
            x=g.uniform(-133,1458);y=g.uniform(426,460)
            blade((x,y),(x+g.uniform(4,149),y-3),g.uniform(1.15,4.76),g.choice([COAL,K,H]))
        for j in range(7):
            y=452+12*(j**1.76)
            for x in range(-323,1573,304):
                x+=g.uniform(1,29)
                cut((x,y),(x+317,y+2),g.uniform(1.6,4.4),g,K,.49)
                blade((x,y+4),(x+274,y+8),g.uniform(2,4),G)
        for j in range(-11,12):
            p=(679+j*69,451)
            q=(679+j*266,863)
            cut(p,q,g.uniform(1.3,4.61),g,K,1.15)
            blade(shift(q,7,0),shift(p,3,0),g.uniform(2,7),G)
        for i in range(230):
            x=g.uniform(-198,1546);y=g.uniform(442,831)
            blade((x,y),(x+g.uniform(7,141),y-g.uniform(-1,6)),g.uniform(.74,4.3),g.choice([G,COAL,D,M,H]))
        for j in range(11):
            a=3.2+.28*j
            p=pol(654,625,20,a)
            for k in range(6):
                q=pol(*p,g.uniform(42,127),a+g.uniform(-.45,.45))
                q=(q[0],mix(p[1],q[1],.39))
                blade(p,q,g.uniform(1.8,9.7),K)
                blade(shift(p,2,4),shift(q,2,2),g.uniform(1,5.2),G)
                p=q
        for j in range(42):
            x=g.uniform(-113,1402)
            y=g.choice([g.uniform(665,792),g.uniform(438,495)])
            z=(y-344)*.002*g.uniform(.37,1.38)
            with at(x,y,z,g.uniform(-5,7)):
                E(5,7,51,6,K)
                P("M-41 0 L-28 -22 2 -36 17 -33 39 -18 46 0 8 7Z",D,K,3.7)
                F("M-41 0 L-28 -22 2 -36 13 -33 -7 -14Z",G)
                blade((-5,0),(18,-25),3.3,M)

def dog(f):
    # His tail continues to wag; he is waiting for the pat from 01:45.
    x=1086;y=522;z=.586
    t=f-3393
    lean=1.4-9*S(t,21,30)+2.1*B(t,30,36)+3.5*S(t,55,66)
    blink=B(t,13,17)
    wag=11*sin(.316*t)
    dy=3*sin(.25*t)-5*S(t,21,31)
    floor_shadow(x,y-16,z,233,39,.89)
    with at(x,y-243*z,z):
        clawd.feather_tail(-14+wag,.72+.07*cos(.316*t))
        for m in [-1,1]:
            clawd.mitten(78*m,132,.82,True,m*3)
            clawd.mitten(166*m,152,1.05,False,-6*m)
        with at(0,dy,1,lean):
            clawd.velvet(blink)
            for m in [-1,1]:
                clawd.velvet_ear(m,-.65*lean*m+1.86*sin(t*.31+m))
            clawd.muzzle(lean,False,0)

def fragments(f):
    # Both ends of one snapped chain. No loop around either character after defeat.
    for s in [-1,1]:
        with at(646,602,s,-3*s,1):
            path=[(19,-3),(73,3),(130,28),(158,25),(177,12),(227,13),(251,7)]
            for a,b in zip(path,path[1:]):
                chainlink(a,b,7,1,1,local_space=True,N=3 if dist(a,b)>43 else 2)
            with at(15,-5,1,25):
                I("M-8 -5 Q14 -14 13 2 Q10 11 -8 5",5.75)
                I("M-8 -6 Q18 -12 12 3",1.9,H)

    # One loose link drops into the open space between the split ends.
    if f>=3424:
        k=uat(f,3424,3448)
        dy=683*(1-k*k)+23*B(f,3448,3454)+6*B(f,3454,3459)
        with at(654-8*k-3*S(f,3448,3458),608-dy,1,16+574*k+121*S(f,3448,3458)):
            ring(0,0,13,6,K,5.8)
            blade((-9,-6),(11,-7),2.17,H)

def shroud(x,y,z):
    # A collapsed train trails along the ground; it can't hover like a flag after the fall.
    with at(x,y,z):
        P("M-86 -250 Q4 -245 32 -182 Q69 -70 132 -46 L174 -33 168 -24 216 -23 245 -11 219 -11 256 4 144 4 162 20 113 12 97 22 29 12 -85 6Z",K,K,4)
        F("M-26 -194 Q44 -97 117 -41 L111 -38 147 -18 127 -24 156 -5 Q54 -26 -7 -94Z",D)
        I("M-19 -199 Q33 -63 127 -53 L101 -51 152 -31 M131 -14 L183 -7 212 -9",2.8,G)
        for i in range(6):
            qink((-46+6*i,-142),(54,-32+i*6),(139+i*7,1+i*2),2,M if i%2 else COAL)

def defeated(f,x=909,y=590,z=1):
    floor_shadow(x-63*z,y-5*z,z,281,32,.97)
    sub=2.4*sin((f-3393)*.17)
    q=list(YIELD)
    q[1]=(127,-147+sub+8*S(f,3406,3436),36+.31*sub+6*S(f,3406,3436))
    shroud(x,y,z)
    E(x-129*z,y-331*z,73*z,73*z,alpha(G,.14))
    d=Actor(1,x,y,tuple(q),z,level=3,turn=1,broken=1,wind=None,gear=('open','open'),frontleg=0,
            anger=.17,blink=.5+.31*S(f,3407,3435),smile=-3.24,shout=.04,
            headsize=1.35,armover=False,gaze=-6)
    d.draw()
    return d

def saint(f):
    t=(f-3393)/30
    x=438;y=586;z=.831
    k=S(f,3396,HALO)
    s=Actor(0,x,y,ASCEND,z,level=5,turn=1,armover=False,gear=('guard','guard'),enlarge=.95,far_first=False,arms=(.89,.96),
            headsize=1.33,wind=(-101,7),gaze=4,anger=.44,smile=.18,
            crown=k,rage=.23)
    cx,cy=s.head()
    floor_shadow(x,y,z,188,20,.98)
    # Same painted petals as the still. They grow into place; the wheel never spins.
    aureole(cx,cy,52+49*k,16)
    if k>.04:
        ring(cx,cy,144*k,144*k,alpha(W,.82),4)
        ring(cx,cy,148*k,148*k,alpha(K,.78),1.3)
    s.draw()
    dx=171;dy=591;dz=.666
    floor_shadow(dx,dy,dz,109,13,.92)
    with at(dx-244*dz,dy-496*dz,dz):
        figure_at(t+.62,blink=max(B(f,3403,3408),B(f,3429,3433)),gaze=.91,
                  cheer=S(f,3401,3411)+.067*B(f,3411,3417),munch=1-S(f,3404,3408))

def congregation(f):
    t=(f-3393)/30
    v.mode=2;v.dark=.11;v.etch=1.15;v.fury=.18
    k=S(f,3392,3411)
    z=1.37-.37*k-.009*S(f,3412,3473)
    x=458+183*k
    y=303+57*k
    with at(640-x*z,360-y*z,z):
        with at(640,360):
            ruin()
        school(f)
        dog(f)
        fragments(f)
        defeated(f)
        saint(f)
        # Quiet fallout. Individual flakes follow the same crosswind.
        g=rnd(57)
        for j in range(72):
            r=g.uniform(.21,1.3)
            x=g.uniform(-140,1476)-r*53*t
            y=g.uniform(-146,497)+r*(41*t+8*t*t)
            if abs(x-405)<224 and y<286 or 686<x<1203 and y>211:continue
            with at(x,y,r,g.uniform(-43,62)+t*101):
                poly([(-4,-8),(1,-6),(4,4),(-4,7)],W if x>629 else K,None)
    v.center=(442,146)
    v.blur=.025*B(f,3390,3403)

