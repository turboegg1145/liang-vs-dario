"""The last appeal. Once the stamp is returned, the same hand tries to keep it off the page."""
from arena import *
import clawd
from signet import block

def return_to_sender(u):
    f=frame(v.t)-tick(236.62)-34
    pos,z,r=clawd.returning(f)
    # The dog raises its head for a pat. The same glove goes down to take the seal.
    land=S(f,59,66)
    change=S(f,66,73)
    take=S(f,74,89)
    recoil=B(f,74,89)
    pos=shift(L(pos,(297,639),take),-21*recoil,-103*recoil)
    z=mix(z,2.26,take)
    r=mix(r,-8,take)-13*recoil
    palm=add(pos,rot((0,-95*z),r))
    grip=add(pos,rot((-31*z,-94*z),r))
    wrist=L((-296,5),(332,73),land)
    start=L(wrist,shift(grip,-153,0),change)
    end=L(start,grip,S(f,69,73))
    elbow=(-204+235*land-149*take,146-121*land+407*change-101*recoil)
    upper=shift(elbow,-394,-224+159*change)
    def close(dark):
        openhand(dark,0,2,S(f,67,72))
    limb((upper,elbow,end),1,2.37+.41*take,1,close if f<73 else 'none',
         (1.36,1.19,.93-.18*S(f,69,73)),1,11+23*B(f,65,72)-8*change)
    if f>=74:hold_seal(*pos,z,r,1)
    elif f>=73:
        with at(*pos,z,r):grasp()
    if f>74:
        p=uat(f,74,87)
        swing((201,608),372,5,-72,p,11,.24)
    v.center=palm
    v.drag=(-7*recoil,-3*recoil)
    v.etch+=.13*take


def disbelief(u):
    # "A job well done." Reverse eyeline onto the recipient through his cracked lens.
    sky_shot(1,.63,8,.18)
    k=S(u,.13,1.93)
    x=810-86*k
    y=241+47*k
    bust(1,x,y,2.23+1.16*k,9-4*k,1,3,look=-18+28*S(u,.7,1.16),anger=.05+.96*S(u,.94,1.79),shout=.31-.25*k,smirk=-1.9,broken=1,arm=False,wind=(-338,41))
    z=2.26-.4*k
    p=(297+71*k,639+167*k)
    with at(*p,z,-8):
        with cone((137,166),(13,-99),2.6,1.78):gauntlet(1)
        hold_seal(0,0,1,0,1)
    for j in range(6):
        y0=y-79+j*62+32*sin(7*j)+u*(45+5*j)
        with at(917+35*j-7*u,y0,2.42-.22*j,14):
            P("M1 -19 Q18 4 4 10 Q-6 13 -5 5Z",G,K,2.01)
            blade((-2,-8),(2,7),2.64,W)
    glare(x-81,y-13,uat(u,1.04,1.91),1.74,13)
    v.fury+=.22+.5*k
    racing((701,211),79,K,1.71,1)
    v.center=(656,y)
    v.blur=.091*B(u,1.49,2.32)
def four(u):
    # Recurrence of the four earlier impressions inside four chipped planes of glass.
    v.mode=3
    c=(583,317)
    k=S(u,.16,1.93)
    sparks=[[(0,0),(398,0),(223,736),(-107,740)],[(407,-6),(759,-11),(563,736),(235,737)],[(770,-9),(1093,-13),(913,735),(582,735)],[(1108,-10),(1327,2),(1370,763),(929,732)]]
    for i,pts in enumerate(sparks):
        px=168+316*i
        t=S(u,i*.31,i*.31+.42)
        py=302+8*sin(4*i)-37*t
        if t<=0:
            with at(px,343,.64,15):mark(0,0,1.54,0,.05,G)
            continue
        with clip('M'+' L'.join(f'{x} {y}' for x,y in pts)+'Z'):
            rect(-32,-11,1326,766,H)
            z=1.75+.37*t+.14*k
            with at(px,py,z,7-11*i/3):
                E(0,0,147,191,D)
                head(0,0,i+1,1,.47+.15*i,.09,.1,0,.09,0,.24*i,0)
            bleed((px,py),u-i*.31,.61,74,COAL,53+i)
            with at(px-16,537,1.13+.96*(1-t),9+18*(1-t)):
                E(0,0,76,82,SALT)
                mark(0,0,.93,-1,.086)
            if t<.86:racing((px,531),63,K,.68,.68)
        for j in range(3):
            blade(shift(pts[1],-j*2,33*j),shift(pts[2],-2.4*j,-25*j),3.3,W)
        jerk(u,i*.31+.21,(px,py+66),.36,95,.31)
    # Sweep of a splinter of glass, not another stamp.
    for j in range(34):
        g=rnd(400+j)
        x=g.uniform(-60,1344)-216*u
        y=g.uniform(0,751)+123*u*u
        with at(x,y,1,47*u*j):
            poly([(-3,-7),(34,5),(-22,7)],G,K,1.05)
            blade((-22,7),(-3,-7),4.66,W)
    v.center=c;v.blur=.073*S(u,1.49,2.19)
    v.etch=1.32;v.fury=.46


