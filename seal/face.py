"""Original pen studies. Eyes at y=0, crown at -142, chin at 118.
Front, three-quarter and profile are separate drawings. +x is the opponent.
"""
from ink import *
from feral import tendon
ASH='858891'
COAL='393942'
MILK='eeeef0'
LIGHT='d5d5d4'
def band(pts,width,k=K,thick=1):
    brush(pts,width,k)
    if thick:brush([shift(p,-1,2.2) for p in pts[1:]],.85,k)

@recorded
def ear(d=False):
    P("M9 -11 C0 -29 -17 -34 -22 -16 Q-27 -4 -18 11 L-9 31 Q2 45 14 25 L16 1Z",MILK,K,2.4)
    F("M8 -11 Q-9 -33 -18 -13 L-18 1 -15 -4 -9 16 -3 20 -4 26 4 27 11 17 3 14 11 5Z",G)
    F("M-18 -7 Q-9 -24 2 -13 L8 -1 -1 -7 0 -1 -6 8 -1 14 -5 15 -12 4 -9 -5 -6 -10 -12 -10Z")
    I("M-16 3 L-10 13 -6 15 M1 7 Q5 14 9 6 M-9 24 L-5 27 0 28",1.4)
    hatch(-8,16,5,8,2.3,3)
    if d:E(-2,27,2.8,3.8,H,K,1.2)

@recorded
def straight(side=0):
    P("M-91 11 L-101 -29 -99 -37 -105 -30 -102 -58 -96 -76 -105 -70 -91 -91 -96 -89 Q-77 -125 -49 -127 L-62 -131 -36 -133 -18 -143 -22 -138 5 -147 0 -142 Q25 -145 44 -133 L60 -132 53 -127 Q82 -116 98 -75 L93 -78 103 -47 98 -23 95 -33 88 -6 80 -1 77 -31 59 -62 55 -79 28 -59 30 -73 11 -41 10 -64 -6 -46 -2 -70 -20 -51 -20 -64 -37 -37 -34 -62 -59 -36 -52 -54 -65 -49 -78 -14 -77 -28 -85 -15 -85 13Z",K,K,2)
    F("M-94 -40 Q-93 -91 -49 -116 L-67 -90 -51 -103 -75 -69 -70 -70Z M-43 -80 Q-37 -117 -9 -131 L-23 -110 -15 -113 -33 -81 -28 -99Z M19 -134 L36 -129 28 -128 49 -104 36 -111 44 -92Z M69 -110 Q93 -85 95 -43 L85 -67 88 -54 73 -86Z",D)
    g=rnd(881)
    with clip("M-102 -16 L-104 -94 -68 -134 2 -144 54 -134 91 -103 94 -27 65 -49 37 -78 5 -62 -37 -46 -51 -54Z"):
        for j in range(46):
            x=g.uniform(-90,89)
            p=(x*.49+15,-147+g.uniform(-21,65));e=(x,-62+g.uniform(-36,34))
            qink(p,((x+p[0])*.51-16+(.4*x),mix(p[1],e[1],.27)),e,g.uniform(.5,2.1),g.choice([COAL,D,D,M,D]))
    for i in (-1,1):
        with at(0,0,i,0,1):
            qink((49,-124),(94,-101),(97,-29),2.73,W if i<0 else M)
            blade((89,-76),(100,-40),1.49,H)
            qink((88,-90),(109,-70),(104,-24),1.53)
    for x,y,a in [(-72,-93,-41),(-24,-107,-47),(22,-112,60),(63,-96,55),(-91,-50,-77)]:
        with at(x,y,.85,a):
            blade((-6,2),(12,0),2.14,G)
            blade((-10,6),(4,2),1.12,M)
    I("M-108 -46 Q-102 -103 -67 -115 M-85 -112 Q-55 -136 -29 -130 M-35 -132 Q-8 -150 21 -145 M88 -75 Q84 -52 72 -48 M7 -63 Q1 -42 -15 -35 M51 -85 L43 -63",1.17)
    blade((-15,-70),(-28,-29),2.3)
    qink((35,-85),(34,-57),(18,-46),2.57)
    qink((-32,-69),(-47,-38),(-64,-29),2.4)

