from figures import *
from action import *
def model(t):
    v.etch=.66;v.mode=2
    grad(0,0,0,720,1280,720,['aeaeb4',W,G])
    for i in range(3):
        x=425*i
        with clip(polyarc([(x+45 if i else -100,-15),(x+470 if i<2 else 1390,-15),(x+388 if i<2 else 1390,740),(x-37 if i else -100,740)],0)):
            rect(-10,-10,1290,745,[H,W,'b6b6bc'][i])
            with at(x+205,355,.99):
                halo(0,0,224+i*8,0,-11+i*19,alpha(K,.39))
                bust(1,0,-19,1.43,[-3,-2,-7][i],i,2,smirk=.21 if i==1 else .05,anger=.22 if i<2 else .75,look=-1,flip=1 if i!=1 else -1)
        if i:
            seg(x+44,-40,x-40,760,K,8)
            blade((x+54,0),(x-37,687),3,W)
