"""Square signet in the local plane of the page. No front view in overhead shots."""
from ink import *
from regalia import lion,rosette,grasp,ASH,COAL,mark

@recorded
def shoulder():
    """Square top plate and the raised plinth; coordinates measured on the page."""
    rect(-76,-76,76,76,COAL,K,3)
    rect(-70,-70,70,70,H,K,2)
    rect(-65,-65,65,65,D,K,1.8)
    for i in range(4):
        with at(0,0,1,90*i):
            for j in range(5):
                with at(j*23-59,-63,.93):
                    I("M0 15 L0 0 21 0 21 15 6 15 6 6 14 6 14 10",2.23,H)
            blade((-72,-73),(62,-74),3.13,W)
            blade((69,-72),(72,-29),1.66,G)
            seg(65,-66,73,-73,K,2.1)
    rect(-46,-46,46,46,K,G,1.35)
    rect(-40,-41,39,40,M,K,2.2)

@recorded
def sleeper():
    """Top of the paired lion knob with its central hole and coiled flanks."""
    for m in (-1,1):
        with at(0,0,m,0,1):
            P("M-1 -31 L13 -36 32 -34 39 -27 36 -19 41 -11 34 5 38 14 31 23 34 29 25 36 8 27 -4 29Z",COAL,K,2.6)
            F("M10 -29 L26 -32 33 -27 18 -24 26 -21 18 -13 32 -11 30 -18 36 -15 31 -1 22 -2 16 5 27 6 31 16 21 23 13 21 20 17 15 13 11 17 4 9Z",G)
            I("M32 -20 Q19 -18 30 -8 M9 1 Q33 7 23 11 Q12 6 16 16 M8 22 L14 23 19 31 29 31",2,K)
            blade((29,-14),(20,-6),2.41,W)
            E(21,11,3,3,W,K,1.84)
            qink((11,-20),(7,-10),(13,-4),2.9)
    P("M-11 -32 L1 -36 12 -31 9 12 0 22 -9 12Z",D,K,2)
    E(0,-15,7,13,K,H,1.88)
    seg(-3,-12,-3,-19,G,1.2)

@recorded
def reverse():
    # The cut face is only visible from below the plane. The corners register with the top.
    rect(-76,-76,76,76,K,K,3)
    rect(-72,-72,72,72,K,H,2.08)
    with at(0,0,-.95,0,.95):mark(0,0,1,0,0,W)

@recorded
def edge(cracked):
    rect(-76,-56,76,0,H,K,3)
    rect(-75,-49,75,-7,K)
    for j in range(8):
        with at(-72+j*18,-44):
            I("M0 31 L0 0 16 0 16 31 6 31 6 8 11 8 11 21",2.13,H)
    poly([(-21,-27),(0,-47),(20,-28),(0,-8)],K,W,1.64)
    with at(0,-28,.32):rosette()
    for j in range(4):
        blade((-74,-53+j),(26,-52+j),1.6,W)
    if cracked:
        I("M32 -56 L28 -43 36 -35 26 -21 32 -15 21 0 M32 -34 L14 -31 7 -24",3.75,W)
        I("M32 -56 L28 -43 36 -35 26 -21 32 -15 21 0 M32 -34 L14 -31 7 -24",1.65,K)

@recorded
def palm():
    # Foreshortened fingers fold into the far rim of the stone. Wrist exits to screen right.
    E(0,0,51,49,ASH,K,3.32)
    E(0,0,47,44,H,K,1.28)
    P("M58 -27 L40 -26 18 -39 -21 -38 -40 -24 -46 -5 -37 25 1 29 19 25 39 24 58 20Z",K,H,2.08)
    F("M-38 -20 L-17 -33 4 -33 -10 -27 5 -27 14 -18 32 -13 12 -14 -4 -20 -31 -11Z M-14 -8 L20 -9 34 -5 4 -6 -9 -4Z",M)
    for j in range(4):
        with at(-26+16*j,13-4*cos(j),1,3*j-8):
            P("M-11 -6 L-6 -17 5 -13 7 -8 8 19 1 28 -8 25 -10 10Z",D,K,2.66)
            F("M-10 -5 L-5 -13 5 -12 4 -7 -5 -7 -6 9 -9 15Z",M)
            I("M-8 9 L-3 6 5 5 M-6 18 L-6 22 -3 24",1.25,G)
            blade((-7,-9),(1,-11),1.69,W)
    P("M35 -25 L18 -43 -4 -48 -22 -40 -15 -32 1 -35 12 -25 10 -18Z",D,K,2.06)
    blade((-17,-40),(5,-44),3.22,G)

def block(elevation=12,yaw=10,cracked=False,held=False):
    """Bottom centre at the origin. 0 = edge on, +90 = exact plan, -90 = worm's eye."""
    a,b=radians(elevation),radians(yaw)
    sa,ca=sin(a),cos(a)
    cf,sf=cos(b),sin(b)
    def p(x,y,h):
        return (cf*x-sf*y,sa*(sf*x+cf*y)-h*ca)
    def surface():
        with at(0,-56*ca if sa>0 else 0,1,0,sa):
            with at(0,0,1,yaw):
                if sa<0:reverse()
                else:
                    shoulder()
                    if cracked:
                        I("M33 76 L26 48 33 39 16 4 18 -23 1 -41 -9 -76 M16 4 L-32 -2 -43 8 -76 4",4.4,W)
                        I("M33 76 L26 48 33 39 16 4 18 -23 1 -41 -9 -76 M16 4 L-32 -2 -43 8 -76 4",2.12,K)
    if sa>0:surface()
    def knob():
        if elevation>48:
            with at(0,-98*ca,1,yaw):sleeper()
        else:
            with at(0,-56*ca,1,0,max(.44,ca)):lion()
        if held:
            if elevation>48:
                with at(0,-95*ca):palm()
            else:
                with at(0,-8*ca,1,0,ca*.88+.04):grasp()
    if sa<0:knob()
    if ca>.035:
        for m in (-1,1):
            if m*sf<.009:continue
            src=[(-76,-56),(76,-56),(76,0),(-76,0)]
            pts=[p(76*m,y,h) for y,h in ((76,56),(-76,56),(-76,0),(76,0))]
            with project(pts,src):
                edge(False)
                rect(-76,-56,76,0,alpha(K,.39))
        pts=[p(x,76,h) for x,h in ((-76,56),(76,56),(76,0),(-76,0))]
        with project(pts,[(-76,-56),(76,-56),(76,0),(-76,0)]):edge(cracked)
    if sa<-.014:surface()
    if sa>=0:knob()
