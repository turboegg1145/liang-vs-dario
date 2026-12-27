"""Ridge sequence. The archive guardian vs the pin on the lapel."""
from arena import *
from herald import cetacean
import clawd
def roof(x,z,y=591,bank=0,damage=2,night=.12,broken=(),drop=0,h=340,air=1050):
    return Stage(x,z,y,h,bank,damage,night,True,air,broken,drop)
def hook(b):
    u=b-50.5
    shove=S(u,1.71,3.84)
    a0=-279+91*S(u,.03,1.41)+164*shove
    d0=202+213*shove
    st=roof(-25+224*shove,1.08-.29*B(u,.4,4.3),601,-11+32*B(u,.67,2.94))
    aq=key(u,(0,JUMP),(.42,STRETCH),(1.04,HOOK),(1.48,SIT),(2.03,SIT),(2.66,KICK),(3.72,WAIT))
    dq=key(u,(0,KNEEL),(.43,BLOCK),(.86,WAIT),(1.51,STRETCH),(1.87,STRETCH),(2.54,WAIT),(2.82,BACK),(3.94,ARMED))
    a=st.guy(0,a0,aq,level=2,stage=1,turn=2,y=-87*(1-S(u,0,.47)),arms=(1,1.23),legs=(1.21,1),frontleg=0 if u>2.07 else -1)
    d=st.guy(1,d0,dq,level=2,turn=2,gear=('fist','claw'),wind=(-243,-107))
    p=shift(d.wrist(),-16,39)
    if .13<u<1.12:contact(a,1,L(shift(a.wrist(),55,0),p,B(u,.14,1.18)))
    if 2.16<u<3.28:
        w=B(u,2.16,3.28)
        a.plant(0,L(a.foot(),shift(d.ribs(),-67,-27),w),-1,-27*w)
    d.draw();a.draw()
    buckle(p,u-.461,.91,-13,13,.61)
    swing(d.ribs(),347,-85,-209,uat(u,.98,2.09),26,.41,-21,11)
    if 1.2<u<1.82:v.drag=(-17*B(u,1.2,1.82),1)
    buckle(d.ribs(),u-2.61,1.27,-26,11,1.11)
    swing(a.ribs(),364,58,-37,uat(u,2.04,3.16),23,.9,0,3)
    chips(st.pt(d0+91),u-2.83,.76,193,19)
    if u>3.03:
        chainlink(d.wrist(0),(1409,30),8,288*(1-S(u,3.12,3.76)),1,24)
        v.tilt-=15*S(u,3.1,3.98)
    leaves(v.t,29,-213)
def cast(b):
    # Release the actual signet. Its loose ring and split ribbon persist to the block.
    u=b-54.5
    f=S(u,.04,1.07)
    sky_shot(1,u,-6+14*f,.39)
    x,y=826-94*f,269+18*f
    rings(x,y,216,u,7,44,W)
    bust(1,x,y,1.74,9-17*f,1,2,anger=1,shout=.65*f,look=9.5,wind=(-238,-94),bite=f,arm=False)
    p=(1071-662*f,193+166*f+131*B(u,.03,1.09))
    z=1.51+.57*f
    thrown=S(u,.81,1.6)
    j=shift(p,-795*thrown,81*thrown**2-167*thrown)
    theta=-27+38*f-79*thrown
    h=add(j,rot((0,-119*z),theta))
    qink((1219,458),(966,714),shift(p,26,68),16,K)
    wrist=add(p,rot((0,-119*z),-27+38*f))
    limb(((1164,765),(899-268*f,452+58*f),wrist),1,3.28,0,'none' if u<.91 else 'open',(1.14,1.05,.91),1,-157)
    if thrown>.02:
        chainlink(h,shift(wrist,8,15),15,69*(1-thrown),1)
    with at(*j,z,theta):
        seal()
        if u<.92:grasp()
    jerk(u,.97,wrist,.63,154)
    swing((783,456),399,57,213,uat(u,.18,1.46),29,.78,-8)
    if u>1.08:v.drag=(-21*S(u,1.06,1.6),2)
    leaves(v.t,26,226)

