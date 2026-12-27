"""The same cub at both scales. The two crossed threads are always on its right tab."""
from arena import *
from quill import cut, burr


def scuff(points, size, shade=K, seed=405):
    g = rnd(seed)
    for a,b in zip(points,points[1:]):
        cut(a,b,size*g.uniform(.63,1.34),g,shade,.46)


def stitch(x,y,s=1,r=0):
    """A double cross-stitch mending a tear on the right-hand tab."""
    with at(x,y,s,r):
        I("M-35 3 L-16 -2 2 3 22 -3 38 -1",5,K)
        for i in [-1,1]:
            with at(16*i,0,1,-6*i):
                for m in [-1,1]:
                    a,b=(-8,12*m),(9,-13*m)
                    E(*a,5.7,4.3,K)
                    E(*b,5.7,4.3,K)
                    seg(*a,*b,K,7)
                    seg(*a,*b,H,2.7)


def eye(x,y,z,angle=0,soft=False,blink=0):
    with at(x,y,z,angle,z*(1-.92*blink)):
        P("M-25 -28 L25 -29 26 27 23 29 -24 28 -26 25Z",K,K,2.8)
        if soft and blink<.68:
            rect(-19,-22,-6,-10,W)
            rect(-3,-23,1,-19,H)
            F("M-18 23 L15 10 21 8 21 22Z",COAL)
            rect(14,13,19,18,G)
        else:
            F("M-20 -23 L13 -25 -19 -20Z",COAL)
            rect(-17,-20,-11,-15,H)
        blade((-27,-29),(-30,40),2.9)
        blade((27,29),(-38,30),2.3)


def rivet(x,y,z=1):
    with at(x,y,z):
        E(0,0,19,18,D,K,3.3)
        ring(-1,-1,15,14,G,2.5)
        E(-1,-1,10,9,K)
        blade((-15,-8),(4,-17),4.1,W)


def tab(m):
    """The two side blocks are part of the silhouette, never separate gauntlets."""
    with at(0,0,m,0,1):
        P("M204 -62 L302 -90 395 -55 395 49 302 80 215 44Z",COAL,K,6)
        F("M212 -60 L309 -87 391 -54 300 -28Z",H)
        F("M301 -30 L394 -54 393 46 305 76Z",D)
        P("M223 -57 L313 -59 337 -55 337 1 328 10 338 14 336 57 235 58Z",H,K,5)
        F("M229 -56 L334 -54 331 -35 278 -48 285 -42 218 -38Z",W)
        F("M232 22 L258 27 260 22 321 40 310 30 334 38 335 55 231 57Z",ASH)
        scuff([(230,-55),(312,-59),(337,-55),(337,0)],4)
        scuff([(227,56),(338,57),(337,14)],7)
        nib(311,46,225,26,1.6,5,4.3,D)
        nib(344,47,-36,46,2.4,6,5,ASH)
        if m>0:stitch(293,-10,.93,-8)
        else:
            blade((327,-42),(306,16),3)
            blade((322,-43),(312,-11),1.5)


def column_leg(x,y,s,r,planted):
    """Four short square feet. Two are seen in foreshortening on the charge."""
    with at(x,y,s,r):
        P("M-39 -52 L42 -69 81 -45 83 86 36 116 -33 111 -42 94Z",D,K,5)
        F("M37 -50 L69 -52 80 78 36 114Z",COAL)
        P("M-40 -41 L36 -44 39 113 -39 110Z",G,K,4)
        F("M-38 -32 L34 -40 35 37 19 25 22 45 -8 34 -6 52 -35 39Z",M)
        F("M-36 40 L-23 47 -27 71 -20 55 -24 97 -36 101Z",W)
        scuff([(-40,-21),(-39,107),(34,114)],5)
        nib(32,39,142,25,1.6,6,3.8,K)
        nib(50,88,-56,21,1.4,6,3.6,G)
        if not planted:
            P("M-38 92 L32 86 79 73 65 111 24 130 -34 118Z",COAL,K,4.2)
            blade((-31,95),(62,85),2.8,W)
            for i in range(4):
                qink((-23+i*18,100),(-24+i*17,108),(-28+i*17,116),3)
        else:
            F("M-44 105 L-15 102 -19 100 75 103 31 115 -48 112 -61 108Z")
            blade((-21,74),(-23,111),2.7)
            blade((15,92),(15,110),2.7)


