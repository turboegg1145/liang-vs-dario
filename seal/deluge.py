"""Pressure from the fourth seal blackens the paper itself.
Six empty beds in the stone and the last chase across the wash."""
from arena import *
from iconostasis import aureole
from stone import planview
from bench import victim
from writ import device,page3
from caskets import BAYS,loose,ruins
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
def runs(u):
    # In plan, negative depth of the foreground pair is downstage.
    for i,(x,depth) in enumerate(BAYS[:6]):
        y=174-depth*.75
        g=rnd(692+i)
        t=S(u,.16+i*.07,.93+i*.066)
        if t<=0:continue
        n=perp(unit((0,0),(x,y)))
        q=[(0,0)]+[plus((x*j*.1,y*j*.1),n,g.uniform(-24,26)) for j in range(1,10)]+[(x,y)]
        for k in range(10):
            h=sat(t*10-k)
            if h<=0:continue
            p=L(q[k],q[k+1],h)
            width=g.uniform(10,21)+16*B(u,.72,2.02)
            blade(q[k],p,width*1.68,K)
            blade(p,q[k],width,K)
            blade(plus(q[k],n,5),plus(p,n,3),width*.19,G)
        f=S(u,.96+i*.074,1.78+i*.07)
        with at(x,y,1,-5+i*3,.47):
            floor_shadow(0,0,1,166,72)
            if f:
                with at(0,0,1.04*f):
                    E(0,0,234,174,K)
                    for j in range(3):
                        ring(0,0,171+21*j,129+19*j,W,4.3)
                    rent((0,0),417,132+i,17,aspect=.95)
                    g=rnd(147+i)
                    for j in range(23):
                        a=j*.273+f*.12
                        p0=pol(0,0,139,a)
                        cut(p0,pol(0,0,g.uniform(222,378),a),g.uniform(7,24),g,K)
            with at(-41*f,-128*f,.84,18-39*f):loose(i,True)

def fourth(b):
    u=b-211.5
    p=(628,443-77*S(u,.5,2.06))
    if u<.149:
        flarepaint(p,4,40,True)
        return
    z=2.16-1.40*punch(u*.48)
    ang0=-18+19*S(u,.06,1.25)
    planview((35,-34),ang0,z,p)
    with at(*p,z,ang0):
        crater((0,0),387,.86,361)
        for j in range(4):
            k=j*pi*.5
            x,y=pol(0,0,213,k-.65)
            mark(x,y,.96,degrees(k),.27)
        runs(u)
        a=Actor(0,-356-32*S(u,.36,1.6),5,between(u,.65,1.59,ROCK,BACK),1,1,-21,True,level=3,stage=1,turn=1,gear=('guard','open'),wind=(-237,103))
        d=victim(between(u,.3,2.34,FOLD,BACK),331+48*S(u,1.15,2.39),-35,1,-29,turn=2,wind=(-68,-292))
        lift=S(u,.45,1.69)
        # Both shoulders are registered to one wrist in the floor plan.
        center=L((0,9),shift(d.wrist(),-58,5),lift)
        d.lock(1,shift(center,54,5),1)
        a.lock(1,L((-45,-9),a.wrist(),S(u,.51,1.33)),1)
        a.draw();d.draw()
        from signet import block
        with at(*center,1.19+.36*lift,6+19*lift):
            with cone((156,-22),(19,0),1.26,.89):gauntlet(1)
            block(90,-8+4*lift,True,True)
    v.center=p
    v.blur=.094*(1-S(u,.54,2.03))
    jerk(u,.1,p,1.76,96,.95)
    rings(*p,573*sat(u*.62),.28*u,9,130,K)
    for j in [-1,1]:
        bleed(p,u*.86,1.64,42+j*87,K,372+j,53)
    if u>1.19:
        tide(878-707*S(u,1.35,2.89),u,-11,0,1,.81)
        if u>1.68:tide(933-393*S(u,1.88,2.86),u+.3,7,1,-1,.76,66)

