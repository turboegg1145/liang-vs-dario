"""Courtyard of the printing house. Long roof eaves, ranks of shelves and
chained stone presses. Plans and cameras stay in one world coordinate system."""
from ink import *
from quill import cut,burr,stones
from feral import rag
from regalia import rosette,fish,COAL,ASH,SALT
from survey import Camera
from beats import *

def out(p,dx=240,dy=240):
    return p[0]<-dx or p[0]>1280+dx or p[1]<-dy or p[1]>720+dy

def bind(cam):
    v.street,v.basis=cam.uniforms()
    v.h=cam.horizon;v.vanish=cam.cx
    v.mode=1;v.surfaceKind=1;v.sun=cam.solar(.354,.297,.066)
    v.camera=cam

def place(cam,x,y,z,w=1):
    p=cam.pixel(x,y,z)
    return at(*p,w*cam.ratio(x,z),0,cam.ratio(x,z))

@recorded
def eaves(width=350,seed=1,light=False):
    """Ridge registered at 0,0. Upturned tips at both ends."""
    g=rnd(seed*4232)
    with at(0,0,width/300,0,1):
        for s in (-1,1):
            with at(0,0,s,0,1):
                P("M-2 -4 Q116 -1 150 -17 L144 -7 121 8 -1 17Z",K,K,2.45)
                P("M-1 -39 L79 -39 Q101 -24 119 -22 Q143 -17 157 -31 Q154 -12 122 -7 Q93 1 -1 1Z",G if light else COAL,K,2.45)
                F("M0 -14 Q76 -15 134 -20 L108 -16 117 -16 123 -16 Q56 -7 0 -6Z",ASH)
                F("M-2 -2 Q99 -4 140 -16 L115 -6 122 -7 97 0 56 9 62 5 -1 9Z")
                for j in range(17):
                    a=j/17
                    x=121*a
                    y=-5-6*a*a
                    w=g.uniform(1.12,3.78)
                    qink((x,y),(x-8*a,-14-4*a),(x*.64,-39),w,K)
                    if j%3:blade((x+2,y-1),(.78*x,-31),g.uniform(.85,2.52),H)
                    if j%3==0:inkdot(x,-.4-8*a*a,2.35,W)
                cut((1,-3),(88,-7),2.4,g,W)
                qink((-2,5),(111,4),(153,-18),2.1,G)
                P("M-2 -36 Q66 -34 84 -43 L95 -54 92 -42 82 -33 53 -30 -2 -32Z",D,K,1.82)
                blade((-2,-38),(83,-38),2.61,H)
                I("M86 -43 L94 -54 94 -51 99 -53 95 -46 98 -47 93 -39 81 -34 M146 -22 L155 -30 157 -41 164 -40 159 -35",2.06)
                if seed%2:poly([(122,1),(128,-4),(129,19),(124,29),(121,14)],D,K,1.51)
                for j in range(4):
                    x=g.uniform(0,105)
                    blade((x,1),(x-1,g.uniform(8,20)),2.81,K)
        qink((-9,-34),(0,-36),(9,-36),2.17,G)
        rect(-5,-34,5,5,D)
        blade((1,-31),(1,-6),2.57,H)

@recorded
def pagoda(seed=0,stump=False):
    g=rnd(48+seed)
    rect(-68,-476,68,54,D,K,2.32)
    for j in range(5):
        if stump and j>2:continue
        y=-72-j*93
        with at(0,y,1-.073*j,0,1):
            rect(-90,0,90,92,ASH,K,1.7)
            rect(-84,7,85,71,D)
            for l in range(-4,5):
                x=l*18
                if (j+l+seed)%4:rect(x-4,24,x+4,g.uniform(41,53),G)
                blade((x-9,74),(x-8,5),2.33,K)
            rect(-99,61,99,66,D,K,1.6)
            for m in [-1,1]:
                with at(0,0,m,0,1):F("M0 5 L98 -4 88 36 84 23 60 31 72 19 42 23 44 17 32 24Z")
            eaves(266,seed+j)
    if not stump:
        P("M-48 -476 L-3 -552 4 -552 52 -475Z",D,K,3)
        blade((-6,-541),(-34,-471),6,G)
        E(0,-550,9,8,H,K,2.8)
        blade((0,-547),(0,-630),6)
    else:F("M-67 -476 L-57 -508 -35 -485 -11 -490 1 -512 11 -471 42 -487 58 -468 70 -486 68 -327 -67 -318Z")

