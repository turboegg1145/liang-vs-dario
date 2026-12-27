"""An emperor still holding the seal in free fall."""
from arena import *
from writ import page3
from bench import victim
def thrown(b):
    u=b-200
    k=uat(u,0,2.35)
    skyfield(-u*.29,.29,25-44*k)
    p=(269+816*k,199+277*k*k)
    r=.54+.7*k
    dx=-62+412*k
    d=victim(between(u,.0,1.45,FLUNG,ROCK),*p,r,dx,turn=2,wind=(-292,-71),gear=('claw','open'))
    for i in range(6):
        # Each broken pillar throws one leaf into his wake.
        a=i*.91
        pos=pol(p[0]-172,p[1],127+512*k,a+2*u)
        page3(pos,r*.66,i,3.14*k+i*.87,31*i+116*k)
    c=d.wrist()
    end=(51+316*k,-167+359*k)
    chainlink(c,end,11,207*(1-k),1,21)
    with at(*end,1.26,-48+118*k):seal(1)
    d.draw()
    leave_angle=7+17*k
    dashlines(leave_angle,98,1.26)
    shower(p,.46*u,1.43,39,1.41,744,181,83,733)
    leaves(v.t,39,-244)
    v.drag=(12,7)
    v.center=p
    v.blur=.18*(1-punch(k*2.53))+.046
def snapchain(b):
    u=b-202.31
    sky_shot(1,.42,-11,.28)
    p=key(u,(0,(934,591)),(.91,(617,314)),(1.77,(531,326)))
    arm=shift(p,31,94)
    with at(*arm,1,-23+51*S(u,.23,1.87)):
        # Forearm enters from frame right. One thumb intercepts the loop.
        limb(((971,687),(581,203),(177,-1)),1,3.79,1,'claw',(1.34,1.61,1.33),1,179)
    q=L((-221,-71),p,S(u,-.3,.88))
    chainlink(shift(p,95,41),(-115,826),16,147,1)
    with at(*shift(q,0,246),2.58,19-22*S(u,0,1.84)):
        seal(1)
        if u>.85:grasp()
    jerk(u,.81,p,.79,154)
    glare(p[0]-75,p[1]-13,S(u,.68,1.61),1.27,-17)
    v.center=p
    v.blur=.092*B(u,.08,.81)
    dashlines(7,63,.77,W)
def doubled(b):
    u=b-204.01
    z=.86+.17*B(u,-.17,2.4)
    t=uat(u,0,3.69)
    st=Stage(172-173*t,z,922-332*S(u,.26,1.86),264,18-33*t,3,.23)
    a=st.guy(0,-368+181*S(u,.43,2.16),key(u,(0,SPRING),(.72,AXE),(1.54,SLAM),(2.16,WAIT),(2.77,BLOCK),(3.58,BACK)),level=3,stage=1,turn=2,gear=('fist','claw'),wind=(-276,-147),y=-284*(1-S(u,.0,1.5)),shade=S(u,.37,1.63))
    q=key(u,(0,FLUNG),(.82,ROCK),(1.46,KNEEL),(2.22,BEND),(2.88,STRETCH),(3.54,HOOK))
    x=641-579*S(u,.1,2.73)
    d=st.guy(1,x,q,y=-413*(1-S(u,0,1.43)),r=43*(1-S(u,0,1.4)),level=3,broken=True,turn=2,gear=('fist','none'),wind=(-361,-16),shade=S(u,.0,1.31))
    p=key(u,(0,(121,-346)),(.64,(269,-365)),(1.44,(137,-118)),(2,(213,-361)),(2.78,(-68,-444)),(3.7,(-104,-397)))
    p=st.pt(*p)
    side=11-94*S(u,2.14,2.76)
    d.lock(1,p,1)
    if u<2.01:
        contact(a,1,L(shift(a.wrist(),58,0),shift(p,-60,28),B(u,.32,2.31)),1.2)
    if u>2.35:
        a.lock(1,L(a.wrist(),shift(p,-141,24),S(u,2.34,2.77)),1)
    d.draw()
    a.draw()
    with at(*p,1.02*z,side):
        with at(0,93):hold_seal(0,0,1,0,1)
    swing(p,227,16,208,uat(u,.18,1.77),27,.98,-15)
    buckle(shift(p,-59,43),u-1.31,1.01,58,415,.79)
    buckle(shift(p,-94,3),u-2.69,1.13,173,144,.81)
    chips(st.pt(199),u-1.33,1.13,715,21)
    leaves(v.t,47,257,712)
    if u>3.1:
        v.center=p
        v.blur=.14*S(u,3.17,3.81)
def faceprint(b):
    u=b-207.57
    t=S(u,.16,1.25)
    sky_shot(0,.15,7,.15)
    z=2.36+.71*t
    p=(418-31*t,303+84*t)
    bust(0,*p,z,-4-18*t,1,3,anger=.96,lid=B(u,.83,1.61),beast=.56,broken=1,bite=.91,clothes=1,wind=(-273,31))
    new=(863+(1-t)*457,253+99*t)
    with at(*new,2.46,84+6*t):
        with cone((14,-346),(0,-104),2.24,1.56):gauntlet(1)
        hold_seal(0,0,1,0,1)
    # The striker's thumb catches the edge. Both palms go down with it.
    wrist=shift(new,-83,169)
    limb(((-488,1108),(164,861),wrist),0,3.04,1,'guard',(1.44,1.15,1.17),1,-80)
    v.drag=(-27*B(u,0,1.26),-3)
    buckle(new,u-1.06,.99,188,137,.51)
    if u>1.1:
        tears(*shift(new,-14,-62),111,-84,31,544,K,.7)
        v.tilt+=34*S(u,1.19,1.91)
    dashlines(-12,77,.95)
def swingdown(b):
    u=b-209.44
    t=uat(u,0,2.06)
    p=(639-116*t,145+416*t**1.6)
    v.mode=3
    g=rnd(59)
    for i in range(5):rings(*p,123+256*t+48*i,u,i+4,740+i,W)
    for j in range(19):blade((g.uniform(-151,1345),840),(p[0]+g.uniform(-44,53),p[1]+71),g.uniform(3,16),H)
    z=1.43+2.41*t
    with at(653,738-175*t,1.7+t):paper(1)
    with at(*p,z,-37+36*t):
        with cone((99,-313),(0,-99),2.34,1.78):gauntlet(1)
        hold_seal(0,0,1,0,1)
    # One bare palm wedges in under the block.
    limb(((-841,-221),(-64,79),shift(p,-57*z-78,96-113*t)),0,2.93,1,'open',(1.03,1.36,1.38),1,-16*(1-t))
    dashlines(84,114,1.11,W)
    v.center=p;v.blur=.03+.12*t
    v.fury=.59
    v.drag=(4,17*t)
def reversal(b):
    if b<202.31:thrown(b)
    elif b<204.01:snapchain(b)
    elif b<207.57:doubled(b)
    elif b<209.44:faceprint(b)
    else:swingdown(b)