def surge(p,z,u,i):
    f=S(u,-.34,.81)
    tail=S(u,.59,1.7)
    m=-1 if i%2 else 1
    with at(*p,m*z,0,z):
        g=rnd(189+i)
        E(0,4,148,22,K)
        h=(203+36*i)*(f+.26)*(1-.68*tail)
        for j in range(9):
            x=g.uniform(-91,88)
            end=(x+g.uniform(17,164),-h*g.uniform(.48,1.22))
            q1=(x-16,-h*.48);q2=shift(end,-67,-48)
            cubicink((x,0),q1,q2,end,43-j,K)
            cubicink((x-8,0),shift(q1,9,0),q2,end,2.3+j%3,H)
            inkdot(*shift(end,17,-33*f),4+3*(j%3))
        with at(44,-h*.7,.72+.38*f,4):crest(i+32,0)
    shower(p,max(0,u*.31),.61*z,17,1.21,261+i,-73,51,661,3)

def upwelling(b):
    u=b-213.96
    t=uat(u,0,2.78)
    # Locked architecture. The changing waterline covers the piers from the bottom.
    # The only travelling silhouettes above the foam are planks freed in the previous cut.
    pan=515*S(t,.285,.948)
    st=Stage(-38,.81,594+pan,315+pan,-4,4,.59)
    ruins(st)
    for i,(x,depth) in enumerate(BAYS[:6]):
        px,py,z=st.cam.foot(x,depth)
        surge((px,py),z,u+.61-i*.105,i)
    water=518-198*S(t,0,1)+pan
    tide(water,u*.71,1,0,-1,.63)
    for j in [0,2,5]:
        k=(j-2)*226+157*t
        pt=st.pt(k)
        with at(pt[0],water+61*sin(j+u*3),.56+.13*sin(j*2),12*cos(3*u+2*j)):
            loose(j,True)
    tide(water+73,u,-1,1,1,.79)
    # The left end submerges under his heel. On release the other end snaps back.
    sink=B(t,0,.61)
    rise=S(t,.09,.88)
    kick=S(t,.45,.68)
    pivot=(417+154*t,water+47+45*sink)
    angle=4-18*sink+23*B(t,.53,1.18)
    with at(*pivot,1.15,angle):
        loose(2,True)
    heel=add(pivot,rot((-101,-41),angle))
    toe=add(pivot,rot((71,-44),angle))
    q=key(t,(0,KNEEL),(.26,BEND),(.44,KNEEL),(.67,SPRING),(1,UP))
    z=.74+.19*rise
    hip=shift(pivot,-38+121*kick,-137-129*S(t,.29,.59)-127*kick)
    a=Actor(0,*hip,q,z,1,7-19*rise,True,level=4,stage=2,turn=1,wind=(-164,216),gear=('fist','claw'))
    a.plant(1,L(heel,a.foot(1),S(t,.48,.64)),-1,angle)
    a.plant(0,L(toe,a.foot(0),S(t,.35,.53)),-1,angle)
    a.draw()
    for j in [-1,1]:
        if t>.36:
            shower(shift(pivot,j*94,7),(t-.36)*.83,.89,30,1.48,162+j,-89+46*j,64,1077,3)
    if .37<t<.66:jerk(u,1.24,pivot,.77,-76,.48)
    tide(water+173,1.31*u,4,0,1,.79,73)
    with clip("M-32 -62 L372 -62 289 741 -29 758Z M851 -21 L1311 -45 1314 751 915 786Z"):
        foreplane()
    v.blur=.103*S(t,.79,1)
    v.drag=(3,-17*B(t,.5,1.15))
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
    t=uat(u,0,3.07)
    st=Stage(-33+45*t,.77,599,287,-7+11*t,4,.63)
    tide(390,u*.45,0,0,-1,.87)
    tide(458,u*.7,7,1,1,.82)
    surge=S(t,.01,.43)
    rebound=B(t,.43,.97)
    sink=S(t,.65,.98)
    # Meet between the two actors without either chest crossing the director's line.
    x=1182-244*surge+139*rebound-17*sink
    p=(x,358-33*surge-64*rebound+207*sink)
    arm=key(t,(0,JUMP),(.43,HOOK),(.73,BACK),(1,STRETCH))
    d=victim(arm,*p,.97,-11*surge+18*rebound,turn=2,gear=('none','claw'),shout=1,wind=(-266,-101))
    q=(142+212*surge-91*rebound,391-43*surge-29*rebound+124*sink)
    a=Actor(0,*q,key(t,(0,JUMP),(.43,STRETCH),(.69,ARMED),(1,STRETCH)),.96,1,-4+12*rebound,
            True,level=4,turn=2,stage=2,wind=(-329,-61),gear=('fist','fist'),arms=(1.1,1.22),shout=1)
    mid=L(d.ribs(),a.ribs(),.5)
    for j in range(4):
        xx=-187+392*j+117*t
        with at(xx,479+39*cos(.81*u+j),.61+.15*sin(j),7+17*sin(4*t+j)):loose(j,j%2==0)
    # His left hand has the seal all the way through the grab.
    for f,i in [(d,-1),(a,1)]:
        power=B(t,.18,.69)+S(t,.71,.97)
        f.lock(1,L(f.wrist(),shift(mid,-61*i,7),power),1)
    d.lock(0,d.point((-141,-13)),1)
    chainlink(d.wrist(0),shift(d.wrist(0),257,81),11,96,1)
    d.draw()
    hold_seal(*shift(d.wrist(0),12,95),1.01,-11,1)
    a.draw()
    tide(681-39*sink,u*1.56,3,0,1,.78)
    buckle(mid,u-1.37,1.19,-3,644,.77)
    if u>1.37:
        for j in [-1,1]:
            bleed(mid,u-1.37,.95,92-89*j,W,649+j)
            jet=1.03*B(u,1.35,3.32)
            with at(641+135*j,556,j*jet,-8*j,jet):crest(14+j,1)
    v.center=mid
    leaves(v.t,32,331,732)
    if u>2.27:tide(872-558*S(u,2.27,3.28),2.83+u*.62,4,0,-1,.97,210)

