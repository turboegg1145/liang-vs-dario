"""An ink-pool insert. The bob, asymmetric lace and gesture are from the supplied stills."""
from ink import *
from quill import cut,burr,stones
from grips import digit
from regalia import SALT, ASH, COAL

def iris(x,y,s,m,look):
    with at(x,y,s*m,3*m,s):
        hull="M-40 -4 Q-28 -31 -8 -29 Q18 -33 37 -2 L41 13 Q12 28 -26 19Z"
        P(hull,W,K,2.3)
        with clip(hull):
            F("M-44 8 Q-9 -31 44 5 L32 -44 -49 -49Z",ASH)
            with at(4+m*look,-8):
                E(0,0,18,24,D,K,2)
                P("M-14 4 Q-4 16 14 5 Q12 22 0 22 Q-13 19 -14 4Z",G,None)
                E(0,-5,6,15,K)
                E(-6*m,-4,5.1,5.7,W)
                E(9*m,11,2.7,2.3,W)
                blade((-3,20),(-7,11),2.7,W)
            qink((-43,6),(-29,-49),(12,-25),5,K)
        F("M-44 -22 L-35 -17 -41 -30 -30 -22 Q-6 -47 24 -22 L41 5 Q12 -34 -13 -23 Q-31 -16 -37 -1Z")
        I("M-42 -3 Q-28 -45 12 -30 M-31 19 L-10 23 22 21",1.9)
        qink((-34,26),(-18,32),(23,26),2.9,ASH)
        for j in range(4):blade((-31+j*7,32),(-43+j*7,42),1.64,M)

@recorded
def ribbon():
    P("M-49 85 L40 79 64 102 98 100 105 126 132 177 100 165 78 173 46 189 -38 165 -135 205 -172 167 -163 116 -110 85Z",D,K,4)
    F("M-66 99 L28 112 75 91 69 127 32 155 -17 162 -92 137Z")
    P("M-70 59 L44 67 42 98 25 117 -6 131 -58 97Z",G,K,3)
    F("M-63 78 L46 83 37 97 24 113 -17 108Z",ASH)
    P("M-73 95 Q-39 133 -2 119 L46 101 48 133 13 154 -48 147Z",K,G,1.7)
    for j in [-1,1]:
        with at(-11,143,j,4,1):
            P("M0 -8 Q22 -23 49 -21 L44 9 58 37 10 22 4 11Z",COAL,K,3)
            blade((7,4),(36,-16),5,G)
    E(-11,146,12,16,M,K,3)
    E(-15,138,5,5,H)
    for j in range(5):
        with at(-121+j*11,101+j*8,1,37):
            ring(0,0,8,11,M,2.6)
    nib(-69,116,48,25,1.61,7,3.8,H)

@recorded
def hairback():
    P("M-68 -106 C-109 -100 -129 -51 -135 4 Q-140 55 -208 114 L-171 92 Q-191 126 -178 150 Q-169 113 -127 102 Q-169 141 -167 173 Q-143 143 -85 115 L-48 141 -43 103 46 94 Q72 128 49 175 Q80 149 86 101 Q90 129 73 163 Q114 139 109 73 Q161 41 108 -49 L85 -92Z",BONE,K,3.1)
    F("M-108 -35 L-132 24 -162 80 -141 68 -188 120 -130 100 -122 115 -166 155 Q-113 104 -72 125 L51 95 63 122 61 155 81 133 91 89 90 118 85 152 Q131 91 94 -29Z",ASH)
    F("M-103 28 Q-104 67 -166 98 L-113 79 -120 103 -94 91 -55 140 -45 78 61 80 69 151 85 73 103 51 86 32Z",D)
    qink((-119,-42),(-129,56),(-190,94),3,H)

def visage(look):
    jaw="M-85 -16 Q-81 -93 -26 -99 L70 -72 92 -26 Q100 11 83 50 Q72 79 36 102 Q-26 96 -66 56Z"
    P(jaw,W,K,3.17)
    F("M-64 12 L-39 40 -35 51 -16 76 22 93 44 98 34 105 -29 90 -80 56Z",G)
    # Real lace cutouts instead of an opaque black patch on the eyes.
    lace="M-96 -58 Q-47 -90 15 -58 Q57 -75 104 -37 L86 18 93 63 64 48 37 23 -12 39 -75 32Z"
    P(lace,COAL,K,2.39)
    with clip(lace):
        for j in range(-14,19):
            qink((j*8-77,-77),(j*8+12,11),(j*8+38,63),1.46,H)
            blade((j*9+35,-58),(j*9-46,51),2,K)
        for j in range(10):
            with at(-46+10*j,24+7*cos(j*.39),.74,9*j):
                ring(0,0,6,11,K,3)
    F("M-58 8 L-38 21 24 16 22 -10 39 -2 42 15 91 5 80 19 57 21 85 43 41 29 34 16 -3 32 -55 28Z")
    iris(-16,4,1,1,look)
    iris(66,-1,.727,-1,look)
    I("M31 13 L46 30 42 35 M48 32 L50 37",1.58,M)
    P("M9 69 Q20 54 47 55 Q54 71 41 83 Q14 86 9 69Z",D,K,2.63)
    P("M12 73 Q23 62 42 72 L39 79 27 82 18 80Z",G,K,1.14)
    blade((18,58),(45,56),5,W)
    I("M14 84 Q25 90 38 85",1.37,ASH)
    P("M-55 11 Q-41 29 -46 62 Q-53 71 -56 61 Q-51 48 -55 11Z",alpha(W,.83),M,.97)

