"""A fall through the desk, a stopped heel, and the first return of the signet."""
from arena import *
from bones import outsole,shin
def planview(ground,rot0,z,focus=(640,360),shade=0):
    v.mode=2
    v.etch=1.25
    with scenery():
        with at(*focus,z,rot0,z*.78):
            with at(*ground):
                g=rnd(624)
                rect(-1511,-1340,1501,1260,H)
                for i in range(-6,7):
                    for j in range(-5,6):
                        x=i*266-127*(j%2);y=197*j
                        p=[(x+3,y),(x+260,y+2),(x+263,y+189),(x+2,y+198)]
                        col0=g.choice([H,SALT,W,W,W,SALT])
                        poly(p,col0,None)
                        for a,b in [(p[0],p[1]),(p[1],p[2])]:
                            cut(a,b,g.uniform(1.3,6),g,K)
                        if (i+j)%3==0:burr(x+141,y+4,-61,17,5,g,1.73,ASH)
                        if j%2:stones(g,x+61,y+119,63,50,7,ASH)
                if shade:rect(-1561,-1432,1520,1440,alpha(K,shade))
def crash(b):
    t=b-16.5
    if t<.13:
        flarepaint((478,460),161,157)
        return
    z=1.64-.82*punch(t*.59)
    mid=(662-49*t,399)
    planview((0,0),16*t,z,mid)
    p=shift(mid,-119*z,-23*z)
    with at(*mid,z,16*t-23):
        crater((-119,-23),125+97*punch(t*1.36),.77,33)
        for i in range(7):
            f=(i-3)*56
            slab(f-96,105+f*.18,1.3,i*11+4,5+i,3)
        q=between(t,.06,1.79,ROCK,FLUNG)
        Actor(0,-23,-9,q,1,1,-4-27*sin(t*2),True,level=1,turn=0,gear=('claw','open'),shout=.47,anger=.85,armover=False).draw()
    leaves(t,44,-108,52)
    shower(p,t*PERIOD,1.16,56,1.81,16,-132,180,367,3)
    shower(p,t*PERIOD,1,43,1.65,41,45,180,186)
    arcshock(p,sat(t*.75),483,3,.78,W,1.44)
    jerk(t,.098,p,1.37,14,1.17)
    v.center=p;v.blur+=.103*(1-sat(t/2.3))
def drag(b):
    u=b-18.5; f=611
    track=-193-310*punch(u/2.35)
    st=Stage(track,1.42-.38*S(u,0,2.11),f,382,17-18*S(u,0,1.9),1)
    with st.flat():
        crater(shift((0,0),160,4),165,.31,33)
        for j in [0,1,2,3]:
            blade((141,11+j*4),(-503,8+j*5),6-j)
        rubble(55,-22,.97,320,27,330,3)
    q=key(u,(0,FLUNG),(.46,DOWN),(1.5,DOWN),(2.15,KNEEL))
    p=st.pt(track)
    guy=st.guy(0,track,q,level=1,turn=2 if u<1.8 else 1,wind=(237,-48),y=-18*B(u,.03,.48),gear=('claw','open'),armover=False)
    guy.draw()
    steam(shift(p,67,3),u*.43,1.37,356,801,13,151)
    bleed(shift(p,120,5),u*.27,.89,-16,K,26)
    leaves(v.t,27,214)
    v.drag=(-22*(1-sat(u*.79)),0)
    v.tilt+=11*B(u,0,.6)
def glint(b):
    u=b-20.65
    # Camera against the ground. His eye moves before the descending sole enters.
    z=2.32+.38*S(u,.53,1.69)
    skyfield(.7)
    v.h=273
    v.sun=(278,41,85)
    v.dark=.13
    p=(521,408-106*S(u,.22,1.45))
    bust(0,*p,z,23-11*S(u,.03,1.24),1,1,beast=.49,shine=(1-S(u,0,1.01)),lid=1-S(u,.24,.85),look=8)
    glare(664,449,.96*S(u,.1,1.35),.92,9)
    v.center=p;v.focus=.56
    if u>1.05:
        t=S(u,1.05,1.96)
        with at(1277-t*337,-226+370*t,2.35+t*2,-16):
            outsole()
        v.drag=(0,12*t)
def stomp(b):
    u=b-22.5
    z=1+1.48*S(u,-.38,1.38)
    skyfield(.68)
    v.sun=(642,149,144)
    with at(640+156*(1-sat(u)),456-112*u,z,-18+23*u):
        q=between(u,-.16,1.24,JUMP,HEEL)
        c=Actor(1,0,0,q,1,flip=-1,center=True,turn=1,level=1,wind=(231,-143),arms=(1,1.27),legs=((1,1.21,1.53),1),shout=.84)
        c.q=setleg(c.q,0,(37,-18),-15,knee=(135,-115))
        c.draw()
        with at(30,-19,1.57+1.64*S(u,0,1.47),-27+12*u):outsole()
    v.center=(597,314)
    racing((603,290),136,K,.84,1.13)
    v.blur=.071+.124*S(u,.62,1.32)
    v.tilt=-16*sin(u*2)