@recorded
def coils(side=0):
    # Curly roof. Loose white cut marks resume after the deep black locks.
    hull="M-89 7 L-100 -40 -99 -72 -79 -98 -53 -118 -17 -117 5 -126 40 -120 65 -106 92 -83 98 -41 88 9 76 -36 65 -70 45 -86 13 -81 -8 -88 -31 -86 -46 -93 -63 -75 -78 -44 -80 -2Z"
    P(hull,K,K,3.1)
    g=rnd(781)
    for i in range(49):
        u=i/48*pi
        x=-91*cos(u)+g.uniform(-7,6);y=-36-(69+g.uniform(-15,23))*sin(u)
        r=g.uniform(9,19)
        a=g.uniform(-2.7,2.2)
        pts=[pol(x,y,r*(.91+g.uniform(-.12,.12)),a+j*tau/9) for j in range(9)]
        organic(pts,K,K,1.5)
        with at(x,y,r/16,28*i+12):
            F("M-14 5 Q-18 -15 1 -15 Q15 -14 14 -3 Q6 -16 0 -8 L4 -6 Q-8 -9 -14 5",D if i%2 else COAL)
            F("M-10 -4 C-10 -13 7 -12 6 -3 Q1 -10 -10 -4 M7 -12 Q20 -4 9 7 Q16 -2 7 -12",M if i%3 else G)
            if (i+side)%3:
                qink((5,15),(18,13),(18,-9),1.34,M if i%2 else W)
            if i%2:feather([(-6,15),(-19,11),(-15,-8),(-2,-18),(13,-14)],1.66)
    I("M-45 -91 Q-50 -78 -33 -79 M-42 -86 Q-37 -68 -23 -83 M4 -95 Q30 -65 32 -91 M-100 -58 Q-119 -79 -89 -84 M55 -117 Q73 -155 89 -124 M27 -126 Q18 -147 3 -128 M-33 -111 Q-49 -144 -67 -112",1.75)
    for x,y,a in [(-48,-121,-34),(-23,-125,-14),(42,-118,55),(61,-104,-31),(-92,-49,71)]:
        with at(x,y,1,a):
            qink((-5,11),(-10,-9),(17,-5),2,H)
            qink((-8,12),(-14,-13),(8,-6),1.)

def eye(x,y,side=1,s=1,look=0,lid=0,anger=.5,d=False,white=False,frenzy=0):
    # Local positive X points from temple to nose
    with at(x,y,s*side,0,s):
        a=anger
        F("M-32 -11 L-26 -24 -16 -20 5 -14 26 -19 28 -10 18 -2 0 2 -23 -2Z",ASH if a>.5 else G)
        p=[(-32,-21-8*a),(-24,-24-6*a),(-14,-24-4*a),(2,-22+8*a),(16,-22+13*a),(28,-19+14*a)]
        band(p,(8.6 if not d else 6.2)+a*2)
        if not d:blade((-22,-27-6*a),(21,-16+11*a),2.82)
        for j in range(3):
            blade((17+j*2,-21+11*a+j*3),(28+j,-22+18*a+j*2),1.9)
        k=1-sat(lid)
        up=-(7.6+5*frenzy)*k+1.5+1.35*a
        down=6.8*k+1+frenzy*4
        p=[(-22,-2-3*a),(-13,up-1),(-3,up-.94),(10,up+1.7),(21,3+1.7*a),(11,down),(-2,down+1.4),(-13,down-2)]
        if k>.11:
            z=organic(p,W,K,1.52,.57)
            with clip(z):
                u=look*side
                r=(6.53 if d else 5.89)-2.62*frenzy
                E(u,.5,r+1,r+1,COAL,K,1.25)
                E(u,0,r*.75,r,K)
                E(u-1.5,-1.7,1.32,1.17,W)
                if white:rect(-25,-22,27,21,W)
        band(p[:5],4.02)
        blade((-12,up),(-27,-8-a*2),2.96)
        qink((-21,4),(-13,11+frenzy*6),(8,10+frenzy*4),1.41)
        brush([(-25,1),(-18,6),(-3,9),(14,14)],1.69)
        if a>.4 or d:
            qink((-29,6),(-19,15),(-5,15),1.57)
            hatch(9,9,-4.3,5,2.16,5,K,1)
            blade((14,-10),(27,-12),1.56)
        if frenzy>.4:
            nib(-20,9,40,15,1.66,7,2.18)
            I("M-6 -14 L7 -13 18 -8 M-22 16 L-20 22 7 28",1.2)

