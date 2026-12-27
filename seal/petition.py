"""The black ledger breaks. Six signed leaves orbit the two fighters."""
from arena import *
from writ import gallery,page3,device,column,leaf
from iconostasis import aureole
from stone import planview
def hush_again(b):
    u=b-145.5
    k=S(u,.4,1.91)
    x=416+197*k
    y=225+76*k
    z=1.27+.51*B(u,.04,2.31)
    sky_shot(0,u,9-11*k,.27)
    aureole(x,y+32,218+101*k)
    bust(0,x,y,z,4-17*k,0 if u<1.52 else 1,3,look=5*k,shine=1-S(u,.35,.94),lid=1-S(u,.11,.8),clothes=1,beast=.56)
    angle=-3+31*S(u,1.11,2.31)
    vx=x+27*k+122*S(u,1.04,2.33);vy=y+z*44+477*S(u,.87,2.22)
    with at(vx,vy,z*1.57,angle):
        with at(-216,-134):hushhand()
    leaves(v.t,42,-343,64)
    if u<.49:
        rect(-20,-20,1312,762,alpha(K,.58*(1-S(u,0,.41))))
    if u>1.38:
        chainlink((1412,-73),(1576-1951*S(u,1.16,2.7),482),36,127-89*k,1)
        v.drag=(-16*S(u,1.57,2.36),4)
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
            s=pol(*p,316*B(u,.68,4.6)+133*k,1.83+i*1.03+.8*k)
            page3(s,.46+.18*k,i,.71*u+i,72*i+65*u)
    buckle(p,u-.73,1.53,21,414,.92,.86)
    if u>2.36:jerk(u,2.54,st.pt(161),.73,104)
    if u>2.89:wipe(uat(u,2.95,3.71),18,W)

def tribunal(b):
    u=b-157.84
    t=uat(u,0,3.37)
    f=.54+.68*S(t,.25,1.06)
    p=(607+43*t,384-43*t)
    planview((42,117),-24+181*t,f,p,.18)
    with at(*p,f,127*t):
        crater((0,0),315,.83,619)
        with at(-15,-7,.71):
            rings(0,0,553,.83*u,11,610,K)
        d=Actor(1,0,32,between(u,0,2.36,DOWN,KNEEL),1,1,22+51*t,True,turn=0,gear=('open','claw'),broken=1,level=3,wind=(-301,252))
        d.draw()
    for j in range(6):
        a=j*tau/6+.36+2.4*t
        x,y=pol(*p,263+66*sin(3.6*t),a)
        page3((x,y),.64+.46*t,j,u*2.97+j*.45,degrees(a)+92)
    leaves(v.t,85,-79,684)
    v.center=p;v.blur=.035+.069*S(u,2.51,3.46)
    jerk(u,.37,p,.73,18)
def summoner(b):
    u=b-161.11
    f=S(u,.41,2.17)
    st=gallery(-67,1.49-.65*f,617,287,1.39,19-23*f)
    a=st.guy(0,-145,brace(key(u,(0,SIT),(.66,WAIT),(1.69,ARMED),(2.81,UP)),153),level=3,turn=1,wind=(-361,-154),gear=('open','open'),arms=(1.22,1.22),rage=.86,blink=1-S(u,.51,1.12),flash=1-S(u,.32,1.08))
    p=a.wrist(1)
    q=a.wrist(0)
    for i in range(6):
        theta=i*tau/6+u
        n=74+153*f
        pt=pol(*L(q,p,.56),n,theta)
        pt=shift(pt,148*f,-304*S(u,1.73,2.88))
        page3(pt,.31+.26*f,i,.76*u+i*.54,degrees(theta))
    if u>.57:swing(a.ribs(),299,-122,267,uat(u,.62,2.34),34,.8,-38)
    a.draw()
    leaves(v.t,53,-326)
    jerk(u,1.63,q,.9,-85)
    if u>1.67:
        bleed(p,u-1.64,.97,-77,K,414)
        v.center=q;v.blur+=.073*S(u,2.35,2.87)
def falling_prints(b):
    u=b-164.06
    t=uat(u,0,3.98)
    z=1.77-1.34*punch(t/.91)
    skyfield(.27*u,.4,22-37*t)
    v.sun=(643,282,218)
    x,y=604,325
    # The summons grow into pillars. Only the near leaves rotate across him.
    floor_shadow(640,565,z,174,28,.78)
    E(634,565,678,34,K)
    rings(x,y,293-169*t,u,9,378,W)
    a=Actor(1,x,565+114*max(z-1,0),between(t,.1,.86,KNEEL,BLOCK),z,-1,13*t,False,turn=1,gear=('guard','claw'),level=3,wind=(-277,-82),broken=1,shout=t,anger=1)
    for j in range(6):
        u1=u-.26*j
        dx=(-1 if j%2 else 1)*(201+149*(j//2))
        yp=574-1540*(1-S(u1,.36,1.83))
        with at(650+dx,yp,.45+.22*(j//2),-dx/31):
            column(j)
        if u1>1.77:chips((650+dx,553),u1-1.83,.61,99+j,21)
        jerk(u1,1.83,(650+dx,553),.41,86,.39)
    a.draw()
    leaves(v.t,67,-206,636)
    g=rnd(451)
    for i in range(25):
        y=(-g.uniform(0,810)+1200*u)%930-110
        x=g.choice((-1,1))*g.uniform(175,710)+634
        blade((x,y),(x+12,y-421),g.uniform(1,8),W)
    if u>2.86:
        z=.74+8.51*S(u,2.87,4.27)
        p=(104+518*S(u,2.76,3.78),735-381*S(u,2.81,3.67))
        page3(p,z,0,(1-S(u,2.9,3.74))*2.33,-34+45*S(u,2.85,3.86))
        v.center=p;v.blur=.071*S(u,3.46,4)
def petition(b):
    if b<147.63:hush_again(b)
    elif b<149.72:chainstop(b)
    elif b<152.57:hauled(b)
    elif b<154.41:by_neck(b)
    elif b<157.84:shelf(b)
    elif b<161.11:tribunal(b)
    elif b<164.06:summoner(b)
    else:falling_prints(b)

