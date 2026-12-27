"""Pressure from the fourth seal blackens the paper itself.
Wind-blown crests, inverted rooftops and the last chase across the wash."""
from arena import *
from iconostasis import aureole
from stone import planview
from bench import victim
from writ import device,page3
def lipstroke(x,y,z,theta,variant,light):
    g=rnd(variant+519)
    c=K if not light else W
    h=W if not light else K
    with at(x,y,z,theta):
        path="M-260 256 Q-125 231 -70 57 Q-25 -74 134 -72 Q199 -75 233 -2 L214 -10 216 4 198 -5 218 25 192 18 176 6 166 18 171 -7 Q113 -14 95 55 L81 47 87 76 Q68 81 67 127 L59 99 47 164 52 131 Q12 241 -102 256Z"
        P(path,c,c,3.91)
        with clip(path):
            for j in range(25):
                a=j*8
                cubicink((-222+a*.56,241),(-63+a*.59,153),(-152+a*.84,-82),(143,-72+a*.43),g.uniform(.69,3.21),h if j%3 else ASH)
            F("M-92 94 Q-19 -85 139 -74 L154 -59 92 -70 128 -57 112 -56 65 -54 73 -49 35 -37 52 -37 9 -12 23 -15 -16 14 -5 9 -38 41 -28 39Z",h)
        for j in range(7):
            a=g.uniform(-.61,1.18)
            b=pol(124,22,g.uniform(65,123),a-1.3)
            q=pol(*b,g.uniform(12,94),a)
            qink(shift(b,-41,7),shift(q,-9,-22),q,9,c)
            blade(L(b,q,.65),q,3.1,h)
            inkdot(*shift(q,9,7),3.62,c)
        for j in range(61):
            a=g.uniform(-2.29,.87)
            p=pol(107,27,g.uniform(121,215),a)
            inkdot(*p,g.uniform(.64,4.18),h if j%2 else c)
@recorded
def crest(n,white=0):
    lipstroke(0,0,1,0,n,white)
def tide(y,u,angle=0,white=0,side=1,amp=1,seed=414):
    z=1.08
    with at(640,y,side,angle,1):
        c=W if white else K
        pts=[]
        g=rnd(seed)
        def ground(x):
            return amp*(34*sin(.008*x+u*3.1)+26*cos(x*.021+u*5.3)+13*sin(.016*x-u*2.07))
        for j in range(-55,56):
            x=18*j
            pts.append((x,ground(x)+g.uniform(-7,11)))
        poly(pts+[(1024,1270),(-1024,1270)],c,None)
        for j in range(9):
            brush([(x,y+13+j*23+27*sin(.011*x+u+j*.61)) for x,y in pts],g.uniform(1.64,4.15),M if j%3 else (K if white else W))
        for j in range(-2,4):
            x=(j*429+173*u+1311)%2574-1214
            yy=ground(x)
            k=.65+.52*cos(j*13.37)*.45+.11*sin(3*u+j)
            with at(x,yy-42*k,k,-13-17*sin(3*u+j)):crest(j,white)
def fourth(b):
    u=b-211.5
    p=(647,444-137*S(u,.5,2.06))
    if u<.149:
        flarepaint(p,4,40,True)
        return
    z=2.16-1.64*punch(u*.41)
    planview((35,-34),-19+21*u,z,p)
    with at(*p,z,-19+21*u):
        crater((0,0),523,.86,361)
        for j in range(4):
            k=j*pi*.5
            x,y=pol(0,0,213,k-.65)
            mark(x,y,.96,degrees(k),.27)
        a=Actor(0,-356,5,ROCK,1,1,-21,True,level=3,stage=1,turn=1,gear=('guard','open'),wind=(-207,103))
        d=victim(FOLD,331,-35,1,-29,turn=2,wind=(-68,-292))
        d.lock(1,(65,-36),1)
        a.lock(1,(-45,-9),1)
        a.draw();d.draw()
        with at(0,9,1.61,6):hold_seal(0,0,1,0,1)
    v.center=p
    v.blur=.094*(1-S(u,.54,2.03))
    jerk(u,.1,p,1.76,96,.95)
    rings(*p,573*sat(u*.62),u,13,130,K)
    for j in [-1,1]:
        bleed(p,u*.86,1.64,42+j*87,K,372+j,63)
    if u>.51:
        tide(824-917*S(u,.58,2.73),u,-17,0,1,1.23)
        if u>1.21:tide(946-647*S(u,1.23,2.94),u+.3,7,1,-1,.76,66)
