"""The black ledger breaks. Six signed leaves orbit the two fighters."""
from arena import *
from writ import gallery,page3
from caskets import BAYS,aisle,seat,emergence
from iconostasis import aureole
from stone import planview
def hush_again(b):
    u=b-145.5
    # The last frame of the engraving and the first live hand register.
    k=S(u,.19,1.85)
    x=405+194*k
    y=214+117*k
    z=1.24+.47*B(u,.04,2.53)
    sky_shot(0,u,1-8*k,.32)
    aureole(x+4,y+20,216+112*k)
    bust(0,x,y,z,-3-6*k,0 if u<1.52 else 1,3,look=.6+5*k,shine=.31+.67*B(u,.01,.88),
         lid=.08+.92*B(u,0,.67),anger=.74,clothes=1,beast=.18+.34*k)
    j=S(u,1.12,2.29)
    angle=-2+32*B(u,1.04,2.1)-18*j
    vx=x+2+201*j
    vy=y+z*42+211*B(u,.78,2.33)-136*j
    with at(vx,vy,z*1.532,angle):
        with at(-216,-134):hushhand()
    leaves(v.t,33,-343,64)
    if u<.59:
        from iconostasis import woodcut
        f=S(u,-.07,.59)
        dx=938*f
        # Carry the right half of the same plate away with the passing chain.
        with at(dx,-83*f,1.0+f*.08,4*f):
            with clip("M521 -145 Q658 115 722 356 L834 799 1444 799 1444 -155Z"):
                woodcut()
            chainlink((454,-308),(932,978),36+9*f,131,1,11,True)
        v.drag=(7*B(u,0,.6),-2)
    if u>1.02:
        # A loose bight swings back towards the raised finger.
        h=S(u,1.09,2.4)
        chainlink((1564,168),(1450-1555*h,654-238*h),27,118-58*k,1)
        v.drag=(-11*S(u,1.4,2.27),4)
    v.center=(x,y)
    glare(x+63,y-4,S(u,.58,1.29),.93,-13)

def chainstop(b):
    u=b-147.63
    abstract((652,355),961,False,1.11,127)
    # His finger hooks a link. Its two neighbours follow the pulled ring.
    p=(529+244*B(u,.04,1.58),281+163*S(u,1.15,2.15))
    r=177-183*S(u,-.22,.67)
    f=S(u,.88,2.39)
    with at(*p,1,-27+49*f):
        chainlink((-1221,112),(-91,5),42,251*(1-f),1,9,True)
        chainlink((81,1),(1244,-96),38,304*(1-f),1,10,True)
        with at(75,r,1):
            limb(((-764,951),(-498,614),(49,433)),0,4.86,1,'point',(1.48,1.24,1.23),1,-91)
            tendon(-254,533,1.27,-16,1)
        for j in range(2):
            arc=arcpts(0,0,144+j*3,-.22,pi+.1,28)
            pts=[(x,y*.48) for x,y in arc]
            brush(pts,41-33*j,K if not j else H)
        ring(0,0,121,51,D,3.4)
    jerk(u,.56,p,.86,169)
    if u>.42:bleed(p,u-.48,.79,-31,K,772,23)
    if u>1.48:v.drag=(-33*S(u,1.54,2.31),8)
    leaves(v.t,29,-417,73)
def hauled(b):
    u=b-149.72
    t=uat(u,0,2.94)
    k=S(u,.36,1.82)
    x0=-429+89*k
    dx=631-602*k
    st=Stage((-259+dx)*.37,.71+.29*S(u,.48,1.6),578,308,-27+43*S(u,.23,2.72),3,.24)
    a=st.guy(0,x0,brace(key(u,(0,STRETCH),(.44,HOOK),(1.16,BACK),(1.63,BEND),(2.27,UP),(2.93,STRETCH)),184),stage=1,level=3,turn=2,gear=('fist','claw'),arms=(1.29,1.26),wind=(-224,-38))
    d=st.guy(1,dx+412*S(u,2,3.06),key(u,(0,ARMED),(.52,RUN),(1.3,STRETCH),(1.87,FOLD),(2.91,FLUNG)),y=-137*B(u,.44,2.16)-178*S(u,2.11,2.87),r=-36*k+73*S(u,2,2.91),turn=2,broken=1,gear=('claw','fist'),wind=(-393,24))
    chainlink(a.wrist(1),d.wrist(),11,12+97*(1-S(u,0,.51))+152*S(u,1.38,2.57),1)
    if u>1.45:
        contact(a,0,L(shift(a.wrist(0),54,0),d.ribs(),B(u,1.42,2.68)),1.35)
    d.draw();a.draw(far_first=False)
    jerk(u,.42,d.wrist(),.89,162,.49)
    chips(st.pt(dx),u-.55,.91,831,25)
    buckle(d.ribs(),u-1.945,1.35,-36,734,1.08)
    swing(a.ribs(),285,66,-99,uat(u,1.45,2.53),41,.93,3,101)
    leaves(v.t,25,316,611)
    if u>2.2:v.drag=(39*S(u,2.28,3),-6)