def lens(x,y,side=1,s=1,d=False,shine=0,fracture=0):
    with at(x,y,s*side,0,s):
        p=("M-34 -13 C-31 -24 15 -23 28 -15 Q34 -7 27 9 C21 29 -5 30 -21 22 Q-32 16 -34 -13Z" if d else
           "M-36 -10 Q-32 -16 2 -14 L28 -10 Q31 -7 27 7 L23 13 Q3 17 -19 15 Q-33 14 -36 -10Z")
        with clip(p):
            if shine:
                rect(-42,-25,41,32,alpha(W,.74*shine))
                poly([(-25,32),(-3,-30),(11,-26),(-15,32)],alpha(W,shine),None)
            F("M-34 -17 L-17 -26 -31 22 -36 12Z",alpha(W,.35))
            if fracture:
                I("M12 27 L2 15 4 9 -3 4 -6 -2 -17 -6 -22 -14 M4 9 L22 0 28 -8 M4 9 L-9 13 -26 23 M-3 4 L7 -6 6 -11 16 -21",2.87,W)
                I("M12 27 L2 15 4 9 -3 4 -6 -2 -17 -6 -22 -14 M4 9 L22 0 28 -8 M4 9 L-9 13 -26 23 M-3 4 L7 -6 6 -11 16 -21",1.28)
        I(p,4.44 if d else 1.84)
        if d:
            F("M-39 -19 Q-8 -25 13 -19 L12 -17 Q-30 -18 -31 -8 L-35 -4 -40 -9Z")
            qink((-31,-16),(-23,-21),(11,-19),1.17,H)
            E(-36,-14,1.22,1.22,W)
        else:blade((-37,-10),(17,-14),2.11)
        qink((-25,12),(-14,18),(17,12),1.13,alpha(W,.66))

def mouth(x,y,w=1,smirk=0,shout=0,d=False,clench=0):
    with at(x,y,w,0,1):
        a=smirk
        o=shout
        p=[(-34,-1-6*a),(-20,-1-1*a),(-6,-2.9),(1,-1.72),(9,-2.3),(23,-1-4*a),(32,-1-8*a)]
        if o>.012:
            r=p+[(28,6+12*o),(17,9+20*o),(-2,10+24*o),(-17,8+19*o),(-28,5+10*o)]
            z=organic(r,K,K,2.4,.57)
            with clip(z):
                organic([(-33,-4),(-25,-7),(1,-6),(31,-8),(30,0),(17,4+3*o),(0,4+4*o),(-18,5+o),(-26,4-3*a)],W,K,1.09)
                yy=(9+o*22) if not clench else (4+3*o)
                organic([(-30,yy+3),(-14,yy+1),(12,yy-.5),(32,yy-5),(21,yy+19),(-27,yy+12)],W,K,1.3)
                if not clench:F("M-21 29 Q-7 17 7 23 L20 19 19 32 2 39 -21 36Z",M)
                for j in range(-3,4):
                    blade((8*j,4+o*3),(j*8-.62,2.8),.8)
        else:
            poly(p+[(13,2),(0,1),(-9,1),(-25,1)],COAL,None)
            band(p,2.3)
        qink((-19,6+23*o),(-5,13+27*o),(20,6+19*o),2.01)
        F("M-17 16 L-4 12 14 11 23 9 9 17 -5 18Z",G) if o<.1 else None
        blade((23,-4*a),(37,-3-9*a),3.65)
        I("M-33 -4 L-36 1 -33 6 M33 -5 L35 -1 33 5",1.48)
        if d:
            nib(-19,10+22*o,47,7,1.04,8,3.44,COAL)


