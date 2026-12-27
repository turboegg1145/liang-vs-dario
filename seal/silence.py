"""Payoff. The outside hand is the same drawing as at the microphones."""
from arena import *
from iconostasis import aureole
from icon import microphone
from throne import cloud

def arrested(u):
    # Stop at a sliver of daylight. Use the edge of the paper for parallax.
    k=S(u,0,.57)
    t=S(u,.69,1.87)
    v.mode=3
    x=597-177*t
    y=123+263*k+64*t
    z=2.55+.36*k
    p=(x+3*sin(21*u),y+2.22*sin(17*u))
    court(769,2.97,1079,409,0,4,.87)
    bust(1,1001-13*t,252,2.13+.81*t,-19+18*k,1,3,look=-13,smirk=-1.29,anger=.93,shout=.59*(1-k),broken=1,arm=False,wind=(-355,26))
    ry=531+64*t
    desk(621,ry,1.78,1)
    floor_shadow(x,ry-14,z,86,6.63,.27+.47*k)
    a=-4+4*k+.43*sin(17*u)
    with at(*p,z,a):
        with cone((247,-257),(2,-99),2.24,1.69):gauntlet(1)
        hold_seal(0,0,1,0,1)
    for j in range(2):
        rj=(x-94*z-9*j,257+43*j)
        qink(rj,shift(rj,-7,36),shift(rj,7,97),2.82,K)
    jerk(u,.47,shift(p,0,11),.47,93,.43)
    v.drag=(.33,17*B(u,0,.45))
    v.etch=1.21;v.focus=.18
    # Empty blade of reflected light between base and paper.
    if u>.48:
        c=shift(p,0,37)
        qink(shift(c,-226,-2),c,shift(c,302,0),2.41,W)
        glare(*shift(c,157,3),uat(u,.42,1.41),.76,0)
def familiar(u):
    t=S(u,.14,1.23)
    v.mode=3
    y=266-18*t
    x=618+29*t
    z=1.86+.64*t
    for m in (-1,1):
        with at(x,y,m,0,1):
            for i in range(7):
                a=(60,39*i)
                rag(a,(283,-204+i*27),(479,68*i-135),(913,-237+122*i+25*sin(u*5.8+i)),18+9*sin(i*3),103+i,u,i%3==1)
    aureole(x,y,316+35*t)
    bust(0,x,y,z,-4+6*t,0,4,look=-7+8*S(u,.32,1.06),anger=.21,lid=.31*(1-t),smirk=.32+.15*t,clothes=2,arm=True,beast=.59,shine=.39*(1-t))
    # The index approaches his lips at the same register as in the opening.
    with at(x+7,y+103+117*(1-t),3.06+.31*t,-17+17*t):
        with at(-215,-134):hushhand()
    glare(x-92,y-22,uat(u,.57,1.54),.8,-11)
    v.center=(x,y);v.etch=1.18;v.fury=.29
    if u>1.49:
        v.blur=.083*S(u,1.47,1.97)
        v.drag=(5,19*S(u,1.58,2.1))