def citadel(step=0,extension=0):
    # The face is the entire front plane. Keep the middle as an expanse of paper.
    for j,(x,y,z,phase) in enumerate(((-82,122,.84,.48),(66,122,.81,0.),
                                          (209,129,1.08,.53),(-187,129,1.14,.04))):
        stride=(step+phase)%1
        rear=j<2
        bound=sin(pi*sat((stride-.42)/.58))
        pitch=9-19*sat(stride/.42)+24*bound*bound
        column_leg(x,y-(23 if rear else 41)*bound,z,pitch,stride<.43)
    with at(-9-10*extension,-4+21*sin(tau*step),1+extension*.1,-3+6*sin(tau*step)):tab(-1)
    P("M-244 -163 L-135 -200 319 -167 346 -156 342 100 244 146 -244 134Z",M,K,6.7)
    F("M-237 -156 L-127 -198 313 -165 341 -152 234 -141Z",H)
    F("M230 -127 L339 -153 343 94 253 140Z",D)
    F("M239 -135 L308 -146 260 -125 317 -132 261 -107 313 -116 253 -89Z",G)
    nib(246,-63,-21,93,3.7,11,5.5,ASH)
    nib(262,101,-27,68,2.4,7,4.4,ASH)
    with at(48,-22-19*sin(tau*step),1.09,-10+6*cos(tau*step)):tab(1)
    P("M-247 -162 L-122 -159 18 -161 186 -156 241 -153 243 21 241 25 244 30 244 137 157 142 130 139 -80 146 -246 135 -249 71 -246 58Z",H,K,6.6)
    F("M-242 -156 L-172 -157 -206 -148 0 -150 -13 -144 137 -148 69 -126 84 -133 -111 -115 -114 -106 -223 -89 -236 -16Z",W)
    F("M243 -150 L233 99 220 88 220 111 127 103 157 115 55 105 82 115 -53 111 -28 122 -173 110 -169 103 -243 87 -244 134 -109 141 239 138Z",ASH)
    F("M203 -148 L226 -137 201 -128 215 -123 188 -105 210 -112 202 -87 230 -118 223 -26 238 -66 239 -149Z",G)
    F("M-246 -63 L-226 -79 -235 -45 -226 -56 -240 29 -245 13Z",G)
    F("M-225 127 L-158 130 -182 125 -24 139 17 143 -89 146 -234 136Z",COAL)
    F("M147 135 L238 126 236 96 230 103 237 57 246 27 245 136Z",COAL)
    scuff([(-245,118),(-248,-51),(-246,-163),(-87,-161),(57,-158),(240,-153)],6.5)
    scuff([(243,-151),(244,-35),(244,133),(62,142),(-93,146),(-239,135)],7.5,K,91)
    nib(-242,66,-59,30,2.3,8,4.2,D)
    nib(163,128,-45,47,2.6,10,4,D)
    nib(217,-22,-55,28,1.7,5,3.3,M)
    nib(-203,100,-19,24,1.22,7,3.65,COAL)
    for i,j in ((-1,-1),(1,1)):
        eye(143*i,-72+3*j,1.07+.05*i,2*i)
    # A torn, black under-edge and a small amount of dry-brush scoring.
    scuff([(-198,9),(-188,-1),(-145,-12)],2.1,M)
    blade((-200,3),(-138,-16),1.75,COAL)
    scuff([(62,79),(73,68),(84,71),(100,52)],2.3)
    blade((80,72),(104,54),1.3,M)
    burr(-32,126,58,-10,10,rnd(2),2.5,COAL,2.3)
    for m in (-1,1):
        rivet(213*m,-139,1.15)