def face(d=0,turn=0,level=2,look=0,anger=.65,lid=0,smirk=0,shout=0,shine=0,broken=0,beast=0,bite=0):
    if turn<0:
        with at(0,0,-1,0,1):
            face(d,-turn,level,-look,anger,lid,smirk,shout,shine,broken,beast,bite)
        return
    if d:
        from dario import draw
        draw(turn,look,anger,lid,smirk,shout,shine,broken,beast,bite)
        return
    if turn>=2:
        profile(d,level,look,anger,lid,smirk,shout,shine,broken,beast,bite)
        return
    j=(.77 if d else level/4)
    q=turn; m=26*q; stretch=shout*16
    jaw=(64 if d else 57+19*j)+beast*6
    chin=(23 if d else 16+16*j)
    bottom=(115 if d else 110+6*j)+stretch
    p=[(-86,-34),(-76,-75),(-48,-109),(-7,-120),(42,-109),(75,-78),(89,-36),
       (88,0),(83,21),(87,36),(jaw+6,53),(jaw+3,66),(jaw,80+stretch*.5),
       (chin+m*.69+9,bottom-8),(m*.81+chin,bottom),(m*.93+2,bottom+2),(m*.88-chin,bottom-1),
       (-jaw-4+10*q,81+stretch*.5),(-jaw-5+3*q,56),(-87,28),(-84,6)]
    if d:
        p[8:13]=[(86,21),(84,38),(81,53),(76,67),(65,84+stretch*.5)]
        p[-4:-1]=[(-65+9*q,83+stretch*.5),(-79+5*q,57),(-87,28)]
    elif j<.5:
        p[9]=(80,34);p[10]=(71,52);p[-3]=(-73,55)
    with at(82,0,-.92+.56*q,0,1):ear(d)
    hull=organic(p,W,K,2.78,.81 if d else .38)
    with clip(hull):
        F("M-78 52 L-108 -31 -83 -92 -63 -111 -2 -121 70 -105 94 -56 57 -76 23 -71 38 -64 -18 -73 -46 -45 -43 -32 -66 -3 -67 27Z",LIGHT)
        # angular cheek plate and jaw cast
        p1=49+m*.5
        poly([(-89,-35),(-65,-51),(-59,-26),(-72,-3),(-57,17),(-p1+1.37*m,32),(-p1+6+1.34*m,47),(-51+m,58),(-40+m,90+stretch),(-22+m,99+stretch*.86),(m+9,bottom-9),(40+m*.65,bottom-21),(81,47),(93,53),(98,141),(-108,141)],G,None)
        poly([(-86,9),(-69,33),(-56,32),(-36+m,45),(-55+.4*m,64),(-45+.5*m,81),(-69,62)],ASH if level>1 or d else G,None)
        poly([(-88,24),(-76,40),(-61,44),(-70,45),(-60,65),(-64,76),(-44,bottom-17),(-53,108),(m,bottom),(60,bottom-16),(84,88),(22,150),(-95,106)],D,None)
        if not d:
            poly([(82,19),(69,30),(52+m*.6,41),(45+m*.72,59),(62+m*.3,48),(60+m*.31,78),(79,65)],G,None)
            for s in (-1,1):
                with at(48*s+m*(.8-.15*s),36,s*(1-.28*s*q),0,1):
                    if j>.36:
                        I("M24 -12 L16 -6 10 -6 -4 4 -8 16 M12 1 L5 9 0 21 4 32 1 41 M13 33 L17 30 20 24",1.41)
                        blade((-8,4),(13,-7),4+beast*5)
                        blade((22,29),(9,47),1.74)
                        nib(2,9,-37,14,1.32,5,2.18,COAL)
                    else:blade((6,0),(-5,16),1.38)
        else:
            for s in (-1,1):
                with at(24*s+m,42,s*(1-.35*s*q),0,1):
                    F("M-5 -2 L0 -7 8 -3 21 11 16 27 11 16Z",G)
                    qink((-3,-6),(20,1),(18,25),2.71)
                    I("M19 14 L21 19 20 26",1.21)
            nib(-61,64,45,23,1.38,9,2.9,COAL)
        nib(-75,40,55,21,1.06,7,2.84)
        if level>=3 or d:nib(-43+m*.64,87+stretch,37,14,1.19,7,2.26)
        if beast>.22:
            with at(-56,-45,.94,19):tendon(0,0,.51,-9)
            for xx,yy in [(-44,21),(57,33),(-39,84)]:
                fleck(xx,yy,16,9,16,-42,83)
            rake([(-78,8),(-67,32),(-50,42),(-54,66),(-34,89)],2.7,4,3.3)
        # temple, furrows
        with at(m,-4,1):
            if d:
                qink((-46,-44),(-5,-53),(39,-43),1.4,M)
                qink((-34,-36),(1,-42),(34,-36),1.14,M)
                I("M-31 -43 L-18 -47 5 -47 M14 -39 L27 -38 33 -33",.95,M)
            if anger>.26:
                I("M-16 -36 L-13 -26 -5 -14 -5 -8 M13 -32 Q14 -24 5 -19 L0 -9 M-4 -19 L0 -13",1.47)
                blade((-1,-12),(-8,-35),2.5)
                if anger>.8:hatch(-14,-29,5,9,2,4,K,1.1)
        for s in (-1,1):
            eye(s*37+m*(1-.26*s),0,-s,1-.16*q*s,look,lid,anger,d,False,beast)
        # nose bridge
        with at(m,0,1):
            F("M-9 -12 L-3 1 -8 26 -19 36 -18 40 -11 37 -2 43 13 40 17 34 2 38 -4 30 -2 16Z",G)
            if q>.1:
                poly([(2,-1),(4,15),(14*q+4,32),(16*q+2,34),(10,40),(-4,34)],W,None)
                brush([(1,-5),(4,14),(5+14*q,31),(5+15*q,34),(8+6*q,39)],2.78)
            else:
                qink((-4,1),(-4,17),(-10,30),1.85)
                blade((9,23),(6,4),1.3)
            if d:organic([(-14,31),(-4,27),(12+6*q,30),(19+3*q,35),(13+5*q,40),(1,45),(-10,41),(-19,38)],G,None)
            I("M-16 30 Q-24 34 -18 40 L-12 41 M-7 42 L1 45 8 41",1.68)
            F("M-17 38 Q-14 34 -7 40 L-11 39 -17 40Z M8 41 Q12 37 17 38 L17 40 13 39Z")
            if not q:I("M19 32 Q24 39 17 41",1.34)
            nib(-3,41,19,8,1.15,3,1.88)
            blade((-6,47),(-10,53),1.42)
            blade((5,45),(7,53),1.31)
        mouth(m*.92,61 if not d else 58,.92+.21*j+beast*.27,smirk,shout,d,bite)
        qink((-20+m,bottom-17),(-4+m,bottom-22),(22+m,bottom-20),1.35,M)
        if broken:
            with at(-70+m*.68,27,1,6):
                F("M-4 -6 L9 -4 16 4 20 6 16 8 7 8 3 21 0 11 0 34 -3 18 -5 4 -14 1Z")
                for k in range(3):
                    qink((4*k,3),(5*k,25),(4*k+12,74-10*k),3.81-k)
                fleck(0,8,23,15,25,-26)
                nib(3,1,-34,21,1.7,8,2)
    with at(-81+q*2,3,.97,2):ear(d)
    if d:coils(0)
    else:straight(0)
    for s in (-1,1):
        x=s*38+m*(1-.26*s)
        z=1-.16*q*s
        if s<0 or (not q and s>0):
            seg(x+32*s*z,-10,86*s,-12- q*7,K,4.78 if d else 2.32)
            blade((x+30*s*z,-12),(86*s,-15-q*7),1.42,G)
        lens(x,1,-s,z,d,shine*(1-.18*s),broken and s<0)
    qink((m-10,-7),(m,-14),(m+10,-7),5.71 if d else 2.64)
    if d:F(f'M{m-13} -12 L{m-6} -13 {m+6} -13 {m+12} -12 {m+9} -6 {m+3} -10 {m-5} -10 {m-10} -4Z')
    if level>2 or d:
        with at(-80,16,1,0):
            blade((3,29),(15,56),2.44)
            qink((12,49),(16,71),(42,85),2.32)
        blade((m-8,bottom+2),(m+27,bottom-2),3.16)


