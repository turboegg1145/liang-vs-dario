"""The second impression. A paving slab is levered up under both fighters."""
from arena import *
from stone import planview
def broken_floor(st,jump=0,span=315):
    with st.flat():
        crater((47,1),span,.29,20)
        rubble(-50,-9,.77,460,23,931)
        if jump<1.9:rent((84,5),579,94,13,aspect=.22)
def monument(b):
    u=b-34.5
    if u<.126:
        flarepaint((668,412),-15,414,True)
        return
    z=1.7-1.07*punch((u-.09)/2)
    st=Stage(57,z,584,311,10*(1-sat(u)),2,.11)
    broken_floor(st,0,468)
    p=st.pt(60)
    with st.flat():
        with at(96,0,4.6-.09*B(u,.0,.31),3*(1-S(u,.1,.84))):
            seal()
        chainlink((135,-525),(1093,-931),21,251*(1-S(u,.2,2.3)),1,27)
        # Feet land on the handle, not suspended on the front of the seal.
    z0=S(u,.24,.88)
    d=st.guy(1,94,between(u,.24,1.6,JUMP,KNEEL),.93,-575-297*(1-z0),shade=0,gear=('claw','open'),wind=(-451,72),turn=1)
    d.draw()
    a=st.guy(0,-429,key(u,(0,BLOCK),(.55,SIT),(1.94,KNEEL)),gear=('guard','claw'),turn=1,level=1,armover=False,bite=.96)
    a.draw()
    chips(p,u,1.71,32,74)
    ripples(p,u,1.63)
    for j in [-1,1]:
        bleed(shift(p,j*140*z,0),u,1.45,(-13 if j==1 else 197),K,245+j,50)
    jerk(u,.112,p,1.65,84,1.31)
    leaves(v.t,45,-219)
    if u>1.28:
        wipe(uat(u,1.4,2.3),-25,W)
def jaw2(b):
    u=b-36.5
    f=S(u,.52,1.14)
    v.mode=3
    p=(615-52*u,192+76*f)
    with at(*p,1,-18):
        for i in [-1,1]:
            with at(88*i,114,i,0,1):
                tears(0,0,250,8,71,520,W,.44)
    if u<.52:
        rings(*p,333,u,9,18,G)
        imprint((648,365),2.24+.37*u,u+1,21-43*u,2)
        v.negative=.85
    else:
        z=4.36-2.52*punch((u-.52)/1.9)
        z1=1.14+.29*B(u,.55,1.43)
        rings(*p,368,u,17,18,W)
        with at(*p,z*z1,13-18*f,z):
            bust(0,0,0,1,0,1,2,lid=1-S(u,.5,.98),beast=.78,bite=.92,look=8.7,shine=.9*(1-f))
        # Tear crosses the pinstriped seam.
        for j in [-1,1]:
            a=shift(p,j*365,221)
            with at(*a,j,0,1):
                for i in range(4):
                    rag((0,33*i),(122,14*i-175*f),(184+57*f,61*i-43),(190+359*f,39*i-196+66*sin(u*8+i)),12-2*i,81+i,u,False)
            bleed(a,u-.81,.79,-11 if j>0 else 166,W,270+j,26)
        v.etch=1.72
        v.fury=.77
        jerk(u,.62,p,1.22,158,1)
        v.blur+=.028*B(u,1.1,2.5)
    if u>1.73:wipe(uat(u,1.71,2.39),24)
def heave(b):
    u=b-38.57
    st=Stage(-181+103*S(u,.5,2.1),.95-.27*S(u,.53,1.39),657,310,-9+19*S(u,.37,2.38),2,.16)
    broken_floor(st,u,480)
    thrust=sat((u-.76)/1.65)**1.4
    q=key(u,(0,KNEEL),(.61,SIT),(1.36,UP),(2.14,SPRING))
    a=st.guy(0,-406+36*thrust,brace(q,177),level=2,turn=2,stage=1,shout=.89*thrust,gear=('open','open'),roll=(-8,-4),arms=(1.11,(1.1,1.26,1.4)))
    # Giant seal tips around its far bottom edge, then leaves the stone.
    center=(87+448*thrust**2,-5-518*thrust)
    tilt=52*thrust+3
    dx,dy=add(center,rot((-341,0),tilt))
    with st.flat():
        with at(*center,4.4,tilt):seal()
    d0=st.pt(*add(center,rot((0,-546),tilt)))
    c=Actor(1,*d0,between(u,.72,1.75,KNEEL,JUMP),st.z*.91,r=tilt,wind=(-345,82),gear=('fist','open'),turn=2)
    c.draw()
    if thrust<.37:
        for i in [0,1]:
            sx,sy=add(center,rot((-280-37*i,6),tilt))
            a.lock(i,st.pt(sx-68,sy-27-11*i),1)
    a.draw()
    palm=st.pt(dx,dy)
    buckle(palm,u-.84,1.17,-38,23,.63)
    chips(st.pt(-295),u-.76,1.23,126,46)
    dashlines(-56,49,.9,W)
    if u>1.6:v.drag=(21*S(u,1.6,2.32),-25*S(u,1.6,2.32))
    leaves(v.t,25,221)