@recorded
def saddle():
    """Strapped to the slab. A narrow roll and footplates keep the boots off its face."""
    E(26,-173,177,22,D)
    P("M-152 -178 L-86 -209 -49 -279 -8 -325 67 -328 106 -303 164 -209 207 -164 123 -158 -103 -160Z",K,K,5)
    P("M-72 -232 L-59 -310 -27 -329 69 -323 94 -284 103 -243 123 -195 -88 -192Z",COAL,K,4)
    F("M-51 -303 L8 -279 88 -311 71 -267 105 -196 -66 -190 -40 -258Z",D)
    I("M-72 -201 L-49 -250 2 -229 88 -263 98 -199 M-103 -181 L106 -180",3.7,H)
    P("M-78 -182 L-59 -261 -16 -272 32 -267 72 -248 83 -170 7 -150Z",K,G,2.6)
    I("M-68 -183 L-49 -249 36 -246 65 -229 74 -179 7 -163Z",2.1,M)
    for j in range(5):
        blade((-40+17*j,-196),(-37+19*j,-167),2.4,G)
    P("M-19 -262 L4 -283 31 -257 12 -230 -14 -238Z",D,H,2)
    with at(5,-253,.39):rosette()
    for m in [-1,1]:
        with at(13,0,m,0,1):
            P("M70 -177 L85 -184 153 -185 170 -172 170 -162 76 -162Z",D,K,4)
            I("M77 -173 L162 -173 M101 -169 L170 -169",2.4,H)
            P("M80 -163 L74 -150 61 -148 63 -164",K,K,3)
    nib(-53,-221,112,31,1.62,6,4,H)

def emperor(step=0,pull=.5,takeoff=0,mounted=True):
    """One frame of reference for seat, stirrups, breast rings and both reins."""
    dip=sin(tau*step*2-.8)
    hip=(19,-308+7*dip-14*pull)
    flex=6*dip+17*pull
    ride=pose((35+flex,-159),(58+flex*1.37,-244+5*dip,1+9*pull),
              (112+flex,-147,182,-87,151,-48),(-62+flex,-145,-169,-113,-81,-67),
              (158,19,113,112,4),(-112,46,-118,119,1),156)
    d=Actor(1,*hip,ride,1,-1,0,True,level=2,turn=1,wind=None,
            shout=.35+.46*pull,bite=.84,headsize=1.02,
            gear=('fist','fist'),arms=(.95,1.04))
    # The near and far forearms angle towards their own reins.
    d.lock(0,(-100-28*pull,-394+12*dip),elbow=(-168,-407+13*dip))
    d.lock(1,(63-23*pull,-388-14*dip),elbow=(137,-426-16*pull))
    if mounted:
        with at(*hip,-1,0,1):
            train((0,0),ride[0],(-681,-4+67*dip),v.t)
    citadel(step,takeoff)
    if not mounted:return
    saddle()
    # Thigh runs forward, knee out, shin back, heel resting on the plate.
    for m in (-1,1):
        knee=(15+m*(131 if m<0 else 121)-15,-275-7*m+6*dip)
        heel=(15+m*(112 if m<0 else 127),-202+3*m)
        leg((hip[0]+m*33,hip[1]+5),(knee,heel,-2),True,0,1,(1.18,1.12,.98),True)
        x=heel[0]-14
        I(f'M{x-25} -200 L{x-20} -172 {x+16} -171 {x+25} -201',6.2,K)
        I(f'M{x-25} -198 L{x-18} -173 {x+17} -173 {x+24} -200',2.6,H)
        qink((x-18,-187),(x,-216),(x+18,-183),4,H)
    for i,m in enumerate((-1,1)):
        tip=plus(d.wrist(i),unit(d.point(d.q[i+2][1]),d.wrist(i)),33)
        chainlink((213*m,-139),tip,8.3,13+9*(1-pull),1,12,True)
    d.draw(nolegs=True)