def press(u):
    # Pre-contact hand position is in the signet's local coordinates.
    # Both wrists and the tip move the same rigid distance during the press.
    hit_at=264.25-261.56
    dt=u-hit_at
    reach=S(u,.03,1.67)
    force=S(u,2.14,hit_at)
    k=S(u,0,2.47)
    st=Stage(771,3.51,1132,339,-7+7*k,4,.76,close=True)
    x=659-13*k
    y=623+17*k
    gap=(128+6*sin(13*u))*(1-force)
    p=(x+4.4*sin(18*u)*(1-force),y-gap)
    zoom=2.11+.39*k
    desk(x,y+21,2.12,1)
    floor_shadow(x,y+6,zoom,83,6,.56+.36*force)
    with at(*p,zoom):
        with cone((327,-158+59*force),(0,-102),2.37,1.67):gauntlet(1)
        hold_seal(0,0,1,0,1)
    # The sloped left crest of the stone lion is at (-21,-127).
    touch=shift(p,-21*zoom,-123.3*zoom)
    tip=shift(touch,-276*(1-reach),-217*(1-reach))
    with at(*tip,-3.64,142+22*reach+8*force,3.64):
        with at(-215,-134):hushhand()
    if u<1.64:leaves(v.t,8,-77,614)
    v.center=touch
    if u>1.39:
        glare(*touch,uat(u,1.38,2.04),.48,-21)
        for j in (-1,1):
            for i in range(3):
                st0=shift(touch,j*(111+17*i),26*i-21)
                qink(st0,shift(st0,j*(21+7*i),14),shift(st0,j*17,32),2.66,K)
    if u>2.05:v.drag=(0,9*B(u,2.13,hit_at-.11))
    if dt>=-.032:
        t0=max(.0,dt+.029)
        if t0<.11:
            # A single compressed drawing, then the impression itself.
            v.flatten=.66
            jerk(t0,0,p,1.02,88,.27)
        else:
            v.mode=2;rect(-71,-41,1351,767,W)
            with at(640,355,2.64+2.99*punch((t0-.11)*3),-7+24*t0):
                mark(0,0,1,1,.46)
            racing((643,361),211,K,.84,1.21)
            v.center=(640,360)
            v.blur=.13*B(t0,.11,.49)
            v.etch=1.57
        for j in [-1,1]:
            bleed(shift(p,164*j,0),t0*2.4,2.46,-91+58*j,K,523+j)
def afterimage(u):
    k=punch(u*.71)
    z=1.51+.61*(1-k)+.049*S(u,1.12,2.79)
    x=644
    y=352-8*k
    v.mode=3;v.etch=1.12;v.fury=.15+.74*(1-k)
    # Cut from printing block to the five seals of investiture.
    for m in [-1,1]:
        with at(640,351,m,0,1):
            for i in range(6):
                a=(111,51*i-36)
                rag(a,(431,-49+27*i),(479,-199+69*i),(771,-264+116*i+47*sin(u*3.2+i)),19+i*2,171+i,u,i%2==1)
    aureole(640,337,312+44*k,24)
    with at(639,332,1,0,1):
        for j in [-1,1]:
            with at(0,0,j,0,1):
                for i in range(5):
                    with at(383+i*71,177*i-545+94*k,.88+.17*i,-14+8*i):
                        cloud(19+i)
    # Black lacquer and the curtain of jade strings settle after the impact.
    bust(0,x,y,z,.87*(1-k),0,5,look=-1,anger=.72,lid=1-S(u,.16,.95),smirk=.13+.36*S(u,.93,1.83),clothes=2,crown=.692+.31*k+.041*B(u,.38,1.46),beast=.47,shine=.96*(1-k))
    # The two microphones return as silent witnesses in the foreground.
    for j,(mx,my,bx) in enumerate([(241+32*k,495,89),(1034-23*k,487,1174)]):
        seg(mx,my,bx,792,ASH,21.4)
        with at(mx,my,3.42,ang((bx,792),(mx,my))+90):
            P("M-5 14 L-6 8 -9 4 Q-12 -14 -1 -14 Q11 -13 9 1 L6 11 4 16Z",K,SALT,1.65)
        microphone(mx,my,bx,792,3.42)
        with at(mx,my,3.42,ang((bx,792),(mx,my))+90):
            qink((-7,-3),(-4,-15),(5,-10),1.47,W)
            blade((-7,2),(5,2),1.17,G)
            qink((-4,10),(0,9),(5,10),1.1,W)
            seg(2.17,15,2.17,58,H,.74)
        glare(mx-14,my-21,uat(u,1.2+.39*j,2.11+.39*j),.208,12)
    if u<1.52:
        for i in (-1,1):
            bleed((641+153*i,349),u+.11,1.73,6+89*(i-1),W,551+i,29)
    if u<1.03:
        v.center=(640,354)
        v.blur=.139*(1-k)
        jerk(u,.04,(640,354),.79,78,.43)
    glare(705,340,uat(u,.52,1.66),.6,-9)
    # The last cel ends on a stare. No end titles and no closing smile.
    v.dark=.19;v.focus=.07
def silence(b):
    if b<259.59:arrested(b-258)
    elif b<261.56:familiar(b-259.59)
    elif b<264.7:press(b-261.56)
    else:afterimage(b-264.7)

