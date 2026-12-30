"""Drawing helpers and the first four looks (flip clock, digital watch, magazine, landscape)."""
import numpy as np, math, random
from PIL import Image,ImageDraw,ImageFont,ImageOps
import pathlib;HERE=pathlib.Path(__file__).parent;T=str(HERE/'fonts')+'/';W,H=400,300
def F(n,s):
    p={'inter9':T+'inter-900.ttf','inter7':T+'inter-700.ttf','inter4':T+'inter-400.ttf','mdi':T+'mdi.ttf'}.get(n,T+n+'.ttf');return ImageFont.truetype(p,s)
B=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64+1/128
def bay(g):h,w=g.shape;return (g>np.tile(B,(h//8+1,w//8+1))[:h,:w]).astype(np.uint8)   # 1=white
class C:
    def __init__(s,bg=1):s.im=Image.new('L',(W,H),255*bg);s.d=ImageDraw.Draw(s.im);s.d.fontmode='1'
    def t(s,xy,x,f,ink=0,a='la'):s.d.text(xy,x,font=f,fill=255*ink,anchor=a)
    def rr(s,b,r,fill=None,o=None,w=1):s.d.rounded_rectangle(b,r,fill=None if fill is None else fill*255,outline=None if o is None else o*255,width=w)
    def r(s,b,f=0):s.d.rectangle(b,fill=f*255)
    def tone(s,b,g):
        x0,y0,x1,y1=b;a=np.full((y1-y0,x1-x0),g,float);s.im.paste(Image.fromarray(bay(a)*255),(x0,y0));s.d=ImageDraw.Draw(s.im);s.d.fontmode='1'
    def paste(s,im,xy,m=None):s.im.paste(im,xy,m);s.d=ImageDraw.Draw(s.im);s.d.fontmode='1'
    def save(s,n):
        a=np.array(s.im)>127;o=np.zeros((H,W,3),np.uint8);o[a]=(200,205,201);o[~a]=(24,24,30)
        Image.fromarray(o).save(n+'.png');Image.fromarray(o).resize((W*3,H*3),0).save(n+'@3x.png')
cov=ImageOps.autocontrast(Image.open(HERE/'sample-cover.jpg').convert('L'),cutoff=2)
def cover(n):return cov.resize((n,n),Image.LANCZOS).convert('1',dither=Image.FLOYDSTEINBERG).convert('L')
I=dict(alarm='\U000F0020',snooze='\U000F068E',note='\U000F075A',bell='\U000F009E')
wd=lambda t,f:f.getlength(t)
# ---------- A: flip clock ----------
def flap(c,x,y,w,h,s,f,dy=0):
    c.rr((x,y,x+w,y+h),12,fill=0);c.t((x+w/2,y+h/2+dy),s,f,1,'mm')
    m=y+h//2;c.r((x,m-1,x+w,m+1),1);c.r((x,m,x+w,m),0) if 0 else None
    for sx in(x,x+w-5):c.r((sx,m-7,sx+5,m+7),1);c.r((sx+1,m-5,sx+4,m+5),0)
def A(st):
    c=C();b=F('barlow-condensed-700',30);s=F('barlow-condensed-500',26)
    if st=='idle':
        f=F('oswald-700',148)
        c.t((14,8),'MONDAY',b);c.t((14+wd('MONDAY',b)+10,11),'December 28',s);c.t((386,11),'66°',s,0,'ra')
        flap(c,14,48,180,180,'10',f,2);flap(c,206,48,180,180,'49',f,2)
        c.t((26,54),'PM',F('barlow-condensed-700',22),1)
        c.t((14,246),I['alarm'],F('mdi',38));c.t((60,244),'6:20',F('barlow-condensed-700',42));c.t((134,257),'AM',s);c.t((386,254),'Tomorrow',s,0,'ra')
    if st=='music':
        f=F('oswald-700',78)
        c.paste(cover(172),(14,14));c.d.rectangle((13,13,186,186),outline=0)
        flap(c,200,14,90,96,'10',f,1);flap(c,297,14,90,96,'49',f,1)
        c.t((200,118),'Moog City',F('barlow-condensed-700',38));c.t((200,158),'C418',F('barlow-condensed-500',28))
        c.d.rounded_rectangle((14,202,386,212),5,outline=0,width=2);c.rr((14,202,160,212),5,fill=0)
        c.t((14,246),I['alarm'],F('mdi',38));c.t((60,244),'6:20',F('barlow-condensed-700',42));c.t((134,257),'AM',s);c.t((386,254),'Tomorrow',s,0,'ra')
    if st=='ring':
        c=C(0);f=F('oswald-700',148)
        for x,t in((14,'6'),(206,'20')):
            c.rr((x,48,x+180,228),12,fill=1);c.t((x+90,140),t,f,0,'mm');c.r((x,137,x+180,139),0)
        c.t((26,54),'AM',F('barlow-condensed-700',22),0)
        c.t((200,8),'GOOD MORNING',b,1,'ma');c.t((14,250),'KEY',b,1);c.t((62,253),'stop',s,1);c.t((386,253),'snooze',s,1,'ra');c.t((386-wd('snooze',s)-8,250),'BOOT',b,1,'ra')
    return c
# ---------- B: digital watch ----------
def seg(c,x,y,s,f,ink=0,ghost=True):
    if ghost:
        m=Image.new('1',(W,H));ImageDraw.Draw(m).text((x,y),''.join('8' if k.isdigit() or k==' ' else k for k in s),font=f,fill=1,anchor='la')
        a=np.array(m);yy,xx=np.mgrid[:H,:W];g=a&((xx+2*yy)%5==0) ;im=np.array(c.im);im[g]=0 if ink==0 else 255;c.paste(Image.fromarray(im),(0,0))
    m=Image.new('1',(W,H));ImageDraw.Draw(m).text((x,y),s.replace(' ','!'),font=f,fill=1,anchor='la')
    im=np.array(c.im);im[np.array(m)]=0 if ink==0 else 255;c.paste(Image.fromarray(im),(0,0))
def week(c,y,ink=0,today=1):
    f=F('inter9',15)
    for i,d in enumerate(['SU','MO','TU','WE','TH','FR','SA']):
        x=20+i*36
        if i==today:c.rr((x,y,x+32,y+21),4,fill=ink);c.t((x+16,y+11),d,f,1-ink,'mm')
        else:c.t((x+16,y+11),d,f,ink,'mm')
def BB(st):
    ink=0 if st!='ring' else 1;c=C(1-ink);l=F('inter9',15)
    c.rr((5,5,394,294),16,o=ink,w=3)
    if st=='music':
        c.paste(cover(136),(20,20));c.d.rectangle((19,19,156,156),outline=0,width=1)
        seg(c,172,22,'10:49',F('dseg7-classic-700',62));c.t((172,92),'PM',l)
        c.t((172,112),'Moog City',F('inter9',26));c.t((172,142),'C418',F('inter4',19))
        n=26
        random.seed(4)
        for i in range(n):
            h=random.randint(1,5)
            for k in range(6):
                b=(20+i*14,212-k*8,30+i*14,217-k*8)
                (c.r(b) if k<h else None)
    else:
        week(c,20,ink,1 if st=='idle' else 2);c.t((380,31),'12-28' if st=='idle' else '12-29',F('inter9',19),ink,'rm')
        c.r((20,50,380,51),ink)
        f=F('dseg7-classic-700',100);s='10:49' if st=='idle' else ' 6:20'
        w=f.getlength('88:88');seg(c,20,84,s,f,ink)
        c.t((382,64),'PM' if st=='idle' else 'AM',F('inter9',17),ink,'ra')
    c.r((20,222,380,223),ink)
    if st=='ring':
        c.t((200,236),'WAKE UP',F('inter9',20),ink,'ma');c.t((200,264),'KEY stop    BOOT snooze',F('inter7',16),ink,'ma')
    else:
        c.rr((20,236,66,254),4,fill=0);c.t((43,245),'ALM',F('inter9',13),1,'mm')
        seg(c,78,238,' 6:20',F('dseg7-classic-700',36));c.t((206,262),'AM',l)
        c.t((20,262),'TUE',l);c.r((248,234,249,282));c.t((264,236),'ROOM',F('inter9',13));seg(c,316,238,'66',F('dseg7-classic-700',36));c.t((378,238),'°F',F('inter9',14),0,'ra') if 0 else c.t((264,262),'°F',l)
    return c
# ---------- C: editorial ----------
def E(st):
    c=C();sf='dm-serif-display-400';s=F('inter4',19);sb=F('inter7',19)
    if st=='idle':
        c.t((16,12),'Monday',F(sf,34));c.t((384,20),'December 28',s,0,'ra');c.r((16,58,384,58));c.r((16,61,384,63))
        f=F(sf,164);c.t((200,148),'10:49',f,0,'mm')
        c.r((16,238,384,238));c.t((16,250),'Alarm',s);c.t((16+wd('Alarm ',s)+4,250),'6:20 AM tomorrow',sb);c.t((384,250),'66° inside',s,0,'ra')
        c.t((384,212),'PM',sb,0,'ra')
    if st=='music':
        c.paste(cover(196),(188,16));c.d.rectangle((187,15,384,212),outline=0)
        c.t((16,14),'10:49',F(sf,58));c.t((180,58),'PM',F('inter7',14),0,'ra');c.r((16,88,170,90))
        c.t((16,100),'Moog',F(sf,44));c.t((16,142),'City',F(sf,44));c.t((16,194),'C418',s)
        c.r((16,238,384,238));c.t((16,250),'Alarm',s);c.t((16+wd('Alarm ',s)+4,250),'6:20 AM tomorrow',sb);c.t((384,250),'66° inside',s,0,'ra')
    if st=='ring':
        c=C(0);c.t((200,18),'Good morning',F(sf,40),1,'ma');c.r((16,74,384,74),1);c.r((16,77,384,79),1)
        c.t((200,160),'6:20',F(sf,176),1,'mm');c.r((16,244,384,244),1);c.t((384,220),'AM',sb,1,'ra');c.t((16,258),'KEY to stop',sb,1);c.t((384,258),'BOOT to snooze',s,1,'ra')
    return c
# ---------- D: sky ----------
def sky(st):
    yy,xx=np.mgrid[:H,:W].astype(float)
    def hill(b,a,p,q):return b+a*np.sin(xx/p+q)+a*.45*np.sin(xx/(p*.43)+q*2.1)
    if st=='ring':
        cx,cy=200,222;d=np.hypot(xx-cx,yy-cy);an=np.arctan2(yy-cy,xx-cx);g=.93-.0*yy
        rays=(np.sin(an*20)>0)&(d>70);g=np.where(rays,.66,.97)
    elif st=='day':g=.80+.2*yy/215
    else:g=np.clip(.0+.42*(yy/215)**2.4,0,1)
    a=bay(g)
    rnd=random.Random(3)
    if st in('idle','music'):
        for _ in range(60):
            x,y=rnd.randrange(4,396),rnd.randrange(4,150);a[y,x]=1
            if rnd.random()<.3:a[y-1:y+2,x]=1;a[y,x-1:x+2]=1
        mx,my,mr=(346,40,27) if st=='idle' else (900,40,27);d=np.hypot(xx-mx,yy-my);a[d<mr+4]=0;moon=(d<mr)&(np.hypot(xx-mx+12,yy-my+5)>mr-5);a[moon]=1
        pass
    if st=='ring':a[d<62]=1;a[(d>=62)&(d<65)]=0
    if st=='day':d=np.hypot(xx-336,yy-52);a[d<38]=1;a[d<28]=1;a[(d>=27)&(d<30)]=0
    h1=hill(200,9,52,.6);h2=hill(216,7,38,2.4);tn=.5 if st in('ring','day') else .24
    m=yy>h1;a[m]=bay(np.full((H,W),tn))[m];a[(yy>h1)&(yy<h1+1.6)]=0 if st in('ring','day') else 1
    a[yy>h2]=0
    rnd=random.Random(8)
    for _ in range(26):
        x=rnd.randrange(6,394);yb=int(h2[0,x]) +3;hh=rnd.randrange(13,27)
        for k in range(hh):
            w=int((k%6)*.55+k*.24)+1;a[max(0,yb-hh+k),max(0,x-w):x+w+1]=0
    c=C();c.paste(Image.fromarray((a*255).astype(np.uint8)),(0,0));return c
def halo(c,xy,s,f,ink,a='la',r=4):
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m);d.fontmode='1';d.text(xy,s,font=f,fill=255,anchor=a,stroke_width=r);im=np.array(c.im);im[np.array(m)>127]=255*(1-ink)
    c.paste(Image.fromarray(im),(0,0));c.t(xy,s,f,ink,a)
def D(st):
    c=sky(st);n='nunito-900';s=F('nunito-800',23)
    if st in('idle','day'):
        ink=1 if st=='idle' else 0
        halo(c,(16,8),'Monday, Dec 28',s,ink);halo(c,(16,36),'66° inside',s,ink) 
        f=F(n,124);t='10:49' if st=='idle' else '2:15';halo(c,(200,134),t,f,ink,'mm',5);halo(c,(386,174),'PM',F(n,21),ink,'ra',3)
    if st=='music':
        c.r((12,12,186,186),1);c.paste(cover(170),(14,14));f=F(n,70);halo(c,(200,24),'10:49',f,1,'la',4)
        halo(c,(200,106),'Moog City',F(n,30),1);halo(c,(200,144),'C418',F('nunito-600',23),1)
    if st=='ring':
        halo(c,(200,104),'6:20',F(n,132),0,'mm',6);halo(c,(200,20),'Good morning',F(n,30),0,'mm',4)
        c.t((16,252),'KEY stop',F(n,24),1);c.t((384,252),'BOOT snooze',F('nunito-600',24),1,'ra')
    else:
        c.t((14,248),I['alarm'],F('mdi',36),1);c.t((58,244),'6:20 AM',F(n,34),1);c.t((386,252),'Tomorrow',s,1,'ra')
    return c