def chase(b):
    # The low camera does not pass the line joining the two fighters.
    u=b-56.12
    if u<.81:
        skyfield(-u,.22,4)
        t=uat(u,0,.83)
        p=(1136-1121*t,348+211*(t-.63)**2)
        z=1.64+1.86*B(t,0,1.12)
        # The top of the seal points backwards in this view.
        r=71+59*t
        edge=add(p,rot((0,-110*z),r))
        dashlines(-3,123,1.57,W)
        chainlink(edge,(1478,159),16,48,1)
        with at(*p,z,r):seal()
        score(501,319,532,-3,48,1.12,K,166,12)
        v.center=p;v.blur=.035
        return
    if u<3.44:
        clawd.charge((u-.81)*1.05)
        # The signet has gone past us. Its trailing links clear the lower edge.
        if u<1.35:
            chainlink((-220,417+618*(u-.81)),(1470,627+349*(u-.81)),23,76,1,27)
        return
    t=u-3.44
    st=roof(-18-144*t,.65+.09*S(t,.4,1.51),596,-8,2,.22)
    x=-544-56*t
    a=st.guy(0,x,brace(between(t,.02,.85,WAIT,BLOCK),163),level=2,stage=1,turn=1,
             gear=('guard','claw'),wind=(-256,-15))
    r=281+867*(1-sat(t/1.33))
    p=st.pt(r,-228)
    # The signet reaches the guard before the much larger forepaw.
    q=st.pt(x+162+951*(1-sat(t/.78)), -295+42*B(t,0,.96)-743*max(0,t-.8))
    chainlink(q,shift(p,-122,-285),8,71,1)
    with at(*p,st.z*.974,-5):clawd.emperor(2+t*.59,.84)
    if t<.99:
        contact(a,0,L(a.wrist(0),shift(q,-38,18),B(t,.27,1.25)),.75)
    a.draw()
    with at(*q,st.z*1.07,98+t*194):seal()
    buckle(q,t-.774,.85,-85,28,.61)
    if t>.72:swing(a.ribs(),243,110,-68,uat(t,.7,1.49),14,.61)
    chips(st.pt(r+113),t-.35,.84,64,14)
    dashlines(-6,49,.91,W)

def caught(b):
    u=b-60.89
    k=S(u,-.03,.53)
    press=S(u,.56,2.35)
    # The left edge of the square paw remains between the palms while the boots skid.
    scale=1.13+.48*press
    track=-311*press-114*k
    st=roof(track,scale,635+141*press,-7+14*press,2,.23)
    ax=-201+track
    brace_x=301-111*k-18*B(u,.95,2.37)+88*S(u,1.87,2.54)
    p=st.pt(ax+brace_x,-329+47*k+64*press-154*S(u,1.78,2.59))
    z=scale*1.59
    origin=shift(p,389*z,4*z)
    # The arm continues into Clawd's flank beyond the right edge.
    with at(*origin,z):
        P("M-226 -161 L165 -155 193 145 -211 155Z",H,K,5)
        clawd.eye(-136,-74,1.14,0)
        clawd.tab(-1)
    q=brace(key(u,(0,BLOCK),(.55,BACK),(1.29,WAIT),(1.81,HOOK),(2.61,UP)),148)
    a=st.guy(0,ax,q,level=2,stage=1,turn=2,gear=('guard','guard'),
             arms=(1.02,1.18),roll=(-34,9),wind=(-321,-27),shout=k,rage=.62,armover=True)
    for j in range(2):
        dest=shift(p,(-47-10*j)*scale,(-42+91*j)*scale)
        elbow=st.pt(ax+(59 if not j else -14),-282+88*j+56*press-111*S(u,1.82,2.52))
        a.lock(j,L(a.wrist(j),dest,S(u,-.17,.21)),1,elbow)
    a.draw()
    if u<.25:
        buckle(p,u-.11,1.32,168,731,.82)
    if u>.12:
        for m in (-1,1):
            z0=st.pt(ax+m*145,0)
            shower(z0,(u-.13)*.23,.73,34,.87,m+241,-172,37,771)
            for i in range(8):
                blade(shift(z0,i*5,-i*.8),shift(z0,312*press+i*8,-i*2),2.3,W if i%3 else K)
    if u>1.21:
        v.center=a.ribs()
        v.blur=.066*S(u,1.46,2.45)
        glare(*a.ribs(),S(u,1.59,2.53),1.07,-23)
    v.fury=.4
    score(735,407,446,1,58,.97,K,189,97)

