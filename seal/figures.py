"""Key poses are specified in a character's local coordinates, looking right.
The origin is the hip. A stance ends in the position of the floor.
"""
from ink import *
from feral import *
from regalia import *
from face import head,diadem,face
from throne import robes,collar
from bones import upper,fore,gauntlet,coat,leg,neck,waistpoint,grip,shoe

def pose(c,n,a,b,l,r,h):
    return (c,n,(a[:2],a[2:4],a[4:]),(b[:2],b[2:4],b[4:]),(l[:2],l[2:4],l[4]),(r[:2],r[2:4],r[4]),h)
STAND=pose((0,-163),(9,-250,1),(84,-151,109,-46,112,52),(-82,-153,-108,-37,-99,58),(60,111,72,240,0),(-51,115,-69,240,0),267)
HUSH=pose((6,-165),(7,-253,-9),(83,-154,108,-37,104,55),(-80,-140,-79,-27,0,-166),(67,111,72,240,0),(-61,120,-71,240,0),267)
ORDER=pose((18,-169),(29,-250,-4),(97,-146,96,-42,29,-109),(-60,-150,49,-163,159,-148),(89,105,128,222,1),(-59,109,-86,222,0),249)
ARMED=pose((-18,-163),(-16,-250,1),(53,-138,106,-210,115,-302),(-97,-150,-101,-44,6,-88),(88,99,118,228,0),(-66,109,-102,228,0),255)
WAIT=pose((32,-157),(67,-230,6),(93,-147,130,-41,177,-138),(-44,-141,-76,-40,32,-130),(101,83,154,205,0),(-84,101,-146,205,0),232)
BLOCK=pose((-9,-155),(17,-231,6),(43,-166,137,-137,99,-247),(-61,-147,51,-110,156,-235),(123,39,171,173,0),(-78,89,-184,173,1),200)
SIT=pose((104,-82),(162,-111,23),(140,-89,209,-4,186,80),(45,-93,5,-6,55,82),(102,0,155,104,0),(-110,69,-208,94,9),131)
BEND=pose((123,-102),(190,-140,21),(152,-61,209,39,271,-32),(72,-149,-38,-73,-69,34),(145,19,144,147,1),(-103,67,-239,132,15),174)
RUN=pose((144,-76),(216,-78,38),(169,-55,261,-2,344,-87),(83,-119,-28,-88,-126,-17),(142,14,89,136,9),(-117,72,-260,106,51),167)
BACK=pose((-51,-164),(-46,-250,-7),(9,-161,112,-126,200,-174),(-130,-125,-195,-51,-118,-123),(126,42,197,155,0),(-91,89,-183,155,0),182)
STRETCH=pose((113,-101),(188,-150,17),(180,-116,123,-15,191,-74),(99,-112,237,-128,376,-143),(135,40,169,171,0),(-114,83,-232,153,23),198)
HOOK=pose((69,-137),(121,-201,13),(104,-150,195,-90,232,-166),(-1,-141,122,-79,235,-212),(120,71,152,196,0),(-101,87,-168,190,9),223)
UP=pose((32,-143),(39,-229,-5),(97,-133,91,-25,172,-51),(-46,-152,69,-216,145,-339),(84,105,160,204,0),(-81,103,-147,190,23),231)
SPRING=pose((3,-171),(34,-248,-6),(69,-163,155,-236,210,-342),(-75,-120,-94,-29,-156,76),(123,-4,78,94,29),(-63,129,-94,243,38),273)
JUMP=pose((105,-128),(161,-166,21),(153,-105,245,-109,215,-18),(36,-167,-56,-205,-113,-275),(139,-63,77,59,28),(-94,106,-197,173,36),198)
KICK=pose((-116,-91),(-151,-155,-38),(-69,-138,45,-95,81,-161),(-179,-62,-238,40,-336,53),(147,-43,299,-99,-25),(-97,59,-81,173,-18),200)
HEEL=pose((-67,-130),(-90,-216,-21),(-22,-156,57,-78,110,-168),(-146,-99,-232,-10,-166,47),(88,-125,70,-264,-74),(-46,121,-49,252,3),279)
AXE=pose((57,-151),(112,-214,13),(124,-149,156,-245,100,-341),(-9,-151,62,-278,66,-364),(104,-72,113,66,14),(-106,67,-191,170,28),197)
SLAM=pose((133,-32),(201,-8,51),(154,-30,195,48,263,112),(91,-74,214,2,294,106),(121,9,89,148,0),(-123,63,-248,139,17),175)
ROCK=pose((-108,-115),(-199,-161,-63),(-52,-140,60,-101,138,-56),(-155,-97,-83,11,24,35),(121,15,209,137,-19),(-54,115,-15,244,6),272)
FLUNG=pose((-149,-31),(-235,-26,-74),(-149,-88,-245,-115,-351,-136),(-124,25,-221,96,-340,84),(138,-53,266,-41,-50),(99,79,231,117,-23),167)
FOLD=pose((137,-37),(199,4,73),(163,-57,221,0,178,97),(97,-90,105,35,199,102),(106,-74,195,15,-18),(-83,98,-215,96,13),146)
DOWN=pose((145,-44),(225,-39,53),(171,-54,229,-7,278,62),(103,-88,189,21,287,67),(83,-25,15,73,25),(-114,45,-246,66,43),113)
KNEEL=pose((74,-124),(121,-167,29),(128,-130,221,-56,246,77),(5,-119,39,-26,121,-44),(113,-69,167,102,2),(-69,97,-206,83,29),129)
BREAK=pose((15,-146),(40,-212,25),(92,-133,167,-69,263,-114),(-57,-114,-117,-8,-214,-56),(113,27,196,151,-1),(-83,95,-211,152,0),179)
POSES=[STAND,HUSH,ORDER,ARMED,WAIT,BLOCK,SIT,BEND,RUN,BACK,STRETCH,HOOK,UP,SPRING,JUMP,KICK,HEEL,AXE,SLAM,ROCK,FLUNG,FOLD,DOWN,KNEEL,BREAK]

