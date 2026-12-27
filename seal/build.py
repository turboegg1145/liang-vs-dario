"""Batch the native GL render into short shots and trim the disk cache as we go."""
from pathlib import Path
from beats import *
import argparse,os,subprocess as sp,sys,time,json

ROOT=Path(__file__).resolve().parents[1]
WORK=ROOT/'.work'/'seven'
LIST=[0]+[tick(k) for k in [16.5,34.5,50.5,69.5,83.5,98.5,114.5,129,139,145.5,168,184,200,211.5,228,244,258]]+[LENGTH]
AMOUNT=len(LIST)-1
def advise(f):
    if not hasattr(os,'posix_fadvise') or not f.is_file():return
    try:
        with f.open('rb') as src:os.posix_fadvise(src.fileno(),0,0,os.POSIX_FADV_DONTNEED)
    except OSError:pass

def probe(f):
    s=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,nb_frames,r_frame_rate,duration','-of','json',str(f)])
    return json.loads(s)['streams'][0]
def okay(f,n,w):
    if not f.exists() or f.stat().st_size<512:return False
    try:
        data=probe(f)
        return int(data['nb_frames'])==n and data['width']==w and abs(float(data['duration'])-n/FPS)<.002
    except Exception:return False

def render(batch,style,w=1920,force=False,cq=16,budget=.43):
    path=WORK/(style+str(w))
    path.mkdir(exist_ok=True,parents=True)
    for j in batch:
        a,b=LIST[j:j+2]
        f=path/f's{j:02}.mp4'
        if not force and okay(f,b-a,w):
            print('existing',f.name,style,flush=True)
            continue
        tmp=path/f'render-{j:02}.mp4'
        print('start',time.strftime('%H:%M:%S'),style,w,a,b,f.name,flush=True)
        cmd=[sys.executable,'-u',str(ROOT/'seal'/'make.py'),'--lo',str(a),'--hi',str(b),'--width',str(w),'--out',str(tmp),'--budget',str(budget),'--cq',str(cq)]
        if style=='ink':cmd+=['--mono']
        sp.run(cmd,check=True,cwd=ROOT)
        if not okay(tmp,b-a,w):raise ValueError(f'Inconsistent stream: {tmp.name}')
        tmp.replace(f)
        advise(f)
        print('ready',style,j,round(f.stat().st_size/1048576,2),'MiB',flush=True)
    if all(okay(path/f's{j:02}.mp4',LIST[j+1]-LIST[j],w) for j in range(AMOUNT)):
        join(style,w)
def join(style,w,first=0,last=AMOUNT):
    path=WORK/(style+str(w))
    listing=path/'list.txt'
    listing.write_text(''.join(f"file 's{j:02}.mp4'\nduration {(LIST[j+1]-LIST[j])/FPS:.9f}\n" for j in range(first,last)))
    out=path/('picture.mp4' if first==0 and last==AMOUNT else 'reel.mp4')
    tmp=path/('join-'+out.name)
    sp.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i',str(listing),'-an','-c:v','copy','-video_track_timescale','15360',str(tmp)],check=True)
    assert okay(tmp,LIST[last]-LIST[first],w)
    tmp.replace(out)
    for j in range(first,last):advise(path/f's{j:02}.mp4')
    advise(out)
    return out
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--chunks',type=int,nargs='+',default=list(range(AMOUNT)),choices=range(AMOUNT))
    ap.add_argument('--style',choices=('ink',),default='ink')
    ap.add_argument('--width',type=int,default=1920)
    ap.add_argument('--cq',type=int,default=16)
    ap.add_argument('--budget',type=float,default=.43)
    ap.add_argument('--force',action='store_true')
    a=ap.parse_args()
    for style in (('ink','sky') if a.style=='both' else (a.style,)):
        render(a.chunks,style,a.width,a.force,a.cq,a.budget)