@recorded
def bangs():
    hair="M-110 59 Q-121 -71 -74 -104 Q-37 -146 13 -134 C67 -146 112 -87 104 -17 L96 28 88 66 94 4 77 -43 78 -17 58 -42 61 -13 43 -51 48 -5 Q24 -41 16 -79 Q14 -31 -14 -7 L-5 -41 -24 -20 -18 -74 Q-60 -59 -58 60 Q-59 119 -24 139 Q-71 133 -79 57 Q-84 116 -69 164 Q-124 109 -98 -2Z"
    P(hair,BONE,K,3.21)
    with clip(hair):
        F("M-105 -6 L-90 -50 -103 63 -85 31 -85 86 -75 144 -45 152 -118 168Z M-68 38 L-66 83 -41 135 -27 60 -26 -17 -9 -26 -26 7 6 -17 16 -61 48 -6 22 -70 69 -23 56 -68 105 10 86 77 109 6 109 143 -74 181Z",G)
        F("M-99 25 L-99 74 -82 126 -101 97 -95 146 -78 153 -68 192 -123 173 -118 27Z M-3 -30 L13 -56 -7 11 41 -5 66 30 92 24 87 66 80 79 -36 76Z",M)
        F("M-99 -76 L-72 -98 -76 -86 -42 -104 -48 -96 16 -105 87 -84 103 -63 61 -73 -13 -81 -52 -70 -45 -77 -103 -46Z",W)
    I("M-115 -6 Q-89 -90 -39 -117 M-91 77 Q-109 -51 -30 -127 M-21 -117 Q-49 -103 -65 27 M10 -130 Q-18 -130 -22 -33 M13 -124 L18 -76 M32 -110 Q69 -79 70 -22 M73 -84 Q95 -52 98 -11 M-79 40 L-75 -13",1.66,ASH)
    qink((-86,24),(-78,87),(-57,106),2.6,W)
    F("M-61 41 Q-61 119 -41 135 L-68 111 -76 51Z",ASH)
    nib(-98,62,67,51,1.42,6,3.67,M)

def echo(u):
    ribbon()
    with at(0,6-9*u,1,-4+5*u):
        hairback()
        visage(-4+10*u)
        bangs()
    # Clasped dark cuffs at the bottom of the pool.
    for m in [-1,1]:
        with at(-47+68*m,151,m,-13*m,1):
            P("M-35 61 L-25 8 -13 -20 20 -17 48 78 6 53Z",D,K,4)
            for j in range(4):
                x=-42+12*j
                digit([(6,4+j*6),(x+12,-16+j*4),(x,-32+j*3),(x-2,-34+j*3)],6,False)

# Source remains outside the repository. Coordinates are in a 992 x 558 gate.
REF = Path(__file__).resolve().parents[1]/"refs/04_uika_golden_retriever/uika_saki_chan_meme.jpg"
SILHOUETTE = (
    "M316 356 Q364 310 393 306 L405 263 Q400 250 403 239 "
    "C412 213 440 191 452 138 L459 93 Q466 61 491 41 "
    "Q516 19 554 23 Q604 17 631 54 C656 89 661 194 646 243 "
    "L635 260 628 267 630 235 622 240 615 289 611 317 "
    "L615 327 614 359 529 359 524 407 308 402 Z"
)
# Sample a real cel through the water, with a wave moving out from the paw.
# Work in linear offsets in the terrace plane, then filter to four ink values.
REFLECT = """
uniform shader cel;
uniform float2 dims;
uniform float u;
half light(float2 p){
    half3 c=cel.eval(p*dims).rgb;
    // Keep the violets in the eyes a stop darker when printed in monochrome.
    return dot(c,half3(0.25,0.62,0.13))-.91*max(0.,c.b-c.g);
}
half4 main(float2 q) {
    float2 d=(q-float2(441.,280.))*float2(1.,1.65);
    float r=length(d);
    float a=r-349.*u;
    float f=exp(-.0004*a*a);
    float pulse=f*sin(.168*a);
    float2 p=q + float2(0.55*sin(q.y*.19+3.*u),0.) + pulse*float2(1.8,2.6);
    half lum=light(p);
    half mean=(light(p+float2(1.3,0))+light(p-float2(1.3,0))+
               light(p+float2(0,1.05))+light(p-float2(0,1.05)))*.25;
    half s=clamp(lum+2.12*(lum-mean),0.,1.);
    half v=.025+.20*smoothstep(.09,.23,s)+.23*smoothstep(.275,.42,s)+
           .26*smoothstep(.49,.69,s)+.194*smoothstep(.78,.89,s);
    // Fine offset hatching fades in the paper-white portions of the hair.
    float line=sin(q.x*.45+q.y*1.31+sin(.35*q.x));
    v-=.092*smoothstep(.7,.97,line)*smoothstep(.04,.2,s)*(1.-smoothstep(.63,.84,s));
    v+=.125*smoothstep(.42,.97,pulse);
    return half4(half3(clamp(v,0.,1.)),1);
}
"""