@recorded
def archive(seed=1):
    g=rnd(seed*31)
    p="M-88 1 L-87 -228 -61 -227 67 -228 89 -216 91 -48 84 2Z"
    P(p,SALT,K,2.74)
    rect(-75,-193,75,-45,D,K,2.46)
    for j in range(6):
        y=-185+j*23
        for k in range(6):
            x=-67+23*k
            if not g.randrange(5):continue
            width=g.uniform(8,19)
            rect(x,y,x+width,y+g.uniform(9,16),G if k%3!=0 else ASH)
            blade((x,y+3),(x+width,y+4),2.36,W)
            seg(x+6,y,x+6,y+14,K,2.51)
        cut((-68,y+20),(65,y+20),2.58,g,H)
    for m in (-1,1):
        with at(0,0,m,0,1):
            rect(60,-202,83,-33,K)
            blade((81,-197),(81,-22),6,H)
            P("M53 -44 L87 -44 88 -7 56 -6Z",ASH,K,2)
            F("M75 -48 L87 -43 86 -6 74 -7 70 -22 74 -20Z")
            P("M-1 -35 L67 -43 61 -28 88 -31 85 1 -1 1Z",G,K,2)
            P("M0 -201 L82 -211 93 -187 70 -151 63 -148 62 -170 -1 -181Z",K,None)
            blade((2,-29),(87,-33),3.6,H)
            cut((3,-11),(84,-12),2.66,g,K)
            burr(22,-10,-12,-8,4,g,1.34,COAL)
    with at(0,-202):eaves(222,seed)
@recorded
def post(seed=0):
    g=rnd(73111+seed)
    P("M-27 -6 L-23 -551 -15 -574 25 -548 28 -9Z",G,K,3.5)
    F("M-11 -521 L22 -550 25 -5 -3 -9 2 -78 0 -163 -7 -231 -2 -279 -7 -366Z",COAL)
    for a in [-18,-12,9,18]:
        cut((a,-501),(a+1,-24),g.uniform(1.3,4.14),g,K if a<0 else G)
    for y in [-479,-458,-137,-99,-86,-54]:
        rect(-28,y,28,y+9,K)
        blade((-25,y+2),(6,y+2),2.89,G)
    for j in range(16):
        a,b=g.uniform(-17,14),g.uniform(-453,-56)
        burr(a,b,g.uniform(-8,8),g.uniform(18,58),g.randint(1,4),g,1.66,K)
    P("M-39 -76 L34 -75 38 -22 55 -18 53 0 -54 0 -52 -24 -36 -29Z",H,K,3)
    F("M-30 -68 L35 -78 37 -19 54 -17 51 -1 -4 -6 -1 -16 16 -27 8 -39 1 -44 -6 -60Z",ASH)
    cut((-43,-25),(45,-26),3,g)
    for y in [-62,-49,-15]:blade((-46,y),(33,y),3.8)
    for m in [-1,1]:
        with at(0,0,m,0,1):
            P("M-1 -458 L50 -469 64 -492 106 -507 72 -516 -8 -515Z",K,G,1.86)
            I("M1 -471 L33 -473 44 -496 67 -504 M13 -490 L26 -492 29 -507",3.1,G)

@recorded
def highcourt(seed=2):
    g=rnd(346+seed)
    P("M-301 -454 L300 -454 300 -4 -300 -2Z",D,K,3.2)
    # curtain and raised throne behind an empty witness rail
    for i in range(11):
        x=(i-5)*50
        a=g.uniform(70,223)
        p=[(x-17,-430),(x+22,-430),(x+26,-a-16),(x+7,-a+11),(x,-a-17),(x-20,-a+29)]
        poly(p,COAL if i%2 else K,K,2.4)
        blade((x-14,-431),(x-11,-a+14),g.uniform(2.01,9),ASH)
    with at(0,-277,1.7):
        ring(0,0,67,67,G,1.4)
        ring(0,0,59,59,H,3.59)
        rosette(12,SALT)
    for m in [-1,1]:
        with at(0,-317,m,0,1):
            for i in range(3):
                xx=147+i*43
                rect(xx,-154,xx+22,119,K,H,1)
                blade((xx+3,-151),(xx,106),5,H)
                poly([(xx-7,98),(xx+36,95),(xx+27,111),(xx-7,114)],G,K,2)
        with at(240*m,0,m,0,.94):post(seed)
    for i in range(8):
        y=-117+15*i;l=202+18*i
        rect(-l,y,l,y+16,H,K,1.49)
        rect(-l,y+5,l,y+16,ASH)
        cut((-l,y+4),(l,y+4),2.57,g)
        for j in range(5):
            x=g.uniform(-l,l)
            blade((x,y+12),(x-83,y+15),5.11,COAL)
    with at(0,-433,1,0,1.94):eaves(790,11)
    with at(0,-507,1,0,1.35):eaves(629,2,True)
    P("M-244 -552 L-163 -626 161 -626 248 -552Z",D,K,3.47)
    for i in range(-9,10):blade((i*17,-624),(i*26,-552),4.5,ASH)
    with at(0,-612):eaves(444,3)
    for j in (-1,1):blade((194*j,-626),(205*j,-713),8.91)
    blade((0,-638),(0,-760),9)


