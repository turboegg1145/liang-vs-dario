"""The imperial horse. A white blaze is visible before the court sees the rider."""
from arena import *

@recorded
def poll():
    # Local zero is at the atlas. Nasal plane falls down to the left.
    P("M-44 -54 L-66 -97 Q-92 -122 -75 -151 L-23 -98 -12 -53Z",D,K,3.76)
    F("M-72 -142 L-37 -100 -28 -77 -57 -94Z",M)
    P("M-9 -77 Q-2 -129 38 -154 Q48 -107 17 -66Z",M,K,4.23)
    F("M30 -134 L26 -105 10 -82 1 -75 6 -106Z")
    P("M-41 -75 Q24 -94 47 -41 L39 2 47 11 Q52 50 -1 79 Q-54 82 -84 115 Q-89 155 -118 154 L-140 147 -157 145 -167 129 -164 108 -153 99 -126 40 -107 14 -110 -13 Q-100 -35 -72 -38Z",D,K,4.2)
    F("M-152 104 L-111 65 -101 49 -100 62 -94 34 -68 14 -83 38 -49 14 -44 -13 -63 -41 -10 -63 -11 -77 26 -61 30 -48 9 -59 -17 -47 -7 -26 -26 -35 -15 7 -58 57 -22 44 -54 72 -95 104 -110 128 -141 115Z",COAL)
    F("M-158 130 L-152 141 -138 145 -117 143 -107 151 -93 136 -78 106 -71 106 -59 82 -33 78 -5 78 28 62 45 33 32 29 15 52 -11 65 -40 59 -23 24 -44 39 -42 54 -86 89 -76 70 -113 107 -130 116Z")
    F("M-89 -26 L-60 -32 -73 -24 -103 -4 -98 13 -128 57 -147 103 -126 92 -117 66 -115 77 -94 30 -80 16 -99 24 -93 0 -67 -10Z M-31 30 Q-17 0 7 -11 L13 -34 22 -26 29 -2 12 -9 -6 11Z",G)
    # Irregular white facial blaze.
    P("M-103 -15 L-97 -28 -49 -62 -41 -52 -72 -31 -85 -17 -98 9 -99 23 -115 48 -113 33 -130 73 -128 65 -143 100 -149 111 -165 121 -163 106 -156 102 -142 67 -137 65 -116 22 -110 17Z",W,K,1.83)
    F("M-140 86 L-109 29 -119 65 -109 56 -113 71 -130 94Z M-112 17 L-105 -9 -95 -26 -102 10Z",ASH)
    P("M-169 113 Q-170 85 -140 90 L-131 87 -110 101 -117 117 -131 124 -137 134 -160 132Z",COAL,K,2.91)
    F("M-166 114 Q-165 96 -154 95 L-143 94 -147 99 -160 117Z M-154 127 L-135 119 -117 115 -143 128Z",G)
    P("M-153 114 Q-151 93 -130 102 L-126 108 -139 110 -148 119Z",K,H,1.52)
    qink((-158,131),(-132,141),(-103,116),5.12)
    qink((-147,136),(-123,140),(-105,122),2.9,G)
    blade((-130,146),(-104,138),3.2,M)
    nib(-96,74,-44,19,1.69,6,3.1,ASH)
    nib(-48,48,-52,23,1.84,8,3.11,M)
    qink((-77,57),(-80,34),(-45,18),2.27,ASH)
    qink((-30,64),(17,79),(28,27),2.39,H)
    qink((-103,96),(-91,83),(-81,81),2.87,W)
    qink((-30,-35),(-10,-25),(-12,11),4.4,M)
    nib(-145,131,-63,7,1.17,6,2.71)
    # Bridle straps run behind the eye.
    P("M-49 -58 L-31 -76 -15 5 -7 24 -2 50 -13 56 -27 27Z",K,H,1.57)
    P("M-140 68 L-129 51 -58 94 -79 111Z",K,W,1.75)
    P("M-13 36 L-8 50 -91 119 -101 107Z",D,H,1.89)
    blade((-29,47),(-75,93),2.85,G)
    E(-16,36,15,15,K,H,2.55)
    with at(-16,36,.26):rosette()
    ring(-101,117,14,14,H,3.36)
    ring(-101,117,10,10,K,2.27)
    F("M-104 -13 Q-97 -47 -62 -62 Q-69 -79 -38 -97 L-36 -88 3 -106 -9 -83 33 -109 17 -80 46 -76 7 -61 2 -34 -9 -56 -17 -48 -12 -64 -38 -54 -63 -40 -53 -42 -72 -29Z")
    for j in range(4):
        qink((-8+j*9,-91+j*3),(-68,-63+j*6),(-68+j*9,-11),3.11,M)
    blade((-39,-81),(-103,-23),3.1,H)
    for j in range(4):blade((-142+j*6,142),(-153+j*8,163-j*2),1.33)
