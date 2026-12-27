"""Six signatures. Each has its own stroke and its own point of contact."""
from arena import *
from witness import portrait
from writ import column,device,leaf,page3
from stone import planview
from summon import roof
def engrave(i,u):
    left=i in (0,1,5)
    m=1 if left else -1
    t=uat(u,0,1.65)
    n=punch(t)
    p=(639-[198,259,218,190,205,208][i]*m+79*m*(1-n),[219,292,175,253,205,217][i]+28*cos(3*t+i))
    z=[1.49,2.18,1.58,2.06,1.49,1.82][i]-.21*n+.53*t**5
    angle=m*([9,-14,4,12,-15,-13][i]+[-17,24,-9,-14,19,20][i]*n)
    v.mode=2 if i in (0,3,4) else 3
    ink=K if v.mode==2 else W
    # Wind and shadows flow off the edge of the same flying paper.
    g=rnd(i+210)
    with at(641,352,m,0,1):
        if v.mode==2:
            rect(-746,-473,703,453,H)
        for j in range(33):
            x=g.uniform(-710,1031)
            y=g.uniform(-437,520)
            k=(j%3)*53
            cut((x-343-112*t,y),(x+236-112*t,y-119),g.uniform(2,16),g,g.choice((M,ASH,D)))
        poly([(33,-628),(160,-412),(120,-341),(224,-304),(146,237),(200,246),(121,382),(124,535),(811,564),(857,-510)],K if ink==K else H,None)
        for j in range(11):
            y=g.uniform(-351,341)
            blade((689,y),(135,y-101),g.uniform(2.46,7),M)
        rag((85,645),(117,-131),(244,32),(230,-610),23,215,u*.41,ink==W)
    x,y=633+m*(373-18*t),325-55*sin(u*2+i)
    rings(x,y,183+33*B(t,-.23,1.18),u,6,530+i,ink)
    with at(x,y,3.48+.38*t,m*(9-17*n)):
        device(i,W if ink==K else K)
    if i==2:
        for j in [0,1]:chainlink((1411,41+471*j),(-360,641*j-54),14,46,1)
    if i==3:
        with at(0,0,1,-31):
            for j in range(21):
                a=g.uniform(-94,734)
                blade((543,a),(2007,a-590),g.uniform(1,12),H)
    portrait(i,*p,z,angle,t)
    if i in (0,2):
        glare(p[0]+47*z,p[1],S(u,.43,1.35),1.43,angle)
    if i==1:
        with at(994,0,1,-15+17*n):
            chainlink((-161,-197),(-210,587),14,88,1,26,True)
            chainlink((161,-197),(210,587),14,74,1,25,True)
    leaves(v.t,11,-191*m,280+i)
    if u<.29:
        wipe(uat(u,-.21,.34),11*m,W,281)
    if u>1.39:
        with at(x,516+31*i,1.,m*(6-i)):
            tears(0,0,291,171 if left else -4,42,789+i,ink,.43)
        v.blur=.14*S(u,1.27,1.79)
        v.center=(x,y)
    v.etch=1.25
    v.fury=.46
def signs(p,z=1,rot0=0,night=.17):
    skyfield(.36,night,rot0)
    v.sun=(620,266,169)
    g=rnd(68)
    for j in range(6):
        x=-50+j*274
        a=pol(*p,448*z,tau*j/6)
        with at(x,789,.338+.246*(j%3),-14+7*j):column(j)
    rect(-47,-35,1342,840,alpha(W,.13))
def victim(q,x=640,y=361,z=1,r=0,**opts):
    kw=dict(broken=1,level=3,turn=1,wind=(-254,118),gear=('claw','fist'))
    return Actor(1,x,y,q,z,-1,r,True,**(kw|opts))
def infinite(u):
    f=S(u,.05,1.19)
    p=(639-51*f,399)
    z=1.2+.44*B(u,.13,1.87)
    signs(p,z,17-35*f,.28)
    a=victim(key(u,(0,WAIT),(.88,BLOCK),(1.49,FOLD),(2.4,FLUNG)),*p,z,18-68*f)
    for m in [-1,1]:
        # Double loop flattening across the sternum.
        with at(*a.ribs(),m,0,1):
            pts=cubic((0,0),(832-262*f,-889+367*f),(760-358*f,703-312*f),(0,0),41)
            brush(pts,78,K)
            brush(pts,7,W)
            for j in range(3):
                brush([shift(q,-6*j,14*j-11) for q in pts],2,H)
    a.draw()
    for m in [1,-1]:
        x=644+m*(861-386*f)
        with at(x,422,-m*3.82,-6*m,3.82):
            with cone((-168,-52),(2,1),1.18,1.07):
                from bones import coat
                coat()
            openhand(False,1,None,0)
    buckle(a.ribs(),u-1.03,1.19,21,639,.92)
    if u>1.21:
        swing(a.ribs(),481,-65,-368,uat(u,1.07,2.5),48,.7,-4)
        v.drag=(-19*S(u,1.54,2.47),-12)
@recorded
def tray():
    P("M-281 -3 Q0 241 282 -3 L291 -27 -295 -31Z",D,K,4.72)
    F("M-261 2 L-34 66 -94 44 177 29 96 60 238 20 Q20 174 -204 63Z",M)
    E(0,-26,294,39,G,K,4.19)
    E(0,-31,261,27,COAL,K,3.86)
    I("M-199 44 Q67 149 217 27",5.77,H)
    nib(-219,31,23,66,3.1,6,5,M)
    with at(0,68,.51):device(1,W)