@lru_cache(1)
def source():
    if not REF.is_file():
        return None       # Reproducible pen-drawn version for a source-only checkout.
    pic=sk.Image.MakeFromEncoded(sk.Data.MakeFromFileName(str(REF)))
    if pic is None or abs(pic.width()/pic.height()-16/9)>.01:
        raise ValueError("Unrecognised Uika still "+str(REF))
    effect=sk.RuntimeEffect.MakeForShader(REFLECT)
    builder=sk.RuntimeShaderBuilder(effect)
    builder.setChild("cel",pic.makeShader(samplingOptions=sk.SamplingOptions(sk.FilterMode.kLinear)))
    builder.setUniform("dims",sk.V2(pic.width()/992,pic.height()/558))
    return builder

def waterlight(u):
    brush=source()
    if brush is None:
        with at(0,13,1.72,1,1.51):
            echo(u)
        return
    brush.setUniform("u",float(u))
    with at(4,-8,2.08,3,1.76):
        with at(-550,-160):
            v.c.drawPath(path(SILHOUETTE),sk.Paint(Shader=brush.makeShader(),AntiAlias=True))
            I(SILHOUETTE,2.73,K)
            # Brush tails at the edge of the reflection run back into the pool.
            blade((458,107),(473,59),1.9,ASH)
            blade((451,145),(429,189),1.81,G)
            blade((413,228),(398,259),1.7,H)
            blade((599,39),(622,60),1.7,ASH)
            blade((644,250),(638,272),1.62,G)
            blade((401,151),(528,150),1.42,K)
            blade((598,253),(679,249),1.31,K)

def pool(frame):
    """A brief reflection occupying only the irregular footprint of the spilled ink."""
    u=S(frame,7,24)
    t=frame-7
    with at(755,298,1,-4):
        water="M-599 45 Q-423 6 -444 -38 L-524 -93 -366 -107 -366 -171 -295 -172 Q-371 -286 -72 -253 L61 -299 172 -249 394 -250 336 -221 428 -192 376 -143 523 -125 423 -76 561 -11 353 28 432 68 505 110 326 124 310 164 458 174 207 222 255 263 38 273 -194 237 -232 206 -418 211 -367 187 -516 155 -391 89Z"
        g=rnd(4327)
        for x,y,m in [(-502,-126,-1),(-292,-221,-1),(422,-139,1),(368,159,1),
                      (-475,46,-1),(136,211,1),(-309,198,-1),(-404,109,-1)]:
            burr(x,y,m*92,-18,9,g,2.63,K,6.03)
            stones(g,x+43*m,y+33,137,76,27,D)
            for j in range(11):
                a,b=x+g.uniform(4,154)*m,y+g.uniform(-25,36)
                E(a,b,g.uniform(3,11),g.uniform(1.1,4),K)
        P(water,K,K,8)
        with clip(water):
            waterlight(u)
            g=rnd(711)
            for i in range(27):
                x=g.uniform(-556,433)
                y=g.uniform(-243,268)
                blade((x,y),(x+g.uniform(77,316),y-3),2.2,alpha(ASH,.69))
            # The small ellipses originate at the metal base beneath her chin.
            for i in (0,1,2,3):
                r=66+93*i+86*u
                ring(-218,215,r*1.54,r*.43,alpha(W,.41) if i in (0,3) else alpha(K,.71),2.5 if i%2 else 5.2)
            qink((-574,-98),(-132,-134),(390,-114),2,alpha(W,.4))
            qink((-417,-192),(13,-217),(433,-212),3,alpha(K,.84))
            fade=1-S(t,-.93,2)*S(t,17,12)
            rect(-656,-327,667,350,alpha(K,.71*fade+.06))
            if t>10:
                h=(t-10)*112
                ring(-218,215,h,h*.47,K,21)
                ring(-218,215,h+25,(h+25)*.47,G,3)
                ring(-218,215,h+48,(h+48)*.47,W,6.8)
    qink((162,218),(244,184),(492,193),2.07,H)
    qink((1036,429),(1161,409),(1250,425),2.61,G)