def upwelling(b):
    u=b-213.96
    t=uat(u,0,2.83)
    st=Stage(-138*u,.479+.17*t,576,227,17-34*t,4,.64)
    v.sun=(630,260,183)
    p=(619,462)
    tide(542-282*t,u*.71,4,0,-1)
    for j in range(6):
        with at(j*266-106,514-163*t+161*sin(j*3),.39+.59*sin(.6*j),18*sin(j*2)-37*t):
            # Break only the upper storeys, leaving loose timbers above the rafters.
            with clip("M-265 -662 L-84 -629 -66 -541 -45 -493 -34 -532 -31 -509 0 -560 26 -509 34 -541 59 -485 72 -535 108 -558 170 -694 266 -696 283 116 -247 123Z"):
                pagoda(j)
            if j%2:
                blade((-53,-444),(-75,-571),8,K)
                blade((12,-451),(55,-565),9,K)
    tide(656-227*t,u,-1,1,1,1.13)
    a=Actor(0,*shift(p,-129+97*t,12-414*t+231*t*t),between(t,0,.81,KNEEL,SPRING),.67+.46*t,1,12-37*t,True,level=4,turn=1,wind=(-137,196),gear=('open','claw'))
    a.draw()
    shower((610,571),u*.39,1.31,53,1.77,159,-97,85,575,3)
    tide(792-322*t,1.31*u,9,0,1,.81,73)
    foreplane()
    v.blur=.117*S(t,.74,1)
    v.center=a.head()
def fourthface(b):
    u=b-216.74
    t=uat(u,0,2.47)
    v.mode=3
    x=602+33*sin(u*3)
    y=428-182*S(u,.25,1.62)
    z=4.41-2.56*punch(t)
    aureole(x,y,351)
    for j in [-1,1]:
        with at(639,227,j,0,1):
            for i in range(10):
                a=(147,34*i)
                rag(a,(391,-87+41*i),(411,53*i-71),(834,398+211*sin(t*6+i)),27-i,46+i,u,i%3==1)
    bust(0,x,y,z,21-28*S(t,.09,.69),0,4,look=2,anger=1,beast=1.23,bite=.92,shine=1-S(u,.32,.96),broken=True,clothes=2)
    for j in [-1,1]:
        p=(x+j*89,y-9)
        glare(*p,S(u,.49,1.17),1.11,-7)
    jerk(u,.77,(621,339),1.01,51)
    if u>1.3:
        bleed((619,471),u-1.32,1.51,121,K,49)
        dashlines(87,65,.91,W)
    v.fury=.97;v.etch=1.59;v.focus=.37
    if t>.79:wipe(uat(t,.76,1.18),-57,K,242)

def emperor_tide(b):
    u=b-219.18
    f=uat(u,0,2.43)
    skyfield(.47,.72,17-22*f)
    p=(652,162+86*f)
    blacksun(*p,174+164*f,.61*u)
    x,y=738-126*f,141+39*B(u,.24,2.16)
    # The mantle opens like shutters. Its edges become the crests below.
    for m in [-1,1]:
        with at(x,y,1,0,1):
            for i in range(4):
                start=(-51+27*i,61)
                rag(start,(-360*m,-12+i*24),(-471*m,247*i-163),(-808*m,371+212*cos(u*3)),57,221+i,u,False)
    a=Actor(1,x,y,KNEEL,.78+1.18*punch(f),-1,-17+27*f,True,turn=0,level=3,broken=True,arms=(1.32,1.52),gear=('claw','none'),wind=(-309,27),shout=.63+f*.39)
    a.y+=221+207*f
    s=.97+2.72*f
    q=(866-46*B(f,.15,1.63),343+338*f)
    a.lock(1,shift(q,-21,-101*s),1)
    a.draw()
    chainlink(shift(q,17,-98*s),(1406,-130),17,85+294*B(f,0,1.21),1)
    with at(*q,s,-13+24*f):hold_seal(0,0,1,0,1)
    if f>.22:
        v.center=q;v.blur=.096*(f**3)
    tide(733-81*f,u*1.7,-4,0,-1)
    leaves(v.t,13,363,616,1)
