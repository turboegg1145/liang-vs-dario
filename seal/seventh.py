"""Only the last seat is unoccupied. One step, a punch and the cost of a broken wall."""
from arena import *
from caskets import aisle, seat, chest, block, splinters, empty, planks, BAYS, row
from bench import doorway, victim, witness, shirtsleeve
from iconostasis import aureole
from writ import page3
from bones import shin, fore

HIT=194.59

def vacant(u):
    k=S(u,-.06,.73)
    z=1.17+1.46*k
    st=doorway(-8+36*k,z,687+687*k,-3+9*k)
    if u<.51:
        cp=st.pt(-327-412*S(u,0,.61),-455)
        witness(5,cp,.536*z,.41,1,-8,6,pants=True)
        shirtsleeve(cp,.532*z,1,shift(cp,87*z,217*z),shift(cp,156*z,258*z),'open',14,1)
    # His step aside uncovers his own insignia. The left strap is still in his hand.
    q=between(u,.02,.68,BACK,BLOCK)
    d=st.guy(1,-11-152*k,q,turn=0 if u<.24 else 2,flip=1,level=3,wind=(-126,-27),
             gear=('claw','open'),broken=1,shout=k*.49,gaze=12,anger=.77)
    target=st.pt(-78,-415)
    d.lock(1,L(d.wrist(),shift(target,-26*z,78*z),k),1)
    chainlink(d.wrist(0),st.pt(18,-13),8,55,1)
    d.draw()
    p=st.pt(0,-409)
    if k>.42:
        with at(*p,z*1.61,0):
            rosette(12,W)
            for j in range(12):
                with at(0,0,1,30*j):blade((0,-41),(0,-41-49*B(u,.34,.97)),2.7,H)
        # Specular jump between the two versions of the logo.
        glare(*p,S(u,.37,.92),1.23,12)
        with at(*d.ribs(),d.s):
            for j in range(3):
                a=j*21
                blade((21+a,-95),(97+a,-206+24*j),4.76,W)
    v.center=p;v.blur=.062*B(u,.09,.61)
    v.fury=.36
    leaves(v.t,9,54,180)

def cuff(u):
    # The lens swings back to the man between the doors. No incoming seventh portrait.
    k=S(u,.02,.56)
    st=aisle(-33,1.02,688,302,-9+7*k)
    row(st,skip=(6,),start=6,level=.51)
    p=(546-61*k,208-23*k)
    aureole(*p,154+74*k)
    bust(0,*p,1.40+.06*k,6-9*k,1,3,look=9,clothes=1,body=8,
         lid=.15,smirk=.32,anger=.84,beast=.88,shine=1-k,arm=False,wind=(-360,-104))
    a=(273,441)
    elbow=(351+72*k,568+27*k)
    wrist=(947-38*k,331+46*k)
    # Exposed flexors, white cuff folded back, the left hand follows the turned seam.
    limb((a,elbow,wrist),0,3.13,1,'fist',(1.3,1.46,1.22),-1,-21)
    angle=ang(elbow,wrist)
    x,y=L(elbow,wrist,.68-.42*k)
    with at(x,y,2.93,angle):
        P("M-84 -28 L-18 -37 -12 -32 12 -32 24 -21 11 40 -8 39 -27 32 -71 37Z",K,K,3)
        P("M-20 -35 L3 -37 12 -33 26 -34 22 35 9 43 -9 37 -21 39 -14 16Z",W,K,2.8)
        I("M-12 -29 L-11 -13 -1 13 -6 35 M12 -31 L9 4 15 38 M24 8 L19 19",2.1,M)
        E(-7,-21,4.6,5.1,K)
        blade((-81,18),(-14,29),3.7,H)
    # Thumb and forefinger actually close round the moving rim, without touching the face.
    limb(((811,426),(1072,745),(x+111,y+122)),0,2.37,1,'pinch',(1.51,1.21,1.02),1,-125)
    if u>.24:
        for j in range(7):
            blade((x+111,y+71+14*j),(1314,399+31*j),3.16,W)
    glare(p[0]+63,p[1]-4,S(u,.09,.48),1.18,-9)
    v.etch+=.41;v.fury=.51

