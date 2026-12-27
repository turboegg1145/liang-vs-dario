"""Camera impulses and ink effects. All simulation is deterministic at the output frame."""
from ink import *
from beats import *
from feral import *
COOL,LEAD,COBALT,SH,STONE,INKBLUE="b4ccda","899fb2","506a8b","182139","f7f6ed","253650"

def hit(u,power=1,angle=17,frames=7):
    if u<0:return
    t=sat(u*FPS*PERIOD/frames)
    r=radians(angle)
    amp=power*max(0,1-t)**1.63
    v.shake=add(v.shake,rot((amp*22*cos(t*tau*1.94),amp*13*sin(t*tau*2.28)),angle))
    v.tilt+=amp*14*cos(t*15)
    v.drag=add(v.drag,rot((amp*14,0),angle))
    v.etch+=amp*.35
    v.dark+=amp*.24
def pop(u,p,amp=1,span=.83):
    t=sat(u/span)
    if t==0 or t==1:return
    v.shock=(*p,18+1050*(t**.71),amp*108*(1-t)**.77)
    v.center=p
    v.blur+=amp*.12*(1-t)**2
    v.bloom+=amp*.51*(1-t)**2
def zoom(p,amt,strength=.11):
    v.center=p
    v.blur+=strength*amt
def score(x,y,h,r=0,count=100,s=1,pal=K,gap=0,seed=None):
    # Hand drawn horizontal runners converging with a moving subject.
    g=rnd(int(v.t*24)*723 if seed==None else seed)
    with at(x,y,1,r):
        for i in range(count):
            j=g.uniform(-h,h)
            size=g.uniform(30,407)*s
            x0=g.uniform(-950,926)
            if abs(j)<gap and abs(x0)<270:continue
            a=(x0,j)
            b=shift(a,size,g.uniform(-3.8,3.8))
            w=g.uniform(.7,2.6)*s
            k=alpha(pal,g.uniform(.26,.95))
            if i%6:blade(a,b,w,k)
            else:
                brush([a,L(a,b,.36),b],w*2.5,k)
                blade(shift(a,0,3*s),shift(b,-.31*size,3*s),w,k)
def racing(p=(640,360),n=143,f=K,opening=.48,s=1,stretch=(1,.59),keyfr=None):
    g=rnd(457*(int(v.t*24) if keyfr==None else keyfr))
    with at(*p,stretch[0],0,stretch[1]):
        for j in range(n):
            a=tau*g.random()
            x=g.uniform(.89,1.42)*881
            y=g.uniform(380,1063)*opening
            k=g.uniform(.6,5.1)*s
            c=alpha(f,g.uniform(.22,.93))
            blade(pol(0,0,x,a),pol(0,0,y,a+.0025*g.gauss(0,1)),k,c)
            if j%4==0:blade(pol(0,0,x+44,a-.0071),pol(0,0,y+110,a-.008),.51*k,c)
def flares(p,r,n,colour=W,width=22,stretch=1,angle=0,seed=0):
    g=rnd(seed)
    with at(*p,1,angle,stretch):
        for i in range(n):
            a=g.uniform(0,tau)
            inn=g.uniform(.01,.28)*r
            out=g.uniform(.55,1.34)*r
            l=width*g.uniform(.41,1.34)
            blade(pol(0,0,inn,a),pol(0,0,out,a+g.uniform(-.19,.18)),l,colour)
            if i%3==0:
                brush([pol(0,0,5,a-.09),pol(0,0,.31*out,a),pol(0,0,.56*out,a-.04),pol(0,0,.9*out,a+.04)],l*.33,colour)
def arcshock(p,u,r=356,slant=0,stretch=1,colour=W,mass=1,seed=13):
    if not 0<u<1:return
    g=rnd(seed)
    q=r*(.12+.88*u**.71)
    with at(*p,1,slant,stretch):
        for j in range(14):
            a=g.uniform(0,tau)+.21*u
            b=a+g.uniform(.25,1.04)
            k=q*g.uniform(.82,1.15)
            brush(arcpts(0,0,k,a,b),g.uniform(3.2,16)*mass*(1-u)**.71,alpha(colour,min(1,3*(1-u))))
            if j%4==0:
                brush(arcpts(0,0,k*1.055,a-.34,b+.01),2.9*mass*(1-u),K)
                for i in range(5):
                    blade(pol(0,0,k,a+.027*i),pol(0,0,1.16*k,a-.17+.023*i),2.18*(1-u),colour)
