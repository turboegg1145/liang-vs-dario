"""The judge, the jury and the improbable contents of a bank vault."""
from arena import *
from menagerie import capy,hen,rice,feeding
from calypso import horseface,neckmane
from stone import planview
@recorded
def bulkhead(dark=0):
    rect(-980,-678,980,662,COAL if not dark else D)
    g=rnd(21)
    for j in range(-3,4):
        x=j*287
        rect(x,-527,x+266,516,D,K,4)
        rect(x,-506,x+255,454,COAL,K,3)
        for i in range(6):
            y=i*183-511
            E(x+28,y,14,14,K,G,1.81)
            blade((x+13,y-6),(x+24,y-11),6,W)
            cut((x+255,y),(x+256,y+170),5.73,g,K)
            blade((x+247,y+19),(x+248,y+153),1.5,H)
        burr(x+33,-273,194,-48,14,g,2.41,M)
        burr(x+18,352,131,-34,9,g,2.47,K)
    for r,c,w in [(541,K,7),(517,G,5),(475,ASH,3),(426,D,4),(396,K,7)]:
        E(0,0,r,r,c,K,w)
        ring(-4,-5,r-11,r-9,H,4)
    for j in range(36):
        with at(0,0,1,j*10):
            E(476,1,14,14,D,K,3)
            blade((471,-12),(488,-1),6,W)
            if j%3==0:
                rect(395,-19,454,18,M,K,3.35)
                blade((411,-19),(454,-12),5.2,H)
@recorded
def door():
    E(0,0,411,411,D,K,9)
    ring(0,0,379,380,H,6)
    for j in range(12):
        with at(0,0,1,30*j):
            P("M121 -21 L380 -61 374 46 135 43Z",COAL,K,5.62)
            F("M162 -16 L370 -46 366 -31Z",H)
            rect(297,-21,351,22,G,K,4)
            rect(301,-20,343,13,D,K,2)
            blade((319,-14),(341,16),4.74,H)
    E(0,0,294,294,COAL,K,4.45)
    ring(0,0,262,262,ASH,13)
    for j in range(36):
        with at(0,0,1,10*j):
            seg(234,0,261,0,K,4.7)
    E(0,0,188,188,K,G,4.52)
    with at(0,0,3.36):rosette()
    for m in [-1,1]:
        for j in [-1,1]:
            E(137*m,142*j,13,14,G,K,5.31)
def chamber(x,y,z,r=0,w=1):
    v.mode=3
    with at(x,y,z,r):
        bulkhead()
        if w:
            with at(348*(1-w),0,w,-91*(1-w),1):door()
def lockfall(b):
    u=b-83.5
    t=S(u,.0,.51)
    p=(676,353)
    if .53<u<.65:
        flarepaint(p,142,813)
        return
    z=1.19-.53*t+.48*S(u,.89,2.1)
    chamber(*p,z,47-41*S(u,.31,1.93),1-.94*S(u,1.28,2.14))
    if u>.52:
        rent(p,451*z*punch((u-.52)/.68),844,18,aspect=1.06,white=True)
        shower(p,(u-.57)*PERIOD,1.2,31,1.51,18,-103,196,574)
    if u<1.72:
        p1=(540+79*t-261*S(u,.65,1.73),-561+892*t+791*S(u,.69,1.73))
        a=Actor(0,*p1,between(u,.18,1.41,FLUNG,DOWN),1.1-.54*t,1,19-41*t-103*S(u,.67,1.76),True,stage=1,level=2,turn=1,gear=('claw','open'))
        a.draw()
    buckle(p,u-.54,1.54,89,741,1.07,0)
    jerk(u,1.34,(1024,307),.82,-8)
    v.center=p;v.blur+=.13*S(u,1.51,2.27)
def quiet(b):
    u=b-85.61
    y=452-18*S(u,.52,2.3)
    z=.79+.84*punch(u*.95)
    chamber(640,339,z,0,0)
    # Top light through the aperture.
    with at(640,342,z):
        for i in range(14):
            E(0,109,368-i*21,255-i*15,alpha(H,.068))
        E(0,194,363,71,D,G,2.14)
        E(0,194,274,56,K)
    capy(u,644,y,z)
    if u<1.03:
        with at(1137+388*punch(u*.88),372,1,-9,1.17):door()
        steam((883,605),.32*u,1.2,116,143,5,128)
    if u>1.34:
        rice(542+73*u,32+709*(u-1.34)**2,1.31,-47*u)
    v.center=(533,284)
    v.blur=.11*max(0,1-u*2)
    v.dark=.19
