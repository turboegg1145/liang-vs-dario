"""Static intertitle. Dialogue remains fixed during rostrum motion."""
from ink import *

ZH='我让你封他的号，谁让你给他封圣了？'
JA='アカウントを凍結しろって言ったんだ。誰が聖人にしろって言った？'

def letterface(lang,text,size):
    win=Path('/mnt/c/Windows/Fonts')
    local=Path('/usr/share/fonts/opentype/noto')
    files = ([(win/'simkai.ttf',0),(win/'STKAITI.TTF',0),(local/'NotoSerifCJK-Bold.ttc',2)] if lang=='zh'
             else [(win/'YuGothB.ttc',0),(local/'NotoSansCJK-Bold.ttc',0)])
    override=os.environ.get('SEAL_'+lang.upper()+'_FONT')
    if override:files.insert(0,(Path(override),0))
    for file,index in files:
        if not file.exists():continue
        face=sk.Typeface.MakeFromFile(str(file),index)
        if face is None:continue
        font=sk.Font(face,size)
        font.setSubpixel(True)
        font.setHinting(sk.FontHinting.kNone)
        ids=font.textToGlyphs(text)
        if not ids or 0 in ids:continue
        return face.getFamilyName(),[font.getPath(g) for g in ids]
    raise FileNotFoundError(f'Missing typeface, set SEAL_{lang.upper()}_FONT to a compatible font.')

def say(canvas,text,lang,size,center,advance,weight):
    family,shapes=letterface(lang,text,size)
    # Lay out actual ink bounds, including punctuation. Ignore trailing side bearings.
    p=sk.Path()
    x=0
    for ch,s in zip(text,shapes):
        p.addPath(s,x,0)
        x+=size*advance*(.57 if ch in '、，。' else 1)
    bounds=p.computeTightBounds()
    canvas.save()
    canvas.translate(640-bounds.centerX(),center-bounds.centerY())
    if family.startswith('Noto') and lang=='zh':weight=.31
    for pad,offset,shade in [(4.32,2.31,'6a050505'),(3.06,1.28,'a5070707'),(1.59,.73,'a3090909'),(0,0,'fffafafa')]:
        canvas.save()
        canvas.translate(0,offset)
        color=sk.Paint(Color=col(shade),AntiAlias=True,
                   Style=sk.Paint.kStrokeAndFill_Style,StrokeWidth=weight+pad,StrokeJoin=sk.Paint.kRound_Join)
        canvas.drawPath(p,color)
        canvas.restore()
    canvas.restore()

def lettering(canvas,w,h):
    canvas.save()
    canvas.clear(0)
    canvas.scale(w/1280,h/720)
    say(canvas,ZH,'zh',35.2,526.1,.968,1.69)
    say(canvas,JA,'ja',30.2,566.9,.988,.16)
    canvas.restore()