def charge(u=1.57):
    """A low tracking shot. Fixed buildings and broken tiles recede down one roof."""
    from summon import roof
    stride=.76*u
    ground=653+13*sin(u*3)
    t=uat(u,0,2.84)
    z=.67+.34*(1-punch(t*1.85))+.27*S(u,1.94,2.94)
    bank=-5+6*S(u,1.62,2.96)
    x=732-171*t
    y=ground-z*(241+13*sin(2*tau*stride))
    roof(646-475*u,.64,ground,-7,2,.31,(),0,398,873)
    v.sun=(443,159,143)
    v.fury=.32;v.etch=1.16
    v.blur=.014+.057*S(u,2.14,2.84)
    v.center=(x-81,y-197)
    racing((774,278),116,W,.93,.91,(1,.63),385)
    racing((726,330),86,K,1.3,1,(1,.67),99)
    floor_shadow(x,ground,z,394,48,.9)
    for k in range(6):
        dt=u-k*.5/.76
        side=-1 if not k%2 else 1
        p=(x+z*199*side+284*dt,ground-6)
        if 0<=dt<=1.65:
            shower(p,.42*dt,.91,34,1.98,139+k,-18,54,893)
    with at(x,y,z,bank):
        emperor(stride,.4+.47*B(u,.38,2.84))
    for k in range(6):
        dt=u-k*.5/.76
        if 0<=dt<1.05:chips((x+z*199*(-1 if not k%2 else 1)+284*dt,ground),dt,.74,73+k,32)
    score(563,322,622,-19,76,1.23,W,192,25)
    if u<.43:v.drag=(-21*(1-S(u,0,.44)),1)
    if u>2.54:v.drag=(-24*S(u,2.54,2.84),-2)

def feather_tail(swing_angle=0,extend=1):
    """Long guard hairs make this read as a retriever at silhouette size."""
    with at(129,111,extend,swing_angle,1):
        tail=("M-40 -18 Q106 -5 159 -89 L164 -74 174 -123 182 -110 "
              "Q215 -252 277 -265 L268 -254 Q316 -294 375 -264 L353 -257 372 -254 "
              "Q326 -251 321 -218 L311 -222 309 -188 302 -197 311 -153 294 -166 "
              "Q321 -115 270 -51 L280 -80 255 -45 249 -53 Q236 -27 213 -15 L223 -39 186 -9 201 -16 172 14 175 0 122 36 144 14 "
              "Q54 52 -19 36Z")
        P(tail,H,K,5.2)
        with clip(tail):
            F("M-55 5 Q90 7 190 -107 L186 -86 222 -154 215 -118 Q257 -230 341 -262 L280 -198 293 -203 273 -134 313 -199 268 -81 339 -119 235 21 33 76 -74 57Z",ASH)
            F("M44 24 Q173 6 225 -69 L220 -49 281 -135 269 -75 309 -95 271 -26 293 -43 188 33 91 54Z",COAL)
            F("M132 16 L197 -18 186 -5 239 -55 228 -37 268 -92 250 -70 290 -153 245 -85 255 -115 210 -51 225 -79 164 -14Z",G)
            F("M141 -93 Q230 -150 249 -210 L241 -175 270 -232 273 -220 Q331 -265 379 -262 L312 -317 157 -194Z",W)
            for a,b,c in [((75,-11),(139,-13),(211,-140)),((153,1),(234,-30),(265,-105)),((216,-156),(257,-244),(312,-250)),((255,-110),(279,-151),(293,-178))]:
                qink(a,b,c,2.3)
            for i in range(6):
                qink((241+i*4,-22),(292+i*3,-74),(294+i*2,-119),1.8)
            nib(264,-170,-62,39,1.88,6,4.3,M)
            nib(248,-65,142,57,2,8,5.1,K)
        qink((172,-133),(179,-174),(210,-208),3.54)
        qink((175,-154),(183,-211),(255,-253),2.03)
        qink((310,-90),(309,-54),(269,-29),3.79)
        qink((319,-94),(316,-64),(294,-42),1.75)