@recorded
def district(phase=0):
    # An entire ward behind the archive. Lower contrast than nearby geometry.
    g=rnd(252+phase)
    for i in range(-6,7):
        x=i*145;h=g.uniform(40,148)
        with at(x,-h):
            rect(-82,0,83,h,M,K,2.16)
            for j in range(5):
                x=j*31-68
                rect(x,13,x+23,min(56,h),D)
                blade((x-3,7),(x,h),3,H)
            eaves(177,i+15+phase)
@recorded
def balcony(seed=13):
    g=rnd(seed)
    rect(-106,-40,109,-29,D,K,2.23)
    for j in range(-4,5):
        x=j*22;h=g.uniform(52,57)
        rect(x-4,-h,x+4,0,ASH,K,1.82)
        blade((x-3,-h),(x-3,-3),2.71,H)
    rect(-115,-57,116,-50,COAL,K,1.67)
    cut((-115,-57),(117,-57),2.56,g,H)
    P("M-111 -19 L114 -19 108 6 -116 7Z",G,K,2.92)
    for i in range(6):
        x=-108+i*37
        cut((x,-18),(x+3,3),2.38,g)
        burr(x+1,-16,18,11,3,g,1.58,K)
    for m in [-1,1]:
        with at(m*105,0,m,0,1):
            rect(-6,-76,7,16,G,K,2.3)
            poly([(-11,-73),(-13,-81),(0,-95),(11,-82),(10,-73)],K)
            blade((-6,-72),(-5,-1),3.44,W)
            blade((5,-74),(6,16),6.23,D)
def chainlink(a,b,w=9,sag=92,light=0,N=None,local_space=False):
    ctrl=shift(L(a,b,.5),0,2*sag)
    n=N if N else min(60,max(3,int((dist(a,b)+abs(sag)*1.46)/(w*2.71))))
    pts=quadpts(a,ctrl,b,n)
    for j in range(n):
        p,q=pts[j:j+2];ang0=ang(p,q)
        if not local_space and (max(p[0],q[0])<-76 or min(p[0],q[0])>1356 or max(p[1],q[1])<-71 or min(p[1],q[1])>791):continue
        with at(*L(p,q,.5),1,ang0):
            r=dist(p,q)*.68
            ring(0,0,r,w*(.4 if j%2 else 1),K,w*.67)
            blade((-r,-w*(.39 if j%2 else 1)),(r*.74,-w*(.39 if j%2 else 1)),w*.37,H if light else M)

