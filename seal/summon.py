"""Ridge sequence. The archive guardian vs the pin on the lapel."""
from arena import *
from herald import wyrm,cetacean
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
    u=b-54.5
    f=S(u,.16,1.23)
    sky_shot(1,u,-8+23*f,.47)
    x,y=735+177*f,245+46*f
    rings(x,y,236,u,8,44,W)
    bust(1,x,y,1.97,14-19*f,1,2,anger=1,shout=.5*f,look=8.7,wind=(-251,-94),bite=B(u,.11,1.46),arm=False)
    p=(277+104*f,497-243*f)
    with at(*p,1,-29+38*f):
        limb(((469,344),(78,289),(0,0)),1,4.7,0,'fist',(1.11,1.34,1.24),1,-66)
    chainlink((-1325,-138+734*(1-f)),shift(p,6,-143),36,353*(1-f),1,21)
    chainlink(shift(p,26,-114),(1446,787),22,195+217*(1-f),1,24)
    v.drag=(11*B(u,.3,1.22),-4)
    jerk(u,1.01,p,.86,155)
    swing((863,426),453,93,219,uat(u,.05,1.43),31,.57,-3)
    glare(x-47,y+2,S(u,.83,1.51),.98,13)
    leaves(v.t,31,-252)
def awaken(b):
    u=b-56.12; z=S(u,.3,1.27);r=1.9+1.31*S(u,1.05,2.2)
    p=(725+91*z+206*(r-1.9),398-17*z)
    abstract(p,217,True,1.1,107)
    rings(*p,320,u,6,396,W)
    with at(*p,4.58,11-39*z):
        with at(0,98):seal()
    if u>.26:
        for j in [0,1]:bleed(p,u-.24,1.37,-163+135*j,W,798+j)
        wyrm(p,r*z,23-39*z,.21+.75*B(u,.36,2.43),u)
    if u>.87:
        dashlines(-19,53,.62,W)
        glare(p[0]-r*76,p[1]-r*48,S(u,1.12,1.99),1.38,3)
    jerk(u,.49,p,.99,-5,.73)
    v.center=shift(p,-149,-23)
    v.etch=1.36
    if u>1.6:v.drag=(-38*S(u,1.68,2.28),8)
def chase(b):
    u=b-58.28
    t=uat(u,0,2.65)
    x=260-1274*t
    st=roof(x+350-.97*215*t,.78-.18*B(t,.0,.99),601,13-23*t)
    j=S(t,.54,.83)
    a=st.guy(0,x,between(t,.45,.83,sprint(1.76*t),BLOCK),level=2,stage=1,flip=-1 if t<.619 else 1,turn=2,wind=(-327,68),gear=('claw','open'))
    n=619-361*sat(t**1.8)
    p=st.pt(x+n,-394-123*sin(5.11*t))
    z=1.12+.76*j
    chainlink(p,(1428,38),21,68+36*sin(t*13),1)
    wyrm(p,z,-21+22*j,.76+.24*B(t,.1,1.31),u)
    a.draw()
    for i in range(4):
        chips(st.pt(246-280*i),u-.55*i,.69,235+i,13)
    if t<.61:v.drag=(-9,0)
    if t>.7:
        swing(p,270,-212,-73,uat(t,.64,1),17,1,62)
        v.blur=.059*S(t,.75,.99)
    leaves(v.t,31,449)
def caught(b):
    u=b-60.89
    if -.03<u<.116:
        flarepaint((645,360),-27,87)
        return
    # Two palms follow independent arcs on the two jaws as he pries them apart.
    p=(989,244-183*S(u,1.34,2.71))
    z=3.53-.67*S(u,.45,2.64)
    jaw=.28-.16*B(u,0,.91)+.51*S(u,.73,2.64)
    a0=4-13*S(u,.32,2.32)
    sky_shot(0,u*.3,-7,.49)
    wyrm(p,z,a0,jaw,u,False)
    def spot(pt,low):
        return add(p,rot((pt[0]*z,pt[1]*z),a0-(jaw*47 if low else 0)))
    target=spot((-118,1),0)
    second=spot((-136,10),1)
    c=Actor(0,271,533,between(u,.36,2.27,KNEEL,UP),1.53,1,-9,True,turn=2,level=2,stage=1,shout=S(u,.45,1.82),arms=(1.14,1.28),gear=('guard','guard'),roll=(-32,32),armover=False)
    c.lock(0,shift(target,-54,36),1)
    c.lock(1,shift(second,-65,-42),1)
    c.draw()
    for pt in (target,second):
        buckle(pt,u-.18,.64,13,187,.54)
        if u>.6:bleed(pt,(u-.6)*.67,.67,-157 if pt==target else 13,K,171,22)
    if u>1.97:
        v.center=c.head()
        v.blur=.117*S(u,2.04,2.58)
        wipe(uat(u,2.07,2.96),39,W)
    v.fury=.58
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
    u=b-65.24
    t=uat(u,0,3)
    sky_shot(0,.55,19-41*t,.26)
    v.sun=(613,280,146)
    dashlines(-12,77,.93,W)
    p=(644,330)
    z=.93+.63*t
    left=(642-229*z-512*(1-sat(t/.6)),341+91*(1-t))
    right=(684+186*z+542*(1-sat(t/.6)),311-87*(1-t))
    for m,pt in [(-1,left),(1,right)]:
        for i in range(4):
            a=shift(pt,-55*m,36+i*23)
            rag(a,shift(a,m*192,55),shift(a,m*380,151*sin(u*4)),shift(a,m*678,213*sin(u*3)),18-i*3,69+i,u,m<1)
    cetacean(left,z,-14+7*t,u)
    wyrm(right,z,-21+11*t,1-.73*S(t,.5,.91),u)
    for m in [-1,1]:
        q=left if m<0 else right
        a=Actor(m==1,*shift(q,-37*m,-110*z),between(t,0,.91,JUMP,STRETCH),z*.68,-m,-13*m,True,turn=2,stage=1,level=2,wind=(-325,13))
        a.draw()
        bleed(p,u-1.72,1.03,-90*m,K,81+m)
    buckle(p,u-1.74,1.68,-14,73,1.24,1.23)
    if u>1.83:
        with at(640,360,1,-17):
            rent((0,0),892*punch((u-1.86)/1.0),62,15,aspect=1,white=True)
        v.blur+=.031+.22*S(u,2.61,2.92)
        v.center=p
    leaves(v.t,41,277,88)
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
    elif b<58.28:awaken(b)
    elif b<60.89:chase(b)
    elif b<63.5:caught(b)
    elif b<65.24:lapel(b)
    elif b<68.18:waters(b)
    else:colliding(b)