def mitten(x,y,z,far,turn):
    with at(x,y,z,turn):
        P("M-32 -86 L33 -86 33 27 38 24 36 48 41 57 39 76 32 79 33 87 14 85 6 89 -24 88 -39 85 -41 72 -36 51 -41 57 -35 31Z",G if far else H,K,5.2)
        F("M-32 -86 L33 -86 33 35 28 29 20 53 18 38 8 49 6 37 -13 54 -12 41 -37 59Z",M if far else ASH)
        F("M-37 69 L-29 58 -27 64 -16 57 9 55 31 61 14 62 19 66 -24 72 -31 75 -39 83Z",H if far else W)
        F("M-39 78 L-29 82 -25 77 -19 83 12 80 25 69 35 67 38 57 42 80 33 85 10 85 1 89 -37 89Z",COAL)
        I("M-21 85 Q-24 78 -19 70 M2 85 Q5 73 1 69 M25 82 L27 76",2.9)
        nib(23,23,124,22,1.58,5,4,D)
        nib(-34,67,-47,11,1.78,3,2.92,D)


def velvet_ear(m,flop=0):
    # The same squared tab hinges down around its inner top corner.
    with at(198*m,-95,m,(12+flop)*m,1):
        P("M-21 12 L-11 -4 16 -12 104 -9 117 -3 119 23 114 32 121 37 124 83 117 78 114 129 107 123 109 143 99 139 89 160 75 152 62 163 60 156 29 171 29 161 4 167 10 155 -11 155 -7 143 -19 133 -18 75Z",M,K,5.7)
        F("M-14 141 L-11 16 5 5 42 -10 77 -5 88 1 67 6 93 13 40 7 54 19 23 10 11 27 5 54 -1 45 -2 107 -7 96 -8 136Z",G)
        F("M-9 142 L10 148 23 134 18 145 43 138 51 115 56 129 78 99 71 130 99 109 95 93 100 99 106 41 113 54 119 32 124 86 116 77 115 128 107 124 109 143 97 138 90 155 75 151 61 162 60 154 29 170 29 157 3 165 11 154 -10 155Z",D)
        F("M6 145 L18 38 21 49 26 15 40 30 55 11 75 24 88 8 97 16 86 75 80 51 70 106 69 82 44 131 47 109 32 128 39 99Z",ASH)
        F("M1 22 L19 -5 102 -9 47 -3 62 -1 21 4Z",H)
        I("M36 8 Q14 11 11 55 M88 17 Q99 20 94 60 M47 80 L40 105 39 98 28 124 M80 36 L76 63 M62 99 L57 114 M22 143 L38 117",1.75,D)
        nib(85,98,116,40,2.1,7,5.7,COAL)
        nib(108,41,91,46,1.62,5,3.9,K)
        nib(25,8,126,21,1.64,4,4.4,D)
        scuff([(-14,16),(-9,2),(15,-10),(94,-10),(113,-7)],5)
        if m>0:stitch(56,53,.87,-3)
        else:
            blade((61,8),(39,75),3.81)
            blade((46,7),(33,50),2.35)