def by_neck(b):
    u=b-152.57
    sky_shot(1,.54,-13,.24)
    z=2.31-.52*S(u,.26,1.63)
    p=(811-97*S(u,0,1),272+51*B(u,.1,1.72))
    bust(1,*p,z,19+23*S(u,.67,1.97),1,3,broken=1,wind=(-372,51),look=-13,shout=.62,body=-29)
    q=shift(p,-193,161)
    limb(((-837,1041),(-37,461),q),0,4.33,1,'claw',(1.29,1.21,1.05),1,-9)
    cuff=shift(q,93,56)
    with at(*cuff,1.31,12):fur(5)
    for i in [0,1]:
        rag(cuff,shift(cuff,-181,125),shift(cuff,-338,-103),shift(cuff,-603,-17+i*128),18,765+i,u,True)
    dashlines(-8,89,1.31)
    v.drag=(18*B(u,-.21,.8)+32*S(u,1.31,1.79),0)
    v.center=p;v.blur=.126*S(u,1.59,2.13)
    v.fury=.57
def shelf(b):
    u=b-154.41
    k=sat((u-.74)/1.84)
    st=gallery(-301+528*punch(u*.31),1.19-.48*B(u,-.23,3.97),538,363,1.34*k,22-34*k)
    x=135-821*(1-S(u,-.11,.79))+176*B(u,.91,3.67)
    p=st.pt(194,-237)
    with st.flat():
        rubble(174,-23,1.13,239,21,66,3,k*.66)
    d=Actor(1,*st.pt(x,-118-156*(1-S(u,.91,2.26))),key(u,(0,FLUNG),(.76,ROCK),(1.48,FOLD),(2.54,DOWN),(3.55,KNEEL)),st.z,-1,-38*(1-S(u,1.03,2.16))+43*B(u,.0,1.94),True,turn=2,broken=1,level=3,wind=(-231,-116),gear=('fist','claw'))
    d.draw()
    if u<1.3:v.drag=(22*B(u,-.16,1.09),2)
    if u>.63:
        shower(p,(u-.62)*PERIOD,1.34,56,1.51,84,-113,173,1040,3)
        steam(shift(p,0,172),(u-.62)*PERIOD,1.4,-161,23,12,173)
        leaves(v.t,round(44+62*k),-333,613)
        for i in range(6):
            a=1.83+i*1.03+.8*k
            pt=pol(*p,316*B(u,.68,4.6)+133*k,a)
            page3(pt,.46+.18*k,i,.71*u+i,72*i+65*u)
    buckle(p,u-.73,1.53,21,414,.92,.86)
    if u>2.36:jerk(u,2.54,st.pt(161),.73,104)
    if u>1.78:
        chainlink((-210,826),d.wrist(),10,50-30*k,1)
    if u>3.04:
        v.drag=(-17*B(u,3.04,3.49),16*B(u,3.04,3.49))

def tribunal(b):
    u=b-157.84
    # A taut line drags the six liberated sheets off the broken shelf.
    # Only the sheets move around the prisoner. The courtyard has a fixed axis.
    k=S(u,.16,2.03)
    h=S(u,1.82,3.46)
    p=(619+82*h,342-132*h)
    f=.79-.25*k+.18*h
    planview((25,52),-11,f,p,.18)
    with at(*p,f,-11):
        crater((0,45),315,.83,619)
        for s in (-1,1):
            rubble(204*s,-175,.97,392+s,17,43,3,.6)
    a=Actor(1,*shift(p,-56*k,32),key(u,(0,KNEEL),(.82,BACK),(1.67,DOWN),(2.45,KNEEL),(3.38,WAIT)),
            f*1.09,1,-27+21*k,True,turn=1,gear=('open','claw'),broken=1,level=3,wind=(-305,-59))
    end=(365-667*h,856+369*h)
    hand=shift(p,-47-143*k,37+95*k)
    a.lock(1,hand)
    deck=[]
    for j in range(6):
        theta=2.63+j*tau/6+1.79*k
        x,y=pol(*p,281+28*sin(j+u),theta)
        drag=S(u,1.23+.129*j,2.83+.083*j)
        q=L(L((x,y),shift(p,-264+j*39,271),drag),L(hand,end,.86-.062*j),drag)
        deck.append((q,j,theta,drag))
    for layer in [-1,1]:
        for pt,j,theta,drag in deck:
            if (pt[1]-p[1])*layer<0:continue
            page3(pt,.67+.57*drag,j,(1-drag)*(1.33*u+j*.85)+.81*drag,degrees(theta)*(1-drag)+21)
        if layer<0:
            a.draw()
            chainlink(hand,end,13+14*h,73*(1-k)+19,1)
    if u>1.34:
        for j in range(7):
            q=L(hand,end,((u-1.34)*.88+j*.135)%1)
            blade(shift(q,36*j-86,-74),shift(q,-11*j,114),3+j%3,W)
    leaves(v.t,43,-179,684)
    v.center=hand;v.blur=.035+.095*S(u,2.89,3.37)
    jerk(u,.65,hand,.86,63)
    v.etch+=.24