def catchhand():
    """Heel takes the weight at (-73,0), fingers under the stone, thumb over the lip."""
    P("M-113 -18 Q-99 -21 -81 -12 L-54 -5 -26 -3 -14 11 -30 25 -79 25 -108 15Z",BONE,K,2.81)
    F("M-113 -11 L-92 1 -63 14 -41 14 -22 20 -65 24 -92 19 -108 16Z",G)
    for j in range(4):
        y=4+j*5
        digit([(-48,y),(-17-j*4,y+2),(11-j*9,y-1),(28-j*11,y-7+j*.7)],6-.29*j)
    digit([(-92,-6),(-83,-27),(-63,-32),(-42,-28)],10)
    I("M-95 8 Q-74 -4 -62 -4 M-78 17 L-59 10 -45 9 M-85 13 L-68 7",1.51)
    blade((-100,8),(-82,15),3.2,ASH)

def torque(f):
    # World x,y are floor coordinates relative to the centre of the same 603-unit desk.
    # Nothing, including a cut, can move the contact point with respect to either wrist.
    a=S(f,3253,3263)
    catch=B(f,3263,3271)
    wind=B(f,3274,3298)
    pull=S(f,3275,3294)
    back=S(f,3293,3306)
    x,y,r=key(f,(3241,(335,-301,-18)),(3247,(310,-426,-13)),
        (3253,(248,-509,3)),(3257,(214,-465,25)),(3263,(244,-233,39)),
        (3266,(240,-222,37)),(3272,(235,-235,39)),(3277,(235,-240,41)),
        (3286,(109,-269,16)),(3293,(-12,-235,-5)),(3298,(0,-232,0)),(3305,(0,-232,0)))
    p=(x,y)
    z=.87
    def pin(ax,ay):return add(p,rot((ax*z,ay*z),r))
    pitch=key(f,(3241,13),(3253,-32),(3262,2),(3278,2),(3285,-17),(3293,7),(3298,5))
    grip=pin(22,-96*cos(radians(pitch)))
    hit=pin(-45,-1)
    target=pin(-105,-2)
    if f<=3260:
        k=S(f,3241,3254)
        st=Stage(378-42*k,1.67+.04*k,977+201*k-221*S(f,3255,3261),393,-3-8*k,4,.52,close=1)
    elif f<3277:
        k=S(f,3258,3263)
        st=Stage(236+9*k,2.69+.79*k,1182+105*(1-k),353,8-11*k,4,.59,close=1)
    else:
        k=S(f,3277,3297)
        st=Stage(190-187*k,1.33-.28*k,688-37*k,352,-4+4*k,4,.54)
    with st.flat():
        dx=461-208*pull-16*wind
        q=key(f,(3241,WAIT),(3249,UP),(3254,ARMED),(3263,BEND),(3270,HOOK),(3276,HOOK),
              (3285,HOOK),(3293,HOOK),(3299,WAIT),(3306,HOOK))
        d=Actor(1,dx,0,q,level=3,turn=1,broken=1,armover=False,gear=('none','claw'),
            wind=(-292,-54+88*pull),headsize=1.17,anger=.96,smile=-1.64,
            shout=.13+.75*B(f,3243,3265)+.57*B(f,3276,3306))
        d.plant(0,(321-207*S(f,3278,3287),-27-51*B(f,3278,3287)),1)
        d.plant(1,(591-181*S(f,3284,3296),-29-27*B(f,3284,3296)),1)
        shoulder=d.point(d.q[2][0])
        lift=ik(shoulder,grip,121,124,-1)
        lower=key(f,(3262,(dx-37,-209)),(3275,(dx-54,-224)),
                  (3286,(dx-49,-237)),(3294,(dx-115,-233)),(3305,(dx-117,-213)))
        elbow=L(lift,lower,S(f,3255,3263))
        d.lock(0,grip,1,elbow=elbow)
        floor_shadow(dx,0,1,191,15,.86)
        # The free arm swings back as he raises the seal. It never passes through the desk.
        d.lock(1,(dx+key(f,(3241,102),(3253,187),(3264,157),(3278,85),(3292,197),(3305,110)),
                  -248+38*a-69*wind),-1)
        d.draw(hide=(0,))
        if f>=3261:
            lx=-88-172*pull-119*(1-S(f,3257,3264))
            q=key(f,(3258,RUN),(3264,interpolate(STRETCH,HOOK,.27)),(3278,interpolate(STRETCH,HOOK,.27)),(3289,HOOK),(3296,WAIT),(3305,HUSH))
            q=list(q)
            q[2]=(shift(q[2][0],-39+35*back,31-27*back),*q[2][1:])
            q=tuple(q)
            left=Actor(0,lx,0,q,level=4,turn=1,gear=('none','fist'),wind=(-293,-45),
                  arms=(.98,1),armover=False,headsize=1.17,rage=.58,anger=.8)
            left.plant(0,(32-160*S(f,3283,3294),-28-32*B(f,3283,3294)),-1)
            left.plant(1,(-299-100*S(f,3276,3284),-28-17*B(f,3276,3284)),-1)
            left.lock(1,(lx-103+61*back,-224-33*wind),1)
            approach=1-S(f,3257,3263)
            offset=(-138*approach-123*back,-52*approach-179*back)
            reach=add(target,offset)
            shoulder=left.point(left.q[2][0])
            ell=ik(shoulder,reach,121,124,1)
            ell=L(ell,(lx+128-55*back,-228-61*back),S(f,3293,3297))
            left.lock(0,reach,1,elbow=ell)
            floor_shadow(lx,0,1,211,16,.8)
            left.draw(hide=(0,))
        with at(0,-158,.62,0,.659):desk(0,0,1,1)
        floor_shadow(x,-163,1,72,6,.79*S(y,-277,-201))
        # A wrist chain responds to acceleration. The anchor stays on the near iron plate.
        chainlink((258,-121),grip,6.05,14+31*B(f,3262,3284),1,local_space=True)
        limb([d.point(k) for k in d.q[2]],True,1.04,1,'none')
        if f>=3261:
            limb([left.point(k) for k in left.q[2]],False,1.19,2,'none')
        with at(*p,z,r):block(pitch,7+3*wind,True,True)
        if f>=3261:
            if f<3296:
                with at(*add(p,offset),z,r):catchhand()
            else:
                with at(*reach,1.08,-4-76*back):
                    openhand(False,1,4,back)
    pp=st.pt(*p)
    v.center=pp
    if f<3261:
        if f<3253:
            swing(st.pt(dx-5,-398),245*st.z,134,237,uat(f,3241,3254),14,.88,-9)
        elif f>=3255:
            dashlines(122,79,.7)
        v.drag=(6*B(f,3241,3252),-9*B(f,3241,3252)+14*S(f,3254,3259))
    elif f<3277:
        if f<3263:dashlines(127,91,.74)
        buckle(st.pt(*hit),(f-3263)/12.77,1.07,-53,815,.31,0)
        glare(*st.pt(*pin(-46,-9)),uat(f,3266,3276),.88,-31)
        v.drag=(-15*B(f,3256,3263),29*B(f,3256,3263))
    else:
        swing(st.pt(99,-233),265,4,-165,uat(f,3277,3296),26,.34,-4)
        steam(st.pt(606-137*pull,0),(f-3277)/30,.67,96,41,9)
        if f>=3286:
            chips(st.pt(434,-7),(f-3286)/14,.51,12,14)
        jerk(f/13,3293/13,pp,.72,7,.56)
        v.drag=(-9.4*wind,0)
    leaves(v.t,11,184,474)
    v.fury+=.31+.29*wind+.4*catch

def lastwrit(b):
    f=frame(v.t)
    if f<3182:return_to_sender(b-244)
    elif f<3207:disbelief(b-246.29)
    elif f<3227:four((f-3207)*.099)
    elif f<3241:
        from investiture import blank
        blank(f)
    elif f<3306:torque(f)
    else:
        from silence import silence
        silence(b)

