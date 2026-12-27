"""Close work, roof collapse, then the fall into the vault."""
from arena import *
from summon import roof
def hardedge(t,a=.15,z=.24):
    return S(t,-a,0)*(1-S(t,.07,z))
def pas(b):
    u=b-69.5
    # Alternating contact positions on the same two rooted torsos. Only an
    # attacking elbow unfolds; the other forearm catches at the new intersection.
    st=roof(-57*cos(u*2.71),1.35+.29*cos(u*2.92),820,12*cos(u*3.1),night=.32,air=1378)
    t=[0,.53,.98,1.48,2.03,2.46,2.98,3.49]
    xs=(-42,49,-49,73,-79,23,95,-9)
    ys=(-429,-321,-368,-276,-456,-418,-375,-371)
    x0=-235+37*sin(3.1*u)
    x1=232+17*sin(3.1*u)
    q=brace(key(u,(0,HOOK),(.43,BEND),(.98,WAIT),(1.48,STRETCH),(2.01,BLOCK),(2.43,UP),(2.91,HOOK),(3.47,WAIT),(4,BEND)),147)
    z=brace(key(u,(0,HOOK),(.53,WAIT),(1,HOOK),(1.42,BACK),(2.01,UP),(2.48,WAIT),(3.02,BLOCK),(3.52,STRETCH),(4,WAIT)),136)
    a=st.guy(0,x0,q,level=2,stage=1,turn=2,arms=(1.02,1.19),bite=.77,wind=(-260,63))
    d=st.guy(1,x1,z,turn=2,level=2,wind=(-310,-11),arms=(1,1.07),bite=.8,shout=.19)
    j=min(range(8),key=lambda i:abs(t[i]-u))
    dt=u-t[j]
    p=st.pt(xs[j],ys[j])
    i=j%2
    for k,aa in enumerate((a,d)):
        m=1-2*k
        arm=(j//2+k)%2
        dest=shift(p,-53*m,0)
        f=hardedge(dt,.24,.251)
        if f>0:aa.lock(arm,L(aa.wrist(arm),dest,f),1)
    # Ink dragged by a sleeve is attached to the same limb.
    c=(d if i==0 else a)
    if -.26<dt<.026:
        wrist=c.wrist((j//2+1-i)%2)
        for k0 in range(6):
            pt=shift(wrist,0,9*k0-32)
            blade(pt,shift(pt,(-1 if i else 1)*(147+k0*26),22*sin(k0*2+j)),6-k0,W if k0%2 else K)
    if i:d.draw();a.draw()
    else:a.draw();d.draw()
    buckle(p,dt,.72 if j%4 else 1.01,15+166*(1-i),454+j,.41,0)
    if j&1 and timeok(dt):swing(p,173,-43,207,uat(dt,-.18,.31),14,.37,38)
    if u>3.58:dashlines(4,103,1)
    v.fury=.42;v.etch+=.21
    leaves(v.t,23,323,291)
def timeok(x):return -.18<x<.31
def windknock(b):
    u=b-73.5
    if u<.14:
        flarepaint((403,391),-57,88)
        return
    f=punch((u-.14)/2.1)
    p=(647+241*f,402-223*f)
    z=2.85-1.22*f
    r=7+32*f
    abstract(p,46,False,1.12,152)
    v.tilt=13+39*f
    bust(1,*p,z,r,2,2,shout=.94,anger=.7,lid=1-S(u,.73,1.35),look=-7,broken=1,wind=(-344,171),body=-23,arm=False)
    chin=add(p,rot((-78*z,78*z),r))
    dt=u-.14
    wt=shift(chin,-136-67*S(u,1.23,1.94),71+244*S(u,1.03,1.95))
    limb(((-217,977),(wt[0]-382,wt[1]+213),wt),0,3.56,1,'fist',(1,1.3,1.25),-1,-34)
    if u>.45:tendon(*shift(wt,-213,93),1.18,-34,1)
    bleed(chin,dt*.61,1.58,-34,K,514)
    swing(chin,327,168,326,uat(u,.1,1.52),32,.87,5)
    jerk(u,.115,chin,1.22,-35,.92)
    dashlines(-31,98,.87)
    if u>.8:glare(*shift(p,-z*23,-z*21),S(u,1,1.93),1.32,14)
    v.blur+=.11*S(u,1.7,2.29)
def ankles(b):
    u=b-75.5
    st=roof(-63,.98-.33*B(u,.1,2.61),606,-11+23*u/2.7,night=.24)
    z=st.z
    a=st.guy(0,-202,between(u,0,1.36,UP,BACK),level=2,stage=1,turn=2,gear=('guard','fist'))
    f=S(u,.36,1.54)
    q=key(u,(0,ROCK),(.57,FLUNG),(1.18,JUMP),(1.71,HEEL),(2.12,KICK))
    d=Actor(1,*st.pt(185-89*f,-351-187*B(u,-.1,2.36)),q,z,-1,219*f,True,level=2,turn=2,gear=('open','claw'),frontleg=0,wind=(-260,-123))
    if u<1.31:
        d.lock(1,L(d.wrist(),a.wrist(),B(u,-.14,1.34)),1)
    else:
        d.plant(0,L(d.foot(0),shift(a.head(),35,-31),S(u,1.32,1.97)),-1,171)
    swing(d.ribs(),261,-93,207,uat(u,.51,2.28),32,.95,-31)
    a.draw()
    d.draw()
    buckle(a.head(),u-1.89,1.18,134,334,.71)
    leaves(v.t,34,-269)
    v.tilt+=13*B(u,.1,1.81)
    if u>1.84:v.blur+=.094*S(u,1.8,2.16)
def collar(b):
    u=b-77.61
    k=S(u,.13,1.71)
    skyfield(.48,.56)
    p=544-76*k,257+243*k
    dashlines(76,122,1.34,W)
    bust(0,*p,1.84,-17-17*k,1,2,shout=.43,lid=B(u,0,1.17),bite=.94,clothes=1,wind=(323,100),arm=False,body=-13)
    # Sole rakes the raised guard and continues to the tiles.
    limb(((-26,922),(663,736),(p[0]+234,p[1]+11)),0,3.52,1,'guard',(1,1,1),1,-118)
    ankle=shift(p,147,-199+92*k)
    from bones import shin
    with cone((1211,-159),ankle,5.2,3.55):shin(False)
    with at(*ankle,-3.66,-33,3.93):shoe(False)
    v.center=p
    v.drag=(-7,23*B(u,.17,1.62))
    for j in range(5):
        pt=shift(p,111+j*7,-33)
        blade(pt,shift(pt,282-j*22,-213-j*73),8-j,W)
    v.fury=.54
    v.blur=.14*S(u,.97,1.63)
def roofbreak(b):
    u=b-79.14
    f=sat(u/2.16)
    g=sat((u-.37)/2.1)
    yy=556-478*g*g
    st=roof(-92,.81-.359*punch(u/2.7),yy,-15+22*g,3,.32,(-2,-1,0),g*1.3,310,1290)
    if u<.46:
        with st.flat():rent((-61,8),649,447,11,aspect=.35)
    p=st.pt(-99,-25+g*g*1061)
    d=Actor(1,*shift(p,st.z*98,st.z*(-245-137*B(u,.1,2.42))),between(u,.21,2.34,SLAM,BEND),st.z,-1,9-28*g,True,level=2,turn=2,wind=(-182,-211),gear=('open','fist'))
    a=Actor(0,*p,between(u,0,1.8,ROCK,FLUNG),st.z*1.09,1,28+154*g,True,turn=2,level=2,stage=1,gear=('claw','claw'))
    if u<1.42:d.lock(1,L(a.ribs(),d.wrist(1),S(u,.68,1.42)),-1)
    a.draw();d.draw()
    buckle(p,u-.23,1.57,93,485,1.46,1)
    chips(st.pt(-82,0),u-.26,1.62,146,72)
    if u>.47:
        shower(st.pt(-81),.37*(u-.47),1,48,.84,16,71,132,319,3)
        v.drag=(0,14*g)
    leaves(v.t,37,-216)
    if u>1.93:wipe(uat(u,1.92,2.92),88,K,354)
def vault_tunnel(b):
    u=b-81.57
    f=uat(u,0,1.95)
    p=(652+58*sin(2*u),350-35*f)
    v.mode=3;v.etch=1.24
    v.tilt=38*f
    # Beams pass outward with the point of view. A hole the size of a coin.
    g=rnd(813)
    for m in range(6,-1,-1):
        z=1/(.18+(m+1)*.47-.9*f) if m else 2+7*f
        if m==1 and f>.99:z=4.2
        colr=W if m==6 else (D if m%2 else COAL)
        with at(*p,z,17*u):
            for i in range(4):
                with at(0,0,1,90*i):
                    rect(-248,-217,232,-184,colr,K,5)
                    for j in range(4):
                        x=g.uniform(-161,142)
                        blade((x,-214+j*6),(x+112,-214+j*6),1.93,G)
    E(*p,114,114,H)
    rings(*p,123,u,8,36,G)
    z=.27+1.69*f*f
    a=Actor(0,*p,between(f,.04,.91,FLUNG,BLOCK),z,1,-68+179*f,True,level=2,stage=1,turn=0,gear=('claw','open'),wind=(216,-121))
    a.draw()
    shower(p,u*.36,1.36,38,1.87,425,37,280,310,3)
    leaves(v.t,44,276)
    racing(p,98,W,1.26,1.19)
    v.center=p;v.blur=.085+.12*f**6
    if f>.82:v.negative=.35*S(f,.82,1)
def gutter(b):
    if b<73.5:pas(b)
    elif b<75.5:windknock(b)
    elif b<77.61:ankles(b)
    elif b<79.14:collar(b)
    elif b<81.57:roofbreak(b)
    else:vault_tunnel(b)

