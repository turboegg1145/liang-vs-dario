"""The seventh signatory arrives in person."""
from arena import *
from writ import page3,device,column,gallery
from bench import signs,victim
from iconostasis import aureole
def rain(x,y,z,u,side=1):
    for i in range(7):
        th=1.7*u+.85*i
        r=352*z+71*cos(3*u+i)
        pt=(x+r*cos(th),y+r*sin(th)*.68)
        if sin(th)*side<0:continue
        page3(pt,z*(.41+.09*sin(th)),i,th*1.47,degrees(th)+47)
def seventh(b):
    u=b-192
    if u<-.025:
        wipe(.5)
        return
    if u<1.58:
        t=uat(u,0,1.58)
        skyfield(.42,.37,-26*t)
        v.sun=(931,225,134)
        p=(487+121*t,291-65*t)
        aureole(*p,301+141*t)
        rain(*p,1.18,u,-1)
        z=2.7-.88*punch(t)
        bust(0,*p,z,12-11*t,1,3,look=7,anger=1,lid=.23,smirk=.43,shine=1-S(t,.08,.48),beast=1,wind=(-217,53),clothes=1)
        e=S(t,.46,1.04)
        palm=(314+627*e,690-329*e)
        limb(((-171,714),(-126+342*e,781+39*e),palm),0,4.31,1,'front',(1.26,1.1,1.31+.48*e),1,-29+41*e)
        if t>.34:
            with at(*shift(p,-151,93),.7,166):tears(0,0,241,3,53,316,W,.78)
            v.drag=(27*e,-6)
            v.blur=.092*e
        v.etch+=.34;v.fury=.51
    elif u<3.63:
        t=u-1.58
        signs((630,338),1,-23+29*t,.31)
        p=(693,331)
        s=.94+.46*B(t,0,2.21)
        q=between(t,.01,1.1,AXE,STRETCH)
        a=Actor(0,472-36*t,596-94*t,q,s,1,-9,True,level=3,stage=1,turn=2,gear=('claw','fist'),arms=(1,(1,1.32,1.52)),wind=(-313,121),shout=1)
        d=victim(between(t,.71,1.6,BLOCK,ROCK),941+176*S(t,1.22,2.36),381-144*S(t,1.26,2.18),s*.88,-17+29*t,shout=.9)
        if t<1.46:
            a.lock(1,L(a.wrist(),shift(d.ribs(),-103,9),S(t,.16,1.01)),1)
        rain(*p,.93,t,-1)
        d.draw();a.draw()
        rain(*p,1.38,t,1)
        hit0=1.01
        pt=d.ribs()
        buckle(pt,t-hit0,1.54,-16,496,1.39)
        if t>hit0:bleed(pt,t-hit0,1.51,159,W,483)
        if 1.011<t<1.163:flarepaint(pt,-15,28)
        v.center=pt
        v.blur+=.101*S(t,1.53,2.06)
    elif u<5.67:
        t=u-3.63
        # A complete bare arm plunging through the punched hole in the ledger.
        abstract((678,332),597,False,1.19,167)
        k=S(t,0,1.69)
        p=(784-48*k,326+62*sin(3*t))
        with at(*p,1,-41+41*k):
            x,y=-614,-378
            rect(x,y,568,356,H,K,3)
            for i in range(8):
                for j in [-1,1]:
                    yy=j*(184+i*19)
                    blade((-576,yy),(547,yy+21),3.54,K)
            ring(0,0,251,251,M,9)
            rent((0,0),853,106,29,aspect=.9)
            g=rnd(136)
            for j in range(19):
                a=j*tau/19
                r=g.uniform(112,241)
                p0=pol(0,0,r,a)
                p1=pol(0,0,r+g.uniform(121,437),a+.09)
                p2=pol(0,0,r+38,a+.25)
                poly([p0,p1,p2,(0,0)],K,None)
        with at(*p,1,-30+41*k):
            limb(((-1426,-284),(-693,-107),(-298+243*k,61-46*k)),0,4.17,1,'front',(1.04,1.42,1.43+.74*k),-1,9-21*k)
            tendon(-327,-9,2.62,14)
        bleed(p,t+.14,1.68,2,K,244)
        swing(p,463,291,631,uat(t,-.29,2.22),43,.87,9,384)
        v.center=p;v.blur=.03+.11*k
        v.fury=.83
        if t>1.44:wipe(uat(t,1.44,2.24),25,K,427)
    else:
        t=u-5.67
        v.mode=3
        p=(665-78*t,399-34*t)
        # The six pillars fracture from bottom to top.
        with at(*p,.81,11+17*t):
            for j in range(6):
                with at(0,0,1,60*j-17):
                    with at(0,-382+217*B(t,.02,1.34)-135*S(t,.84,2.17),1,13*t):
                        column(j)
                    blade((0,-105),(-39,-615),17,W)
        k=S(t,.0,1.01)
        a=victim(between(t,0,2.19,ROCK,FLUNG),*p,1.49-.88*k,68-207*t,turn=0,wind=(242,-72),gear=('claw','open'))
        a.draw()
        if t<1.58:
            rain(*p,1.6-k,t)
            rings(*p,314*k,t,8,748,H)
        buckle(p,t-.67,1.47,143,11,1.21,1)
        if t>.72:
            shower(p,(t-.68)*.42,1.37,76,1.96,472,156,190,493,3)
            for j in [-1,1]:bleed(p,t-.68,1.63,21+91*j,W,740+j,78)
            v.negative+=.97*S(t,1.86,2.36)
        v.fury=.73