def profile(d,level,look,anger,lid,smirk,shout,shine,broken,beast,bite):
    j=level/4 if not d else .56
    o=shout
    # Brow, bridge and tip form an uninterrupted contour in silhouette.
    p=[(-82,41),(-95,2),(-93,-58),(-55,-103),(21,-119),(64,-93),(78,-58),(80,-26),
       (84,-18),(79,-6),(87,11),(105+6*d,32),(102+5*d,38),(90,40),(86,48),
       (94,55),(91,60),(84-20*o,61+3*o),(91-11*o,65+16*o),(86-12*o,72+18*o),
       (86-11*o,82+18*o),(88-15*o,94+18*o),(79-18*o,108+18*o),(47-14*o,113+17*o),
       (30-20*j-12*o,106+19*o),(-45-20*j,77+12*o)]
    z=organic(p,W,K,2.81,.63 if d else .28)
    with clip(z):
        F("M-100 -76 L16 -127 46 -112 4 -78 2 -66 -14 -71 -18 -36 -30 -4 -6 27 -14 9 12 29 22 33 4 44 -4 62 31 84 64 110 78 111 7 150 -108 83Z",G)
        F("M-92 -39 L-44 -69 -28 -37 -51 -4 -31 23 -17 37 -37 48 -14 58 -27 60 17 103 -44 88 -93 43Z",D)
        F("M80 -59 L68 -64 37 -86 17 -59 49 -67Z M36 -21 L72 -19 82 -12 74 -5 63 3 52 0 16 4Z M13 40 L36 27 52 25 62 37 45 38 34 57 31 64 16 57Z",G)
        if not d:
            F("M18 45 L44 34 28 47 22 61 37 81 22 73 16 66 9 62Z",COAL)
            nib(14,43,-39,18,1.24,7,2.51)
        else:
            qink((19,-42),(49,-43),(70,-39),1.64,M)
            qink((55,31),(75,43),(74,70),2.54)
            qink((43,56),(32,31),(66,32),1.04,M)
            nib(-3,63,32,23,1.1,8,2.42,COAL)
        nib(-42,44,33,31,1.66,10,3.76)
        qink((-7,62),(8,78),(27,86),1.43)
        F("M75 24 L83 34 104 33 91 40 85 43 72 39 63 39Z",ASH)
        F("M68 39 Q73 33 81 39 L89 41 80 42Z")
        I("M71 28 Q62 34 67 39 M77 44 L86 46 M71 73 L81 77 72 82 M68 83 L75 85",1.62)
        eye(55,-2,1,.9,look*.36+4.5,lid,anger,d,False,beast)
        if o>.03:
            poly([(52,56-smirk*8),(75,58),(98,56),(94,65+18*o),(69-o*5,64+18*o)],K,None)
            poly([(54,57-smirk*7),(88,58),(98,62),(74,63)],W,None)
            if bite:poly([(67,65),(95,64),(94,63+18*o),(68,62+18*o)],W,None)
        brush([(45,58-6*smirk),(55,58-9*smirk),(69,59),(86,58),(94,61)],3.64)
        qink((52,60-4*smirk),(60,71+20*o),(76,71+18*o),1.64)
        if broken:
            nib(-7,31,-15,42,2.1,7,1.64)
            blade((33,27),(29,97),3)
            fleck(19,29,22,15,26)
    with at(-34,-6,.92,0,.951):
        if d:
            F("M-85 -54 L-84 43 -68 58 -51 27 -41 -16 -28 -39Z")
            with clip("M-146 -179 L147 -169 109 -75 68 -62 32 -38 18 -7 -45 15 -71 55 -137 38Z"):
                coils(1)
        else:
            with clip("M-157 -172 L139 -169 127 -63 80 -30 41 -12 35 28 -146 73Z"):
                straight(1)
            P("M-66 -53 Q-87 16 -45 51 L-23 61 -28 13 20 -47Z",K,K,2)
            rake([(-78,-54),(-73,-21),(-60,6),(-38,18)],1.35,4,3.34,M)
    with at(-42,6,1.18,-12):ear(d)
    seg(-40,-17,43,-11,K,5 if d else 3)
    blade((-42,-19),(37,-14),1.51,H)
    if d:
        with at(89,-3,.48,9,.85):lens(0,0,-1,1,True,shine)
    with at(58,-1,.84,2,1):lens(0,0,1,1,d,shine,broken)
    if beast>.39:tendon(14,-37,.47,6)