def push(u):
    """Toe before heel. Planted through the cut to the two-shot."""
    k=S(u,-.01,.22)
    st=aisle(-507,2.09,546,31,9-8*k)
    st0=st.pt(-562,-38)
    p=shift(st0,-52+52*k,0-86*(1-k))
    with at(*p,3.54,21-21*k):
        with cone((-163,-231),(2,-8),1.57,1.17):shin(False)
        shoe(False)
    if k>.18:
        chips(shift(p,17,61),u-.094,.86,807,34)
        rent(shift(p,-17,54),548*k,414,21,aspect=.15)
    jerk(u,.135,p,.81,111,.28)
    for j in range(12):
        blade((585+36*j,453+13*j),(76-46*j,623+7*j),5,W if j%3 else K)
    v.etch+=.36;v.fury+=.23

@recorded
def timbers(i):
    # Tongue and groove joinery and the black iron dogs holding the back boards.
    g=rnd(469+i)
    w=79
    P("M-69 -591 L-19 -636 62 -592 86 -443 44 -6 -48 2 -70 -467Z",D,K,6)
    for j in range(4):
        x=-53+29*j
        poly([(x,-601),(x+29,-589),(x+20,-5),(x-3,4)],g.choice((K,COAL,D)),K,3.73)
        blade((x,-581),(x-4,-7),3.7,ASH)
        for k in range(9):
            y=g.uniform(-618,-57)
            blade((x+g.uniform(-5,15),y),(x+7,y+g.uniform(19,148)),g.uniform(1.7,3.7),g.choice((K,ASH,M)))
    for y in (-523,-460,-185,-133,-68):
        with at(0,y):
            rect(-65,-11,68,14,K,G,2.5)
            blade((-59,-7),(61,-8),4.6,H)
            for x in (-52,0,52):E(x,0,4.9,4.7,SALT,K,1.91)
    I("M-59 -581 L-52 -427 -46 -17 M63 -568 L86 -442 48 -16",5.28,H)
    nib(-12,-558,73,69,2,7,3.6,K)

def jamb(st,h):
    """Narrow side view. Separate the boards only after the back has landed."""
    with st.flat():
        with at(147,0,1,-4):
            if h<=0:timbers(6)
            else:
                k=S(h,-.02,.72)
                with at(71*k,-462,1,37*k):
                    with at(0,462):
                        with clip("M-171 -711 L226 -711 207 -337 28 -390 7 -368 -6 -432 -23 -365 -31 -383 -65 -299 -147 -333Z"):
                            timbers(6)
                with at(17*k,0,1,11*k):
                    with clip("M-145 23 L-123 -343 -53 -316 -29 -273 -22 -304 17 -221 38 -309 43 -279 66 -330 78 -276 176 -312 141 18Z"):
                        timbers(6)
                for j in range(7):
                    a=-69+j*23
                    blade((a,-83),(a+32,-266+62*sin(j)),7,G)
        if h<.25:
            P("M36 -18 L28 -147 60 -311 34 -497 51 -576 89 -603 107 -382 78 -13Z",K,D,5)
            for j in range(11):
                y=-103-j*39
                P(f"M47 {y} L91 {y-32} 80 {y+12} 39 {y+19}Z",G if j%3 else M,K,3.2)