def balance(u):
    t=uat(u,0,2.37)
    signs((640,360),1,21-38*t,.14)
    x=529+151*t
    y=540+74*B(u,.01,1.12)-474*S(u,1.03,2.86)
    for m in [-1,1]:
        for j in [1,2]:
            chainlink((643-166*m,-397),(x+241*m,y-62+24*j),13,26,1,18)
    with at(x,y,1.32,-11+22*t):tray()
    p=(x+21,y-23)
    q=key(u,(0,FLUNG),(.57,DOWN),(1.12,KNEEL),(1.67,ROCK),(2.41,FLUNG))
    a=victim(q,*shift(p,-61+127*t,-116-487*(1-S(u,-.17,.53))-121*S(u,1.16,2.35)),1.03,-31+69*t,turn=2)
    a.draw()
    buckle(p,u-.47,1.12,90,716,.86)
    if u>.88:
        dashlines(-89,151,1.53)
        jerk(u,1.31,p,.99,-79)
        v.drag=(3,-16*B(u,1.21,2.45))
        leaves(v.t,48,-127)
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
def shutter(u):
    f=S(u,.12,1.12)
    skyfield(.21,.16)
    p=(648,341)
    a=victim(between(u,.02,1.81,ROCK,KNEEL),678,417-83*B(u,.03,1.19),1.51,74-96*f,wind=(-262,-176))
    rings(*p,274,u,9,241,K)
    a.draw()
    for j in range(8):
        r=280+664*(1-f)+61*B(u,.91,1.87)
        pos=pol(*p,r,j*pi*.25+.71*u)
        with at(*pos,1.47,-j*45+28*u):
            chip()
            for k in range(4):blade((73,11*k-17),(479,11*k-18),6,W)
    q=shift(p,-26,6)
    for i in [-1,1]:
        with at(*q,1,38*i):
            y=i*(412-406*f)
            P(f"M-1162 {y} L-784 {y-11} -344 {y-59} -211 {y-91} -82 {y-22} 138 {y} -227 {y+91} -168 {y+66} -356 {y+38}Z",K,W,4.41)
            with at(0,y,.9):tears(0,0,229,175,31,51+i,W,.87)
    buckle(q,u-.91,1.41,31,662,.64,1.1)
    if u>1.06:
        shower(q,(u-1.06)*.41,1.17,30,1.41,730,16,252,475)
        v.blur+=.061*S(u,1.71,2.41)
def crossing(u):
    abstract((608,322),615,True,.93,117)
    t=S(u,.03,1.24)
    a=victim(between(u,0,1.81,HOOK,ROCK),533+214*t,437+42*sin(3*u),1.41,-39+71*t,turn=2,wind=(-342,-104))
    p=a.ribs()
    # Each diagonal sweeps through an open part of the guard.
    for j in range(2):
        if j:a.draw()
        m=2*j-1
        k=uat(u,.41*j-.21,1.38+.48*j)
        x=m*(1116-2130*k)
        with at(592,367,1,51*m):
            for y in [-51,7,24]:
                blade((x+m*641,y),(x-671*m,y-21),96 if y==7 else 11,H)
            with at(x,0,-m*2.75,0,2.75):tears(0,0,136,177,62,374+j,W,.54)
        buckle(p,u-.52-.57*j,1.16,43*m,620+j,.83)
    if u>1.29:
        for j in [-1,1]:
            bleed(p,u-1.32,1.32,-32+127*j,W,316+j)
        v.drag=(18*S(u,1.49,2.04),-16)
    v.etch=1.53
def bench(b):
    i=min(5,max(0,floor((b-168)/4+.002)))
    u=max(0,b-168-4*i)
    if u<1.64:engrave(i,u)
    else:(infinite,balance,shutter,crossing,refusal,embrace)[i](u-1.64)

def refusal(u):
    # A space remains between the two fists. Only the old chain touches.
    f=S(u,-.04,1.12)
    y=481-264*f
    z=.97+.43*S(u,.73,1.87)
    p=(642,y)
    sky_shot(1,.73,6-11*f,.24)
    with at(640,393,z,0):
        rings(0,-132,171,u,8,83,H)
        portrait(4,-310,1,1,3,.51,-1,False)
        bust(1,322,1,.91,-7,1,2,look=-12,anger=.33,broken=1,arm=False,wind=(-295,0))
        for i in [-1,1]:
            x=i*(54+36*f)
            limb(((i*149,165),(i*88,137),(x,y-317)),i==1,1.48,0,'fist',(1.15,1.24,1.28),i,-87+9*i)
        if u<1.29:chainlink((-83,y-317),(82,y-317),13,64*(1-f),1,7,True)
        else:
            for m in [-1,1]:
                xx=m*(82+36*S(u,1.28,2.47))
                chainlink((xx,y-317),(xx-37*m,y-278+96*S(u,1.28,2.47)),14,13,1,4,True)
    if u>1.13:
        bleed(p,u-1.23,.54,73,K,60,25)
        jerk(u,1.29,p,.73,81)
        glare(640,174,S(u,1.11,1.84),1.42,-23)
    leaves(v.t,27,193,516)
def embrace(u):
    f=S(u,.13,1.33)
    skyfield(.21,.38)
    p=(633,359)
    E(636,271,237,237,G,K,8)
    with at(635,251,4.62):device(5)
    a=victim(between(u,0,1.32,SPRING,FOLD),688,478-153*f,1.08+.51*f,-14+63*f,turn=0)
    a.draw()
    for m in [-1,1]:
        x=633+m*(940-511*f)
        wt=(x,531-70*f)
        limb(((641+1493*m,1071),(632+928*m,758),wt),0,5.14,0,'claw',(1.16,1.21,1.13),m,-90-46*m)
    buckle(p,u-1.15,1.4,-76,69,.78)
    if u>1.11:dashlines(85,143,1.37)
    if u>1.78:wipe(uat(u,1.68,2.67),-11,W,317)

