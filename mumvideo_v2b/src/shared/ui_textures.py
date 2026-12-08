"""All flat UI images (laptop, Carnile chat mock, doc, checker, phone, TV, cutout face, aisle sign). Pillow only. Cached by key.
// MOCK UI - replace with real Carnile screenshot  (Carnile panel redrawn from references/carnile_real_ui.jpg)"""
import os, math, hashlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ui'); os.makedirs(D,exist_ok=True)
FD='/usr/share/fonts/opentype/inter/'
def F(sz,w='Medium'): return ImageFont.truetype(FD+f'Inter-{w}.otf',sz)
def out(name): return os.path.join(D,name+'.png')
def cached(name,fn):
    p=out(name)
    if not os.path.exists(p): fn().save(p)
    return p
def rr(d,box,r,fill,outline=None,w=1): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=w)
BLUE=(59,130,246); GREY=(111,111,120); CHIP=(240,240,245)
def orb(im,cx,cy,r):
    d=ImageDraw.Draw(im)
    for i in range(r,0,-1):
        t=i/r; c=(int(125+(47-125)*t),int(180+(111-180)*t),int(255+(230-255)*t)); d.ellipse((cx-i,cy-i,cx+i,cy+i),fill=c)
def carnile(req='',q=0,typing=0,reply='',q2=False,inp='',reqpop=1.0,qpop=1.0,replypop=1.0,doc=None):
    key=hashlib.md5(repr((req,q,typing,reply,q2,inp,reqpop,qpop,replypop)).encode()).hexdigest()[:10]
    def mk():
        W,H=880,600; im=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(im)
        PX=190
        d.rectangle((0,0,PX+8,H),fill=(217,217,222)); d.text((36,300),'Sta',font=F(30),fill=(154,154,163))
        d.rectangle((PX,0,W,H),fill=(252,252,253))
        orb(im,PX+44,48,18); d=ImageDraw.Draw(im)
        d.text((PX+80,32),'Ask Carnile',font=F(24,'Medium'),fill=(28,28,34)); d.text((PX+80,62),'Find your way in',font=F(19),fill=GREY)
        d.line((W-52,34,W-28,58),fill=(85,85,92),width=3); d.line((W-28,34,W-52,58),fill=(85,85,92),width=3)
        d.line((PX,92,W,92),fill=(227,227,232),width=2)
        dy=0
        if req:
            f=F(24); tw=d.textlength(req,font=f); bw=int(tw+52); x1=W-30; x0=x1-bw
            ph=int(8*(1-reqpop)); rr(d,(x0,108+ph,x1,158+ph),25,(232,232,242)); d.text((x0+26,119+ph),req,font=f,fill=(38,38,45)); dy=70
        if typing and not q:
            d.text((PX+32,112+dy),'Carnile asked',font=F(20),fill=GREY)
            for i in range(3):
                ph=math.sin((typing*6-i*0.9)*math.pi); d.ellipse((PX+44+i*26-7,176+dy-7-max(0,ph)*8,PX+44+i*26+7,176+dy+7-max(0,ph)*8),fill=(163,163,173))
        if q:
            qq=['Why does that','matter to you?'] if q2 else ["I don't write essays.",'I ask questions.','What’s it about?']
            sh=int(16*(1-qpop))
            d.text((PX+32,112+dy+sh),'Carnile asked',font=F(20),fill=GREY)
            for i,l in enumerate(qq): d.text((PX+32,150+dy+sh+i*40),l,font=F(30,'Medium'),fill=(95,95,105))
            if reply:
                f=F(24); tw=d.textlength(reply,font=f); bw=int(tw+52); x1=W-30; x0=x1-bw
                rr(d,(x0,390,x1,440),25,BLUE); d.text((x0+26,401),reply,font=f,fill=(255,255,255))
        if not (reply and q) and q:
            y=330+(0 if not req else 20)
            if not q2:
                pass
        # input pill
        rr(d,(PX+28,500,W-28,556),28,CHIP); 
        if inp: d.text((PX+52,515),inp+'|',font=F(22),fill=(38,38,45))
        else: d.text((PX+56,516),'Answer, or ask anything about the page',font=F(20),fill=(138,138,147))
        d.ellipse((W-96,516,W-52,560),fill=(156,194,251))
        return im
    return cached('carnile_'+key,mk)
def laptop_screen(kind='blank',title='Essay_FINAL_final.docx',words=None,fill=0.0,lines=0):
    def mk():
        W,H=880,600; im=Image.new('RGB',(W,H),(236,238,244)); d=ImageDraw.Draw(im)
        d.rectangle((0,0,W,44),fill=(70,100,190)); d.text((20,8),title,font=F(24,'Bold'),fill=(255,255,255))
        for i,c in enumerate([(255,95,87),(255,189,46),(40,201,64)]): d.ellipse((W-120+i*34,12,W-120+i*34+20,32),fill=c)
        rr(d,(90,70,W-90,H-20),6,(255,255,255))
        if kind=='doc':
            f=F(40,'Black'); d.text((130,96),'My Dog, Biscuit',font=f,fill=(60,60,70))
            import random; rnd=random.Random(5)
            for p in range(3):
                for l in range(5):
                    y=170+p*110+l*18; w=int(540*(0.55+0.45*((l*7+p*3)%5)/4)) if l<4 else 300
                    d.line((130,y,130+w,y),fill=(190,190,200),width=7)
        elif kind=='draft':
            d.text((130,96),'Your draft',font=F(34,'Bold'),fill=(60,60,70))
            n=int(lines)
            for l in range(n):
                y=160+l*16; w=int(540*(0.5+0.5*((l*5)%7)/6)); d.line((130,y,130+w,y),fill=(185,185,198),width=7)
            rr(d,(W-300,H-90,W-110,H-40),20,(225,236,255)); d.text((W-285,H-80),f'{int(words)} / 650 words',font=F(22,'Bold'),fill=BLUE)
        return im.filter(ImageFilter.GaussianBlur(0.0))
    return cached(f'lap_{kind}_{title[:5]}_{int(words or 0)}_{int(lines)}',mk)