def court(track=0,z=1,foot=628,h=388,yaw=0,damage=0,night=0,roof=False,air=0,close=False,skyonly=False):
    cam=Camera(h,(foot-h)/z+air,track,z,yaw,1030)
    bind(cam)
    v.night=night
    if roof or skyonly and air>400:v.mode=0
    if skyonly:return cam
    g=rnd(105)
    with scenery():
        # Depth first. Bounding volumes are tested before recording paths.
        for j in range(-4,5):
            x=j*1730+343;d=2996
            if cam.depth(x,d)<32:continue
            p=cam.pixel(x,air*.21,d);s=cam.ratio(x,d)
            if out(p,980*s,540*s):continue
            with at(*p,s*1.13):district(j%2)
        for j in range(-9,10):
            x=580*j+g.uniform(-147,153)
            d=2260+g.uniform(-100,510)
            k=g.uniform(.74,1.76)
            if cam.depth(x,d)<36 or out(cam.pixel(x,40,d),268*k*cam.ratio(x,d),690*k*cam.ratio(x,d)):continue
            with place(cam,x,41,d):
                with at(0,0,k):pagoda((j+9)%4)
        rect(-100,0,1380,850,alpha(W,.22-.1*night))
        if not close:
            for x in (-790,805):
                if cam.depth(x,1540)<80 or out(cam.pixel(x,0,1540),520,940):continue
                with place(cam,x,0,1540):
                    with at(0,0,1.74):pagoda(3,damage>=3 and x>0)
        # Wall of registers. The broken spans keep their world-space indices.
        for i in range(-20,21):
            x=i*214;d=1220
            if abs(i)<=1 or cam.depth(x,d)<81:continue
            s=cam.ratio(x,d)
            if out(cam.pixel(x,30,d),171*s,346*s):continue
            with place(cam,x,0,d):
                if (damage>=1 and i in [3,4]) or (damage>=3 and i in [-3,-2,2]):
                    with at(0,67,1,8 if i%2 else -15,.57):archive(i%3)
                else:archive(i%3)
        if cam.depth(0,1186)>120 and not out(cam.pixel(0,30,1186),550*cam.ratio(0,1186),920*cam.ratio(0,1186)):
            with place(cam,0,0,1186):
                if damage>=4:
                    with at(0,88,1,5,.7):highcourt()
                else:highcourt()
        for i in range(-5,6):
            x=i*817+118;d=892
            if i==0 or cam.depth(x,d)<62 or out(cam.pixel(x,11,d),183,720):continue
            if damage>=2 and i==1:continue
            with place(cam,x,0,d):
                post(i%3)
                with at(0,-513,1.22):eaves(244,i+12)
        if not roof:
            for j in range(-18,19):
                x=j*221;d=506
                if cam.depth(x,d)<46 or out(cam.pixel(x,0,d),270,190):continue
                if abs(j)<2 or (damage and 2<=j<=4) or (damage>2 and j in [-4,-3]):continue
                with place(cam,x,0,d):balcony(j%4)
        if damage or night:
            for j in range(-4,5):
                d=884
                ax,bx=(817*j+111,817*j+925)
                if min(cam.depth(ax,d),cam.depth(bx,d))<119:continue
                a=cam.pixel(ax,468,d);b=cam.pixel(bx,468,d);z0=cam.ratio(ax,d)
                if min(a[0],b[0])>1360 or max(a[0],b[0])< -80:continue
                if damage>=2 and j in [0,1]:continue
                chainlink(a,b,max(4,z0*13),z0*124,0,24)
        rect(-40,-40,1330,775,alpha(W,.136-.039*night))
        if night>.01:rect(-30,-40,1330,790,alpha(D,.46*night))
    return cam

def floor_shadow(x,y,s=1,w=155,h=19,opacity=1,skew=0):
    with at(x,y,s,skew):
        g=rnd(79)
        z=alpha(K,.68*opacity)
        pts=[]
        for i in range(33):
            r=g.uniform(.76,1.2);a=tau*i/33
            pts.append((w*r*cos(a),h*r*sin(a)))
        poly(pts,z,None)
        for i in range(14):
            x=g.uniform(-w,w);y=g.uniform(-h,h)
            blade((x,y),(x-g.uniform(.16,.58)*w,y-1),g.uniform(1.31,4.64),z)

@recorded
def sheet(j=0,black=0):
    p=[(-32,-41),(30,-45),(29,23),(26,41),(-31,43),(-35,13)]
    poly(p,K if black else W,ASH if black else K,1.44)
    f=H if black else K
    g=rnd(j*8+131)
    for i in range(6):
        x=-22+i*8;h=g.uniform(-5,32)
        for k in range(g.randint(3,7)):
            y=-32+k*8
            if y>h:break
            blade((x,y),(x-.71,y+7),2.39,f)
    F("M-31 36 L-18 28 23 41 -30 44Z",ASH if black else G)
    if j%2:
        with at(11,19,.22):rosette(12,f)