def hard_palm(b):
    u=b-40.80
    z=1.3+.64*B(u,.21,2.26)
    p=(740+287*S(u,.68,2.09),405-215*S(u,.49,2.16))
    sky_shot(1,u,-23,.11)
    v.sun=(361,97,147)
    with at(*p,z,-18):
        q=between(u,.15,.84,BLOCK,ROCK)
        d=Actor(1,0,0,q,1,-1,24*punch((u-.55)/1.89),True,turn=0,wind=(-312,131),gear=('guard','claw'),bite=1,blink=B(u,.71,1.31),shout=S(u,.61,1.3))
        shift0=d.ribs()
        with at(-shift0[0],-shift0[1]):d.draw()
        # Follow the wrist to the elbow; the shoulder comes in as Liang breaks through.
        travel=1-S(u,.01,.64)
        recoil=123*S(u,1.33,1.98)
        l=Actor(0,-424-367*travel-recoil,129,between(u,-.2,.71,BEND,STRETCH),1,1,-9,True,stage=1,level=2,turn=2,gear=('fist','open'),arms=(1,(1.14,1.36,1.48)))
        l.lock(1,(-100-347*travel-recoil,32+87*travel),1)
        l.draw()
    if u<1.7:dashlines(-20,134,1.28)
    buckle(p,u-.656,1.48,-24,31,1.49,1)
    if u>.67:bleed(p,u-.67,.87,171,W,30)
    v.center=p
    v.drag=(19*B(u,-.22,.8),-7)
    leaves(v.t,23,-267)
def upward(b):
    u=b-42.85
    # Dario's launch follows the rake of the open palm.
    t=uat(u,0,2.88)
    z=.67-.27*B(t,-.07,1.5)
    x=162+1248*t
    y=-319-1974*t+642*t*t
    ground=366-z*y
    st=Stage(x-171,z,ground,336,11-27*t,2,.18,False,0)
    with st.flat():
        with at(401+217*u,-84-1063*t+1809*t*t,3.98-2.67*t,64+168*t):seal()
    r=-23+265*t
    d=Actor(1,*st.pt(x,y),between(t,0,.71,ROCK,FLUNG),z*1.27,r=r,center=True,wind=(-356,53),gear=('open','fist'),turn=2)
    for i in range(3):rag(st.pt(x-56,y+43+i*18),st.pt(x-479,y+95+i*47),st.pt(x-691,y+404+i*77),st.pt(x-1730,y+687+i*87),22-i*6,12+i,u)
    chainlink(d.wrist(1),st.pt(401+217*u,-99-1063*t+1809*t*t),8,153-105*t,1)
    d.draw()
    dashlines(-41+23*t,70,1.5)
    leaves(v.t,42,-304,42)
    v.drag=(8,-8)
    v.blur=.037;v.center=d.ribs()
def stone_spring(b):
    u=b-45.7
    skyfield(.2,.23)
    v.h=387
    p=(651,513)
    st=Stage(-307,2.18,521,219,-11,2,.14)
    with st.flat():
        rubble(-341,1,1.16,230,30,271)
    with at(*p,3.62,-2):
        z=1+u
        k=S(u,.71,1.4)
        x,y=13-38*k, -29-202*k
        with cone((-71+177*u,-178-135*k),(x,y),1.21,1.12): 
            from bones import shin
            shin(True)
        with at(x,y,1.28,9+49*k,1.14):
            shoe(True)
    g=rnd(445)
    for j in range(18):
        q=shift(p,g.uniform(-321,247),g.uniform(-23,32))
        blade(q,shift(q,g.uniform(-301,-82),g.uniform(-171,8)),g.uniform(1.1,6),K)
    chips(p,u-.61,1.6,301,51)
    buckle(p,u-.68,1.11,-77,180,.64)
    v.drag=(0,-31*B(u,.74,1.52))
def crossing(b):
    u=b-47.12
    t=uat(u,0,3.38)
    x=-324+1842*t;y=-179-2082*t+656*t*t
    z=.84-.5*B(t,-.1,1.23)
    f=446-z*y
    st=Stage(x+209*t,z,f,434-122*t,-26+39*t,2,.22)
    # A group of actual roofs comes into the foreground as we rise above the wall.
    if t>.39:
        with st.flat():
            with at(2136,-1376,2.61):eaves(590,162)
    q=key(t,(0,SPRING),(.27,JUMP),(.61,ARMED),(.84,RUN),(1,JUMP))
    a=Actor(0,*st.pt(x,y),q,z*1.29,1,-9+21*t,True,turn=2,stage=1,level=2,wind=(-311,172),arms=(1,1.26))
    for j in range(6):
        xw=x-141*j-43
        blade(st.pt(xw,y+53+65*j),st.pt(xw-582,y+701+j*86),7-j,W if j%2 else K)
    a.draw()
    if t>.39:
        d=Actor(1,*st.pt(2114,-1616),KNEEL,z*1.06,center=True,turn=2,gear=('claw','open'),wind=(-371,16))
        d.draw()
    dashlines(-48,71,.66)
    leaves(v.t,41,-331,72)
    v.drag=(6*(1-t),-6*(1-t))
    v.center=a.head();v.blur=.039*(1-t*t)
def lever(b):
    if b<36.5:monument(b)
    elif b<38.57:jaw2(b)
    elif b<40.80:heave(b)
    elif b<42.85:hard_palm(b)
    elif b<45.7:upward(b)
    elif b<47.12:stone_spring(b)
    else:crossing(b)

