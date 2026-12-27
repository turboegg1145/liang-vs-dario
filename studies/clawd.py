"""Hand-inked Clawd studies. The live film's scene table stays untouched.

From the repository root:
python studies/clawd.py --ids 0 1 --width 1920 --png --folder .work/clawd
python studies/clawd.py --lo 2 --hi 62 --width 1920 --budget 0.35 --cq 15 --out .work/clawd/pup.mp4

Frame 0 is the mounted pose, frame 1 is the waiting pose.
The 60 frames starting at 2 form a separate, silent movement test.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'seal'))
from ink import v, layer
from clawd import charge, returning


def keys(t):
    i=round(t*30)
    if i==0:
        charge()
    else:
        # 1 is the retrieval key. [2,62) is the independent two-second test.
        f=46 if i==1 else i-2
        v.t=(f+2)/30
        returning(f)


if __name__=='__main__':
    import make
    make.scene.story=keys
    make.aside=lambda _:None
    try:
        make.main()
    finally:
        layer.cache_clear()
