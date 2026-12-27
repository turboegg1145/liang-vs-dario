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
    a.passby(59.34,.162,-.81,.84,1.32)
    a.leaf(59.71,.13,.42,.21)
    a.thump(61.07,-.08,.26)
    a.chink(61.12,.117,1197,-.18,.35)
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
    a.rumble(163.85,1.31,.126)
    for j in range(6):
        a.strike(165.89+.26*j,.143+.013*j,(-1)**j*(.16+j*.05),.78,.86)
        a.chip(165.89+.26*j,.054,11,.28,1)
    # Hand strokes, creasing pages and then one exchange in each court.
    for i in range(6):
        b=168+4*i
        a.leaf(b-.08,.136,.45*(-1)**i,.237)
        a.snap(b+.04,.148,.14*(-1)**i,1)
        a.passby(b+1.455,.159,-.47*(-1)**i,.279,.77)
    for b,p in ((170.67,.21),(174.11,.05),(174.95,-.06),(178.55,.19),(182.16,-.18),(182.73,.24),(183.3,-.23),(186.93,.01),(190.79,.13)):
        a.thump(b,p,.275 if b<188 else .36)
    a.glass(178.66,.095,-.21)
    a.chink(186.93,.131,1136,.12,.61)
    a.leaf(192.04,.142,.11,.18)
    a.thump(194.59,.07,.405,1.17,1.018)
    a.peel(195.12,.097,.82,-.15)
    a.debris(198.34,.05,.427)
    a.passby(201.36,.134,-.64,.71,1.21)
    a.glass(203.26,.126,.22)
    a.thump(205.32,-.18,.29)
    a.thump(206.7,.2,.336)
    a.thump(208.63,-.18,.31)
    a.passby(210.14,.147,.28,.47,1.16)
    a.spray(212.24,.201,2.71)
    a.rumble(213.06,2.91,.184)
    a.chip(215.08,.067,38,1.1,0)
    a.peel(217.23,.128,.45,.14)
    a.thump(217.51,.04,.287,.73,1.19)
    a.chink(219.46,.114,847,.32,.48)
    a.spray(221.67,.143,1.68)
    a.thump(222.98,-.03,.402,1.06,1.08)
    a.passby(224.21,.173,-.51,.389,1.23)
    a.thump(225.5,-.14,.306)
    a.passby(227.49,.184,.61,.74,1.27)
    a.debris(229.218,.04,.465,1)
    a.thump(230.98,.24,.288)
    a.thump(231.59,-.19,.244)
    a.thump(232.101,.12,.36,1.16,.91)
    a.chink(233.59,.063,1683,.09,.3)
    a.passby(235.03,.221,.88,.37,.82)
    a.strike(236.01,.222,-.18,.68,1.18)
    for j,dt in enumerate((0,.317,.471)):a.chink(236.01+dt,.107*.7**j,784,-.13,.28)
    a.chip(236.01,.062,22,.38,1)
    a.snap(237.65,.079,-.2,1)
    a.chink(237.74,.071,1273,-.07,.374)
    for j in range(6):a.snap(238.97+j*.386,.067-.004*j,.34-.112*j,1)
    a.leaf(241.81,.064,.13,.16)
    a.chink(242.97,.048,2111,.03,.37)
    a.snap(245.01,.146,-.12)
    a.leaf(246.18,.126,-.41,.13)
    a.glass(247.55,.073,.24)
    for j in range(4):a.snap(248.47+j*.31,.122+.013*j,-.63+.42*j,1)
    a.passby(250.86,.114,.77,.41)
    for b,p in ((251.91,.12),(252.917,.21),(254.28,.09)):a.thump(b,p,.317,.98,.83)
    a.thump(255.82,.27,.228,.74,.74)
    a.chip(255.82,.061,17,.5,0,.25)
    a.snap(256.83,.149,.17,1)
    a.passby(257.97,.156,-.39,.24)
    a.snap(258.47,.126,.03,0)
    a.chink(258.91,.069,1781,.21,.33)
    a.leaf(259.67,.077,-.16,.196)
    a.chink(260.49,.074,2117,-.17,.36)
    a.passby(262.16,.099,.23,.31,.71)
    a.snap(263.21,.128,-.104,1)
    a.chink(263.23,.073,1397,-.104,.215)
    a.peel(263.59,.065,.18,.01)
    a.spray(264.39,.116,.44,False)
    a.rumble(264.6,1.12,.173)
    a.chink(265.51,.048,2087,.26,.69)
    return a.mixdown()