def at_sea(b):
    u=b-221.61
    t=uat(u,0,3.12)
    k=S(t,.36,.74)
    skyfield(.38,.47,-11+23*t)
    v.sun=(420+237*t,281,159)
    tide(390,u*.45,0,0,-1,.87)
    tide(458,u*.7,7,1,1,.82)
    x=1140-577*punch(t*.96)
    p=(x,277+73*sin(2.67*u))
    d=victim(between(t,.03,.76,RUN,SLAM),*p,1.04-.31*t,36-69*k,turn=2,gear=('open','fist'))
    q=(182+753*t,374-98*B(t,0,.78))
    a=Actor(0,*q,between(t,0,.54,RUN,STRETCH),.82+fmod(.33*t,1),1,-17+32*t,True,level=4,turn=2,stage=2,wind=(-332,-44),gear=('fist','claw'),arms=(1.22,1.54),shout=1)
    # Distance is closed before the two arms meet.
    mid=L(d.ribs(),a.ribs(),.5)
    if .28<t<.74:
        power=B(t,.28,.74)
        for f,i in [(d,-1),(a,1)]:
            f.lock(1,L(f.wrist(),shift(mid,-55*i,4),power),1)
    for j in range(4):
        xx=-187+392*j+117*sin(u*2+j)
        with at(xx,641+205*cos(.81*u+j),.43+.25*sin(j),40*j+71*t):archive(j%3)
    if t<.53:d.draw();a.draw()
    else:a.draw();d.draw()
    tide(639,u*1.68,3,0,1,1.1)
    buckle(mid,u-1.37,1.29,-3,644,.91)
    if u>1.37:
        for j in [0,1]:
            bleed((641,407),u-1.37,1.43,88-179*j,W,649+j)
        jet=1.48*B(u,1.18,3.67)
        for j in [-1,1]:
            with at(644,489,j*jet,-8*j,jet):
                crest(14+j,1)
    v.center=mid
    leaves(v.t,41,331,732)
    if u>2.26:wipe(uat(u,2.35,3.53),-43,K,403)
def rip_current(b):
    u=b-224.68
    t=uat(u,0,3.32)
    # Reverse angle on the submerged fist then on the second hand closing.
    v.mode=3;v.etch=1.43
    p=(592+112*sin(u*1.17),351-94*S(u,1.2,2.66))
    rings(*p,224+89*t,u,9,813,H)
    for m in [-1,1]:
        with at(*p,m,0,1):
            for j in range(6):
                a=(23,-71+j*22)
                colr=(j%3!=0)
                rag(a,(133,281-97*j),(321,-229+91*j),(955,212*sin(u*6+j)),36-j*3,j,u,colr)
    if t<.49:
        # The opposing hand closes on the wrist.
        limb(((-353,427),(137,372),shift(p,-83,21)),0,3.87,2,'fist',(1.18,1.36,1.34),1,-16)
        a=shift(p,873-754*S(t,.01,.29),-114+162*t)
        limb(((1604,284),shift(a,472,-217),a),1,4.35,1,'claw',(1.17,1.31,1.31),-1,163)
        buckle(p,u-.82,1.08,177,791,.64)
        v.drag=(17*B(t,.04,.39),4)
    else:
        k=S(t,.49,.98)
        with at(*p,1.49-.39*k,-41+193*k):
            d=victim(between(k,0,1.0,STRETCH,ROCK),249,51,1,17,turn=2)
            a=Actor(0,-237,98,between(k,0,.67,BREAK,UP),1,1,-11,True,turn=2,level=4,wind=(-331,-101),gear=('fist','claw'),stage=2)
            d.lock(1,(29,-76),1)
            a.lock(1,(-29,-76),1)
            d.draw();a.draw()
            swing((41,-30),314,63,-331,k,38,.72)
        racing(p,171,W,1.27,1.29)
        v.center=p;v.blur=.091*B(t,.51,1.13)
    leaves(v.t,30,-471,1090)
def deluge(b):
    if b<213.96:fourth(b)
    elif b<216.74:upwelling(b)
    elif b<219.18:fourthface(b)
    elif b<221.61:emperor_tide(b)
    elif b<224.68:at_sea(b)
    else:rip_current(b)