def leaves(t,n=38,wind=170,seed=63,near=0,black=0,opacity=1):
    g=rnd(seed)
    for i in range(n):
        k=g.uniform(.12,.74) if not near else g.uniform(.87,1.73)
        a=g.random()*tau
        r=(g.uniform(-180,1530)+wind*t*(k+.24)+56*sin(t*3+a))%1910-298
        y=(g.uniform(0,900)+t*(42+71*k)+48*k*cos(a+5*t))%1024-152
        if out((r,y),101,128):continue
        if k<.36:
            blade((r,y),(r+17*cos(t*3+a),y+21*sin(t*4+a)),5,alpha(K if i%2 else W,.87*opacity))
        else:
            with at(r,y,k,41*wind/120+116*t+360*a,k*(.07+.93*abs(sin(t*5+a)))):
                sheet(i%5,black)

@recorded
def deskfront(chip=0):
    # Top of the writing desk is y=0. Copper corner plates and jointed timber.
    g=rnd(589)
    rect(-451,9,455,245,K,K,2.71)
    rect(-449,53,447,223,COAL)
    for j in range(9):
        x=-435+j*98
        rect(x,70,x+86,205,D,K,3)
        rect(x+6,77,x+80,196,K,M,1.52)
        with at(x+42,133,.51,45):
            rect(-39,-39,38,38,D,ASH,3.52)
            rect(-25,-25,27,27,K,H,2.8)
    for m in [-1,1]:
        with at(0,0,m,0,1):
            rect(389,41,442,230,K,M,1.84)
            for j in range(8):E(416,64+21*j,5,5,M,H,1)
    rect(-486,8,486,43,D,K,3)
    rect(-462,43,462,58,K,ASH,2.54)
    cut((-480,28),(458,28),2.8,g,H)
    for k in range(48):
        a=g.uniform(-481,441);b=g.uniform(11,41)
        blade((a,b),(a+g.uniform(9,48),b),g.uniform(.72,2.12),G if k%5 else W)
    if chip:
        F("M-61 12 L-26 17 -38 0 37 18 54 14 34 23 28 55 -7 97 12 123 -14 153 -88 61 -23 47Z")
        I("M-23 7 L-5 16 -15 32 24 55 -3 76 -12 114 -36 146 -46 194 M4 71 L32 85 13 113 50 151",2.7,G)
@recorded
def paper(chip):
    g=rnd(742)
    poly([(-432,-52),(435,-52),(487,8),(-487,8)],G,K,3)
    for i in range(37):
        x=g.uniform(-419,325);y=g.uniform(-43,-2)
        blade((x,y),(x+g.uniform(17,144),y),g.uniform(.53,2.58),M)
    poly([(-260,-41),(264,-39),(283,11),(-243,10)],W,K,1.9)
    for x in [-261,258]:
        with at(x,-16):
            P("M-14 -24 L14 -24 24 26 0 28Z",D,K,1.74)
            E(12,26,12,5,G,K,1.71)
            blade((-6,-17),(4,12),3.35,H)
    if chip:
        for j in range(161):
            x=g.uniform(-221,228);y=g.uniform(-37,5)
            if abs(x)<111 or g.random()>.8:inkdot(x,y,g.uniform(.62,2.89))
def desk(x=640,y=550,z=1.44,k=0):
    with at(x,y,z):
        deskfront(int(k>0));paper(int(k>0))

@recorded
def ridge_segment(i=0):
    g=rnd(i+173)
    rect(-1,0,244,167,D,K,3)
    for j in range(10):
        x=j*24
        y=g.uniform(2,12)
        poly([(x-6,y),(x+20,1),(x+25,191),(x+3,194)],ASH,K,2)
        blade((x+5,1),(x+19,167),8,H)
        for k in range(3):
            yy=k*56+4
            poly([(x,yy),(x+17,yy+7),(x+17,yy+14),(x,yy+10)],D,None)
            blade((x,yy),(x+18,yy+5),3.31,W)
        for k in range(5):
            blade((x+g.uniform(-2,18),g.uniform(22,110)),(x+9,154),g.uniform(.7,2.2),K)
    rect(-1,3,242,24,COAL,K,2.72)
    for j in range(4):cut((j*60,2),(j*60+59,4),3.7,g,H)
def ridge(track,z,y,broken=(),collapse=0):
    j0=floor((track-709/z)/240)
    j1=ceil((track+709/z)/240)
    for j in range(j0,j1):
        drop=collapse if j in broken else 0
        if drop>1.28:continue
        with at(640+(j*240-track)*z,y+712*drop*drop,z,(-1 if j%2 else 1)*drop*43):ridge_segment(j%4)