def horseface(x=0,y=0,z=1,a=0,t=0,lid=0,look=0,run=0):
    with at(x,y,z,a):
        # Forked forelock and ear hair have a shorter period than the main mane.
        for j in range(4):
            u=j*13
            qink((-1,-84+u),(71,-96-u),(81+run*91,-51-u+11*sin(5*t+j)),14-j*2)
        poll()
        with at(-69,-4,1,-16,1):
            F("M-20 -4 Q-10 -20 7 -14 L31 -20 22 -5 32 -6 15 7 -8 13 -17 7Z")
            with at(0,1,1,0,max(.09,1-lid)):
                P("M-17 1 Q-2 -14 18 -3 L24 -6 Q8 14 -14 6Z",W,K,1.97)
                E(-4+look,1,8.61,8,K)
                E(-7+look,-2,2.74,2.54,W)
                blade((-14,7),(14,7),2.1,M)
            qink((-21,-1),(-3,-17),(26,-11),3.56,G)
            qink((-12,11),(3,16),(14,9),2.19,M)
            nib(9,12,-32,13,1.17,4,2.5,ASH)
        for i in range(6):
            cubicink((11,-83),(-52,-85-i*3),(-102,-43+sin(t*5)*4),(-123-6*i,-13-19*sin(i+t*3)),9-1.38*i,K)
        cubicink((6,-86),(-54,-82),(-74,-43),(-126,-22-17*sin(t*3)),2.2,H)
        if run:
            for j in [-1,1]:
                qink((-134,111),(-191-21*j,143+8*j),(-168,175+6*j),4.54*run,W)

def neckmane(t,fast):
    # Withers are approximately (0,199), poll is (-123,-27).
    for j in range(9):
        a=(-103+j*19,-46+j*23)
        b=shift(a,93,-103)
        c=shift(a,133,93*sin(t*4-j))
        d=shift(a,137+149*fast+43*sin(j*3.8),-28+56*sin(t*6+j*3)-40*fast)
        rag(a,b,c,d,12+8*(j%2),510+j,t,False)
    P("M-151 -22 Q-38 -92 73 113 L139 207 -67 246 -121 175 -99 139 -124 66 -161 20Z",D,K,4)
    F("M-121 41 Q-75 25 -44 84 L-41 63 -25 123 -17 85 22 142 -19 74 37 128 19 96 68 169 30 161 57 194 -35 160 -27 176 -85 155 -105 92Z",COAL)
    F("M-73 -27 L-27 -12 23 56 0 35 7 53 -40 9 -68 -1 -53 -1Z M-96 37 Q-45 56 -21 142 L-42 101 -62 81 -51 107 -83 69Z",M)
    F("M-131 38 L-117 78 -96 121 -88 114 -96 79 -71 115 -77 81 -37 147 -52 151 -82 117 -94 165 -104 140 -120 141Z")
    for j in range(5):qink((-111+j*11,19),(-56+j*14,21),(1+j*11,162-j*6),2.13,M)
    nib(-71,91,48,22,1.67,8,3.48,ASH)
    P("M-95 170 L-83 151 Q-25 175 57 96 L80 117 Q-8 199 -90 182Z",K,H,2.61)
    for i in range(6):
        E(-76+26*i,169-i*i*1.94,4,4,H,K,1.12)
    E(-65,168,29,29,D,W,3.12)
    with at(-65,168,.52):rosette()

