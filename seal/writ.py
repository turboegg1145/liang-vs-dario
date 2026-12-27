"""A writ split into leaves, then into the six faces of the court."""
from arena import *
from throne import cloud

@recorded
def device(i,c=K):
    """Signatures. The prints sit on the obverse of each sheet."""
    other=W if c==K else K
    if i==0:
        path="M-58 14 C-58 -2 -42 -34 -26 -34 C-4 -34 12 34 36 34 C58 34 54 8 40 -18 C27 -42 15 -38 -1 -16 C-21 13 -22 34 -42 34 Q-58 35 -58 14Z"
        I(path,14,c)
        I("M-55 15 C-53 -13 -32 -44 -16 -25 Q-9 -16 -6 -7",1.17,other)
    elif i==1:
        # A tilted balance for the imperial title.
        poly([(-7,-42),(0,-53),(7,-42),(4,-17),(4,31),(26,44),(-25,44),(-4,32)],c,None)
        I("M-51 -17 L-14 -21 0 -27 52 -32",5,c)
        for j in [-1,1]:
            with at(j*41,-23-j*6):
                I("M-19 40 L0 -1 19 40",3.11,c)
                F("M-23 37 L24 37 Q18 55 0 55 Q-16 55 -23 37Z",c)
    elif i==2:
        rect(-4,-41,55,42,c)
        F("M-61 -3 Q-31 -29 -4 -29 L-4 -21 Q-30 -19 -50 -2 Q-28 26 -4 26 L-4 34 Q-32 35 -61 -3Z M-43 -2 Q-26 -18 -4 -17 L-4 -10 Q-19 -12 -32 0 Q-19 14 -4 14 L-4 21 Q-28 20 -43 -2Z M-27 -1 Q-18 -7 -4 -6 L-4 4 -9 1 -9 8Z",c)
        F("M-4 -29 Q26 -30 49 -3 L31 9 Q14 -11 -4 -10 L-4 -17 Q14 -18 31 -2 L37 -5 Q17 -22 -4 -21Z M-4 -6 Q6 -6 21 9 L6 17 Q0 21 -4 21 L-4 14 6 11 -4 4Z M-4 26 Q13 26 31 15 L48 23 Q18 39 -4 34Z",other)
    elif i==3:
        F("M-45 41 L34 -41 49 -41 -30 41Z M-39 -32 L-22 -32 45 42 26 42 9 17 -11 -3Z",c)
        poly([(40,-17),(44,-20),(44,33),(33,20)],c,None)
    elif i==4:
        for j in range(6):
            with at(0,0,1,60*j):
                I("M-16 -9 L-16 -33 Q-13 -53 5 -53 Q26 -53 31 -37 L31 -15",8,c)
                seg(-16,-12,0,-20,c,8)
    elif i==5:
        E(0,-2,43,43,c)
        for m in [-1,1]:
            E(15*m,-9,4,5,other)
            with at(52*m,38,.42*m,-146*m,.42):
                openhand(int(c!=K),0)
        P("M-16 4 Q-1 9 16 4 Q11 28 -11 19Z",other,None)
    else:fish(c)

@recorded
def leaf(i,reverse=False):
    g=rnd(75+i)
    rect(-75,-95,75,95,W,K,3.21)
    rect(-66,-87,66,85,SALT,COAL,1.25)
    if reverse:
        mark(0,0,.59,12,.13)
        for j in range(10):
            blade((g.uniform(-71,31),g.uniform(-84,-61)),(41,-66),1.21,K)
        return
    device(i)
    for j in range(4):
        y=64+4*j
        x=-56
        while x<41:
            dx=g.uniform(7,27)
            brush(((x,y),(x+dx*.37,y-1),(x+dx,y)),g.uniform(1.17,2.53),K)
            x+=g.uniform(2,7)+dx
    blade((-45,-67),(57,-68),3,K)
    for j in range(5):
        x=-56+27*j; y=-68
        E(x,y,3.57,3.57,W,K,1.57)
    burr(-64,-42,12,17,7,g,1.41,ASH)

def page3(p,z,i,t,a=0):
    # The leading corner flies ahead of the bottom corner, changing the
    # page's vanishing line. Its reverse is stamped, never backwards text.
    k=cos(t)
    if abs(k)<.025:return
    h=sin(t)
    with at(*p,z,a):
        d=abs(k)
        pts=[(-73*d,-94+28*h),(76*d,-94-21*h),(82*d,99+16*h),(-76*d,91-32*h)]
        with project(pts,[(-75,-95),(75,-95),(75,95),(-75,95)]):
            leaf(i,k<0)
@recorded
def column(i):
    g=rnd(i+31)
    rect(-69,-851,68,38,D,K,5.22)
    rect(-49,-847,41,32,K,COAL,3.43)
    for j in range(5):
        x=-61+26*j
        blade((x,-684),(x+3,11),g.uniform(2.3,8),G if j in (0,4) else M)
        burr(x,-520+g.uniform(-142,71),-7,315,4,g,1.18,M)
    for y in [-592,-161,-103,-36]:
        with at(0,y):
            P("M-72 -13 L74 -15 76 14 56 21 -73 15Z",M,K,4.17)
            F("M-68 -7 L61 -10 41 -6 44 3 -62 7Z",D)
            blade((-61,-11),(71,-11),3.77,W)
            for j in range(5):
                E(-52+j*25,0,4.53,4.53,H,K,2.24)
    with at(0,-391,.89):
        E(0,0,69,69,COAL,K,6)
        ring(0,0,62,62,H,1.7)
        device(i,W)
    with at(0,-256):cloud(i)
    rect(-97,-44,94,32,COAL,K,4)
    I("M-91 -33 L90 -33 M-90 -22 L85 -22",3.25,H)
@recorded
def stack(i):
    g=rnd(32+i)
    rect(-160,-750,160,16,K)
    for a in range(8):
        y=3-a*92
        for j in range(12):
            x=-146+j*25
            h=g.uniform(56,85)
            rect(x,y-h,x+21,y-2,g.choice([M,COAL,D,D,ASH]),K,2.42)
            rect(x+5,y-h+6,x+13,y-h+23,H)
            if j%3==0:burr(x+6,y-10,5,-16,4,g,1.34)
        rect(-157,y-7,160,y+3,COAL,K,3.67)
        blade((-145,y-7),(152,y-5),2.22,G)
def gallery(track,z,f=605,h=346,crash=0,tilt=0):
    st=Stage(track,z,f,h,tilt,3,.46,close=1)
    cam=st.cam
    with scenery():
        rect(-32,-62,1341,789,alpha(K,.48))
        for i in range(-8,9):
            x=343*i;d=639
            if out(cam.pixel(x,83,d),245,834):continue
            if i in (0,1) and crash>1.2:continue
            with place(cam,x,0,d):
                with at(0,0,1,(min(1,crash)**2*(-47 if i==0 else 54)) if i in [0,1] else 0):
                    stack(i%4)
        for i in range(-8,9):
            x=687*i-343
            p=cam.pixel(x,0,487)
            if out(p,212,943):continue
            with place(cam,x,0,487):
                with at(0,0,1,-min(1,crash)**2*41 if i==1 else 0):
                    column((i+3)%6)
        rect(-43,-43,1351,807,alpha(H,.18))
    return st