def forearm_stop(b):
    u=b-24
    p=(684+13*sin(5*u),364+35*B(u,.02,1.27))
    skyfield(0,.24);v.h=318
    with at(*p,1,-21+11*S(u,.17,1.4)):
        # A single bent arm, shoulder exiting frame lower left
        limb(((-811,434),(-350,175),(71,57)),0,3.73,0,'claw',(1.35,1.26,1.22),1,-14)
        with at(0,-48-min(510,610*sat(-u/.43)**2),3.15,-13):
            with cone((32,-182),(-4,-18),1.36,1.2):shin(False)
            with at(0,-23,-1.36,3,1.21):shoe(False)
    buckle(p,u,1.38,88,4,.59,1)
    if 0<u<1.48:
        t=sat(u/1.47)
        for j in [-1,1]:
            bleed(p,t,.91,164 if j==-1 else -14, W,17+j)
    if u>1.25:v.drag=(-23*S(u,1.25,1.63),-12)
def sweep(b):
    u=b-25.5
    st=Stage(-375+138*punch(u/3.45),1.04-.27*B(u,-.2,3.2),599,302+71*B(u,0,2.21),-10+28*B(u,0,2.85),1)
    with st.flat():
        rubble(0,-34,.85,400,21,74,3)
        rent((100,4),366,2,7)
    a=st.guy(0,-470,key(u,(0,KNEEL),(.44,SIT),(1.43,UP),(1.92,SPRING),(2.8,WAIT)),turn=2,level=1,wind=(-299,-85),gear=('guard','open'))
    fly=S(u,.91,2.76)
    q=key(u,(0,STRETCH),(.97,FOLD),(1.55,ROCK),(2.71,FLUNG))
    d=st.guy(1,-171+343*fly,q,level=1,r=-237*fly,y=-95-115*fly-248*B(u,.32,3.1),shade=1-fly,gear=('claw','fist'),wind=(-291,39),turn=2)
    sw=a.wrist()
    if u<1.54:
        d.plant(0,shift(sw,48,-22),-1,-12)
    swing(a.ribs(),288,47,-127,S(u,.43,2.43),39,.82,0)
    d.draw();a.draw()
    buckle(sw,u-1.29,1.13,-52,28,.74,0)
    if u>1.23:chips(st.pt(-522),u-1.23,.9,5,20)
    leaves(v.t,31,31)
def return_grip(b):
    u=b-28.25
    # The signet is yanked from the splintered desk by its lanyard.
    p=(520+501*S(u,.46,1.91),568-521*S(u,.46,1.91))
    st=Stage(0,2.6,591,229,16,1)
    with st.flat():rubble(0,-41,1.61,290,23,43,3)
    z=2.71-.69*S(u,.65,1.98)
    roll=-21-152*S(u,.17,1.91)
    chainlink(add(p,rot((0,-100*z),roll)),(1385,-108),14,376*(1-S(u,.24,.84)),1,23)
    with at(*p,z,roll):seal()
    bleed(p,u-.67,.86,-108,K,48)
    v.drag=(17*B(u,.73,2),-12*B(u,.73,2))
    jerk(u,.58,p,.8,-42)
    leaves(v.t,21,-133)
def emperor_air(b):
    u=b-30.25
    sky_shot(1,u,21,.25)
    p=(868-56*u,285+34*u)
    z=1.24+.4*u
    ring(620,325,366,327,alpha(K,.67),5)
    bust(1,*p,z,-29+21*u,0,1,smirk=.74,look=-8,anger=.62,wind=(-256,-212))
    y=470-181*B(u,-.43,2.5)
    x=308+59*S(u,1.5,2.2)
    s=1.86
    with at(x,y,s,-12+11*u):
        with cone((252,277),(9,-89),2.13,1.59):
            gauntlet()
        hold_seal(0,0)
    if u<1.9:chainlink((x+45,y-205),(-190,850),12,77+82*sin(u*4),1)
    if u<.7:glare(x-83,y-48,u/.7,1.11,-15)
    leaves(v.t,41,-277)
    v.drag=(4,17*B(u,1.21,2.6))
    v.center=p
    dashlines(-57,77,.87)
def dropseal(b):
    u=b-32.38
    x=534+103*S(u,0,1.2)
    skyfield(.21,.49)
    v.sun=(601,229,182)
    k=uat(u,0,2.11)
    z=.38+1.52*k+6.2*k**6
    y=286+k*103
    with at(x,y,z,25-56*k):
        with at(0,0,.76,7):seal()
        P("M-134 -101 L118 -113 134 114 -130 122Z",K,H,4)
        with at(0,0,1.64):mark(0,0,1,0,0,W)
    racing((x,y),155,W,1.1,1.11)
    v.fury=.37;v.blur=.076+.081*k
    v.center=(x,y)
    leaves(v.t,24,-182)
def stone(b):
    if b<18.5:crash(b)
    elif b<20.65:drag(b)
    elif b<22.5:glint(b)
    elif b<23.61:stomp(b)
    elif b<25.5:forearm_stop(b)
    elif b<28.25:sweep(b)
    elif b<30.25:return_grip(b)
    elif b<32.38:emperor_air(b)
    else:dropseal(b)