@recorded
def barrel():
    P("M-215 -22 C-217 -109 -148 -131 -87 -109 Q-27 -86 72 -112 C170 -131 217 -106 227 -43 L209 14 Q178 69 76 49 Q-107 111 -188 55Z",D,K,4.96)
    F("M-188 -89 Q-158 -119 -84 -104 L-72 -98 -113 -93 -88 -73 -111 -78 -74 -41 -109 -54 -114 8 -145 -55 -171 -77Z M50 -75 L109 -106 Q201 -118 210 -66 L168 -91 115 -86 90 -65Z M-90 22 Q-47 54 63 -13 L50 6 22 21 81 3 59 22 -37 57 -75 49Z",COAL)
    F("M-210 -37 L-167 -32 -185 26 -160 9 -124 31 -91 28 -71 44 -16 45 -33 54 91 23 145 -28 174 21 85 51 54 57 62 52 -35 78 -93 78 -149 69 -187 39 -191 9Z")
    qink((-172,-113),(-135,-133),(-86,-105),4.3,H)
    qink((86,-106),(164,-137),(211,-83),4.7,H)
    qink((-138,27),(-163,37),(-185,19),2.94,M)
    nib(-138,-39,-33,27,1.62,8,4.49,G)
    nib(135,7,-57,28,2.44,7,5,COAL)
    # Beaded saddlecloth
    P("M-97 -105 Q-38 -88 107 -110 L109 -75 88 -6 70 12 53 25 -35 34 -82 13 -96 -68Z",COAL,K,3.82)
    P("M-84 -92 Q0 -77 96 -94 L68 -6 52 8 -27 20 -71 -3Z",D,G,3.13)
    I("M-85 12 L-28 28 49 21 79 5 99 -53",3.8,H)
    for j in range(9):
        x=20*j-79;y=14-abs(j-4)*4.15
        E(x,y,4.26,4.26,G,K,1.2)
    for x in [-62,54]:
        with at(x,-36,.37):rosette()
    P("M-106 -135 L-71 -123 Q-11 -98 65 -131 L110 -132 96 -105 Q25 -73 -93 -99Z",D,K,4.21)
    I("M-83 -109 Q0 -79 97 -119",4.39,W)

@recorded
def hoof():
    P("M-13 -21 L8 -23 16 -1 13 15 -20 18 -33 11 -20 -5Z",K,G,1.69)
    P("M-15 -8 L10 -9 14 3 13 13 -20 17 -31 11Z",COAL,K,2.68)
    F("M-18 -2 L-8 -5 -16 8 0 6 -17 15 -27 8Z",G)
    blade((-24,13),(9,11),3.69,W)
    qink((-15,-10),(0,-6),(12,-14),2.52,H)
@recorded
def hoof_thigh(hind):
    w=1.16 if hind else 1
    with at(0,0,1,0,w):
        P("M-39 -42 L-13 -54 Q22 -68 71 -30 L99 -24 116 -2 108 24 70 29 Q7 70 -42 44 L-58 21 -57 -15Z",D,K,4.27)
        F("M-37 -43 Q-3 -61 51 -40 L64 -24 33 -31 44 -24 -7 -37 21 -33 1 -23 -33 -11 40 -17 1 -3 -33 6 -51 3Z M14 26 L43 12 71 15 83 6 98 11 62 26 34 27Z",COAL)
        F("M-46 29 Q3 65 42 38 L87 21 102 6 73 13 39 19 14 10 21 21 -9 15 -35 26Z")
        blade((-38,-44),(32,-47),4.62,H)
        qink((-34,27),(12,49),(74,17),2.11,ASH)
        nib(48,-25,31,17,1.64,5,4,M)
@recorded
def cannon(thick):
    with at(0,0,1,0,1.26 if thick else .88):
        P("M-13 -14 L-6 -20 16 -21 38 -15 79 -10 92 -15 108 -13 115 4 102 15 91 11 77 8 31 12 4 21 -10 14Z",D,K,3.7)
        F("M-7 -16 L18 -17 61 -8 95 -11 66 -4 16 -5 22 -10 1 -6Z",M)
        F("M1 15 L35 6 23 3 79 5 105 -1 103 11 39 8Z")
        blade((3,-17),(71,-6),2.52,H)
        blade((71,5),(103,4),1.87,G)
        if thick:
            I("M9 -17 L11 17 M20 -19 L21 13",3,H)
            for j in range(3):
                blade((37+6*j,-10),(31+6*j,-2),1.72,ASH)

def foot_cycle(ph,hind,h):
    q=ph%1
    a=62 if hind else -296
    if q<.26:
        return (a+792*q,h),0
    if hind:
        return key(q,(.26,((268,h),0)),(.36,((355,184),-41)),(.49,((341,125),-56)),(.63,((219,143),-87)),(.79,((56,155),-27)),(.91,((10,191),8)),(1,((a,h),0)))
    return key(q,(.26,((-90,h),0)),(.41,((33,164),-66)),(.59,((-38,107),-96)),(.71,((-163,101),-88)),(.83,((-314,118),28)),(.91,((-354,174),31)),(1,((a,h),0)))
def hoofleg(p,k,hind,far,tuck=0,extra=None):
    ph=p+((.53 if hind else -.02)+(.15 if far else 0))
    v0=(162 if hind else -157,-28 if hind else -9)
    foot,a=foot_cycle(ph,hind,k)
    if extra is not None:foot,a=extra
    elif tuck:
        foot=L(foot,(82 if hind else -184,160 if far else 129),tuck)
        a=mix(a,-61,tuck)
    (x,y)=foot
    if hind:
        f=sat((x-22)/338)
        v1=(76+119*f,44+42*f)
        v2=ik(v1,foot,117,113,-1)
    else:
        f=sat((35-x)/371)
        v1=(-84-f*92,61-15*f)
        v2=ik(v1,foot,109,111,1)
    size=.87 if far else 1.03
    with cone(v0,v1,1.18*size,.89*size):hoof_thigh(hind)
    with cone(v1,v2,1.36*size,1.02*size):cannon(True)
    with cone(v2,foot,1.06*size,.86*size):cannon(False)
    with at(*foot,size,a):hoof()
    return foot

