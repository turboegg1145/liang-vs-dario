"""Pen layout of the two foreground designs. 0 is the sheet, 1 is the clean full pose.
python studies/dafeiyu.py --ids 0 1 --width 2560 --png --folder .work/sheets
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'seal'))
from ink import *
from dafeiyu import figure_at
from congregation import calf
from regalia import COAL

def proof(t):
    f=round(t*30)
    v.mode=2
    v.fury=.05
    v.etch=1.11
    rect(-100,-100,1420,828,W)
    if f==1:
        with at(201,-72,1.532):figure_at(.29)
        return
    g=rnd(269)
    wedge="M831 -47 L1500 -49 1500 891 479 810Z"
    with clip(wedge):
        rect(290,-109,1583,806,D)
        for j in range(64):
            a=g.uniform(0,762)
            blade((522,a),(g.uniform(891,1533),a-201),g.uniform(1,11),g.choice((K,COAL,M)))
        E(1012,311,349,349,BONE,K,5)
        ring(1012,311,358,358,H,2.1)
        with at(535,-48,1.89):figure_at(.32,.04,1.52,0,1)
    with at(-18,-46,1.46):
        E(254,487,149,12,G)
        figure_at(.18)
        calf(68,421,.58,6,.15,1)
    for j in range(5):
        x=492+g.uniform(-28,34)
        y=522-g.uniform(7,108)
        r=g.uniform(2.6,10)
        E(x,y,r,r,BONE,K,r*.13)
        blade((x-r*.8,y),(x-.4*r,y-r*.7),r*.24,M)

if __name__=='__main__':
    import make
    make.scene.story=proof
    make.aside=lambda _:None
    try:make.main()
    finally:layer.cache_clear()