def two_shot(t):
    # Coordinates relative to the instant of contact. The rear shoe is pinned at -562.
    load=S(t,-.79,-.38)
    drive=S(t,-.43,.048)
    stop=S(t,.04,.58)
    z=1.13+.117*B(t,-.53,.8)
    st=aisle(-242+51*stop,z,658,302,-8+9*drive)
    row(st,skip=(0,1,6),start=6,level=.54)
    jamb(st,t-.27)
    dx=38*stop+89*S(t,.31,.74)
    # The head lags the chest. Both feet remain on the floor through the first compression.
    q=key(t,(-.97,WAIT),(-.21,BLOCK),(.01,BLOCK),(.185,FOLD),(.48,ROCK),(.86,FLUNG))
    d=Actor(1,*st.pt(dx,-218-63*stop+21*B(t,0,.47)),q,z,-1,4-8*stop,True,
            turn=2,wind=(-122-189*stop,-116),gear=('claw','open'),broken=1,shout=stop,level=3)
    for j in range(2):
        foot=st.pt(-136+243*j,-24)
        d.plant(j,L(foot,d.foot(j),S(t,.06,.61)),-1 if j==0 else 1,0)
    x=-432-52*load+82*drive+87*stop
    h=188-19*load+13*drive
    q=key(t,(-1,RUN),(-.61,ARMED),(-.4,BACK),(-.19,HOOK),(.04,STRETCH),(.62,STRETCH))
    a=Actor(0,*st.pt(x,-h),q,z,1,0,True,turn=2,level=3,stage=1,gear=('claw','fist'),arms=(1.06,(1.13,1.27,1.36)),
            wind=(-319,36),rage=1,shout=drive)
    a.plant(1,st.pt(-562,-25),1,6)
    a.plant(0,st.pt(-305+71*load,-23-51*B(t,-.92,-.42)),-1,0)
    # Target is the breastplate, then the timber directly behind it.
    p=d.ribs()
    # A single compressed anticipation before extension. Keep the line of the arm below the face.
    wrist=st.pt(-114+127*S(t,.002,.44),-317-18*S(t,.1,.57))
    wrist=L(st.pt(-431+89*S(t,-.68,-.23),-247),wrist,S(t,-.261,-.019))
    a.lock(1,wrist,1)
    floor_shadow(*st.pt(-384),z,221,17,.92)
    floor_shadow(*st.pt(9),z,183,14,.76)
    chainlink(d.wrist(0),st.pt(-74,-17),13,56-19*stop,1)
    d.draw()
    if t>.24:
        splinters(st.pt(123,-327),t-.24,z,11,19)
    a.draw(armover=True)
    # A short dry brush line on the actual path replaces a free-floating impact streak.
    if -.22<t<.38:
        for j in range(10):
            q=shift(wrist,12,-51+11*j)
            blade(shift(q,-202-94*sin(j),31),q,5 if j%3 else 11,H)
    if t>.015:bleed(p,t,.89,9,W,284,47)
    buckle(p,t,1.25,-3,486,.85,.73)
    if .18<t<.42:chips(st.pt(105,-331),t-.17,.72,42,18)
    v.center=p
    v.fury+=.32
    v.etch+=.26


def through(t):
    # The camera follows the grain from inside to outside. The broken boards
    # lie in front of the shoulder but behind the wrist and knuckles.
    k=S(t,-.11,.92)
    z=1.6-.26*k
    p=(532+118*k,349+25*k)
    abstract(p,786,False,.89,104)
    with at(*p,z,-14+12*k):
        with at(-118,449,1.42,3):
            planks(6)
        with at(202,400,1.67,-3):
            planks(6)
        P("M-405 -252 L287 -369 462 -185 393 183 104 261 -358 212Z",K,None)
        g=rnd(260)
        for j in range(33):
            a=(j+g.uniform(-.16,.24))*tau/33
            x,y=pol(0,0,g.uniform(221,298)+78*k,a)
            q=pol(0,0,g.uniform(479,658),a+.34)
            tip=pol(x,y,g.uniform(23,166),a+pi-.19)
            tip2=pol(x,y,g.uniform(8,111),a+pi*1.19)
            poly([q,(x,y),tip,tip2,pol(x,y,g.uniform(23,117),a+1.1)],g.choice((D,COAL,ASH,K)),K,4)
            blade(q,tip,6,H)
        with at(-419,68,1.46,-17):
            bust(0,0,0,1,7,1,3,clothes=1,arm=False,wind=(0,0),anger=1,smirk=.18)
    # Fully connected knuckles, wrist and elbow. The shoulder exits lower left.
    shoulder=(-163,658)
    elbow=(106+76*k,581-72*k)
    fist=shift(p,32+128*k,-34*k)
    limb((shoulder,elbow,fist),0,3.85,1,'front',(1.13,1.38,1.43+.46*k),1,-16+6*k)
    for j in range(5):
        blade((107,634+j*23),shift(fist,-237,56*j),6.1,H)
    if t<.57:bleed(fist,t+.11,1.16,16,K,328,42)
    for j in [-1,1]:
        splinters(shift(p,j*139,0),t+.09,1.3,42+j,19,j)
        if t<.66:shower(shift(p,77*j,0),.37*t,1.1,24,1.36,893+j,90-72*j,150,777,3)
    v.fury=.79;v.etch=1.38;v.center=p
    v.blur=.065*B(t,.32,1.64)
    if t>.83:v.drag=(23*S(t,.87,1.48),5)