def warhorse(x,y,z,phase,bank=0,lift=0,tuck=0,rear=0,rider=1,rage=0,hit0=0,face=1,nearfoot=None,attack=0,pin=None,brace=0):
    """x is leftward travel, y the floor. One stride is 792 drawing units.
    Contact returns for the leading foreleg are in camera coordinates."""
    bob=(14*sin(tau*(phase+.2)) + 3*cos(tau*2*phase))*(1-tuck)
    k=275-bob
    body0=(x,y+(lift-k-18)*z)
    theta=bank+4.92*sin(phase*tau-.53)*(1-tuck)+41*rear
    # One body transform drives saddle, hands, reins, ears and tail.
    with at(*body0,z,theta):
        for j in range(11):
            w=135+106*abs(sin(j*81))
            rag((177,-73+j*2),(264,-148+45*sin(phase*3.11+j*3)),(277+w*.6,12+j*7),(266+w,71*sin(3*phase+j*5)+j*14-81),14-j*.91,j*8,v.t,False)
        # Hoof targets are transformed from the support plane, never rotated
        # about the barrel while bearing weight.
        def toe(hind,far):
            if not hind and not far and nearfoot:return nearfoot
            u=(phase+((.53 if hind else -.02)+(.15 if far else 0)))%1
            q,tilt=foot_cycle(u,hind,k)
            s=1-sat(tuck)
            if tuck:
                q=L(q,(93 if hind else -128-69*far,152 if far else 117),tuck)
                tilt=mix(tilt,-79,tuck)
            foot0=L(q,rot(q,-theta),s)
            if hind and brace:
                plant=rot((183+(47 if far else -22),k-lift),-theta)
                foot0=L(foot0,plant,brace)
                tilt=mix(tilt,theta*(s-1),brace)
            if pin is not None and not hind and not far:
                xx,yy=pin[0]
                target=rot(((xx-x)/z,(yy-body0[1])/z),-theta)
                foot0=L(foot0,target,pin[1])
                tilt=mix(tilt,22,pin[1])
            return foot0,tilt-theta*s
        for i in (True,False):hoofleg(phase,k,i,True,extra=toe(i,True))
        barrel()
        a=-7+6*sin(phase*tau)+19*tuck-6*rage
        neck=(-137,-167)
        with at(*neck,1,a):
            neckmane(v.t,1)
            h0=(-123,-27)
            headrot=-5-16*rage+7*sin(phase*tau+1.2)
            horseface(*h0,1,headrot,v.t,.04,0,1)
        bit=add(neck,rot(add(h0,rot((-100,117),headrot)),a))
        hoofleg(phase,k,True,False,extra=toe(True,False))
        fp=hoofleg(phase,k,False,False,extra=toe(False,False))
        if rider:
            lunge=.31+.5*attack
            ride=pose((49,-151),(80,-235,11),(121,-142,173,-78,231,-113),(-14,-156,97,-91,171,-138),(119,26,93,155,7),(79,29,44,144,-11),170)
            ride=between(hit0,.13,.9,ride,ROCK)
            ride=setleg(ride,1,(36+41*sin(phase*6),158),-9,knee=(94,42))
            ride=setleg(ride,0,(111,124),3,knee=(117,19))
            d=Actor(1,-13,-111-7*sin(phase*tau),ride,.87,-1,-3-17*attack,True,level=2,turn=face,wind=(-383,-59+46*cos(phase*3)),shout=rage,broken=True,bite=.94,armover=True)
            hand0=(-180-24*attack,-174-41*B(phase%1,.21,.91))
            d.lock(0,hand0,1)
            tip=(-188-169*attack,-176+84*attack)
            d.lock(1,tip,1)
            for i in range(2):
                mid0=L(bit,hand0,.57)
                ctrl=shift(mid0,23,69+54*i-46*attack)
                qink(bit,ctrl,hand0,9.81)
                qink(bit,ctrl,hand0,2.62,H)
            d.draw()
            ring(-64,41,31,19,H,3)
            if attack>.17:
                chainlink(tip,(-505,60),9,108-88*attack,1)
        p=add(body0,rot((z*fp[0],z*fp[1]),theta))
        return p