def velvet(blink=0):
    P("M-215 -131 L-199 -145 -115 -145 -80 -150 -86 -145 -51 -146 -19 -158 -22 -151 6 -160 0 -152 32 -149 37 -144 122 -145 120 -148 195 -144 212 -138 219 -116 217 -78 222 -81 214 16 221 4 215 68 226 66 211 126 203 123 205 138 177 135 168 150 150 143 133 159 129 147 99 156 100 144 66 161 68 147 47 164 35 149 9 167 8 152 -21 174 -17 159 -61 167 -57 154 -73 161 -91 148 -119 160 -121 150 -151 155 -148 142 -181 152 -175 140 -210 140 -207 129 -216 123 -221 102 -214 104 -224 62 -217 66 -220 -63 -215 -60Z",H,K,5.7)
    F("M-209 -116 L-197 -139 -94 -142 -105 -137 -49 -143 -15 -146 0 -153 -4 -146 128 -142 184 -141 195 -134 134 -124 147 -120 8 -114 21 -107 -101 -113 -77 -106 -181 -103 -168 -96 -201 -81Z",W)
    F("M-205 -107 L-186 -102 -168 -64 -172 -70 -161 -14 -154 -20 -148 8 -166 4 -109 78 -111 65 -70 82 -101 35 -69 46 -58 20 -13 55 39 27 75 67 121 45 111 58 163 24 145 24 167 4 170 -30 180 -10 183 -79 199 -123 210 -135 218 -87 200 119 162 138 119 127 98 143 74 130 -70 128 -98 147 -151 135 -197 131 -211 68Z",G)
    for m in [-1,1]:
        with at(0,0,m,0,1):
            F("M101 14 Q168 27 183 -29 L171 -27 194 -91 208 -98 208 -34 218 2 212 21 212 61 225 65 214 85 201 69 202 82 187 67 184 86 169 51 167 67 149 39 147 56 130 27Z",ASH)
            F("M82 33 L108 35 127 54 124 41 163 87 163 67 192 93 187 106 207 108 172 129 133 99 129 116 107 86 107 105 84 78Z",W)
            F("M25 51 L56 64 78 95 71 72 96 96 88 72 119 104 106 102 141 137 125 133 128 144 98 139 102 153 93 140 59 128Z",ASH)
            qink((34,-109),(77,-117),(133,-113),1.73,M)
            scuff([(172,57),(185,81),(183,59),(207,91)],2.8)
            nib(144,-7,23,22,1.44,6,3.3,COAL)
            nib(69,79,27,25,2.22,6,3.4,COAL)
            nib(196,106,44,28,1.9,5,4.2,K)
            nib(93,-128,13,19,1.3,4,4.6,ASH)
    scuff([(-208,-135),(-184,-145),(-104,-144)],4.2)
    scuff([(73,-144),(162,-146),(202,-142),(214,-132)],4.8)
    blade((-38,-142),(3,-163),2.46,K)
    blade((-24,-130),(38,-149),1.39,M)
    for m in (-1,1):
        eye(124*m,-65,.98,0,True,blink)


def muzzle(tilt=0,parcel=True,pendulum=0):
    # The top jaw occludes the handle. Gravity keeps the seal hanging down.
    P("M-58 34 L-54 62 -38 79 3 90 37 82 52 62 54 30Z",K,K,3.4)
    if parcel:
        with at(0,55,1,-.8*tilt+3+pendulum):
            with at(5,101,1.12):seal(True)
    elif parcel is False:
        P("M-25 48 L31 50 28 84 Q24 108 0 108 Q-28 109 -25 77Z",ASH,K,3.3)
        qink((1,60),(-1,76),(3,88),2)
    F("M-72 22 Q-66 -3 -43 2 L-31 -15 10 -20 41 -8 54 3 78 20 62 44 57 55 42 63 13 60 0 54 -13 62 -43 64 -61 51Z",BONE)
    for m in (-1,1):
        with at(0,0,m,0,1):
            F("M10 50 L25 48 18 56 36 51 34 56 53 46 51 38 67 23 61 52 50 62 25 62 1 55Z",G)
            qink((0,53),(58,84),(66,32),4.5)
            qink((43,0),(62,2),(71,21),1.73)
            for x,y in ((23,25),(32,20),(41,27),(30,35),(45,38)):
                E(x,y,1.93,1.81,D)
            for i in range(3):
                qink((43,27+i*6),(77,22+i*6),(98+7*i,8+i*14),1.43)
    P("M-29 -8 L-21 -14 19 -14 31 -9 30 6 15 19 2 23 -18 17 -30 8Z",D,K,4)
    F("M-22 -8 L-15 -11 17 -11 24 -7 8 -6 6 -1 -16 0Z",M)
    I("M-22 -6 L-17 -9 12 -9",3.12,W)
    F("M-26 6 L-13 5 -1 18 10 8 26 3 20 17 0 24 -19 17Z")
    seg(0,21,0,54,K,4.83)



def suspension(x,y,z,tilt,wheel):
    # A single attachment for the teeth and the hand that takes over the load.
    a=-.8*tilt+3+wheel
    px,py=add((0,55),rot((5,101),a))
    return add((x,y),rot((px*z,py*z),tilt)),1.12*z,tilt+a