def setlimb(q,i,wrist,bend=-1,elbow=None,shoulder=None):
    q=list(q)
    origin=shoulder or q[i+2][0]
    elbow=elbow or ik(origin,wrist,121,124,bend)
    q[i+2]=(origin,elbow,wrist)
    return tuple(q)
def setleg(q,i,foot,pitch=0,sign=-1,knee=None):
    q=list(q)
    base=waistpoint((0,0),q[0],(1 if not i else -1)*27,-5)
    q[i+4]=(knee if knee else ik(base,foot,129,135,sign),foot,pitch)
    return tuple(q)
def brace(q,wide=154,front=None,rear=None):
    h=q[-1]-27
    q=setleg(q,0,front or (wide,h))
    return setleg(q,1,rear or (-wide,h),sign=1 if wide>120 else -1)
def breathe(q,t,force=1):
    x=sin(t*4.7)*3.6*force;y=cos(t*4.7)*3.35*force
    def n(pt,z=1):return shift(pt,x*z,y*z)
    return (n(q[0],.43),(*n(q[1]),q[1][2]+x*.45),*(tuple(n(pt,m) for m,pt in zip((.39,.68,1.11),chain)) for chain in q[2:4]),*q[4:])
def sprint(p,rate=1):
    # The planted shoe travels backwards with the same speed as the hip travels forwards.
    def shin(i):
        u=(p+i*.5)%1
        k=0 if i==0 else -1
        knee=key(u,(0,(125,39)),(.23,(55,75)),(.43,(-92,81)),(.6,(-84,51)),(.8,(95,-20)),(1,(125,39)))
        if u<.4:foot=(158-723*u,161);pitch=0
        else:
            foot,pitch=key(u,(.4,((-131,161),0)),(.52,((-226,98),39)),(.64,((-192,30),66)),(.77,((-27,71),29)),(.89,((111,78),-21)),(1,((158,161),0)))
        return knee,foot,pitch
    z=cos(p*tau);q=list(RUN)
    q[1]=(206, -111+9*cos(p*2*tau),29-6*z)
    for j in range(2):
        s=q[2+j][0];r=z*(1-2*j)
        q[2+j]=(s,shift(s,110*r,88-52*abs(r)),shift(s,204*r+9,26-92*r))
        q[4+j]=shin(j)
    q[-1]=188
    return tuple(q)