def breach(u):
    # Cut back to the side just outside the frame. The same two halves at the hinge.
    t=u-4.96
    k=S(t,-.19,1.73)
    z=.97-.29*k
    st=aisle(-93+531*k,z,584-45*k,317,4-9*k)
    # The back row collapses away from the blast. Each box rotates on its own foot.
    for i in [5,4,3,2,1,0]:
        x,y,a=st.cam.foot(*BAYS[i])
        if out((x,y),750*a,821*a):continue
        a0=-1 if not i%2 else 1
        f=S(t,.12+i*.076,1.27+i*.074)
        if i<2:
            # This reverse angle sees the outer two past the side of the chamber.
            a*=.75
            x+=a0*145
        with at(x,y,a):
            with at(87*a0,0,1,83*a0*f):
                with at(-87*a0,0):chest(i,.32*(1-f),False,-a0,.48)
            block(80*a0,4,.72,-14*a0)
        if t>1.09:chips((x+326*a0*a,y),t-1.09-i*.068,a*.61,i+70,11)
    jamb(st,1.2)
    # The near fist holds for two cels after the break. Everything else carries on.
    a=st.guy(0,-306-36*k,brace(between(t,.11,1.84,STRETCH,WAIT),177),
             level=3,turn=2,stage=1,wind=(-288,114),gear=('claw','fist'))
    a.lock(1,L(st.pt(40,-327),a.wrist(),S(t,.18,1.39)),1)
    a.draw()
    x=184+608*t
    y=-291-326*t+98*t*t
    d=victim(key(t,(0,ROCK),(.53,FLUNG),(1.58,BACK),(2.14,ROCK)),*st.pt(x,y),z,6+21*t,
        gear=('claw','open'),turn=2,wind=(318,53),shout=.73)
    handle=st.pt(22+573*max(0,t-.21),-136-439*max(0,t-.11)+121*max(0,t-.11)**2)
    chainlink(d.wrist(0),handle,10*z,83*(1-k)+37,1,14)
    with at(*handle,z*1.17,14-121*t):seal(1)
    d.draw()
    head=st.pt(144,-348)
    if t<1.11:
        bleed(head,t+.24,1.26,-31,W,775,48)
    if t<.71:
        arcshock(head,t+.06,499*z,-21,.67,W,2,114)
    splinters(head,t+.27,z*1.31,799,57)
    for j in range(6):
        if t<.29+j*.11:continue
        x,y,z1=st.cam.foot(*BAYS[j])
        a=t-.29-j*.11
        pos=(x+z1*(338+81*j)*a,y+z1*(-402-(113+44*j)*a+133*a*a))
        if not out(pos):page3(pos,z1*.56,j,a*2.83+j*.25,49*j+134*a)
    v.fury=.68;v.etch=1.38
    jerk(t,.16,head,.76,-21,.49)
    if t>1.09:
        v.drag=(15*k,-4)
        dashlines(-16,52,1.1,H)

def flyout(u):
    # Follow him out of the ruined court. A chain pulls the stamp along behind.
    t=u-6.73
    k=sat(t/1.27)
    skyfield(.13,.41,-12+15*k)
    v.sun=(447,243,157)
    if k<.87:
        with at(149-593*k,1021+434*k,1.14,-9):timbers(4)
    p=(840-447*k,364-358*k+238*k*k)
    z=.92-.26*k
    d=victim(between(k,.0,1,BACK,FLUNG),*p,z,37-55*k,turn=2,wind=(329,-44),gear=('open','claw'))
    q=(100-27*k,582-884*k+203*k*k)
    chainlink(d.wrist(0),q,11,202-83*k,1,21)
    with at(*q,1.2,-56+31*k):seal(1)
    d.draw()
    for j in [-1,1]:splinters((119,503),t+.27,1.1,85+j,23,j)
    leaves(v.t,46,-288,731)
    # The new camera pans with him. Only a splintered shutter crosses this foreground.
    if k<.91:
        with at(1061-1305*k,937+192*k,1.14,-41+65*k):
            with clip("M-156 0 L-110 -390 38 -441 24 -390 164 -577 164 65Z"):planks(1)
    dashlines(-7,74,1.18)
    v.center=p;v.drag=(9,-4)
    v.fury=.47;v.etch+=.27

def seventh(b):
    u=max(0,b-192)
    if u<.79:vacant(u)
    elif u<1.51:cuff(u-.79)
    elif u<1.84:push(u-1.51)
    elif u<3.23:two_shot(b-HIT)
    elif u<4.96:through(u-3.23)
    elif u<6.73:breach(u)
    else:flyout(u)