def comet(p,angle=0,size=1,t=0,k=K,f=W):
    with at(*p,size,angle):
        g=rnd(191+int(t*30))
        for j in range(13):
            y=g.uniform(-99,99)
            a=(g.uniform(-38,46),y)
            c=(g.uniform(-640,-178),y*.6+g.uniform(-28,28))
            b=L(a,c,.47)
            qink(a,shift(b,0,34*sin(t*182+y)),c,g.uniform(2,14),k if j%4 else f)
        for i in (-1,1):
            rake([(27,84*i),(-81,122*i),(-172,117*i),(-238,74*i),(-531,78*i)],4.41,6,5.41,k,g.randrange(20))
def star(p,r=126,seed=1):
    g=rnd(seed*177)
    pts=[]
    for j in range(26):
        a=(j+g.uniform(-.26,.28))*tau/26
        pts.append(pol(*p,r*g.uniform(.72,1.21),a))
        pts.append(pol(*p,r*g.uniform(.12,.38),a+.094))
    return pts
def strike(p,u,r=197,angle=0,colour=W,seed=1):
    if not 0<=u<1:return
    s=r*(.69+.37*min(1,u*4))
    g=rnd(seed)
    with at(*p,1,angle):
        if u<.31:
            poly(star((0,0),s*(1-u*1.5),seed),colour,K,3.73)
            flares((0,0),s*1.63,20,colour,17*(1-u),.91,14,seed)
            flares((0,0),s,13,K,6*(1-u),.91,14,seed+43)
        for j in range(43):
            a=g.choice([-1,1])*g.uniform(.3,2.95)
            t=g.uniform(.23,1.76)
            q=r*t*(1-(1-u)**2.7+.15)
            w=g.uniform(1.5,10)*(1-u)**.58
            b=pol(0,0,q,a)
            l=pol(0,0,q+r*g.uniform(.12,.63)*(1-u),a-.036)
            blade(b,l,w+1.94,K)
            blade(b,l,w,colour)
            if not j%4:inkdot(*b,1.65*w,K)
        arcshock((0,0),u,s*2.7,0,.76,colour,1,seed)
def spike(a,b,w,k,f=False,seed=1,t=0):
    g=rnd(seed)
    pts=zig(a,b,w*2.57,seed,14)
    if f:
        brush(pts,w*3.41,alpha(AZ,.49))
        brush(pts,w*1.84,ICE)
    brush(pts,w,k)
    for j in range(3):
        pp=pts[2+j*3]
        end=shift(pp,w*g.uniform(-8,12),w*g.uniform(-10,9))
        brush(zig(pp,end,w*.67,seed+j,6),w*.51,k)
def bolt(a,b,w=9,salt=0,cold=True,fork=2,frame=None):
    seed=(int(v.t*19) if frame==None else frame)+1373*salt
    g=rnd(seed)
    segs=clamp(round(dist(a,b)/25),5,28)
    res=[a]
    q=perp(unit(a,b))
    for j in range(1,segs):
        z=g.uniform(-12,12)+.036*dist(a,b)*g.uniform(-1,1)
        p=plus(L(a,b,(j+g.uniform(-.55,.55))/segs),q,z)
        res.append(p)
    res.append(b)
    if cold:line(res,alpha(AZ,.34),3.7*w)
    brush(res,w*2.07,ICE if cold else K)
    brush(res,w*(.95 if cold else .52),W)
    for j in range(fork):
        base=g.randrange(1,segs-1)
        root=res[base]
        end=shift(L(root,b,g.uniform(.15,.67)),g.uniform(-61,61),g.uniform(-88,88))
        brush(zig(root,end,8,seed+j,6),w*.58,W if cold else K)


@recorded
def dressed_stone(seed,detail):
    # Different materials shear on different axes: part of a cornice, spall,
    # broken paving or a tapering sliver. No omnipresent faceted boulders.
    j=seed%5
    g=rnd(seed*541+71)
    if j==0:
        h=[(-35,-9),(-27,-23),(28,-18),(36,-9),(29,4),(24,3),(20,12),(-15,19),(-27,11)]
    elif j==1:
        h=[(-32,16),(-19,-11),(-13,-7),(-9,-16),(11,-12),(39,-3),(16,4),(13,10),(-12,17)]
    elif j==2:
        h=[(-19,-7),(-13,-16),(18,-9),(25,-3),(16,1),(22,4),(-1,9),(-18,7)]
    elif j==3:
        h=[(-29,1),(-17,-11),(41,-2),(20,1),(17,5),(-14,13)]
    else:
        h=[(-30,-9),(-22,-25),(1,-19),(8,-8),(11,-11),(21,-1),(14,15),(-4,17),(-19,8)]
    h=[shift(p,g.uniform(-4,4),g.uniform(-3,3)) for p in h]
    poly(h,STONE,K,2.38)
    point=shift(L(h[1],h[-2],.57),-5,-2)
    poly([h[-1],h[0],point,h[-3],h[-2]],INKBLUE,K,1.59)
    poly([point,h[0],h[1],L(h[1],h[2],.19)],LEAD,None)
    blade(h[0],h[1],2.28,K)
    if detail:
        blade(shift(h[1],4,3),shift(h[2],-3,2),2.36,K)
        blade(shift(point,0,4),h[-3],1.58,W)
        if j in (0,1,4):
            q=L(h[1],h[2],.66)
            line([q,shift(q,-5,7),shift(q,0,9),L(point,h[2],.48)],K,1.38)
            nib(*shift(point,-10,0),-14,9,1.19,3,2,K)
            if j==0:
                line([(-21,-17),(-12,-14),(8,-14),(30,-9)],K,2.09)
                blade((-17,-9),(24,-5),4.3,LEAD)