def checker(pct=0,result=False):
    def mk():
        W,H=880,600; im=Image.new('RGB',(W,H),(245,247,252)); d=ImageDraw.Draw(im)
        d.rectangle((0,0,W,70),fill=(255,255,255)); d.text((30,18),'Originality check',font=F(34,'Bold'),fill=(40,40,60))
        if not result:
            rr(d,(70,300,W-70,350),25,(224,228,240)); rr(d,(70,300,70+int((W-140)*pct/100),350),25,(250,170,40)) if pct>0 else None
            d.text((W//2-40,380),f'{int(pct)}%',font=F(52,'Black'),fill=(80,80,100))
            cx,cy=W//2,185
            for k in range(8):
                a=k*math.pi/4; d.line((cx+math.cos(a)*40,cy+math.sin(a)*40,cx+math.cos(a)*62,cy+math.sin(a)*62),fill=(120,130,160),width=14)
            d.ellipse((cx-44,cy-44,cx+44,cy+44),outline=(120,130,160),width=14)
            d.text((W//2-150,460),'Scanning document…',font=F(32),fill=(120,120,140))
        else:
            d.ellipse((W//2-130,100,W//2+130,360),fill=(34,197,94)); d.line((W//2-70,230,W//2-20,290,W//2+75,170),fill=(255,255,255),width=34,joint='curve')
            f=F(86,'Black'); t='100% ORIGINAL'; tw=d.textlength(t,font=f); d.text(((W-tw)/2,410),t,font=f,fill=(22,130,70))
        return im
    return cached(f'chk_{int(pct)}_{int(result)}',mk)
def phone(kind='call'):
    def mk():
        W,H=420,860; im=Image.new('RGB',(W,H),(24,24,40)); d=ImageDraw.Draw(im)
        d.ellipse((W//2-80,170,W//2+80,330),fill=(160,120,230)); d.text((W//2-30,205),'T',font=F(110,'Black'),fill=(255,255,255))
        f=F(60,'Bold'); d.text(((W-d.textlength('Tamara',font=f))/2,370),'Tamara',font=f,fill=(255,255,255))
        d.text((W//2-85,455),'calling…',font=F(38),fill=(180,180,200))
        d.ellipse((W//2-60,640,W//2+60,760),fill=(229,72,77)); d.line((W//2-30,700,W//2+30,700),fill=(255,255,255),width=12)
        return im
    return cached('phone_'+kind,mk)
def tv_game():
    def mk():
        W,H=800,500; im=Image.new('RGB',(W,H),(20,10,60)); d=ImageDraw.Draw(im)
        for i in range(8): d.rectangle((i*100,380+(i%3)*20,i*100+90,H),fill=(60,200,120))
        d.ellipse((330,230,470,370),fill=(255,200,50)); d.rectangle((560,280,660,380),fill=(240,80,80)); d.rectangle((100,200,180,380),fill=(80,140,255))
        d.text((30,20),'LEVEL 7',font=F(40,'Black'),fill=(255,255,255)); d.text((W-250,20),'SCORE 9999',font=F(34,'Bold'),fill=(255,230,100))
        return im
    return cached('tv_game',mk)
def aisle_sign():
    def mk():
        W,H=800,520; im=Image.new('RGB',(W,H),(242,201,76)); d=ImageDraw.Draw(im); d.rectangle((0,0,W-1,H-1),outline=(29,29,43),width=14)
        d.text((W//2-135,40),'AISLE',font=F(96,'Black'),fill=(29,29,43)); f=F(300,'Black'); d.text(((W-d.textlength('6',font=f))/2,150),'6',font=f,fill=(229,72,77))
        return im
    return cached('aisle6',mk)
def cutout_face():
    def mk():
        W,H=400,400; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.rounded_rectangle((20,20,380,380),70,fill=(198,138,94,255),outline=(109,74,42,255),width=10)
        for x in (125,275): d.ellipse((x-45,120,x+45,210),fill=(16,16,24,255)); d.ellipse((x-6,140,x+24,170),fill=(255,255,255,255))
        d.rounded_rectangle((185,230,215,262),8,fill=(180,120,80,255))
        return im
    return cached('cutout_face',mk)
def sticky(text):
    def mk():
        im=Image.new('RGB',(300,300),(255,236,110)); d=ImageDraw.Draw(im); d.text((30,100),text,font=F(60,'Black'),fill=(70,60,20)); return im
    return cached('sticky_'+text.replace(' ','_'),mk)
