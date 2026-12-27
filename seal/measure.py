"""Check the physical camera move in the encoded frames, separately from both title lines."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
import json, csv, argparse
from finish import FFMPEG, release, sp, WORK, advise
from beats import HOLD, RELEASE, FPS
from rostrum import offset, STRENGTH
import numpy as np
import cv2 as cv

cv.setNumThreads(1)
if hasattr(cv, 'ocl'): cv.ocl.setUseOpenCL(False)
# Layout coordinates independent of the delivery size.
BOXES={
    'eyes':  (310,133,498,287),
    'hand':  (519,344,742,469),
    'glasses': (784,150,1026,340),
    'halo': (52,77,297,308),
    'zh':    (398,503,893,545),
    'ja':    (161,549,1103,594),
}

def track(ref, gray, key):
    pts, original=ref
    if key.endswith(('zh','ja')):
        # Keep only the bright glyphs. Reject changes in the art behind the text.
        gray=cv.threshold(gray,170,255,cv.THRESH_TOZERO)[1]
    if original is None:
        pts=cv.goodFeaturesToTrack(gray,64,.016,7.0,blockSize=5)
        if pts is None or len(pts)<6:raise RuntimeError(f'No usable corners in {key}')
        return (pts,gray), (0.0,0.0)
    p1,ok,err=cv.calcOpticalFlowPyrLK(original,gray,pts,None,winSize=(21,21),maxLevel=1,
            criteria=(cv.TERM_CRITERIA_EPS | cv.TERM_CRITERIA_COUNT,18,.001))
    d=(p1-pts).reshape(-1,2)[ok.ravel()!=0]
    if len(d)<len(pts)//2:raise RuntimeError(f'Lost track of {key}')
    return ref, tuple(np.median(d,axis=0))

def measure(source,w,dest,first=HOLD,verify=True):
    dest.mkdir(exist_ok=True,parents=True)
    h=w*9//16
    k=w/1280
    boxes={name:tuple(round(x*k) for x in area) for name,area in BOXES.items()}
    n=RELEASE-HOLD
    cmd=FFMPEG+['-ss', f'{(first-1)/FPS:.9f}', '-c:v','h264_cuvid','-i',source,
        '-map','0:v:0','-an','-frames:v',str(n+2),'-fps_mode','passthrough',
        '-c:v','rawvideo','-threads','1','-pix_fmt','nv12','-f','rawvideo','-']
    tracks=[]
    refs={name:(None,None) for name in boxes}
    ms=[]; boundaries=[]; prev=None
    with sp.Popen(cmd,stdout=sp.PIPE) as q:
        for j in range(-1,n+1):
            data=q.stdout.read(w*h*3//2)
            if len(data)!=w*h*3//2:raise RuntimeError(f'Decode stopped at {first+j}')
            luma=np.frombuffer(data,dtype=np.uint8,count=w*h).reshape(h,w)
            small=luma[::12,::12].astype('float32')
            ms.append(float(small.mean()))
            if j in (0,n):boundaries.append(round(float(np.mean(np.abs(prev-small))),2))
            prev=small
            if not 0<=j<n:continue
            row=[]
            for name,(x1,y1,x2,y2) in boxes.items():
                patch=np.ascontiguousarray(luma[y1:y2,x1:x2])
                refs[name],delta=track(refs[name],patch,name)
                row.append(delta)
            tracks.append(row)
        if q.wait():raise RuntimeError('Hardware decode failed')
    points=np.asarray(tracks)
    art=np.median(points[:,:4,:],axis=1)
    expect=k*np.array([offset(HOLD+j) for j in range(n)])
    expect-=expect[0]
    def magnitude(values):return np.linalg.norm(values,axis=-1)
    def peak(values):return float(magnitude(values).max())
    with open(dest/'motion.csv','w',encoding='utf-8',newline='') as out:
        rows=csv.writer(out)
        rows.writerow(['frame','target_x','target_y','measured_x','measured_y','mean_y']+
                [name+'_'+axis for name in boxes for axis in ('x','y')])
        for j in range(n):
            rows.writerow([first+j]+[round(float(x),4) for x in [*expect[j],*art[j],ms[j+1],*points[j].ravel()]])
    summary=dict(first=first,last=first+n-1,frames=n,
        range_px=np.ptp(art,axis=0).round(3).tolist(),
        step_px=round(peak(np.diff(art,axis=0)),4),
        acceleration_px=round(peak(np.diff(art,n=2,axis=0)),4),
        max_tracking_error_px=round(peak(art-expect),4),
        region_disagreement_px=round(peak(points[:,:4,:]-art[:,None,:]),4),
        zh_drift_px=round(peak(points[:,4,:]),4),ja_drift_px=round(peak(points[:,5,:]),4),
        brightness_jump=round(float(np.max(np.abs(np.diff(ms[1:-1])))),4),
        cut_difference=boundaries,
        cut_deltas=[round(abs(ms[1]-ms[0]),2),round(abs(ms[-1]-ms[-2]),2)])
    print('Motion',source.name, json.dumps(summary),flush=True)
    (dest/'motion.json').write_text(json.dumps(summary,indent=2))
    advise(source)
    if verify:
        assert np.max(np.abs(np.ptp(art,axis=0) - np.ptp(expect,axis=0)))<.45
        assert summary['step_px']<1.2*k*STRENGTH+.2
        assert summary['acceleration_px']<.45*k*STRENGTH+.2
        assert summary['max_tracking_error_px']<.38
        assert summary['region_disagreement_px']<.55
        assert max(summary['zh_drift_px'],summary['ja_drift_px'])<.25
        assert summary['brightness_jump']<1.95
        assert min(summary['cut_difference'])>18.
        assert max(summary['cut_deltas'])<32.
    return summary

