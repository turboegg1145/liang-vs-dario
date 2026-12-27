"""The fall is a chain of throws joined by the two-handed lock."""
from arena import *
def air(b):
    u=b-114.5
    h=uat(u,0,3.14)
    skyfield(.3*u,.18,-17+31*h)
    v.sun=(638,331,175)
    z=.79+.23*B(h,0,1)
    spin=39*sin(u*1.76)
    p=(623,382)
    with at(*p,z,spin):
        # Heels pass on either side. The second contact closes the gap.
        q=key(u,(0,JUMP),(.43,BLOCK),(.94,BACK),(1.41,KICK),(1.98,BLOCK),(2.71,BEND),(3,JUMP))
        zq=key(u,(0,KICK),(.56,KICK),(1.19,FOLD),(1.81,WAIT),(2.3,STRETCH),(3,BACK))
        x=187+42*B(u,1.45,2.44)
        a=Actor(0,-x,55+68*cos(u*2),q,1,1,-22+23*h,True,level=2,stage=1,turn=2,wind=(-309,61),frontleg=0,legs=(1.24,1),gear=('open','fist'))
        d=Actor(1,187,-63+86*sin(u*2),zq,1,-1,36-76*h,True,turn=2,wind=(-215,-139),level=2,arms=(1,1.24),frontleg=0,gear=('claw','fist'))
        l0=L(a.head(),a.wrist(),.83)
        l1=shift(d.ribs(),-41,-37)
        if u<1.02:
            d.plant(0,L(d.foot(),l0,B(u,-.29,.97)),1,9)
        if .92<u<1.95:
            a.plant(0,L(a.foot(),l1,B(u,.93,1.92)),1,-18)
        pt=(6,5-78*S(u,2.19,3.04))
        if u>1.71:
            a.lock(1,L(a.wrist(),(-49,3),S(u,1.83,2.25)),1)
            d.lock(1,L(d.wrist(),(50,8),S(u,1.8,2.27)),1)
            a.lock(0,L(a.wrist(0),shift(pt,19,22),S(u,2.02,2.74)),1)
        d.draw();a.draw()
        swing((5,8),303,211,-97,uat(u,.43,1.66),18,.97,-43)
    for j,(t,local0) in enumerate([(.32,l0),(1.37,l1),(2.27,(0,5))]):
        pos=add(p,rot((local0[0]*z,local0[1]*z),spin))
        buckle(pos,u-t,.98,158-j*69,634+j,.72)
    leaves(v.t,44,-245)
    v.blur+=.122*S(u,2.72,3.22)
def take(b):
    u=b-117.62
    # Dario's chain is wound around the resisting sleeve. The lighter
    # hand turns it over and pulls on the slack just behind his elbow.
    abstract((618,376),145,False,1.25,127)
    s=S(u,.19,1.42)
    p=(734-336*s,313+153*s)
    roll=-12+32*s
    with at(*p,1,roll):
        limb(((1301,-312),(635,-127),(31,3)),1,4.52,0,'fist',(1.17,1.28,1.15),-1,172)
        chainlink((476,-218),(92,39),24,12+123*(1-s),1)
        limb(((-820,782),(-414,332),(-72,149)),0,3.65,1,'claw',(1.42,1.18,1.29),1,-42)
        for i in range(2):
            x=i*133-101*s
            chainlink((x-163,103),(x+96,-151),21,61,1,9)
    chainlink(shift(p,49,-22),(1424,-139),17,351*(1-s),1,28)
    jerk(u,.78,p,.86,159)
    glare(p[0]+24,p[1]+21,S(u,.05,.81),1.3,-11)
    v.drag=(-24*B(u,.53,1.65),9*B(u,.67,1.55))
    dashlines(-24,62,.73)
def bracket(u):
    """Broken eaves fixed to the left tower, in the same plane as the sole."""
    with at(-555,0):
        P("M-44 -744 L54 -737 78 750 -63 734Z",D,K,5)
        F("M-38 -655 L-27 -184 -47 707 -12 578 -8 -624Z M24 -645 L48 -605 44 168 32 73Z",M)
        for y in (-255,-190,185,237):
            P(f'M-64 {y} L68 {y} 71 {y+26} -61 {y+22}Z',K,G,2)
            for a in [-36,3,39]:E(a,y+13,5,5,G)
        P("M28 285 L198 48 257 42 50 336Z",D,K,4)
        blade((55,255),(201,56),7,H)
        P("M-204 2 L367 0 426 9 398 20 416 24 371 42 395 48 329 63 -217 72Z",COAL,K,5.7)
        F("M-166 1 L342 -2 317 9 198 13 227 8 -184 19Z M363 14 L397 12 300 37Z",G)
        for j in range(9):
            blade((-45,19+j*5),(329-41*(j%3),12+j*6),1.8,G if j%2 else K)
        for x in [35,67,290]:
            rect(x,0,x+20,66,K,H,1.45)
            E(x+9,37,5,7,M)
        if u>.36:
            with at(272,0,1,19):
                rent((0,0),103*punch((u-.35)/.71),205,9,74,71,.64)
        if u>1.06:
            for j in range(8):
                with at(307+j*7+103*(u-1.06),43+20*j*(u-1.06)**2,1,74*(u-1)*(-1)**j):
                    blade((-24,7),(43,-21),7,K)

