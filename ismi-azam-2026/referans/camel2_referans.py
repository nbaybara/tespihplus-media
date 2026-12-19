import numpy as np, math, random
from PIL import Image, ImageDraw, ImageFont
W,H=540,960
S=2
FA='/mnt/project-files/sosyal/fonts/Amiri-Bold.ttf'
FI='/usr/share/fonts/opentype/inter/'
PAL=[("Çöl kumu",(74,48,24),(26,16,8),(90,60,20),(240,205,140)),
("Gece vahası",(6,40,52),(2,14,22),(10,60,64),(150,220,210)),
("Ay gümüşü",(34,38,52),(10,12,22),(60,64,84),(220,224,240)),
("Mürdüm gül",(70,24,56),(24,8,22),(90,40,70),(240,190,200)),
("Çam yeşili",(16,46,30),(6,18,12),(30,66,40),(220,210,140)),
("Şafak",(90,44,70),(28,14,40),(120,70,60),(255,214,170))]
def camel(dr,x,y,s,c):
    def P(px,py): return (x+(px-60)*s,y+py*s)
    body=[(4,-46),(10,-54),(24,-58),(32,-74),(42,-80),(52,-74),(58,-58),(68,-56),(78,-74),(86,-96),(94,-102),(106,-102),(114,-96),(110,-90),(100,-91),(94,-84),(88,-64),(82,-44),(70,-36),(40,-34),(14,-38)]
    dr.polygon([P(*p) for p in body],fill=c)
    for lx in (16,27,62,74):
        dr.polygon([P(lx-4,-42),P(lx+4,-42),P(lx+3,-8),P(lx+6,0),P(lx-4,0),P(lx-2,-8)],fill=c)
    dr.line([P(5,-48),P(-3,-30),P(-2,-22)],fill=c,width=int(3*s))
def card(name,top,bot,glow,acc):
    w,h=W*S,H*S
    yv=np.linspace(0,1,h)[:,None,None]
    img=np.array(top)*(1-yv)+np.array(bot)*yv
    img=np.broadcast_to(img,(h,w,3)).copy()
    xx,yy=np.meshgrid(np.arange(w),np.arange(h))
    d=np.sqrt((xx-w/2)**2+((yy-h*0.36)*0.9)**2)
    img+=np.exp(-(d/(240*S))**2)[...,None]*np.array(glow)
    im=Image.fromarray(np.clip(img,0,255).astype('uint8')).convert('RGB')
    dr=ImageDraw.Draw(im)
    random.seed(4)
    for _ in range(40):
        sx,sy=random.randint(0,w),random.randint(0,int(h*0.55)); r=random.choice([1,1,2])*S
        dr.ellipse([sx-r,sy-r,sx+r,sy+r],fill=acc)
    # dunes
    def dune(base,amp,ph,col):
        pts=[(0,h)]
        for x in range(0,w+1,6):
            pts.append((x,base+amp*math.sin(x/w*math.pi*1.4+ph)))
        pts.append((w,h)); dr.polygon(pts,fill=col)
    dark=tuple(int(c*0.55) for c in bot); darker=tuple(int(c*0.35) for c in bot)
    dune(h*0.87,26*S,0.4,dark)
    ground=h*0.87+26*S*math.sin(0.66*math.pi*1.4+0.4)
    camel(dr,w*0.66,ground+4*S,0.8*S,darker)
    dune(h*0.935,20*S,2.0,darker)
    cx,cy=w/2,h*0.25
    for r,al in ((165,70),(130,50)):
        dr.ellipse([cx-r*S,cy-r*S,cx+r*S,cy+r*S],outline=acc,width=1*S)
    fa=ImageFont.truetype(FA,66*S); ft=ImageFont.truetype(FI+'InterDisplay-SemiBold.otf',19*S)
    fs=ImageFont.truetype(FI+'Inter-Medium.otf',11*S); fm=ImageFont.truetype(FI+'Inter-Regular.otf',19*S)
    def ct(y,t,f,c):
        b=dr.textbbox((0,0),t,font=f); dr.text(((w-(b[2]-b[0]))/2-b[0],y),t,font=f,fill=c)
    ct(58*S,"DUÂ-YI İSM-İ ÂZAM  ·  1 / 14",fs,acc)
    ct(185*S,"يَا جَمِيلُ",fa,acc); ct(255*S,"يَا الله",fa,acc)
    ct(580*S,"Yâ Cemîlü yâ Allah",ft,(245,238,225))
    ct(640*S,"Ey sonsuz ve kusursuz güzellik",fm,(245,238,225)); ct(665*S,"sahibi Allah",fm,(245,238,225))
    ct(905*S,"Tespih+",ft,acc)
    return im.resize((W,H),Image.LANCZOS)
sh=Image.new('RGB',(3*W+40,2*H+30),'white')
for i,p in enumerate(PAL):
    sh.paste(card(*p),(10+(i%3)*(W+10),10+(i//3)*(H+10)))
sh.save('/mnt/project-files/sosyal/ism-i-azam/palet-deve-birlesik.jpg',quality=88)
