"""An emperor still holding the seal in free fall."""
from arena import *
from writ import page3
from caskets import ruins,splinters
from bench import victim
def thrown(b):
    u=max(0,b-200)
    k=uat(u,0,2.31)
    # Keep the same leftward drift in the first six cels, then let the ground catch up.
    skyfield(.13-.34*u,.41,3-12*k)
    v.sun=(447-163*k,243+23*k,157-29*k)
    p=(388-152*k+739*k*k,244+119*k+123*k*k)
    z=.66+.49*k
    d=victim(key(k,(0,FLUNG),(.44,ROCK),(.72,BACK),(1.0,KNEEL)),*p,z,-18+43*k-17*B(k,.28,1.11),
        turn=2,wind=(318-37*k,-56-122*k),gear=('open','claw'))
    splinters((119,503),1.54+u,1.1,86,23)
    splinters((-331,441),.53+u,.78,125,24)
    for i in range(6):
        # A few of the signatures ride the same pressure front as the splinters.
        x,y=127+89*i+637*k-35*i*k,551-142*i+441*k*k+65*sin(i+4*k)
        page3((x,y),z*.64,i,.51+u*1.17+i*.67,32*i+77*k)
    c=d.wrist(0)
    end=(72+289*k,-98-184*k+460*k*k)
    chainlink(c,end,11,119+49*B(k,.01,.68)-116*S(k,.46,.98),1,21)
    with at(*end,1.2,-25+89*k):seal(1)
    d.draw()
    dashlines(-7+37*k,72,1.21)
    leaves(v.t,46,-288,731)
    v.drag=(9+2*k,-4+13*k)
    v.center=p;v.blur=.027+.071*S(k,.77,1)
    v.etch+=.27;v.fury=.48

def snapchain(b):
    u=b-202.31
    sky_shot(1,.42,-7,.28)
    # The thumb travels into the last open link. All the chain beyond the hand
    # runs back out of frame to the left once the taut section has done its work.
    reach=S(u,-.05,.67)
    tuck=S(u,.67,1.21)
    wr=(1128-423*reach+81*tuck,473-103*reach-117*tuck)
    z=2.39+.27*tuck
    tilt=27-29*reach+9*tuck
    end=add(wr,rot((0,95*z),tilt))
    q=L((38,381),end,S(u,-.05,1.02))
    pivot=add(q,rot((0,-95*z),tilt))
    knuckle=shift(wr,-153,24)
    if u<1.01:chainlink(knuckle,pivot,21,93*(1-tuck),1,9)
    limb(((1714,776),shift(wr,488,56),shift(wr,122,5)),1,3.93,1,'claw' if u<.95 else 'none',(1.15,1.24,1.34),-1,165)
    chainlink(shift(knuckle,19,6),(-68,-161),17,341*(1-reach)+92,1,19)
    with at(*q,z,tilt):
        seal(1)
        if u>.93:grasp()
    for j in [-1,1]:
        splinters((361,251),u+.23,.96,887+j,8,j)
    jerk(u,.91,knuckle,.83,154,.39)
    glare(*shift(knuckle,24,-19),S(u,.59,1.16),1.06,-12)
    v.center=wr
    v.blur=.072*B(u,.08,.81)
    dashlines(7,53,.77,W)

def doubled(b):
    u=b-204.01
    z=.86+.17*B(u,-.17,2.4)
    t=uat(u,0,3.69)
    st=Stage(172-173*t,z,922-332*S(u,.26,1.86),264,18-33*t,3,.23)
    ruins(st)
    a=st.guy(0,-368+181*S(u,.43,2.16),key(u,(0,SPRING),(.72,AXE),(1.54,SLAM),(2.16,WAIT),(2.77,BLOCK),(3.58,BACK)),level=3,stage=1,turn=2,gear=('fist','claw'),wind=(-276,-147),y=-284*(1-S(u,.0,1.5)),shade=S(u,.37,1.63))
    q=key(u,(0,KNEEL),(.75,BLOCK),(1.46,KNEEL),(2.22,BEND),(2.88,STRETCH),(3.54,HOOK))
    x=523-421*S(u,.1,2.73)
    d=st.guy(1,x,q,y=-466*(1-S(u,0,1.43)),r=16*(1-S(u,0,1.4)),level=3,broken=True,turn=2,gear=('fist','none'),wind=(-361,-16),shade=S(u,.0,1.31))
    p=key(u,(0,(211,-547)),(.64,(204,-476)),(1.44,(137,-118)),(2,(213,-361)),(2.78,(-68,-444)),(3.7,(-104,-397)))
    p=st.pt(*p)
    side=11-94*S(u,2.14,2.76)
    shoulder=d.point(d.q[3][0])
    # The block is in the hand now. It cannot drag an arm beyond full extension.
    if dist(shoulder,p)>249*z:p=plus(shoulder,unit(shoulder,p),249*z)
    d.lock(1,p,1)
    chainlink(d.wrist(0),p,9,114-79*S(u,.05,1.35)+52*B(u,1.59,3.48),1)
    if u<2.01:
        contact(a,1,L(shift(a.wrist(),58,0),shift(p,-60,28),B(u,.32,2.31)),1.2)
    if u>2.35:
        a.lock(1,L(a.wrist(),shift(p,-141,24),S(u,2.34,2.77)),1)
    target=a.wrist()
    origin=a.point(a.q[3][0])
    if dist(origin,target)>269*z:a.lock(1,plus(origin,unit(origin,target),269*z),1)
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
        v.blur=.085*S(u,3.17,3.81)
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
    for i in range(3):
        with at(*p,1,0,.39):ring(0,0,116+453*t+48*i,136+426*t+37*i,G,4.71-1.3*i)
    for j in range(19):blade((g.uniform(-151,1345),840),(p[0]+g.uniform(-44,53),p[1]+71),g.uniform(3,16),H)
    z=1.43+2.41*t
    with at(653,738-175*t,1.7+t):paper(1)
    from signet import block
    elevation=-46+51*S(t,.16,.89)
    with at(p[0],p[1]-8*z,z,-40+40*S(t,.02,.93)):
        with cone((149,-265),(0,-94*cos(radians(elevation))),2.34,1.78):gauntlet(1)
        block(elevation,18-11*t,True,True)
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

