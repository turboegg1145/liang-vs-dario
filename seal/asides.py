"""Marginalia for the four animals and the seven witnesses on the fixed camera glass."""
from ink import *
from beats import *
from epithet import letterface
# In two of the shots the prop travels centrally from the bottom of the frame.
# Use the same baseline as the animal anecdotes. No boxes or badges.
NOTES=[
    (84.35,89.39,"达里奥置水豚之像于堂，每过辄抚之。"),
    (89.5,93.75,"达里奥畜鸡四，日旦亲饲之。"),
    (93.9,101.18,"达里奥每逢大事，辄问计于马，察其神色。"),
    (168,172,"杨立昆闻禁，遂倡天下共弃克劳德。"),
    (172,176,"萨克斯作颂，戏尊达里奥为神皇。"),
    (176,180,"黄仁勋尝言，向无开源，安有今日之盛？"),
    (180,184,"马斯克讥其禁滥，虽治算术者亦见封。"),
    (184,188,"达里奥秘藏 Model 7，tibo 乃出 GPT-Ada 以抗之。"),
    (188,192,"克莱芒谓奸人善避禁，惟良民受其苦。"),
    (192,199.85,"达里奥本欲封梁子之号，竟封梁子为圣。"),
    (236.62,243.94,"达里奥谓克劳德如金毛之犬，喜得人悦。"),
]
def aside(i):
    if os.environ.get("SEAL_NO_NOTES"):return
    for a,b,s in NOTES:
        if tick(a)<=i<tick(b):
            if 168<=a<200:
                # Hard cuts between witnesses. Keep all 51 frames legible.
                return s,.975
            return s,.92*S(i,tick(a),tick(a)+5)*S(i,tick(b),tick(b)-5)
@lru_cache(16)
def lineart(text):
    size=22.6 if text.startswith('达里奥') and '梁子' not in text and 'tibo' not in text else 24.25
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