def lapel(b):
    u=b-63.5
    k=uat(u,0,1.75)
    v.mode=3
    if k<.47:
        with at(630,381,3.26+7*k,-23+28*k):
            with at(267,748,5.13):suit(False,0)
            E(0,0,57,54,K,G,2.11)
            fish(W)
        v.blur=.17*B(k,0,.69)
        v.negative=.84*S(k,.25,.47)
    else:
        v.mode=2
        z=1.44+4.12*(k-.45)
        p=(462-391*(k-.46),431)
        bleed((546,335),k-.46,1.32,-113,K,542)
        for j in range(4):
            rings(*p,132+93*j,u-.13*j,5,600+j,K)
        cetacean(p,z,-18+12*k,u)
        v.center=shift(p,244,-55)
        v.blur=.05
        v.fury=.59
        dashlines(-11,86,1.14)
def waters(b):
    """Match the leading edge of both silhouettes to a common impact plane."""
    u=b-65.24
    f=S(u,0,1.76)
    recoil=S(u,1.83,2.94)
    up=S(u,1.31,2.93)
    sky_shot(0,.55,12-24*f,.23)
    v.sun=(635,246,161)
    dashlines(-12,74,.83,W)
    point=(649,431)
    gap=289*(1-f)+163*recoil
    # The whale's snout is at +231. The outstretched square paw is at -404.
    left=shift(point,-gap-248,22*(1-f)+59*recoil)
    right=shift(point,gap+275,62*recoil)
    for m,q in ((-1,left),(1,right)):
        for i in range(4):
            a=shift(q,55*m,24*i)
            rag(a,shift(q,m*215,22*i-27),shift(q,m*328,139*sin(u*3)),shift(q,m*647,126-48*i),17-i*3,69+i,u,m<0)
    cetacean(left,1.098,-2-11*(1-f)-19*recoil,u)
    with at(*right,.666,-5+16*recoil):
        clawd.emperor(3+u*.45,.67,1,u<1.47)
        if u>=1.47:clawd.saddle()
    for m,pt in [(-1,left),(1,right)]:
        if m>0 and u<1.47:continue
        origin=shift(pt,-32 if m<0 else 5,-115 if m<0 else -207)
        goal=(646+m*144,301)
        pos=L(origin,goal,up)
        pos=shift(pos,0,-86*B(u,1.25,2.96))
        q=key(u,(0,KNEEL),(1.42,KNEEL),(1.89,SPRING),(2.33,JUMP),(2.94,HOOK))
        hero=Actor(int(m>0),*pos,q,.606+.361*up,-m,16*m,True,turn=2,
                   stage=int(m<0),level=2,wind=(-336,43),gear=('claw','fist'))
        hero.draw()
        bleed(point,u-1.72,1.03,-90*m,K,81+m)
    buckle(point,u-1.74,1.68,-14,73,1.24,1.23)
    if u>1.76:
        with at(*point,1,-16):
            rent((0,0),674*punch((u-1.75)/1.1),62,13,aspect=.66,white=True)
        v.blur+=.024+.19*S(u,2.57,2.94)
        v.center=(650,211)
    leaves(v.t,38,266,88)

def colliding(b):
    u=b-68.18
    z=2.63+.71*u
    abstract((651,313),215,False,.92,141)
    f=S(u,-.42,1.41)
    for i in [0,1]:
        m=2*i-1
        x=635+m*(402-114*f)
        y=319+73*m-63*m*f
        bust(i,x,y,z,-m*11,2,2,bite=.64,shout=.81,look=8.1,anger=.96,beast=.95,clothes=1-i)
    v.tilt=21-41*u
    v.etch=1.42
    bleed((631,327),u-.72,1.37,-92,K,151)
    glare(638,321,S(u,.37,1.3),1.42,-16)
    v.blur=.121*S(u,1.08,1.37)
def summon(b):
    if b<54.5:hook(b)
    elif b<56.12:cast(b)
    elif b<60.89:chase(b)
    elif b<63.5:caught(b)
    elif b<65.24:lapel(b)
    elif b<68.18:waters(b)
    else:colliding(b)