@recorded
def fixed_face(d,turn,level,anger,lid,smirk,shout,broken,beast,bite):
    face(d,turn,level,3.8,anger,lid,smirk,shout,0,broken,beast,bite)

def head(d=0,turn=1,level=2,look=3.8,anger=.73,lid=0,smirk=0,shout=0,shine=0,broken=0,beast=0,bite=0,small=False):
    if small and shine<=0 and turn in [-2,-1,0,1,2]:
        fixed_face(d,turn,level,.86 if anger>.6 else .35,round(lid),round(smirk*2)*.5,round(shout*3)/3,broken,round(beast*2)*.5,bite)
    else:face(d,turn,level,look,anger,lid,smirk,shout,shine,broken,beast,bite)

def diadem(t=0,veil=1):
    # Liang Zu, black lacquered board and double rank of jade strings.
    P("M-93 -86 L-81 -168 -43 -196 53 -188 77 -173 89 -79 38 -91 -35 -91Z",K,K,3.6)
    for i in range(13):
        x=-78+i*13
        blade((x,-153),(x+2,-92),2.2,G)
    P("M-157 -161 L-78 -205 108 -203 149 -175 149 -157 -153 -144Z",K,W,2.4)
    P("M-143 -162 L-78 -199 105 -198 141 -174Z",D,W,2.3)
    seg(-149,-151,142,-163,G,1.7)
    P("M-75 -123 L72 -127 84 -98 33 -105 5 -87 -28 -103 -87 -98Z",D,G,1.93)
    poly([(-21,-120),(0,-129),(26,-120),(2,-100)],H,K,2.53)
    g=rnd(42)
    for i in range(-6,7):
        x=22.9*i
        l=veil*(164+abs(i)*11.7)
        def pt(u):return (x+u*(8*sin(t*7+i*.23)+i*1.7)+u*u*6*sin(t*5-.54*i),-153-.042*x+l*u)
        p=[pt(j/18) for j in range(19)]
        line(p,K,2.14)
        for j in range(18):
            a,b=p[j+1]
            E(a,b,2.7,3.64,G if j%3 else W,K,1.6)
            if j%2:blade((a+1,b),(a-.6,b-3),1.1)
        E(*pt(1),3,7,K,W,.63)

