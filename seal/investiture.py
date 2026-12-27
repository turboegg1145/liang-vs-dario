"""The same petition before and after the final impression. Gate coordinates in pixels."""
from arena import *
from regalia import fish
from signet import block

# Index of the fifth impact and of the last completed halo. Clock shared with foley.
from beats import FIFTH

@recorded
def intaglio():
    """White seal script cut into the black ground. One character, 聖."""
    g=rnd(393)
    with at(0,0,1,-1.7):
        P("M-84 -71 L-79 -84 51 -85 71 -81 78 -83 86 -76 83 17 86 23 83 73 77 83 -38 84 -44 81 -72 83 -83 74 -84 -42 -81 -48Z",K,K,3.32)
        I("M-77 -62 L-75 -76 -54 -77 62 -77 77 -72 75 61 70 76 -59 76 -75 73 -77 29 -75 -41",2.82,W)
        # The ear and mouth share the top field.
        F("M-68 -67 L1 -68 -2 -58 -6 -57 -6 -17 -2 -19 -1 -12 -6 -8 -7 1 -18 1 -18 -7 -67 -3 -68 -12 -60 -13 -60 -57 -68 -58Z",W)
        F("M-48 -58 L-17 -59 -17 -49 -48 -48Z M-48 -41 L-17 -42 -17 -33 -48 -31Z M-48 -24 L-17 -25 -17 -16 -48 -14Z")
        F("M7 -64 L67 -65 65 -7 52 -7 52 -10 19 -9 18 -5 7 -4Z",W)
        F("M19 -54 L54 -55 53 -21 19 -20Z")
        # The lower 壬 has a chipped rising crossbar and a heavy base.
        F("M-52 9 L-8 6 28 2 51 -2 61 9 9 15 9 28 57 26 59 37 9 39 9 55 65 53 67 65 -67 66 -66 56 -5 55 -5 39 -54 41 -54 30 -5 28 -5 17 -45 19Z",W)
        for s in [-1,1]:
            for a in (0,90):
                with at(0,0,s,a,1):
                    for k in range(12):
                        x=g.uniform(-86,71)
                        blade((x,-83+g.uniform(-3,1)),(x+g.uniform(4,19),-86),g.uniform(.6,4.6),K)
                    for k in range(4):
                        x=g.uniform(-78,68)
                        blade((x,-88),(x+g.uniform(-3,5),-81+g.uniform(-4,6)),g.uniform(1.4,4.7),W)
        for j in range(86):
            x,y=g.uniform(-83,83),g.uniform(-83,83)
            inkdot(x,y,g.uniform(.19,1.18),W if j%3 else K)
        for j in range(53):
            x,y=g.uniform(-85,85),g.choice([-1,1])*g.uniform(84,105)
            inkdot(x,y,g.uniform(.29,1.87),K)

@recorded
def edict():
    """The four small prints surround an unused fifth space, tied to the whale crest."""
    g=rnd(2104)
    rect(-871,-587,901,632,D)
    for j in range(21):
        y=j*49-532
        cut((-874,y),(850,y),g.uniform(2,6),g,COAL)
        for k in range(10):
            x=g.uniform(-773,699)
            blade((x,y-22),(x+g.uniform(24,248),y-31),g.uniform(.39,2.3),M)
    sheet="M-294 -147 Q-134 -151 -38 -147 L208 -145 257 -152 295 -146 297 137 265 149 60 147 -9 150 -13 144 -263 151 -297 144Z"
    P(sheet,BONE,K,4)
    with clip(sheet):
        rect(-301,-153,301,-125,G)
        rect(-301,125,301,154,G)
        for m in (-1,1):
            with at(0,0,1,0,m):
                seg(-297,136,299,135,K,5)
                seg(-297,123,299,122,COAL,2)
                for j in range(-21,22):
                    a=j*14
                    blade((a-3,123),(a+6,134),2.1,D)
                    blade((a-7,123),(a+1,134),.85,D)
        for j in range(172):
            x=g.uniform(-320,280);y=g.uniform(-136,137)
            blade((x,y),(x+g.uniform(13,48),y-3.4),g.uniform(.25,1.6),alpha(G,.44))
        for j in [-1,1]:
            for m in [-1,1]:
                x,y=j*181,m*59
                with at(x,y,.76,3*j+2*m):
                    mark(0,0,1,1,.42)
            with at(243*j,-7,.48,-77*j):
                fish()
            with at(j*88,0,j,0,1):
                for m in [-1,1]:
                    with at(0,90*m,1,0,m):
                        I("M-19 0 L3 -1 2 -24 M-11 5 L7 5 8 -14",2.83,D)
    for m in (-1,1):
        with at(m*296,0,m,0,1):
            P("M-14 -164 L16 -168 23 -160 23 151 12 164 -14 160Z",K,K,3.45)
            rect(-9,-140,11,143,ASH,K,2.33)
            seg(-3,-138,-4,140,W,4.35)
            for a in [-1,1]:
                with at(0,148*a,1,0,a):
                    rect(-13,-13,15,8,D,G,2.8)
                    rect(-9,10,13,23,G,K,3.4)