@recorded
def torncloth(d=0):
    P("M-19 -33 L0 -45 28 -35 60 -43 51 -22 76 -16 46 -1 72 6 44 13 50 30 26 22 10 40 -7 32 -23 41 -35 17 -34 -5Z",K,K,2)
    F("M-23 -18 L-16 -31 29 -32 2 -25 31 -20 11 -18 42 -17 4 -3 -18 -6Z M-24 4 L11 11 8 15 22 13 9 24 -17 17Z",COAL)
    I("M-25 -12 L-15 -31 6 -32 M-26 14 L-3 30 11 26 M24 -24 L38 -27 26 -15 M39 14 L24 5",1.81,W)
    nib(-14,-26,14,29,1.32,6,2.6,G)
def limb(chain,d=False,wide=1,torn=0,style='fist',depth=(1,1,1),flip=1,roll=None,reverse=False):
    a,b,c=chain
    w1,w2,w3=[wide*l for l in depth]
    def up():
        with cone(a,b,flip*w1,flip*w2):
            if not d and torn:
                upper(min(2,torn));torncloth()
            else:
                with at(0,0,1,0,1.54 if not d else 1.34):
                    coat(int(torn>0))
                    if not d:
                        F("M11 -26 L33 -25 42 -17 49 -23 66 -16 73 -14 54 -8 34 -5 13 -17Z M37 12 L58 6 91 3 61 11Z",COAL)
                        I("M34 -23 L38 -11 53 2 67 1 M10 -18 Q32 -13 43 -14",1.64,M)
                    if d:
                        with at(1,0,.62,2,.66):fur(3)
    def low():
        with cone(b,c,w2*flip,w3*flip):
            if torn and not d:fore(min(torn,2))
            elif not d:
                with at(0,0,.94,0,1.26):
                    # Cuff emerging from the navy sleeve
                    P("M87 -16 L109 -14 108 16 82 17Z",W,K,2.12)
                    P("M-18 -17 L-6 -25 8 -21 26 -26 54 -22 65 -19 78 -21 97 -16 97 18 75 23 68 19 38 22 21 29 4 28 -13 17Z",D,K,2.18)
                    F("M-9 -19 L8 -18 26 -26 53 -20 25 -19 17 -14 31 -14 1 -5 14 -14Z M3 19 L52 4 49 8 85 -2 57 10 37 12 57 15 23 20Z",COAL)
                    blade((3,-19),(66,-21),2.92,H)
                    qink((9,21),(30,9),(75,3),2.2,G)
                    for i in range(3):E(84-i*8,-11,2.65,2.85,K,M,1.1)
            else:
                with at(0,0,1,0,1.31):
                    gauntlet(min(1,torn))
                    with at(51,-1,.26):rosette()
        grip(style,d,b,c,w3,flip,roll,True)
    if reverse:low();up()
    else:up();low()


class Actor:
    def __init__(self,d,x,y,q=STAND,s=1,flip=None,r=0,center=False,**kw):
        self.d=d
        self.q=q
        self.s=s;self.flip=flip if flip else (-1 if d else 1)
        self.r=r
        self.x=x;self.y=y if center else y-q[6]*s
        self.kw=kw
    def point(self,p):
        x,y=p[:2]
        return add((self.x,self.y),rot((self.s*self.flip*x,self.s*y),self.r))
    def inv(self,p):
        x,y=rot((p[0]-self.x,p[1]-self.y),-self.r)
        return (x/self.s*self.flip,y/self.s)
    def wrist(self,i=1):return self.point(self.q[2+i][-1])
    def foot(self,i=0):return self.point(self.q[4+i][1])
    def head(self):return self.point(self.q[1])
    def ribs(self):return self.point(L((0,0),self.q[0],.62))
    def lock(self,i,target,bend=1,elbow=None):
        self.q=setlimb(self.q,i,self.inv(target),bend,self.inv(elbow) if elbow else None)
        return self
    def plant(self,i,target,bend=-1,pitch=0):
        self.q=setleg(self.q,i,self.inv(target),pitch,bend)
        return self
    def draw(self,**kw):
        with at(self.x,self.y,self.s*self.flip,self.r,self.s):
            figure(self.d,self.q,**(self.kw|kw))
        return self