def slab(x,y,s=1,a=0,j=0,kind=0,detail=1):
    with at(x,y,s,a,s*(.78+.14*(j%4))):
        if kind==0:
            dressed_stone(j%43,bool(detail))
            return
        if kind==1:
            g=rnd(j*23)
            w=g.uniform(9,24)
            h=g.uniform(18,47)
            hull=[(-w,4),(-w*.72,-h*.34),(w*.37,-h), (w,-h*.53),(w*.63,7),(-w*.29,h*.57)]
            poly(hull,ICE,INKBLUE,1.49)
            poly([hull[0],hull[1],hull[2],(0,2),hull[-1]],"a5daf3",None)
            poly([hull[2],hull[3],hull[4],(0,2)],"4284ae",None)
            poly([hull[4],hull[-1],hull[0],(-1,-3)],COOL,None)
            blade(hull[0],hull[2],4.13,W)
            blade(shift(hull[1],4,1),(3,7),2.54,W)
            if detail:
                blade((3,4),hull[3],1.62,INKBLUE)
                line([hull[-1],(0,2),hull[2]],W,2.13)
            return
        if kind==3:
            length=37+(j%7)*5
            t=4+(j%5)*1.7
            poly([(-length,-t*.6),(-length*.71,-t),(-6,-t*.79),(length,-t*.8),
                  (length*.52,-1),(length*.85,2),(length*.62,t),(-length*.82,t*.72)],
                 "b37a48",K,2.48)
            blade((-length*.7,-t*.74),(length*.78,-t*.67),3.64,"ffe3af")
            blade((-length*.54,-t*.38),(length*.31,t*.3),2.12,"573623")
            if detail:
                E(-8,2,5.8,3.2,INKBLUE,K,1.23)
                blade((1,2),(length*.51,t*.41),1.58,K)
            return
        g=rnd(j*721)
        A=(-g.uniform(18,33),g.uniform(-18,-9))
        B=(g.uniform(-11,5),g.uniform(-31,-16))
        C=(g.uniform(17,37),g.uniform(-17,-7))
        D0=(C[0]*.85,g.uniform(8,18))
        E0=(g.uniform(-2,17),g.uniform(15,32))
        F0=(g.uniform(-27,-12),g.uniform(9,20))
        O=(g.uniform(-9,9),g.uniform(-5,6))
        face,sh,mid=((STONE,INKBLUE,LEAD),("dfffff","1877ab","69ceeb"),(G,M,D),("e6ad70","46291e","ac6743"))[kind]
        poly([A,B,C,D0,E0,F0],face,K,2.18)
        poly([A,O,E0,F0],sh,K,1.91)
        poly([O,C,D0,E0],mid,K,2.16)
        if detail:
            poly([A,L(A,O,.5),F0],K,None)
            blade(shift(O,2,-3),shift(C,-7,-2),1.67)
            blade(shift(B,2,2),shift(O,-4,-5),1.84)
            nib(10,7,-34,13,1.57,4,3.1,K)
            fleck(-6,-12,9,5,7,-29,j)
            blade(shift(O,2,4),shift(E0,-3,-1),1.85,W)

def rubble(x,y,z=1,width=351,n=29,seed=1,kind=0,t=0):
    g=rnd(11*seed)
    for i in range(n):
        s=z*g.uniform(.24,1.19)
        px=x+g.uniform(-width,width)
        py=y+g.uniform(-3,26)*z+s*6
        if px<-s*60 or px>1280+s*60:continue
        if i%3==0:
            blade((px,py),(px+97*s,py+7*s),24*s,SH)
        slab(px,py-s*24,s,g.uniform(-179,180),i+seed,kind,s>.57)
