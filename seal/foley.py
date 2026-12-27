"""Original short physical sound effects. No samples, music or speech in these stems."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np
from beats import FPS, PERIOD, LENGTH, HOLD, RELEASE, when, CUP, STAMPS
RATE=24000
COUNT=LENGTH*RATE//FPS

class Soundstage:
    def __init__(self):
        self.rng=np.random.default_rng(75190)
        self.fx=np.zeros((COUNT,2),'f')
        self.r=self.rng.uniform
    def track(self,b,s,amp,pan=0,delay=0):
        a=round((when(b)+delay)*RATE)
        if a<0:s=s[-a:];a=0
        n=min(len(s),COUNT-a)
        if n<1:return
        p=np.clip(pan,-.96,.96)
        k=s[:n]*amp
        self.fx[a:a+n,0]+=k*np.sqrt(1-p)
        self.fx[a:a+n,1]+=k*np.sqrt(1+p)
    def time(self,d):return np.arange(round(d*RATE),dtype=np.float32)/RATE
    def noise(self,t,stride=1):
        k=len(t)
        if stride==1:return self.rng.standard_normal(k,dtype=np.float32)
        return np.interp(np.arange(k)/stride,np.arange(k//stride+2),
            self.rng.standard_normal(k//stride+2)).astype('f')
    def sweep(self,t,f):
        return np.sin(np.cumsum(6.283185307179586/RATE*f,dtype=np.float64)).astype('f')
    def strike(self,b,amp=.34,pan=0,deep=1,hard=1):
        t=self.time(1.27*deep)
        k=t/deep
        body=self.sweep(t,(59+178*np.exp(-k*27))/deep)*np.exp(-k*7.13)
        bottom=self.sweep(t,(44+97*np.exp(-k*63))/deep)*np.exp(-k*5.25)
        crunch=.56*self.noise(t,11)*np.exp(-k*13.72)+hard*.72*(self.noise(t,2)+.32*self.noise(t))*np.exp(-k*47)
        s=(1-np.exp(-1901*t))*np.tanh(1.19*(body+.76*bottom+crunch))
        self.track(b,s,amp,pan,-.004)
        self.track(b,s*.26,amp,-pan,.021)
    def snap(self,b,amp=.21,pan=0,wood=0):
        t=self.time(.294)
        x=self.noise(t,4)*np.exp(-84*t)
        fc=183 if wood else 113
        s=self.sweep(t,fc+507*np.exp(-61*t))*np.exp(-28*t)
        a=1-np.exp(-2201*t)
        s+=.47*x+.38*self.noise(t,2)*np.exp(-94*t)
        if wood:
            s+=.42*np.sin(6.283185*t*597)*np.exp(-29*t)
        self.track(b,np.tanh(a*s),amp,pan)
    def passby(self,b,amp=.205,pan=.51,d=.39,weight=1):
        t=self.time(d)
        u=t/d
        a=self.noise(t,int(9*weight))*1.4+.54*self.noise(t,3)
        hiss=self.noise(t)-self.noise(t,4)
        base=self.sweep(t,(75+154*(1-u)**3)/weight)
        s=np.tanh(.81*a+.1*hiss+.52*base)*np.sin(np.pi*u)**2.8
        if pan>=0:l=1-u;r=u
        else:l=u;r=1-u
        self.track(b,s*l,amp*1.36,-abs(pan),-.64*d)
        self.track(b,s*r,amp*1.36,abs(pan),-.64*d)
    def chink(self,b,amp=.142,freq=1420,pan=0,long=.9):
        # Damped, inharmonic modes of metal or ceramic.
        t=self.time(long*1.1)
        k=t/long
        s=.51*self.noise(t)*np.exp(-t*172)
        for p,g,h in [(1,1.,6.8),(1.291,.32,7.9),(2.661,.57,9.1),(3.88,.314,11.62),(5.312,.17,14.47)]:
            if freq*p>=RATE*.453:break
            s+=g*np.sin(6.283185307*t*freq*p)*np.exp(-k*h)
        self.track(b,s*(1-np.exp(-2311*t)),amp,pan)
    def chip(self,b,amp=.106,n=38,span=.89,stone=1,pan=0):
        for i in range(n):
            r=self.r
            f=r(560,3511) if stone==1 else r(1271,4111) if stone==2 else r(227,861)
            t=self.time(r(.065,.298))
            p=r(-.78,.78)*.89+pan*.35
            j=r(.016,1)**1.82
            s=np.sin(6.283185*t*f)*.38+self.noise(t,1 if stone==2 else 3 if stone else 8)*.66
            if stone==2:s+=.46*np.sin(6.283185*t*f*1.79)
            s*=np.exp(-t*r(24,109))*(1-np.exp(-t*2097))
            self.track(b,s,r(.31,.96)*amp*(1-.61*j),p,.014+j*span)
    def peel(self,b,amp=.13,d=1.04,pan=0):
        # A periodic tearing envelope, deformed by isolated arcing contacts.
        t=self.time(d)
        a=(.54*self.noise(t,24)+.64*self.noise(t,5)+.371*self.noise(t))*self.noise(t,316)
        s=a*(.52+.44*np.sin(6.283*t*91))**3
        self.track(b,np.tanh(1.6*s)*np.sin(np.pi*t/d)**.51,amp,pan)
        for j in range(int(39*d)):
            x=self.time(self.r(.028,.067))
            k=self.noise(x,1)+self.noise(x,5)
            self.track(b,k*np.exp(-x*177),amp*self.r(.27,.69),self.r(-.77,.77),self.r(0,d))
    def rumble(self,b,d=1.21,amp=.158):
        t=self.time(d)
        for m in [-1,1]:
            a=self.noise(t,161)+.36*self.noise(t,39)+.093*self.noise(t,4)
            self.track(b,np.tanh(a)*np.sin(np.pi*t/d)**.773,amp*.786,m*.629)
    def knell(self,b,amp=.167,pan=0,scale=1):
        t=self.time(3.76/scale)
        for i,(hz,r,decay) in enumerate([(124.19,1,1.71),(167.22,.27,1.58),(295.7,.76,1.19),
            (314.09,.25,2.04),(424.84,.42,1.71),(546.73,.289,1.85),(795.33,.32,1.43),
            (1568.73,.18,3.07),(2511.9,.16,5.17),(3872.19,.18,7.26),(5204.39,.114,7.44)]):
            p=pan if i%2 else -pan*.71
            s=np.sin(6.283185*t*scale*hz)*np.exp(-t*decay*scale)
            s*=1-np.exp(-t*573)
            self.track(b,s,r*amp,p)
            if i<7:
                s=np.sin(6.283185*t*scale*(hz+self.r(.4,2.66)))*np.exp(-t*decay*scale*1.29)
                self.track(b,s,.254*r*amp,-p,.011)
        self.strike(b,amp*1.61,pan,1.05,.61)
    def spray(self,b,amp=.143,d=.96,wet=True):
        t=self.time(d)
        a=(1-np.exp(-t*37))*np.exp(-3.77*t/d)
        for j in [-1,1]:
            s=(self.noise(t,2)*.32+self.noise(t,7)*.52+self.noise(t,25)*.61)
            s*=a*(1+.48*self.noise(t,480))
            self.track(b,np.tanh(s),amp,j*.61)
        if wet:
            for j in range(int(73*d)):
                t1=self.time(.116)
                f=self.r(221,2131)
                s=self.sweep(t1,f*(1+t1*16))*np.exp(-t1*53)
                self.track(b,s,amp*self.r(.098,.54),self.r(-.83,.83),self.r(.02,.85)*d)
    def bubble(self,b,amp,pan):
        t=self.time(.23)
        f=self.r(127,591)
        s=self.sweep(t,f*(1+4.6*t)**1.74)*np.exp(-24*t)*(1-np.exp(-157*t))
        self.track(b,s,amp,pan)

    def mixdown(self):
        out=self.fx
        # Two short reflections in the cloister. Longer tails stop before the held picture.
        for delay,frac in [(1257,.139),(2573,.084),(4319,.036)]:
            out[delay:]+=frac*out[:-delay,::-1]
        a=HOLD*RATE//FPS
        z=RELEASE*RATE//FPS
        out[a-2400:a]*=np.linspace(1,0,2400)[:,None]
        out[a:z]=0
        out[z:z+240]*=np.linspace(0,1,240)[:,None]
        out[-11230:]*=np.linspace(1,0,11230)[:,None]
        print('FX, mix bus: raw pK %.2f dBFS, rms %.2f dBFS'%
            (20*np.log10(np.max(np.abs(out))),10*np.log10(np.mean(out*out))),flush=True)
        return .851*np.tanh(out*1.12)


    def register(self,b,index):
        # The same wooden block with a cold collar, heavier at each return.
        pan=[-.07,.09,-.08,.065,0][index]
        self.passby(b-.21,.14+.023*index,-.27,.24+.026*index,.89)
        self.strike(b,.47+.024*index,pan,1+.062*index,1.04)
        self.snap(b+.002,.206,pan,1)
        self.strike(b+.046,.22,-pan,1.34,.21)
        self.chink(b+.017,.131,803-41*index,-pan,.83)
        if index in [3,4]:self.knell(b+.03,.091,pan,.85)
        if index!=2:
            self.chip(b,.086,24,.54,0,pan)
            self.rumble(b,.86+.16*index,.156)
    def rubber(self,b):
        # Two short friction chirps as the soft plastic folds and releases.
        t=self.time(.194)
        k=t/.194
        f=1526+814*np.sin(k*3.59)-835*k+44*np.sin(173*t)+27*self.noise(t,77)
        wave=self.sweep(t,f)+.29*self.sweep(t,f*2.022)
        env=(1-np.exp(-t*133))*(1-k)**.47*(.34+.59*np.sin(k*3.54)**2)
        self.track(b,np.tanh(1.4*(wave+.17*self.noise(t)))*env,.269,-.05)
        self.bubble(b+.39,.081,.08)
    def hoof(self,b,a,p):
        self.snap(b,a*.67,p,1)
        t=self.time(.18)
        s=(self.sweep(t,314+397*np.exp(-t*96))+.46*self.noise(t,4))*np.exp(-28*t)*(1-np.exp(-t*2300))
        self.track(b,s,a*.94,p)
        self.strike(b,a*.69,p,.54,.81)
    def leaf(self,b,a,p,d=.14):
        # Sparse paper flexes cut through the heavier impacts.
        t=self.time(d)
        k=t/d
        s=self.noise(t,3)*.34+self.noise(t)*.68
        s*=np.sin(np.pi*k)**1.12*(.86+.27*self.noise(t,91))*(.68+.22*np.cos(t*132))
        self.track(b,s,a,p)
        self.track(b,s,a*.53,-p*.4,d*.29)
    def glass(self,b,a,p):
        self.chink(b,a,2429,p,.39)
        self.chip(b,a*.59,28,.49,2,p)
        self.snap(b,a,p)
    def thump(self,b,p=0,a=.32,hard=1,deep=.75):
        self.passby(b-.177,a*.41,-p if p else .27,.238,deep)
        self.strike(b,a,p,deep,hard)
        self.snap(b+.012,a*.49,p)
    def debris(self,b,p=0,a=.325,wood=0):
        self.thump(b,p,a*1.03,1.03,1.07)
        self.chip(b,.102,47,.74,wood,p)
        self.chip(b+.24,.061,22,.58,1,p)
        self.rumble(b,1.07,a*.36)
        self.peel(b,.074,.37,p*.65)


def perform():
    a=Soundstage()
    # Clock is shared with the actor track. These are impacts and cuts, in beats.
    for j,b in enumerate(STAMPS):a.register(b,j)
    a.chink(-1.41,.068,2117,-.12,.42)
    a.passby(-.42,.129,.34,.37,.83)
    a.spray(1.33,.131,.59)
    a.chink(2.61,.078,1822,.16,.56)
    for j in range(3):a.chink(4.42+j*.19,.063,1289+j*238,-.23,.25)
    a.leaf(5.79,.145,.34,.239)
    for j in range(5):a.snap(7.78+.378*j,.124+.014*j,-.47+.18*j,1)
    a.passby(9.46,.217,.74,.53)
    a.chink(10.31,.097,2643,.25,.37)
    a.spray(11.88,.128,.53,False)
    a.thump(13.77,-.21,.236,.71,.63)
    a.passby(15.43,.214,-.61,.71,1.3)
    a.debris(16.58,-.12,.357)
    a.peel(18.74,.115,.66,-.24)
    a.chink(21.37,.119,1657,.28,.41)
    a.passby(22.92,.217,.42,.39,1.16)
    for b,x,v in [(24,.11,.418),(26.79,-.21,.32),(28.83,.14,.255)]:a.thump(b,x,v,1.07,.91)
    a.passby(31.08,.154,.63,.62,1.38)
    a.chink(32.46,.12,849,-.13,.41)
    a.chip(34.71,.071,36,.81,1,-.11)
    a.peel(36.83,.177,.44,.03)
    for j in range(4):a.snap(37.11+j*.114,.165-j*.023,(-1)**j*.43)
    a.thump(39.41,.12,.32)
    a.thump(41.46,.02,.44,1.13,1.15)
    a.spray(41.55,.136,.57,False)
    a.passby(43.39,.153,.26,.68,1.07)
    a.debris(46.38,-.19,.311,1)
    a.passby(48.8,.174,-.73,.72)
    a.peel(49.37,.065,.51,.45)
    a.thump(50.96,-.18,.259)
    a.thump(53.11,.24,.35)
    for j in range(5):
        a.chink(54.79+j*.19,.096-j*.007,a.r(790,2083),-.45+j*.11,.42)
    a.snap(55.51,.237,-.16)
    a.rumble(55.81,1.63,.212)
    a.knell(56.61,.102,-.06,1.012)
    # Two-beat gallop under the chain. The deflected seal lands before the forepaw.
    a.passby(56.59,.157,-.63,.43,1.08)
    for j,b in enumerate((57.21,57.49,58.28,58.55,59.3,59.54)):
        a.strike(b,.146-.036*(j%2),.54-j*.105,.87,.36)
        a.snap(b+.035,.051,.33-j*.086,1)
    a.passby(59.34,.162,-.81,.84,1.32)
    a.leaf(59.71,.13,.42,.21)
    a.thump(60.334,-.27,.19,.92,.58)
    a.chink(60.338,.107,1105,-.26,.36)
    a.thump(61.0,-.08,.327,1.04,1.18)
    a.chip(61.065,.067,19,.33,1,-.16)
    a.peel(61.14,.058,.47,-.27)
    a.snap(62.94,.126,.2,1)
    a.peel(63.61,.131,.68,-.26)
    a.spray(65.47,.214,1.81)
    a.debris(66.98,.02,.428,1)
    a.rumble(67.29,1.01,.174)
    # Eight short irregular guard contacts, with a longer valley after the last.
    for i,dt in enumerate((0,.53,.98,1.48,2.03,2.46,2.98,3.49)):
        ang=(-1)**i
        a.thump(69.5+dt,.26*ang,.245 if i%4==0 else .172,.88,.51+.037*(i%3))
    a.thump(73.62,.19,.379,1.12,1.021)
    a.passby(75.79,.164,-.57,.49,.83)
    a.thump(77.39,-.24,.34)
    a.snap(78.32,.173,.06,1)
    a.debris(79.37,-.07,.398)
    a.passby(82.23,.154,.35,.971,1.42)
    a.debris(84.04,.19,.374,1)
    for f0 in (698,1320):a.chink(84.84,.076,f0,.28,.86)
    a.snap(86.48,.077,-.04,1)
    a.leaf(87.8,.097,.16)
    # Keep the menagerie quiet enough that a small motion reads as a joke.
    a.chip(89.94,.032,42,.36,0)
    for dt in [.67,1.43,2.38]:
        for j in range(4):
            x=(-1)**j*.36
            a.snap(89.84+dt+.16*j,.094-.009*j,x,1)
    a.leaf(93.42,.061,-.47,.21)
    a.hoof(96.22,.177,.23)
    a.rumble(97.16,2.89,.155)
    for i in range(4):
        for d,p in ((.02,-.35),(.47,.3)):
            b=98.5+(i+d-.33)/.63
            if 98.5<b<102.63:a.hoof(b,.189+.012*i,p)
    for dt,p in [(.083,-.27),(.383,.21),(.533,.39)]:
        b=102.63+dt/.67
        a.hoof(b,.254,p);a.chip(b,.068,16,.31,1,p)
    a.chink(104.97,.077,1838,.2,.39)
    a.peel(106.47,.107,.68,-.17)
    a.thump(108.4,-.23,.346,1,1.12)
    a.thump(109.37,.24,.223)
    a.thump(111.96,-.07,.305)
    a.passby(113.58,.169,-.44,.6,.94)
    for j,b in enumerate((114.82,115.87,116.77,118.4,121.24)):
        a.thump(b,.16*(-1)**j,.219+.026*j,.91,.57+.08*j)
    # The rail is loaded by the back foot, then gives way as the kick clears it.
    a.strike(119.69,.177,-.3,.66,.86)
    a.snap(119.7,.155,-.32,1)
    a.peel(119.88,.069,.256,-.29)
    a.snap(120.41,.167,-.31,1)
    a.chip(120.42,.056,21,.57,0,-.32)
    a.passby(120.9,.116,.41,.26,1.14)
    a.debris(122.55,.03,.339)
    a.leaf(124.89,.106,-.37,.184)
    a.passby(127.93,.211,.22,.506,1.14)
    a.strike(CUP,.144,-.03,.71,.46)
    a.rubber(CUP+.075)
    a.thump(130.95,.07,.346)
    a.bubble(132.91,.093,.07)
    a.thump(133.69,-.27,.306)
    a.passby(135.25,.15,.38,.39,.75)
    a.chink(136.33,.108,1161,.26,.31)
    a.leaf(138.58,.144,-.06,.13)
    # A pause for the bilingual plate. mixdown gates the reverb as well.
    a.leaf(145.53,.195,-.36,.225)
    a.peel(145.72,.132,.51,-.19)
    a.passby(147.72,.13,.51,.35)
    a.thump(148.19,.22,.227)
    for j in range(6):
        a.chink(148.11+j*.11,.082,a.r(798,2092),-.31+j*.13,.29)
    a.snap(150.14,.195,-.35)
    a.thump(151.665,.06,.357,1.09,.87)
    a.passby(153.49,.179,.45,.52,1.19)
    a.debris(155.14,.31,.359)
    a.snap(156.95,.128,.21,1)
    a.chip(156.95,.046,19,.68,0)
    a.chink(158.21,.122,738,0,.89)
    a.leaf(160.37,.137,.32)
    a.knell(162.74,.094,.16,.83)
    # Wood follows the six sockets in the masonry, two receding rows.
    a.rumble(163.89,1.32,.148)
    for j,b in enumerate((164.25,164.59,164.88,165.17,165.45,165.65)):
        p=(-1 if j%2==0 else 1)*(.53-.049*j)
        a.strike(b,.189-.011*j,p,.83,.71)
        a.chip(b+.024,.057,14,.37,1,p)
        a.snap(b+.104,.087,p,1)
    a.peel(166.83,.091,.388,-.28)
    a.passby(167.79,.12,-.51,.339)
    # Six different materials and six different rhythms in the same space.
    # LeCun tears the seals, the two loops pull tight at the wrists.
    a.thump(168.293,-.18,.258,.89,.62)
    a.leaf(168.54,.126,.23,.211)
    a.peel(168.88,.107,.319,-.21)
    a.passby(169.85,.151,.65,.36,.72)
    a.snap(170.24,.204,.14,1)
    a.leaf(170.26,.14,-.41,.198)
    a.thump(170.51,.14,.192,.69,.64)
    a.passby(171.43,.208,-.61,.346,1.09)
    # The lightly ringing arm of the balance tilts, crown strikes, far pan lifts.
    a.thump(172.47,.29,.278,.86,.96)
    a.chink(172.58,.092,1432,.27,.514)
    a.snap(173.23,.131,.24)
    a.chink(173.29,.089,873,.19,.26)
    a.passby(174.67,.148,-.27,.32,.93)
    a.thump(174.91,-.35,.34,.81,1.17)
    a.knell(174.915,.091,-.31,1.342)
    a.passby(175.38,.175,.61,.467,.66)
    # Delicate latch on the chip. Eight thin glass planes, then the first break.
    a.snap(176.76,.135,-.13)
    a.chink(176.79,.082,2246,-.138,.42)
    for j in range(8):
        a.chink(177.58+.12*j,.037,a.r(1354,2574),(-1)**j*(.24+.074*j),.26)
    a.passby(178.96,.093,.3,.19)
    a.thump(179.19,.14,.302)
    a.glass(179.208,.139,.18)
    # A shard is caught and used again, twice, in opposite directions.
    a.snap(180.51,.16,-.31)
    a.chink(180.527,.102,1648,-.29,.319)
    for b,p in ((181.59,-.64),(182.18,.66)):
        a.passby(b,.183,p,.266,.57)
        a.snap(b,.123,p*.4)
        a.glass(b+.072,.083,p*.73)
    a.chip(183.09,.053,21,.348,2,.19)
    a.snap(183.19,.172,.24,1)
    a.leaf(184.51,.063,-.16,.192)
    # One thumb and four locks. The first click is dry and close to the listener.
    a.snap(185.32,.202,-.065,1)
    a.chink(185.35,.072,1207,.026,.162)
    for j in range(4):
        p=(j-1.5)*.337
        a.snap(185.34+.08*j,.086,p,1)
        a.strike(186.8+.082*j,.175-.011*j,p,.94,.61)
        a.peel(186.84+.082*j,.066,.221,p)
    a.peel(185.67,.063,.156,.08)
    a.chink(186.04,.082,1554,.14,.262)
    a.chip(187.03,.044,23,.37,0,-.08)
    for j in range(3):a.snap(187.25+.211*j,.081,-.25+.137*j)
    # Soft fabric in the hug. Keep daylight between the two pats on the back.
    a.leaf(188.81,.069,.19,.219)
    a.strike(189.55,.126,.064,.66,.31)
    a.leaf(189.56,.082,.16,.156)
    for b in (190.02,190.38):
        a.snap(b,.107,.06)
        a.leaf(b+.024,.057,.14,.107)
    a.passby(190.97,.122,-.34,.394,.87)
    a.strike(191.58,.178,-.11,.64,.68)
    a.snap(191.68,.115,-.11,1)
    # The carved flower, a tug on the cuff, heel, fist, frame, exit and chain.
    a.chink(192.53,.097,837,.01,.49)
    a.leaf(192.948,.138,-.19,.154)
    a.snap(193.10,.126,-.148)
    a.strike(193.645,.243,-.24,.77,.85)
    a.chip(193.664,.054,15,.34,1,-.22)
    a.passby(194.28,.148,.56,.381,1.05)
    a.thump(194.59,.07,.416,1.17,1.018)
    a.snap(194.85,.182,.18,1)
    a.peel(194.865,.107,.47,.146)
    a.chip(195.27,.082,32,.69,0,.33)
    a.passby(196.46,.131,.62,.319,1.01)
    a.debris(197.12,.11,.36,0)
    a.strike(198.33,.241,.31,1.15,.51)
    a.chip(198.37,.064,26,.716,0,.34)
    a.passby(199.08,.148,-.54,.43,.794)
    a.passby(201.36,.134,-.64,.71,1.21)
    for j in range(5):a.chink(202.36+j*.142,.054,a.r(817,1653),-.31+.124*j,.214)
    a.snap(203.22,.176,.21)
    a.chink(203.25,.135,792,.22,.418)
    a.thump(205.32,-.18,.29)
    a.thump(206.7,.2,.336)
    a.thump(208.63,-.18,.31)
    a.passby(210.14,.147,.28,.47,1.16)
    a.spray(212.24,.201,2.71)
    a.rumble(213.06,2.91,.184)
    # Re-use the side of each coffin as its joint opens again under the flood.
    for j in range(6):
        a.strike(213.58+j*.105,.082,(-1)**(j+1)*(.53-.049*j),.91,.19)
    a.snap(215.2,.154,-.24,1)
    a.chip(215.216,.067,38,1.1,0,-.22)
    a.peel(217.23,.128,.45,.14)
    a.thump(217.51,.04,.287,.73,1.19)
    a.chink(219.46,.114,847,.32,.48)
    a.spray(221.67,.143,1.68)
    a.thump(222.98,-.03,.402,1.06,1.08)
    a.passby(224.21,.173,-.51,.389,1.23)
    a.thump(225.5,-.14,.306)
    a.snap(226.98,.118,-.076)
    a.leaf(227.27,.091,-.138,.31)
    a.passby(227.49,.149,.61,.59,1.13)
    a.passby(228.935,.176,.35,.401,1.27)
    a.debris(229.218,.04,.444,1)
    a.thump(230.98,.24,.288)
    a.thump(231.59,-.19,.244)
    a.thump(232.101,.12,.36,1.16,.91)
    a.chink(233.59,.063,1683,.09,.3)
    a.passby(235.03,.221,.88,.37,.82)
    a.strike(236.01,.222,-.18,.68,1.18)
    for j,dt in enumerate((0,.317,.471)):a.chink(236.01+dt,.107*.7**j,784,-.13,.28)
    a.chip(236.01,.062,22,.38,1)
    # These exact cels are shared with the mouth and hand attachment.
    from beats import beat,tick
    dog=tick(236.62)
    at=lambda i:beat((dog+i)/FPS)
    a.snap(at(3),.082,.412)
    a.snap(at(6),.074,-.153)
    a.bubble(at(10),.054,-.198)
    a.snap(at(25),.091,-.047,1)
    a.chink(at(26),.073,1061,.01,.383)
    a.leaf(at(34),.081,.14,.246)
    a.passby(at(42),.066,-.11,.28,.682)
    a.strike(at(47),.136,-.107,.54,.39)
    a.snap(at(48),.082,-.13)
    a.chip(at(48),.036,9,.19,1)
    a.chink(at(78),.05,1848,.031,.47)
    a.leaf(at(94),.079,-.49,.24)
    a.snap(at(107),.142,-.12)
    a.chink(at(108),.063,963,-.14,.296)
    a.leaf(at(113),.112,-.41,.228)
    a.glass(247.55,.073,.24)
    for j in range(4):a.snap(248.47+j*.31,.122+.013*j,-.63+.42*j,1)
    cue=lambda f:beat(f/FPS)
    # Empty square. A blow is intercepted at the rim before the block is turned.
    a.leaf(cue(3227),.093,.016,.192)
    a.peel(cue(3233),.06,.21,.21)
    a.passby(cue(3244),.108,.37,.35,.72)
    a.chink(cue(3251),.064,1325,.24,.28)
    a.passby(cue(3257),.16,-.42,.252,1.18)
    a.thump(cue(3263),-.07,.347,.89,.76)
    a.snap(cue(3264),.106,-.19)
    a.chink(cue(3265),.082,996,.055,.4)
    a.peel(cue(3276),.095,.353,.27)
    a.passby(cue(3281),.147,-.54,.412,.87)
    a.chip(cue(3285),.051,18,.35,1,.59)
    a.thump(cue(3293),.1,.19,.74,.76)
    a.leaf(cue(3298),.067,-.27,.18)
    a.passby(cue(3307),.082,-.11,.201,.58)
    # A single bare fingertip. The fifth strike itself is registered by STAMPS above.
    a.leaf(cue(3326),.066,-.192,.271)
    a.snap(cue(3335),.101,-.047)
    a.chink(cue(3336),.072,1830,-.021,.262)
    a.peel(cue(3341),.08,.271,.3)
    a.chink(cue(3348),.062,723,.33,.195)
    a.snap(cue(3357),.068,.29,1)
    a.snap(cue(3365),.17,.27)
    a.chink(cue(3366),.139,1295,.31,.73)
    a.thump(cue(3372),.41,.302,.68,1.08)
    a.chip(cue(3372),.083,25,.51,1,.38)
    a.strike(cue(3375),.178,.17,.77,.62)
    a.snap(cue(3380),.176,.06,1)
    a.chip(cue(3382),.091,17,.27,1,-.19)
    a.spray(cue(3384),.094,.42,False)
    # In the coda the whale crowd stirs on the left, the loose link lands at centre.
    a.rumble(cue(3394),1.86,.088)
    for i in range(7):a.bubble(cue(3395+2*i),.028,-.72+i*.09)
    a.leaf(cue(3402),.063,-.48,.19)
    a.knell(cue(3411),.125,-.24,.94)
    a.chink(cue(3411),.064,1719,-.192,.89)
    a.chink(cue(3448),.054,1660,.035,.46)
    a.snap(cue(3448),.029,.01)
    a.chink(cue(3454),.029,2318,.028,.32)
    a.chink(cue(3459),.013,2481,.019,.26)
    return a.mixdown()