def summoner(b):
    u=b-161.11
    f=S(u,.34,2.17)
    st=gallery(-67,1.26-.42*f,746-127*f,328-45*f,1.39,9-12*f)
    a=st.guy(0,-145,brace(key(u,(0,SIT),(.42,BACK),(1.23,HOOK),(1.73,UP),(2.48,STRETCH),(2.91,BEND)),153),
        level=3,turn=1,wind=(-361,-154),gear=('fist','open'),arms=(1.24,1.31),
        rage=.86,blink=1-S(u,.51,1.12),flash=1-S(u,.32,1.08))
    p=a.wrist(1);q=a.wrist(0)
    chainlink(q,(1551,-13+613*f),13,33+228*B(u,.24,2.9),1)
    a.draw()
    for i in range(6):
        cp=shift(p,16*(i-2),-52+14*i)
        catch=S(u,.08*i-.56,.87+.071*i)
        depart=S(u,1.55+.09*i,2.67+.089*i)
        origin=shift(q,917,-236-45*i)
        pt=L(origin,cp,catch)
        end=(1774-143*i,934+33*i)
        mid=shift(p,424+31*i,-214-44*i)
        pt=L(L(pt,mid,depart),L(mid,end,depart),depart)
        scale=.51+.94*depart if i%2 else .54+.33*depart
        page3(pt,scale,i,(1-catch)*(i*.2+1.37)+depart*4,-23+i*8+64*depart)
        if .15<depart<.76:blade(shift(pt,-138,-78),pt,4,W)
    swing(a.ribs(),310,42,-139,uat(u,.51,1.69),23,.85,-26)
    swing(a.ribs(),359,-119,17,uat(u,1.68,2.49),49,.84,-21)
    leaves(v.t,53,-326)
    jerk(u,1.63,p,.89,-65)
    if u>1.76:
        bleed(p,u-1.77,.91,12,K,414)
        v.center=q;v.blur+=.06*S(u,2.4,3.07)

def falling_prints(b):
    u=b-164.06
    reveal=S(u,.02,2.21)
    approach=S(u,2.98,4.49)
    # The first leaf stops on the left foreground brick. Dolly back along
    # the path between the rows, ending on the very same door opening.
    z=1.45-.69*reveal+.58*approach
    st=aisle(-527*(1-reveal)-432*approach,z,514+74*reveal+61*approach,258+54*reveal,7*(1-reveal)-6*approach)
    seat(st,6,0,False,.86)
    for i in [4,5,2,3,0,1]:
        x,y,s=st.cam.foot(*BAYS[i])
        h=u-(.19,.53,.82,1.11,1.39,1.59)[i]
        if out((x,y),235*s,862*s):continue
        emergence(i,(x,y),s,h,.39*S(u,2.94,3.86) if i==0 else 0)
    q=key(u,(0,KNEEL),(.54,BLOCK),(1.34,ORDER),(2.53,WAIT),(3.17,RUN),(4.16,HOOK))
    offset=-37-281*approach
    d=st.guy(1,offset,q,r=-2*approach,turn=1 if u<2.87 else 2,gear=('guard','open'),
            level=3,wind=(-277,-82),broken=1,shout=B(u,1.26,2.83),anger=1)
    if u>3.02:
        p=st.cam.pixel(-541,346,-208)
        d.lock(1,L(d.wrist(),shift(p,38,7),S(u,3.03,4.11)))
        swing(d.ribs(),207,-23,-159,uat(u,3.21,4.12),23,.68)
    chainlink(d.wrist(0),st.pt(offset+218,-8),8,53,1)
    d.draw()
    leaves(v.t,43,-206,636)
    v.etch+=.28
    v.fury+=.15
    v.center=st.cam.pixel(-493,355,-208)
    v.blur+=.021*B(u,3.27,3.89)

def petition(b):
    if b<147.63:hush_again(b)
    elif b<149.72:chainstop(b)
    elif b<152.57:hauled(b)
    elif b<154.41:by_neck(b)
    elif b<157.84:shelf(b)
    elif b<161.11:tribunal(b)
    elif b<164.06:summoner(b)
    else:falling_prints(b)