def stolen(b):
    u=b-87.96
    planview((53,-63),-4+11*u,.78,shade=.16)
    feeding(u)
    if u>1.32:glare(719,270,S(u,1.31,1.92),.7,-23)
def jury(b):
    u=b-89.84
    p=S(u,.1,1.41)
    x=646+36*sin(3*u)
    v.mode=2
    with at(642,144,.95):bulkhead()
    rect(-46,274,1321,799,H)
    g=rnd(55)
    for j in range(11):
        blade((j*182-232,785),(j*84+180,275),g.uniform(2,6),M)
    for j in range(4):
        y0=296+57*j*j
        blade((-32,y0),(1311,y0+11),6,K)
    with at(641,463,1.73-.65*punch(u/1.12),-3+5*S(u,.63,2.84)):
        # Two votes to each side of the falling grain.
        for j in range(53):
            t0=g.uniform(0,.42)
            a=g.uniform(-1,1)
            xx=231*a
            yy=g.uniform(-81,90)
            t=max(0,u-t0)
            q=min(t/.95,1)
            rice(xx*q,yy-221*(1-q*q)-42*B(t,.95,1.46),.64,147*a*q)
        for i in range(4):
            m=1 if i%2 else -1
            xx=m*(148 if i<2 else 248)
            yy=-79 if i<2 else 112
            j=.16*[2,0,3,1][i]
            down=B(u,.34+j,1.0+j)**2+.97*B(u,1.13+j,1.74+j)**2+S(u,2.02+j,2.62+j)
            floor_shadow(xx,yy,1,127,19,.8)
            hen(xx,yy,1.06 if i<2 else 1.34,-m,i,min(1,down))
        rice(0,-306+253*sat(u/.67)**2-47*B(u,.67,1.22),2.53-1.36*p,-48+353*p)
    if u<.72:v.drag=(0,21*(1-p))
    leaves(v.t,12,103,462)
    if u>2.52:wipe(uat(u,2.53,3.19),71,K)
def deciding(b):
    u=b-92.86
    c=S(u,1.09,2.02)
    chamber(636,391,1.26,0,0)
    g=key(u,(0,-8),(.36,8),(.77,-8),(1.15,7),(1.63,9))
    x=642+218*c
    y=318+41*sin(u*4.1)
    rings(x,y,275,.31*u,6,83,G)
    bust(1,x,y,1.92-.24*c,6+13*c,0 if u<1.32 else 1,2,anger=.39,lid=1.0*B(u,1.08,1.46),smirk=.19,look=-g,wind=(-175,-51),shout=.24*B(u,1.53,1.97))
    for j in [-1,1]:
        a=(59+107*(1-c),562-83*B(u,.11,1.07))
        if j==1:a=(1124+229*c,548-66*B(u,.28,1.42))
        with at(*a,-j*2.87,-49*(-j),2.87):
            with cone((-141,12),(0,0),1.33,1.01):gauntlet()
            openhand(1,0)
    if u>1.39:
        k=S(u,1.24,2.43)
        with at(-384+443*k,156,-1,0,1):
            horseface(0,0,2.05,8,u,0,1)
    v.center=(x,y);v.dark=.14
def verdict(b):
    u=b-95.09
    f=B(u,.55,1.91)**2
    z=1.94+.44*S(u,0,1.61)+6.71*S(u,1.74,3.21)
    p=(754+53*sin(u*.89),241+62*f)
    a=5-26*f
    eye=rot((-68*z,-4*z),a)
    center=(651-eye[0],319-eye[1])
    p=L(p,center,S(u,1.68,3.17))
    v.mode=3
    rings(570,304,325,.11*u,12,46,H)
    for i in range(11):
        blade((1055,23+77*i),(1580,-106+93*i),7,D)
    with at(*p,z,a):
        with at(117,27):
            P("M-70 126 Q14 37 192 185 L344 770 -92 774 -82 224Z",D,K,4)
            neckmane(.29*u,.1)
    horseface(*p,z,a,u*.33,B(u,.7,1.34)**2,6*S(u,1.47,2.11))
    jerk(u,1.13,(565,372),.61,89)
    p0=add(p,eye)
    glare(*p0,S(u,2.47,3.25),1.53,-17)
    if u>1.94:
        racing(p0,127,W,1.11,1.43)
        v.blur=.092*B(u,2.04,3.11)
    if u>3.17:wipe(uat(u,3,3.61),8,W,312)
def vault(b):
    if b<85.61:lockfall(b)
    elif b<87.96:quiet(b)
    elif b<89.84:stolen(b)
    elif b<92.86:jury(b)
    elif b<95.09:deciding(b)
    else:verdict(b)

