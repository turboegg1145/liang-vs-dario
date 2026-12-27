"""Single exposed, locked ultimate illustration. Lens movement lives in rostrum.py."""
from arena import *
from throne import cloud
def aureole(x,y,r,n=16):
    g=rnd(13)
    with at(x,y,r/100,2):
        E(0,0,143,143,K)
        ring(0,0,128,128,H,1.37)
        ring(0,0,122,122,M,.72)
        ring(0,0,119,119,W,2.1)
        for j in range(n):
            with at(0,0,1,j*360/n):
                P("M0 -62 Q-22 -89 -1 -118 Q22 -93 0 -62Z",COAL,G,.87)
                P("M-6 -89 L0 -112 6 -89 1 -72Z",H,None)
                blade((1,-73),(-1,-104),1.96)
                for k in (-1,1):
                    qink((0,-112),(k*11,-99),(k*9,-85),1,W)
                with at(0,0,1,180/n):
                    E(0,-122,3.21,3.21,G,K,.87)
                    blade((0,-161),(0,-93),2,H)
                    blade((-1,-113),(2,-195),2.61,K)
                    with at(0,-104,.21):cloud(j)
                    for i in range(4):
                        a=g.uniform(-6,6);k=g.uniform(125,177)
                        blade((a,-124),(a*1.6,-k),g.uniform(.66,1.77),K if i%2 else H)
        E(0,0,86,86,H,K,1.44)
        E(0,0,73,73,W,K,1.71)
        ring(0,0,77,77,K,1.25)
        ring(0,0,80,80,COAL,.52)
        for j in range(48):
            with at(0,0,1,j*7.5):
                blade((0,-81),(0,-87),.82)
def flakes():
    g=rnd(54)
    for j in range(127):
        p=(g.uniform(-80,1316),g.uniform(-10,763))
        if p[1]<467 and 240<p[0]<1089:continue
        a=g.uniform(0,tau)
        l=g.uniform(7.42,45)
        q=pol(*p,l,a)
        poly((p,pol(*p,l*.48,a+.46),q,pol(*p,.71*l,a-.17)),g.choice((K,K,H,G,M)),K,1.12)
        if j%3==1:blade(q,shift(q,-53,19),1.66,H)
def canvas():
    grad(0,0,0,720,1280,720,[COAL,G,M,D])
    g=rnd(580)
    for j in range(133):
        a=g.uniform(0,tau)
        end=pol(412,220,986,a)
        begin=pol(412,220,g.uniform(131,491),a-.011)
        cut(begin,end,g.uniform(.93,13),g,g.choice([M,K,D,G,H]))
    # Receding beams and towers of the condemned court.
    for i in range(9):
        x=125+i*146
        with at(x,531+67*sin(x),.65+g.random()*.65,2):pagoda(i%3,True)
    aureole(409,234,216)
    with at(402,202,1,-8):
        for i in range(9):
            a=i*.37+.4
            x,y=pol(0,0,236,a)
            end=pol(0,0,485,a-.23)
            rag((x,y),shift((x,y),-91,23),shift(end,25,-132),end,11+i%4,62+i,.83,1)
    for x,y,s,a in [(107,183,2.54,-27),(736,35,1.36,43),(1143,354,1.82,-12),(1227,167,2.11,-19),(621,389,1.56,53),(54,47,1.12,-33)]:
        with at(x,y,s,a):
            rect(-47,-61,47,65,H,K,2.17)
            mark(0,0,.53,-3,.18)
            blade((-36,51),(24,51),5.1,K)
            blade((-36,-51),(40,-51),2.6,M)
def tablet(b):
    v.mode=3;v.still=1.;v.glow=0;v.dark=.21
    v.etch=1.13;v.fury=.13;v.grade=.14
    v.center=(649,292)
    woodcut()

def woodcut():
    canvas()
    # A serene three-quarter-length sovereign behind the court.
    bust(0,405,214,1.24,-3,0,3,look=.6,anger=.74,beast=.18,shine=.31,lid=.08,clothes=1)
    with at(395,359,.8):
        P("M-71 -3 L-47 15 -11 41 3 49 12 32 59 -10 84 -8 48 59 2 119 -32 73 -66 35Z",K,G,3.4)
        I("M-60 4 L-35 54 3 104 51 32",1.71,W)
        with at(4,86,.43):fish()
    # A bent gesture of blessing and rings of ink at the shoulder.
    with at(407,266,1.9,-2):
        with at(-216,-134):hushhand()
    for j in range(7):
        a=(693+19*j,293+31*j)
        rag(a,shift(a,167,-107),shift(a,339,103),shift(a,774,-379+71*j),23-2*j,16+j,.38,False)
    chainlink((703,-124),(1381,473),29,121,1,17)
    # Light comes from Liang's seal. The nearer eye has a split lens.
    bust(1,904,252,1.93,-15,1,2,look=-17,anger=1,lid=.0,smirk=-1.3,shout=.84,broken=True,beast=.41,body=11,arm=False,wind=(-341,-101))
    for x,y,w in [(1016,331,8),(1041,362,4),(1054,287,5),(966,126,4)]:
        P(f"M{x} {y} Q{x+13} {y+17} {x+3} {y+22} Q{x-w} {y+23} {x} {y}Z",H,K,2.13)
    for j in range(4):
        with at(1018+42*j,334+21*j,.73,28):burr(0,0,14,5,6,rnd(7+j),2)
    # Torn mantle linking the signet to the fist. One passing link is the
    # foreground limit; the open space in the lower third is for the quote.
    with at(617,582,1.92,-16):
        with cone((265,127),(0,-98),2.85,1.68):gauntlet(1)
        hold_seal(0,0,1,0,1)
    for i in (1,2):qink((566,437+i*8),(813,547),(1006,711),3.18,H)
    chainlink((-91,499),(637,386),14,262,1,17)
    for j in range(4):
        with at(66+j*32,511+61*j,1.34,28*j-63):
            scrap(0,0,1.31,17,H)
    flakes()
    # Holdouts under the type are part of the same fixed painting.
    grad(0,381,0,722,1280,341,['00070a0c','4404090b','bc07080a'])
    # Keep a band of light at head height; most ink gathers by the frame edge.
    for j in range(9):
        x=164*j-51
        blade((x,760),(x+79,601+26*sin(j*21)),32,alpha(K,.57))