CARRIED=pose((141,-26),(217,-2,68),(94,-91,42,-85,-56,-112),(122,25,155,121,224,149),
             (-86,-72,-201,-122,-35),(-123,32,-225,-16,16),138)

def shoulder_throw(u):
    """One transfer from the grip to the low shoulder, continued across the reel cut.
    u=0 is beat 228, the instant the prisoner is clear of the broken deck."""
    a0=S(u,-1.74,-.69)
    toss=S(u,-.73,.36)
    fall=uat(u,.29,1.218)
    ground=S(u,1.21,1.71)
    height=241*B(u,-1.07,1.23)
    z=.99-.23*toss+.34*fall-.31*ground
    bottom=605+73*toss-100*ground+27*B(u,-.52,.55)
    st=Stage(7-68*B(u,-1.67,.81),z,bottom,323,9-17*a0+11*fall,4,.64)
    ruins(st)
    if u<.73:
        tide(412+367*S(u,-1.66,.88),u*.57,-2,0,1,.75)
    with st.flat():
        if ground>0:
            crater((47,0),423*ground,.29,411)
            rent((47,0),782*ground,37,18,aspect=.28)
        for j in [-1,1]:
            with at(222*j,-2+9*B(u,-1.7,.21),1.04,3*j+13*j*ground):loose(1+j,True)
    # A keeps the heel on the left plank until the throw is finished.
    hip=-258+59*a0+36*toss-99*fall
    q=key(u,(-1.74,STRETCH),(-1.28,BLOCK),(-.65,BEND),(-.16,UP),(.25,AXE),(.66,HOOK),(1.218,SLAM),(2.4,SLAM))
    a=st.guy(0,hip,q,s=1.02,turn=2,stage=2,level=4,rage=1,wind=(-198,-107),
             gear=('open','claw'),bite=.93,arms=(1.05,1.29))
    a.plant(1,st.pt(-377-76*fall,-28),1,8)
    a.plant(0,st.pt(-91,-32),-1,-2)
    # Lift the hips over the shoulder. The knees lag, then extend behind the falling back.
    body=key(u,(-1.79,STRETCH),(-1.27,BLOCK),(-.84,HOOK),(-.19,CARRIED),(.27,CARRIED),(.7,DOWN),(1.21,FOLD))
    dx=242-117*a0+52*toss+43*fall
    dy=-216-height-157*toss+225*fall**2
    bank=key(u,(-1.78,0),(-.86,12),(-.25,18),(.23,34),(.64,-19),(1.15,0))
    d=victim(body,*st.pt(dx,dy),z,bank,turn=2,gear=('none','open'),shout=.92,wind=(-237,133),armover=True)
    sh1=a.point(a.q[3][0]);sh2=d.point(d.q[3][0])
    control=key(u,(-1.72,(4,-322)),(-1.12,(-12,-302)),(-.54,(-64,-287)),(.21,(-69,-548)),(.62,(119,-351)),(1.22,(8,-97)))
    target=st.pt(*control)
    for j in range(3):
        for origin in (sh1,sh2):
            if dist(origin,target)>252*z:target=plus(origin,unit(origin,target),252*z)
    a.lock(1,shift(target,-39*z,5*z),1)
    d.lock(1,shift(target,39*z,-4*z),1)
    # The bare left hand takes the weight at the ribcage, then slips free.
    support=B(u,-.97,.65)**.58
    palm0=L(a.wrist(0),shift(d.ribs(),-43*z,81*z),support)
    anchor=a.point(a.q[2][0])
    if dist(anchor,palm0)>259*z:palm0=plus(anchor,unit(anchor,palm0),259*z)
    a.lock(0,palm0,1)
    palm=d.wrist(0)
    chainlink(palm,shift(palm,163*z,-61*z),10*z,143*z,1)
    d.draw()
    with at(*palm,z,17+43*B(u,-.81,1.21)):hold_seal(0,92,1,0,1)
    a.draw(far_first=False,armover=True)
    if -.76<u<.79:
        swing(a.ribs(),331,-27,-99,uat(u,-.67,.89),29,.82,6,718)
    if u<.23:tide(566+223*S(u,-1.27,.53),u*.64,2,0,-1,.63)
    if -.58<u<.24:chips(st.pt(-231,-4),u+.55,.81,105,22)
    if .31<u<1.24:
        dashlines(82,82,.97,K)
        v.drag=(7,33*B(u,.38,1.24))
    v.fury+=.43
    v.center=target
    return st

def rip_current(b):
    u=b-224.68
    t=uat(u,0,3.32)
    if t>=.49:
        shoulder_throw(b-228)
        leaves(v.t,15,-248,922)
        return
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
    # The opposing hand closes on the wrist.
    limb(((-353,427),(137,372),shift(p,-83,21)),0,3.87,2,'fist',(1.18,1.36,1.34),1,-16)
    a=shift(p,873-754*S(t,.01,.29),-114+162*t)
    limb(((1604,284),shift(a,472,-217),a),1,4.35,1,'claw',(1.17,1.31,1.31),-1,163)
    buckle(p,u-.82,1.08,177,791,.64)
    v.drag=(17*B(t,.04,.39),4)
    leaves(v.t,30,-471,1090)

def deluge(b):
    if b<213.96:fourth(b)
    elif b<216.74:upwelling(b)
    elif b<219.18:fourthface(b)
    elif b<221.61:emperor_tide(b)
    elif b<224.68:at_sea(b)
    else:rip_current(b)