def blank(f):
    # Dario's four memories are now four physical impressions. The last stays empty.
    u=sat((f-3227)/14)
    v.mode=2;v.dark=.14
    x=642-71*S(u,.08,.9);y=358
    z=2.03-.39*S(u,0,.91)
    with at(x,y,z,-12+5*u,z*.94):
        edict()
        pull=S(u,.26,.94)
        with at(19+308*pull,-18-125*pull,1.12+.14*pull,5+32*pull):
            for k in range(4):
                shade=alpha(K,.113+.02*k)
                rect(-82-3*k,-72-3*k,81+3*k,79+3*k,shade)
            # The casting arm withdraws with the shadow of the handle.
            poly([(35,-27),(266,-356),(421,-348),(83,56)],alpha(K,.45),None)
        if u<.95:
            with at(79+342*pull,-86-145*pull,1.18+.22*pull,8+17*pull):
                block(90,-6+3*pull,True,True)
                with cone((277,-181),(39,-12),1.73,1.24):gauntlet(1)
    v.center=(x,y);v.blur=.028*B(u,.23,.8);v.drag=(18*B(u,.44,.87),-6)
    v.etch=1.05

def impression(f):
    """The off-axis desk shot cuts to the same paper in plan. It buckles under the seal."""
    u=sat((f-(FIFTH+17))/13)
    v.mode=2
    v.dark=.14;v.etch=1.21
    z=1.7+.62*S(u,.38,.98)
    with at(642-7*u,351+5*u,z,-7+6*S(u,.04,1),z*.957):
        edict()
        # The star-shaped signet has left a different print. Ink leaks from its border.
        with at(0,1,.92):
            intaglio()
        g=rnd(586)
        for n in range(25):
            x=g.uniform(-81,81)
            y=g.uniform(71,88)
            m=g.choice([1,-1])
            if n%3:
                blade((x,y*m),(x+g.uniform(-8,8),m*(y+g.uniform(6,29)*u)),g.uniform(1.1,4.5))
            else:
                blade((y*m,x),(m*(y+28*u),x+2),1.44)
        # The old fracture through the lion opens. Each half carries half of the first mark.
        # A released piece slides almost freely until it clears the frame.
        lift=uat(u,-.009,.67)
        if lift<1:
            for m in (-1,1):
                # The fracture intersects the front edge at x=33 on the top and side views.
                xx=558*m*lift
                yy=m*111*lift-13*B(u,0,.3)
                with at(xx,yy,1.1+.11*lift,m*54*lift):
                    edge=146*m
                    with clip(f"M-9 -122 L-9 -76 1 -41 18 -23 16 4 33 39 26 48 33 76 32 129 {edge} 129 {edge} -122Z"):
                        block(90,0,True,False)
            chips((19,41),u,.53,33,13)
    v.center=(640,355)
    v.fury=.24
    if u>.81:
        racing(v.center,63,K,1.16,.8,keyfr=611)
        v.blur=.038*S(u,.85,1)