def expect(f):
    """Last bound, weight transfer, then a single head cock. Frames at 30 fps."""
    # Movement towards the lens is linear in world depth during the bound.
    flight=sat((f-2)/11)
    lift=4*flight*(1-flight)
    z=1.22/(1+.83*(1-flight))
    x=640+(-23-59*flight)*z
    near=353+221*z
    compression=12*B(f,-2,2)+27*B(f,13,19)
    bounce=-10*B(f,19,27)+4*B(f,27,32)
    breathe=S(f,29,36)*2.5*sin(.32*f)
    raise_head=12*S(f,33,43)
    flinch=B(f,69,80)
    raise_head+=14*B(f,59,71)-9*flinch+8*S(f,76,83)
    offset=compression+bounce+breathe-raise_head-85*lift
    y=near+(-243+offset)*z
    lean=4*B(f,0,12)-3*B(f,13,22)+2.3*B(f,24,36)-8*S(f,35,43)+1.35*B(f,43,49)
    lean+=3.5*B(f,60,73)+9*S(f,70,81)-2*B(f,82,90)
    blink=max(B(f,12,16),B(f,31,35),B(f,71,76))
    # Momentum carries the seal past its lowest point when the muzzle stops.
    wheel=7*B(f,1,10)-9*B(f,10,17)+6*B(f,17,25)-2.8*B(f,25,31)
    wheel+=4.4*B(f,36,42)-4*B(f,42,49)+1.4*B(f,49,57)
    flap=-37*B(f,4,15)+10*B(f,15,21)-7*B(f,21,27)+3*B(f,27,33)
    flap+=-6*B(f,69,76)+5*B(f,76,83)
    wag=sin(f*.503-.3)+.12*sin(f*1.006+.43)
    tail=6+7*B(f,0,19)+wag*(10-3*S(f,30,46))
    reach=.91+.089*cos(.503*f)-.12*lift

    floor_shadow(x,near-26*z,z,245-25*lift,37,.83-.51*lift)
    for m in (-1,1):
        floor_shadow(x+159*m*z,near,z,69,8.5,.88-.79*lift)
        floor_shadow(x+79*m*z,near-40*z,z,53,7,.87-.78*lift)

    with at(x,y,z):
        feather_tail(tail,reach)
        for m in [-1,1]:
            # After impact the paws keep the same contact coordinates.
            front=243-1.05*87-offset-85*lift-16*lift*lift
            rear=203-.82*87-offset-85*lift-27*B(f,2,16)
            mitten(78*m,rear,.82,True,m*(3-20*lift))
            mitten(166*m,front,1.05,False,m*(-6+15*lift))
        with at(0,0,1,lean):
            velvet(blink)
            for m in (-1,1):
                velvet_ear(m,flap-lean*m*.77+1.45*sin(.47*f+m))
            muzzle(lean,f<74,wheel)
    if 13<=f<=23:
        for m in (-1,1):
            p=(x+183*m*z,near-4)
            shower(p,(f-13)/30,.43,10,.65,375+m,-90+66*m,37,1580)
            steam(p,(f-13)/30,.44,66*m,183+m,4,84)
    return suspension(x,y,z,lean,wheel)


def stain(x,y,z,amount=1):
    with at(x,y,z):
        rent((-64,0),143*amount,21,8,aspect=.24)
        if amount>0:
            with at(3,0,amount,0,amount):
                F("M-186 -17 L-121 -26 -52 -25 -72 -31 23 -29 72 -23 131 -28 105 -18 172 -12 113 -8 196 1 118 5 87 18 112 21 -78 25 -42 19 -161 17 -149 7 -199 3 -108 -5 Z",K)
                blade((-95,-8),(113,-15),2.46,ASH)
                blade((69,8),(143,1),1.78,H)
                blade((-101,13),(-41,16),1.8,G)
                E(-182,-7,15,2.26,K)
                E(146,11,7.1,2.31,K)

def returning(f):
    Stage(540,1.26,643,353,-9+9*S(f,75,89),4,.60,close=True)
    stain(628.4,500.33,1.12*1.22/1.83)
    leaves(v.t,11,-41,4341)
    v.sun=(816,111,120)
    v.etch=.96
    v.fury=.11+.1*B(f,2,16)
    v.center=(547,299)
    v.focus=.36
    v.dark=.072
    rubble(106,599,.67,140,17,91,2,.13)
    socket=expect(f)
    rubble(1064,702,.9,287,14,84,2,.21)
    return socket


