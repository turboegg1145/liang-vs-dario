from silence import silence
from lastwrit import lastwrit
from returning import returning
from deluge import deluge
from reversal import reversal
from seventh import seventh
from bench import bench
from petition import petition
from iconostasis import tablet
from decoy import decoy
from falling import falling
from ride import ride
from vault import vault
from gutter import gutter
from summon import summon
from lever import lever
from stone import stone
from prologue import *
def story(t):
    b=beat(t)
    v.fury=.168
    v.etch=1.06
    if frame(t)<tick(16.5):start(b)
    elif frame(t)<tick(34.5):stone(b)
    elif frame(t)<tick(50.5):lever(b)
    elif frame(t)<tick(69.5):summon(b)
    elif frame(t)<tick(83.5):gutter(b)
    elif frame(t)<tick(98.5):vault(b)
    elif frame(t)<tick(114.5):ride(b)
    elif frame(t)<tick(129):falling(b)
    elif frame(t)<tick(139):decoy(b)
    elif frame(t)<tick(145.5):tablet(b)
    elif frame(t)<tick(168):petition(b)
    elif frame(t)<tick(192):bench(b)
    elif frame(t)<tick(200):seventh(b)
    elif frame(t)<tick(211.5):reversal(b)
    elif frame(t)<tick(228):deluge(b)
    elif frame(t)<tick(244):returning(b)
    elif frame(t)<tick(258):lastwrit(b)
    elif frame(t)<tick(300):silence(b)
    else:raise RuntimeError('Unpainted scene at beat %f'%b)
