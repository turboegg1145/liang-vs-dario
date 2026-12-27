"""Very small margin glosses. Only on animal cues. No camera or vibration on the ink."""
from ink import *
from beats import *
from epithet import letterface
# In two of the shots the prop travels centrally from the bottom of the frame.
# Keep all four glosses on the same baseline at the left. No boxes or badges.
NOTES=[
    (84.35,89.39,"达里奥置水豚之像于堂，每过辄抚之。"),
    (89.5,93.75,"达里奥畜鸡四，日旦亲饲之。"),
    (93.9,101.18,"达里奥每逢大事，辄问计于马，察其神色。"),
    (236.62,243.94,"达里奥谓克劳德如金毛之犬，喜得人悦。"),
]
def aside(i):
    if os.environ.get("SEAL_NO_NOTES"):return
    for a,b,s in NOTES:
        if tick(a)<=i<tick(b):
            return s,.92*S(i,tick(a),tick(a)+5)*S(i,tick(b),tick(b)-5)
@lru_cache(8)
def lineart(text):
    size=22.6
    family,chars=letterface("zh",text.replace(" ",""),size)
    p=sk.Path()
    q=iter(chars);x=0
    for ch in text:
        if ch==" ":x+=size*.28;continue
        a=next(q)
        p.addPath(a,x,0)
        x+=size*(.529 if ord(ch)<128 else .963)
    return p
def marginal(canvas,w,h,pair):
    text,z=pair
    canvas.clear(0)
    canvas.save()
    canvas.scale(w/1280,h/720)
    p=lineart(text)
    bb=p.computeTightBounds()
    canvas.translate(43-bb.left(),659-bb.top())
    for shade,weight,opacity in [(K,5.68,.35),(K,3.73,.86),(W,.85,1)]:
        p0=sk.Paint(Color=alpha(shade,opacity*z),AntiAlias=True,Style=sk.Paint.kStrokeAndFill_Style,StrokeWidth=weight,StrokeJoin=sk.Paint.kRound_Join)
        canvas.drawPath(p,p0)
    canvas.restore()