def figure(d,q,level=2,turn=1,stage=None,gear=('fist','fist'),roll=(None,None),headsize=1,
        arms=(1,1),legs=(1,1),enlarge=1,wind=(-186,20),rage=0,back=False,armover=True,
        nolegs=False,frontleg=-1,far_first=True,hide=(),under=False,mirror=(1,1),attach=None,
        gaze=3.6,smile=0,broken=False,blink=0,bite=0,shout=0,anger=.88,flash=0,crown=0):
    c,h=q[:2];p=(0,0)
    w=(.93 if d else [.82,.9,1,1.14,1.28,1.34][level])*enlarge
    bone=(1 if d else [.91,.98,1.055,1.16,1.3,1.36][level])*enlarge
    if stage is None:stage=(int(level>=3)+int(level>=4)) if not d else int(level>=3)
    angt=ang(p,c)+90
    deep=lambda z:(z,z,z) if type(z) in (float,int) else z
    if d and wind:train(p,c,wind,v.t,stage)
    if not d and wind and stage and abs(wind[0])>130:
        for i in range(min(2,stage)):
            a=q[3-i][0];z=plus(a,wind,1.01-i*.43)
            rag(a,shift(L(a,z,.4),-37,-53),shift(z,72,-70),shift(z,0,41*sin(v.t*9+i)),9.6-i*2,63+i,v.t,False)
    def lower(i):
        if nolegs:return
        a=waistpoint(p,c,(1-2*i)*28*w,-5)
        leg(a,q[4+i],d,min(1,stage),1.04+(.043*level if not d else 0),deep(legs[i]),False)
    def arm(i):
        if i in hide:return
        ch=q[2+i]
        j=deep(arms[i])
        if w>1.1:
            pt,ch2,ch3=ch
            ch=(plus(pt,dxy(c,pt),.38*(w-1)),ch2,ch3)
        limb(ch,d,bone,stage,gear[i],j,mirror[i],roll[i],False)
        if attach:attach(i,ch[-1])
    if frontleg!=0:lower(0)
    if frontleg!=1:lower(1)
    if far_first:arm(0)
    with at(0,0,w,angt,max(.22,dist(p,c)/164)):
        if d:gown(back,min(1,stage))
        elif level>=3:robes(level,back)
        else:suit(back,stage)
    if not far_first:arm(0)
    if h:
        neck(waistpoint(c,h[:2],0,2),h[:2],.76+(0 if d else level*.066))
    if not armover:arm(1)
    if h:
        s=.465*headsize
        with at(*h[:2],s,h[2]):
            if turn==3:
                if d:
                    from face import coils
                    E(0,-14,95,113,K);coils()
                else:
                    from face import straight
                    E(0,-16,92,109,K);straight()
                    nib(-58,79,-16,14,2.8,6,4,G)
            else:
                head(d,turn,level,gaze,anger,blink,smile,shout,flash,broken,rage,bite,small=True)
                if crown:diadem(v.t,crown)
    if armover:arm(1)
    if frontleg>=0:lower(frontleg)

def bust(d,x,y,s,r=0,turn=1,level=2,wind=(-160,10),flip=None,arm=True,gear=('fist','fist'),body=0,
         look=3,anger=.86,lid=0,smirk=0,shout=0,shine=0,broken=0,beast=0,bite=0,clothes=0,crown=0,adjust=0):
    """Face-centred portrait at full pen resolution, with a separately acting neck."""
    if flip==None:flip=-1 if d else 1
    with at(x,y,s*flip,r,s):
        with at(-11,53,2.22,body):
            with at(0,201):
                if d and wind:train((0,0),(0,-159),wind,v.t)
                w=1.01 if d else [.84,.95,1,1.12,1.23,1.36][level]
                if arm:
                    for m in [-1,1]:
                        limb(((87*m*w,-151),(m*125*w,-30),(130*m*w,73)),d,w*1.05,clothes,gear[(1-m)//2])
                with at(0,0,w,0,1):
                    if d:gown()
                    elif level>=3:robes(level)
                    else:suit(False,clothes)
            P("M-34 -3 L32 0 31 33 8 56 -18 66 -32 38Z",G,K,1.63)
            F("M-30 5 L35 -3 28 39 13 47 18 32 5 38 10 46 -9 56 -21 46 -17 55 -32 36Z",D)
            nib(-29,33,36,22,1.21,7,2.46)
            if d:
                for j in (-1,1):
                    with at(34*j,34,.67*j,22*j,.74):fur(3+j)
            elif level>=3:
                with at(0,201,w,0,1):collar(level)
        with at(0,0,1,adjust):
            head(d,turn,level,look,anger,lid,smirk,shout,shine,broken,beast,bite)
            if crown:diadem(v.t,crown)