def shower(p,u,size=1,n=49,power=1,seed=15,angle=0,sector=180,grav=611,kind=0,blot=True):
    """Ballistic fragments. u is in seconds after the impact."""
    if u<0:return
    g=rnd(seed)
    for j in range(n):
        t=u*g.uniform(.83,1.12)
        direction=radians(angle+g.uniform(-sector,sector))
        speed=g.uniform(.24,1.66)*478*power
        base=pol(*p,g.uniform(1,97)*size,direction)
        r=g.uniform(.15,1.1)
        s=(r**1.87)*size*(.28+t*g.uniform(.11,1.86))
        if j%12==0:s*=2.17
        roll=g.uniform(-180,180)+t*g.uniform(-971,971)
        a=pol(*base,speed*t,direction)
        x,y=shift(a,0,.5*grav*t*t)
        if not -88*s<x<1280+88*s or not -88*s<y<720+88*s:continue
        if blot and s<.187:
            inkdot(x,y,2.72*s+1.9,K)
            blade((x,y),pol(x,y,speed*.029,direction+pi),s*7+1.2,K)
        else:slab(x,y,s,roll,j+seed,kind,s>.77)
def rent(p,r,g=0,number=12,base=0,spread=180,aspect=.42,white=False):
    gen=rnd(g)
    k=W if white else K
    with at(*p,1,0,aspect):
        for j in range(number):
            a=radians(base+gen.uniform(-spread,spread))
            reach=gen.uniform(.42,1.32)*r
            q=[(0,0)]
            for l in range(13):
                q.append(pol(0,0,reach*(l+gen.uniform(.29,1.25))/13,a+gen.uniform(-.18,.18)))
            width=gen.uniform(2.87,9.74)
            brush(q,width,k)
            brush([shift(z,0,4.8) for z in q],2.14,W if not white else K)
            blade((0,0),q[6],14.32,k)
            for l in (4,9):
                b=gen.uniform(-.64,.64)
                e=pol(*q[l],gen.uniform(.17,.51)*reach,a+b)
                brush(zig(q[l],e,8,g+j*13+l,5),width*.52,k)
def crater(p,r,w=.34,seed=1):
    g=rnd(seed)
    with at(*p,1,0,w):
        edge=[pol(0,0,r*g.uniform(.74,1.18),j*tau/39) for j in range(39)]
        poly(edge,SH,K,4)
        poly([L((0,0),a,g.uniform(.63,.96)) for a in edge],K,None)
        for j in range(39):
            a=edge[j]
            x,y=L(a,edge[(j+1)%39],.8)
            q=g.uniform(.91,1.48)
            poly([a,(x,y),(x*q,y*q),L(a,(0,0),1-q)],g.choice([LEAD,W,H]),K,2.81)
            blade((x,y),(x*1.28,y*1.28),5.36)
    rent(p,r*2.55,seed,19,aspect=w)
    rubble(p[0],p[1]+.54*r*w,r/165,r*1.29,27,seed)

def puff(seed=0):
    g=rnd(seed)
    edge=[]
    for j in range(22):
        a=j*tau/22
        rad=g.uniform(34,58)
        for i in range(5):
            k=a+.047*i
            r=rad+sin(.69*i)*g.uniform(5,12)
            edge.append(pol(0,0,r,k))
    organic(edge,W,K,1.33,1.16)
    organic([shift(L(j,(0,0),.81),-3,7) for j in edge],G,None,0,1)
    organic([shift(L(j,(0,0),.76),4,-7) for j in edge],W,None,0,.87)
    for j in range(9):
        a=g.uniform(0,tau);n=g.randrange(len(edge))
        brush([L(p,(0,0),.16) for p in (edge+edge[:6])[n:n+5]],1.28)
    F("M-38 16 Q-16 23 -7 9 Q-12 25 10 19 Q19 15 25 8 Q19 24 9 25 Q-17 34 -38 16Z",H)
    qink((-45,6),(-40,22),(-26,19),1.44)
    qink((-19,24),(-5,30),(8,23),1.4)
    fleck(-27,27,12,5,8,12)
def steam(p,u,s=1,flow=0,seed=5,n=12,lift=72):
    if u<0 or u>2.1:return
    g=rnd(seed)
    for j in range(n):
        t=(u-.022*j)*g.uniform(.74,1.35)
        a=g.choice([-1,1])
        x=g.uniform(.45,1.01)*(j*36*a*s+190*s*(1-exp(-4*t))*a)
        y=g.uniform(.33,1.31)*lift
        vel=g.uniform(-23,23)
        b=s*g.uniform(.5,1.29)*max(0,1-.074*j)
        scale=b*(1-exp(-10*t))*sat(1.34-t)
        if t<0 or scale<.02:continue
        nx=p[0]+x+flow*t;ny=p[1]-y*sqrt(t)-scale*24
        if nx<-96 or nx>1376:continue
        with at(nx,ny,scale*1.4,t*vel,scale):
            cached(puff,(-81,-81,162,162),1.43,j%5)

