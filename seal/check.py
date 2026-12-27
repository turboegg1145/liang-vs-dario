"""Packet timing, measured rostrum movement and a complete NVDEC review pass."""
import argparse,json
import subprocess as sp
from beats import FPS,HOLD,RELEASE,LENGTH
from build import WORK,advise
from finish import release,low_priority,AUDIO,FFMPEG
from measure import measure

def streamhash(p):
    return sp.check_output(FFMPEG+['-i',p,'-map','0:a:0','-c:a','copy','-f','hash','-'],text=True).strip()
def check(w=1920):
    style='ink'
    p=release(w)
    out=WORK/(style+str(w))
    out.mkdir(exist_ok=True,parents=True)
    print('Verify',p,flush=True)
    probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))
    assert len(probe['streams'])==2
    v,a=probe['streams']
    assert (v['codec_name'],a['codec_name'],a['channels'],int(a['sample_rate']))==('h264','aac',2,48000)
    assert v['r_frame_rate']==v['avg_frame_rate']==str(FPS)+'/1'
    assert int(v['nb_frames'])==LENGTH and v['width']==w and v['height']==w*9//16
    assert abs(float(v['duration'])-float(a['duration']))<.001
    assert all(abs(float(x['start_time']))<.001 for x in (v,a))
    assert v['time_base']=='1/15360'
    times=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
           'packet=pts','-of','csv=p=0',p],text=True)
    assert list(map(int,times.splitlines()))==[i*(15360//FPS) for i in range(LENGTH)]
    ha=streamhash(p)
    if AUDIO.exists():assert ha==streamhash(AUDIO)
    print('Original-size NVDEC rostrum and subtitle test',flush=True)
    camera=measure(p,w,out,verify=False)
    print('Review all frames',flush=True)
    rec=review(p,style,out)
    rec.update({"name":p.name,"size":p.stat().st_size,"dimensions":[v['width'],v['height']],
         'fps':FPS,'video_sec':v['duration'],'audio_sec':a['duration'],'audio':ha,
         'all_pts_correct':True,'rostrum':camera})
    (out/'checks.json').write_text(json.dumps(rec,indent=2,ensure_ascii=False))
    print(json.dumps(rec,ensure_ascii=False)[:1200],flush=True)
    advise(p)
    assert not (rec['black'] or rec['white'] or rec['other_repeats'])
    assert camera['max_tracking_error_px']<.38
    assert camera['region_disagreement_px']<.55
    assert max(camera['zh_drift_px'],camera['ja_drift_px'])<.25
    assert camera['step_px']<w/1280*1.2+.2
    assert camera['acceleration_px']<w/1280*.45+.2
    assert min(camera['cut_difference'])>18.
    return rec
def review(p,style,out):
    import numpy as np
    from PIL import Image
    width,height=288,162
    cmd=FFMPEG+['-c:v','h264_cuvid','-resize',f'{width}x{height}','-i',p,
        '-map','0:v:0','-an','-fps_mode','passthrough','-c:v','rawvideo','-threads','1',
        '-pix_fmt','nv12','-f','rawvideo','-']
    blank=[];white=[];stuck=[];colors=0
    count=0;last=None;stats=[]
    keys={0,1,HOLD-1,HOLD,HOLD+1,RELEASE-1,RELEASE,RELEASE+1,LENGTH-20,LENGTH-1}
    with sp.Popen(cmd,stdout=sp.PIPE) as q:
        area=width*height
        while True:
            raw=q.stdout.read(area*3//2)
            if not raw:break
            assert len(raw)==area*3//2
            ydata=raw[:area]
            y=np.frombuffer(ydata,dtype='uint8')
            uv=np.frombuffer(raw,dtype='uint8',offset=area)
            c=max(abs(int(uv.max())-128),abs(int(uv.min())-128))
            colors=max(colors,c)
            if count%15==0 or count in keys:
                im=Image.frombytes('L',(width,height),ydata)
                im.save(out/f'snap{count:04}.jpg',quality=88)
            lo=int(y.min());hi=int(y.max())
            if hi<=23:blank.append(count)
            if lo>=226:white.append(count)
            if ydata==last and not HOLD<count<RELEASE:stuck.append(count)
            stats.append((count,lo,hi,c,round(float(np.mean(y)),2)))
            last=ydata;count+=1
        assert q.wait()==0
    assert count==LENGTH
    (out/'levels.csv').write_text('frame,minimum,maximum,chroma_deviation,average\n'+
          ''.join(','.join(map(str,s))+'\n' for s in stats))
    if style=='ink':
        off=[i for i,lo,hi,c,mean in stats if c>0]
        assert not off, f'Unexpected chroma in frames {off[0]} to {off[-1]} (peak {colors})'
    return dict(decoded=count,black=blank,white=white,other_repeats=stuck,max_uv_deviation=colors)
if __name__=='__main__':
    low_priority()
    ap=argparse.ArgumentParser()
    ap.add_argument('--width',default=1920,type=int)
    check(ap.parse_args().width)
