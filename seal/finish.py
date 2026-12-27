"""Mix a locally supplied recording with the physical effects, then remux once."""
from pathlib import Path
import argparse,json,os,subprocess as sp
from beats import FPS,LENGTH,AUDIO_IN,SCORE_FRAMES
from build import ROOT,WORK,advise,okay

def low_priority():
    if hasattr(os,'sched_setaffinity'):
        os.sched_setaffinity(0,{min(os.sched_getaffinity(0))})
        os.nice(15)

DURATION=LENGTH/FPS
SAMPLES=round(DURATION*48000)
AUDIO=WORK/'mix.m4a'
TITLE='梁武锋 vs 神皇达里奥 · 封号 · 七棺篇'
FFMPEG=['ffmpeg','-v','error','-nostdin','-xerror','-y','-threads','1','-filter_complex_threads','1','-filter_threads','1']

def release(width=1920):
    suffix='' if width==1920 else '-'+str(width*9//16)+'p'
    return ROOT/('梁武锋vs神皇达里奥-封号-七棺篇V2'+suffix+'.mp4')

def render_mix(path,db=-5.95,fx_gain=.88):
    from foley import RATE,perform
    if not path.is_file():raise FileNotFoundError(path)
    WORK.mkdir(parents=True,exist_ok=True)
    meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','json',path]))
    if float(meta['format']['duration'])+.05<AUDIO_IN+SCORE_FRAMES/FPS:
        raise ValueError('Source too short for the supplied edit')
    fx=perform()
    output=WORK/'temp-mix.m4a'
    # Decode once from source, trimming after sample-rate conversion. This
    # avoids MP3 seek-table rounding. Leave the last 21 frames to the broken chain and the room tail.
    start=round(AUDIO_IN*48000)
    graph=(f'[0:a:0]aresample=48000,atrim=start_sample={start}:end_sample={start+round(SCORE_FRAMES*48000/FPS)},'
           f'asetpts=PTS-STARTPTS,apad=whole_len={SAMPLES},volume={db}dB,afade=t=in:d=0.036[m];'
           f'[1:a]aresample=48000,highpass=f=31,volume={fx_gain:.5f}[f];'
           '[m][f]amix=inputs=2:duration=first:normalize=0,'
           'alimiter=limit=0.794:attack=4:release=62:level=0:latency=1,'
           f'apad=whole_len={SAMPLES},atrim=end_sample={SAMPLES},afade=t=out:st={DURATION-.09:.8f}:d=0.08[out]')
    sp.run(FFMPEG+['-vn','-i',path,'-f','f32le','-ac','2','-ar',str(RATE),'-i','pipe:0',
        '-filter_complex',graph,'-map','[out]','-ar','48000','-ac','2','-threads','1',
        '-c:a','aac','-b:a','256k','-map_metadata','-1','-movflags','+faststart',output],
        input=fx.astype('<f4',copy=False).tobytes(),check=True)
    output.replace(AUDIO)
    print('Mixed',AUDIO.name,flush=True)

def mux(w=1920,music=AUDIO):
    picture=WORK/('ink'+str(w))/'picture.mp4'
    out=release(w)
    if not okay(picture,LENGTH,w):raise ValueError('Render is incomplete: '+str(picture))
    tmp=WORK/f'publish-{w}.mp4'
    sp.run(FFMPEG+['-i',picture,'-i',music,'-map','0:v:0','-map','1:a:0','-c','copy','-map_metadata','-1',
        '-metadata',f'title={TITLE}','-metadata','comment=架空戏仿 · 手绘程序动画',
        '-video_track_timescale','15360','-movflags','+faststart',tmp],check=True)
    if not okay(tmp,LENGTH,w):raise RuntimeError('Mux failed')
    tmp.replace(out)
    advise(picture);advise(out)
    print('Ready',out.name,f'{out.stat().st_size/1048576:.2f} MiB',flush=True)

if __name__=='__main__':
    low_priority()
    ap=argparse.ArgumentParser()
    ap.add_argument('--music',type=Path,default=ROOT/'music.mp3')
    ap.add_argument('--gain',type=float,default=-5.95)
    ap.add_argument('--fx',type=float,default=.88)
    ap.add_argument('--width',type=int,default=1920)
    phase=ap.add_mutually_exclusive_group()
    phase.add_argument('--mix-only',action='store_true')
    phase.add_argument('--reuse-audio',action='store_true')
    args=ap.parse_args()
    if not args.reuse_audio:render_mix(args.music,args.gain,args.fx)
    if not args.mix_only:mux(args.width)