def springboard(b):
    """Brace on a broken strut. Pull against it, then send the heel over the guard."""
    u=b-119.33
    k=S(u,1.34,2.07)
    fly=uat(u,1.91,3.02)
    # The camera follows the losing shoulder only after the heel has landed.
    scale=.963+.068*B(u,.83,2.56)
    focus=-41+134*k+81*fly
    height=548+25*B(u,.71,2.27)-155*fly*fly
    skyfield(.031*u,.29,0)
    v.sun=(772-72*k,192,147)
    for j,(x,y) in enumerate([(-701,652),(-446,636),(477,670),(698,601)]):
        with at(640+x-.36*focus,y+.35*height,.55+(j%2)*.16):pagoda(j)
    with at(640-focus*scale,height,scale):
        bracket(u)
        # Different paths and independent centres of mass, held by the wrapped wrist.
        x,y=key(u,(0,(-248,-268)),(.39,(-227,-214)),(.86,(-234,-143)),
                    (1.29,(-162,-236)),(1.91,(-69,-286)),(2.96,(16,-274)))
        a=Actor(0,x,y,key(u,(0,JUMP),(.49,SIT),(.87,KNEEL),(1.38,JUMP),(1.91,KICK),
                (2.39,BACK),(2.99,AXE)),1,1,1-8*k,True,turn=2,stage=1,level=2,
                gear=('claw','guard'),wind=(-248,-33),legs=((1.03,1.12,1.16),1),frontleg=0)
        x1,y1=key(u,(0,(245,-233)),(.75,(212,-173)),(1.42,(171,-124)),(1.91,(187,-101)))
        x1+=168*fly
        y1+=403*fly+124*fly*fly
        d=Actor(1,x1,y1,key(u,(0,STRETCH),(.94,HOOK),(1.62,BLOCK),(1.9,FOLD),
                (2.25,ROCK),(2.85,FLUNG)),.95,-1,-12+46*fly,True,turn=2,level=2,
                wind=(-294 if fly<.1 else -133,-26-326*fly),gear=('claw','fist'),broken=True,shout=k)
        toe=(-277,-25)
        if u<1.53:
            anchor=S(u,-.18,.36)*(1-S(u,1.12,1.53))
            a.plant(1,L(a.foot(1),toe,anchor),-1,0)
        lock=1-S(u,1.58,2.17)
        q=key(u,(0,(-17,-354)),(.52,(-64,-244)),(.92,(-83,-219)),(1.57,(-61,-279)),(2.17,(33,-337)))
        if lock:
            a.lock(1,L(a.wrist(),shift(q,-31,3),lock),1)
            d.lock(1,L(d.wrist(),shift(q,27,-9),lock),-1)
        if .47<u<1.54:
            a.lock(0,L(a.wrist(0),shift(q,-18,23),B(u,.47,1.54)),1)
        hit=shift(d.ribs(),-19,-8)
        aim=shift(hit,-35,-32)
        ankle=key(u,(0,(-131,-82)),(.68,(-136,-44)),(1.31,(-108,-107)),
                  (1.67,(21,-153)),(1.91,aim))
        # Fold the knee towards his target. Keep it out of the rear shin's silhouette.
        ca=L(ankle,aim,S(u,1.67,1.91))
        k0=key(u,(0,(-127,-183)),(.68,(-95,-154)),(1.31,(-26,-221)),
                 (1.71,(55,-256)),(1.91,L((x,y),ca,.51)))
        a.q=setleg(a.q,0,a.inv(L(ca,a.foot(0),S(u,1.98,2.46))),-24+38*k,
                   knee=L(a.inv(k0),a.q[4][0],S(u,1.97,2.49)))
        if u<2.41:
            loose=S(u,1.93,2.4)
            tail=L(a.wrist(),shift(d.wrist(),-168,-325),loose)
            chainlink(tail,d.wrist(),10,18+49*(1-k)+53*loose,1,None,True)
        d.draw();a.draw()
        if .26<u<1.21:arcshock((-269,0),sat((u-.36)/.84),169,6,.14,W,.8)
        if 1.14<u<2.22:swing(a.ribs(),266,-21,88,uat(u,1.1,2.26),31,.98,-4)
    def world(pt):return (640+(pt[0]-focus)*scale,height+pt[1]*scale)
    support=world((-263,0));point=world(hit)
    if u>.35:shower(support,(u-.35)*.34,.66,24,1.05,9,-45,73,840,1)
    if u>1.08:shower(support,(u-1.08)*.42,.86,42,1.36,31,-34,71,928,1)
    jerk(u,.36,support,.65,81,.39)
    buckle(point,u-1.91,1.52,65,514,1.1)
    if 1.882<u<1.996:flarepaint(point,62,722)
    if u>1.84:
        dashlines(71,73,1.16,W)
        v.center=point
        v.drag=(3*fly,14*fly)
    leaves(v.t,21,144,770)

def first_drop(b):
    u=b-122.31
    p=(656,573)
    if .21<u<.33:
        flarepaint(p,83,770)
        return
    st=Stage(-60,1.19-.51*B(u,-.24,2.7),572,280,-23+33*S(u,0,2.96),3,.27)
    with st.flat():
        if u>.14:
            crater((-23,-7),388*punch((u-.11)/1.26),.38,64)
            rent((-79,1),660,594)
    p=st.pt(5,0)
    d=Actor(1,*st.pt(5-117*(1-sat(u/.26)),-79-515*(1-sat((u+.015)/.28)**1.25)-119*B(u,.33,1.26)),key(u,(0,FLUNG),(.48,FOLD),(.91,ROCK),(1.6,DOWN),(2.5,KNEEL)),st.z,-1,39*(1-S(u,.15,1.32)),True,turn=1,level=2,wind=(-384,-158),blink=1-S(u,.49,1.53),gear=('claw','open'))
    d.draw()
    chips(p,u-.21,1.43,765,64)
    ripples(p,u-.23,1.27)
    jerk(u,.24,p,1.27,91,1.04)
    if u>1.61:
        v.center=d.head()
        v.etch+=.46*S(u,1.57,2.6)
        v.blur=.08*S(u,1.78,2.59)
        for j in range(5):
            q=shift(d.head(),-71+31*j,31)
            rag(q,shift(q,313,134),shift(q,324,-166),shift(q,772,231*sin(6*u+j)),12+j,38+j,u,False)
    leaves(v.t,34,417)
def incoming(b):
    u=b-124.72
    z=1.84+1.41*punch(u/2.55)
    p=(722-191*S(u,0,1.86),348-61*u)
    sky_shot(1,u*.41,-9,.43)
    bust(1,*p,z,19-41*S(u,.36,1.82),1,2,wind=(-183,133),anger=1-S(u,.36,1.14),lid=B(u,.29,.83),smirk=S(u,.72,1.4),look=4+4*S(u,.23,.86),broken=1)
    eye=shift(p,-63,23)
    glare(*eye,S(u,.68,1.41),1.38,-15)
    leaves(v.t,21,-311,131)
    # The mantle cuts across the opening as the smile appears.
    k=S(u,1.18,2.1)
    if k:
        with at(0,773-473*k):
            for j in range(8):
                rag((1451,122+j*51),(863,-201+31*j),(326,11+j*49),(-312,-141+64*j),98-j*5,411+j,u,False)
        v.drag=(-31*k,11*k)
def plummet(b):
    u=b-126.57
    k=uat(u,0,2.43)
    if k<.49:sky_shot(0,u,-21,.16)
    else:sky_shot(0,u,-21+57*S(k,.49,.98),.16)
    v.sun=(571,192,187)
    z=.58+.93*k+1.19*k**4
    q=between(k,.18,1,AXE,SLAM)
    pp=(561-266*k,458-36*k+74*cos(3*k))
    a=Actor(0,*pp,q,z,1,7+13*k,True,turn=1,level=2,stage=1,arms=(1.16,(1.21,1.26,1.63)),gear=('guard','front'),rage=.96,shout=.53,wind=(-244,-192))
    p=(527+212*k,-1+341*k+174*k**3)
    a.lock(1,p,-1)
    a.lock(0,shift(p,-62*z,-33*z),-1)
    for j in range(3):
        pt=a.head()
        rag(shift(pt,-13*j,-22),shift(pt,-115,-71-j*37),shift(pt,-214,-221-41*j),shift(pt,-621,-411-71*j),17-j*3,321+j,u,1)
    a.draw()
    racing(p,174,K,1.03,1.34)
    v.center=p
    v.blur=.037+.113*k*k
    if k>.84:v.drag=(6,31*S(k,.84,1))
    leaves(v.t,36,-331)
def falling(b):
    if b<117.62:air(b)
    elif b<119.33:take(b)
    elif b<122.31:springboard(b)
    elif b<124.72:first_drop(b)
    elif b<126.57:incoming(b)
    else:plummet(b)

