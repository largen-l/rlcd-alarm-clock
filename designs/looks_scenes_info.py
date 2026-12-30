from base import *
from looks_numbers_analog import SC,IN,AN
def night(top=0,bot=.35,stars=70,hz=300,seed=3,p=2.2):
    a=bay(np.clip(top+(bot-top)*(yy/hz)**p,0,1));q=random.Random(seed)
    for _ in range(stars):
        x,y=q.randrange(3,397),q.randrange(3,int(hz*.75));a[y,x]=1
        if q.random()<.25:a[y,x-2:x+3]=1;a[y-2:y+3,x]=1
    return a
def tone(a,m,v):a[m]=bay(np.broadcast_to(np.asarray(v,float),(H,W)))[m]
@look('Star horizon',SC,'Watchy Starry Horizon')
def _():
    a=night(0,0,150,300);r=np.hypot(xx-200,yy-640);tone(a,r<430,np.clip((430-r)/90,0,1)*.0+.0);a[abs(r-430)<2]=1;g=np.clip(1-(r-430)/46,0,1)*.6;m=(r>430)&(r<476);tone(a,m,g);c=C();P(c,a)
    halo(c,(200,100),'10:49',F('orbitron-700',92),1,'mm',4);c.t((200,170),'MONDAY 28 DEC',F('orbitron-700',17),1,'mm');c.t((200,250),'6:20 AM',F('orbitron-700',24),1,'mm');c.t((200,278),'66°F',F('orbitron-700',16),1,'mm');return c
@look('Moonlit sea',SC)
def _():
    a=night(0,.12,50,170);d=np.hypot(xx-300,yy-62);a[d<44]=0;tone(a,d<36,1.0);tone(a,(np.hypot(xx-290,yy-54)<9)|(np.hypot(xx-312,yy-74)<6)|(np.hypot(xx-306,yy-46)<4),.7)
    a[yy>=170]=0;t=(yy-170)/130;w=np.sin(xx/(9+t*16)+yy*1.7)+np.sin(xx/5.3-yy*.9)*.6;wd_=14+t*60;gl=(yy>172)&(abs(xx-300)<wd_*(1+.4*np.sin(yy*2.1)))&(w>.1);a[gl]=1;a[(yy>172)&(((yy-172)%14)<1)&(np.sin(xx/11+yy)>.75)]=1;a[(yy>=169)&(yy<171)]=1
    c=C();P(c,a);halo(c,(14,20),'10:49',F('playfair-display-900',92),1,'la',3);c.t((18,136),'Monday, Dec 28 · 66°',F('playfair-display-700',19),1);halo(c,(18,254),'Alarm 6:20 AM',F('playfair-display-700',26),1,'la',5);return c
@look('City night',SC)
def _():
    a=night(0,.5,40,230);q=random.Random(6);x=0
    while x<400:
        w=q.randrange(26,58);h=q.randrange(50,118);a[238-h:,x:x+w]=0;a[238-h:238-h+1,x:x+w]=1;a[238-h:,x:x+1]=1
        for yy_ in range(238-h+8,234,10):
            for xx_ in range(x+6,min(x+w-6,398),9):
                if q.random()<.42:a[yy_:yy_+5,xx_:xx_+4]=1
        x+=w
    a[238:]=0;a[238:240]=1;c=C();P(c,a);halo(c,(200,84),'10:49',F('bebas-neue-400',112),1,'mm',5);s=F('barlow-condensed-700',25);halo(c,(14,8),'MONDAY 28',s,1);halo(c,(386,8),'66°',s,1,'ra');al(c,270,1,'barlow-condensed-700',27);return c
@look('Snowy cabin',SC)
def _():
    a=night(0,.25,0,220);q=random.Random(4);b=212+10*np.sin(xx/70+1);a[yy>b]=1
    def tree(x,yb,h):
        for k in range(h):
            w=int((k%14)*.7+k*.26)+1;a[yb-h+k,max(0,x-w):x+w+1]=0
            if k%14>10:a[yb-h+k,max(0,x-w):x+w+1:2]=1
        a[yb:yb+6,x-2:x+3]=0
    for x,h in((24,84),(62,64),(372,92),(334,66),(300,48)):tree(x,220+(x%9),h)
    c=C();P(c,a);c.r((140,176,236,232),0);c.d.polygon([(126,180),(188,134),(250,180)],fill=255,outline=0);c.d.line([(126,181),(188,135),(250,181)],fill=0,width=3);c.r((212,136,224,160),0);c.r((210,132,226,138),1)
    c.r((154,192,176,212),1);c.r((164,192,165,212),0);c.r((154,201,176,202),0);c.r((198,194,218,232),1);c.r((200,196,216,232),0)
    for k in range(5):cir(c,220+k*7+(k%2)*4,122-k*13,4+k*1.5,1)
    a=G(c)
    for _ in range(130):
        x,y=q.randrange(2,398),q.randrange(2,205);a[y:y+2,x:x+2]=1
    P(c,a);halo(c,(200,62),'10:49',F('nunito-900',88),1,'mm',5);al(c,266,0,'nunito-800',25,right='Mon 28 · 66°');return c
@look('Sunset drive',SC,'Norulab Ligne de fuite')
def _():
    a=night(0,.1,60,170);d=np.hypot(xx-200,yy-150);m=(d<92)&(yy<176);a[m]=1;a[m&(yy>104)&(((yy-104)%12)<(yy-104)/9)]=0;a[yy>=176]=0;a[(yy>=175)&(yy<177)]=1
    for k in range(-14,15):
        x=200+k*(16+(yy-176)*.62);a[(yy>=176)&(abs(x-xx)<.9)]=1
    y=176
    for k in range(9):y=176+2.2*(k+1)**1.95;a[(abs(yy-y)<.8)]=1
    c=C();P(c,a);halo(c,(200,72),'10:49',F('unbounded-900',74),0,'mm',5);s=F('unbounded-700',16);c.t((12,10),'MON 28',s,1);c.t((388,10),'66°',s,1,'ra');halo(c,(200,268),'WAKE 6:20 AM',F('unbounded-700',21),1,'mm',7);return c
@look('Cat on the sill',SC)
def _():
    c=C();c.r((0,0,400,300),0);c.rr((190,14,386,214),6,1);a=G(c);n=night(0,.3,60,214,9);m=(xx>198)&(xx<378)&(yy>22)&(yy<206);a[m]=n[m];a[np.hypot(xx-340,yy-58)<22]=1;a[(np.hypot(xx-348,yy-52)<18)&(np.hypot(xx-340,yy-58)<23)]=0;a[(abs(xx-288)<3)&(yy>14)&(yy<214)]=1;a[(abs(yy-112)<3)&(xx>190)&(xx<386)]=1;P(c,a)
    c.r((170,214,400,224),1)
    k=Image.new('L',(W,H));d=ImageDraw.Draw(k);d.ellipse((214,128,284,222),fill=255);d.ellipse((222,92,272,140),fill=255);d.polygon([(224,108),(226,78),(244,98)],fill=255);d.polygon([(270,108),(268,78),(250,98)],fill=255);d.line([(276,208),(312,212),(324,196),(318,182)],fill=255,width=10,joint='curve');d.ellipse((313,177,323,187),fill=255);d.rectangle((206,215,330,240),fill=0)
    b=np.array(k)>127;a=G(c);a[outline(b,2)&(yy<214)]=1;a[b&(yy<214)]=0;P(c,a);cir(c,238,114,4,1);cir(c,256,114,4,1);c.r((237,111,239,117),0);c.r((255,111,257,117),0);c.d.polygon([(245,122),(250,122),(247,126)],fill=255)
    c.t((14,16),'Monday',F('fredoka-700',27),1);c.t((14,46),'Dec 28 · 66°',F('fredoka-300',22),1);f=F('fredoka-700',104);c.t((12,132),'10',f,1,'lm');c.t((12,212),'49',f,1,'lm') if 0 else c.t((12,214),'49',f,1,'lm');c.t((200,262),'purrs at 6:20 AM',F('fredoka-700',24),1,'lm');return c
@look('Desert caravan',SC,'Norulab Siq')
def _():
    a=bay(np.clip(1.1-.55*(yy/200),0,1));d=np.hypot(xx-310,yy-120);a[d<40]=1;a[abs(d-40)<1.5]=0
    h1=196+22*np.sin(xx/68+.4);h2=226+16*np.sin(xx/90+2.6);tone(a,yy>h1,.62);a[abs(yy-h1)<1]=0;a[yy>h2]=0
    c=C();P(c,a)
    for x0 in(74,122,170):
        y0=int(h1[0,x0])-22;c.d.ellipse((x0-15,y0,x0+13,y0+13),fill=0);c.d.ellipse((x0-7,y0-7,x0+5,y0+8),fill=0);[c.r((x0+q,y0+8,x0+q+1,y0+24),0) for q in(-11,-7,6,10)];ln(c,[(x0+11,y0+6),(x0+19,y0-3),(x0+19,y0-9)],3);c.r((x0+18,y0-11,x0+25,y0-8),0)
    halo(c,(150,72),'10:49',F('righteous-400',90),0,'mm',5);s=F('righteous-400',22);halo(c,(14,126),'Monday 28 · 66°',s,0,'la',4);c.t((200,270),'Alarm 6:20 AM',F('righteous-400',25),1,'mm');return c
@look('Iceberg',SC,'Norulab Banquise')
def _():
    c=C(1);a=G(c);w=126+3*np.sin(xx/14);tone(a,yy>w,np.clip(.55-(yy-126)/260,.05,1));P(c,a);top=[(210,128),(238,76),(262,92),(296,34),(330,88),(350,80),(378,128)];bt=[(196,128),(214,190),(250,226),(276,284),(318,250),(352,214),(388,128)]
    c.d.polygon(top,fill=255,outline=0);c.d.line(top,fill=0,width=3,joint='curve');c.d.polygon(bt,fill=255);c.d.line([(296,34),(284,84),(300,126)],fill=0,width=1);a=G(c);k=Image.new('L',(W,H));ImageDraw.Draw(k).polygon(bt,fill=255);m=(np.array(k)>0)&(yy>w);tone(a,m,.86);a[abs(yy-w)<1.4]=0
    P(c,a);halo(c,(14,18),'10',F('unbounded-900',84),0,'la',0);halo(c,(14,146),'49',F('unbounded-900',84),1,'la',5);c.t((292,196),'6:20',F('unbounded-700',26),0,'mm');c.t((292,168),I['alarm'],F('mdi',26),0,'mm');halo(c,(14,266),'MON 28 · 66°',F('unbounded-700',16),1,'la',4)
    return c
@look('Orbit',SC)
def _():
    a=night(0,0,90,300,12);cx,cy=278,140;d=np.hypot(xx-cx,yy-cy);u=(xx-cx)*.94+(yy-cy)*.34;v=-(xx-cx)*.34+(yy-cy)*.94;rr_=np.hypot(u,v/.26);ring=(rr_>84)&(rr_<122)&~((rr_>100)&(rr_<104));sh=np.clip(.95-((xx-cx+26)**2+(yy-cy+26)**2)**.5/104,0.05,1)
    a[d<64]=0;tone(a,d<60,sh);fr=ring&((v>0)|(d>62));a[(rr_>81)&(rr_<125)&((v>0)|(d>62))]=0;a[fr&~((rr_>92)&(rr_<93))]=1;c=C();P(c,a);halo(c,(14,18),'10:49',F('michroma-400',54),1,'la',4);c.t((18,92),'MON 28 DEC',F('michroma-400',14),1);c.t((18,118),'66°F',F('michroma-400',14),1);c.t((18,232),'NEXT TRANSIT',F('michroma-400',12),1);c.t((16,252),'6:20 AM',F('michroma-400',24),1);return c
@look('Misty mountains',SC)
def _():
    a=np.ones((H,W),np.uint8);
    for b,am,p,q,v in((118,26,46,.4,.86),(150,24,38,2.1,.66),(184,22,52,4.4,.42),(214,18,44,1.2,.2),(246,12,60,3.0,0)):
        h=b+am*np.sin(xx/p+q)+am*.5*np.sin(xx/(p*.37)+q*3)+am*.15*np.sin(xx/5+q);tone(a,yy>h,np.clip(v+(yy-h)/150*.5*(v>0),0,1))
    c=C();P(c,a);halo(c,(200,62),'10:49',F('playfair-display-900',108),0,'mm',4);s=F('playfair-display-700',20);halo(c,(200,140),'Monday, December 28',s,0,'mm',5);c.t((16,276),'6:20 AM',F('playfair-display-700',24),1,'lm');c.t((384,276),'66°',F('playfair-display-700',24),1,'rm');return c
@look('Rainy window',SC)
def _():
    a=np.zeros((H,W),np.uint8);q=random.Random(5)
    for _ in range(150):
        x,y,l=q.randrange(0,400),q.randrange(-10,240),q.randrange(8,26)
        for k in range(l):
            X,Y=int(x-k*.35),y+k
            if 0<=X<400 and 0<=Y<236:a[Y,X]=1
    for _ in range(16):
        x,y,r=q.randrange(0,400),q.randrange(244,296),q.randrange(8,26);d=np.hypot(xx-x,(yy-y)*2.6);a[abs(d-r)<1.1]=1
    c=C();P(c,a);halo(c,(200,112),'10:49',F('nunito-900',118),1,'mm',9);s=F('nunito-800',23);halo(c,(16,10),'Monday, Dec 28',s,1,'la',6);halo(c,(384,10),'66°',s,1,'ra',6);halo(c,(200,214),'Alarm 6:20 AM',F('nunito-800',27),1,'mm',7);return c
@look('House plant',SC)
def _():
    c=C();c.d.polygon([(284,216),(372,216),(358,286),(298,286)],fill=0);c.r((276,204,380,220),0)
    for an,L,wd_ in((-62,120,30),(-38,150,34),(-12,172,36),(14,160,36),(40,136,34),(66,104,28)):
        b=(328,206);t=pol(*b,L,an);m1=pol(*pol(*b,L*.5,an),wd_,an+90);m2=pol(*pol(*b,L*.5,an),wd_,an-90)
        pt=[]
        for u in np.linspace(0,1,24):pt.append(((1-u)**2*b[0]+2*u*(1-u)*m1[0]+u*u*t[0],(1-u)**2*b[1]+2*u*(1-u)*m1[1]+u*u*t[1]))
        for u in np.linspace(1,0,24):pt.append(((1-u)**2*b[0]+2*u*(1-u)*m2[0]+u*u*t[0],(1-u)**2*b[1]+2*u*(1-u)*m2[1]+u*u*t[1]))
        c.d.polygon(pt,fill=0,outline=255);ln(c,[b,pol(*b,L*.86,an)],1,1)
    halo(c,(12,18),'10',F('fraunces-900',118),0,'la',3);halo(c,(12,126),'49',F('fraunces-900',118),0,'la',3);s=F('fraunces-600',21);halo(c,(14,8),'Monday, Dec 28',s,0,'la',3);c.t((14,264),'Alarm 6:20 AM · 66°',s);return c
# ---- useful
@look('Sleep countdown',IN)
def _():
    c=C(0);c.t((16,12),'10:49 PM',F('inter9',34),1);c.t((384,18),'Mon 28 · 66°',F('inter7',20),1,'ra');c.t((16,76),'Sleep left',F('inter7',22),1);f=F('inter9',104);c.t((12,206),'7',f,1,'ls');c.t((76,206),'h',F('inter9',44),1,'ls');c.t((122,206),'31',f,1,'ls');c.t((250,206),'m',F('inter9',44),1,'ls')
    c.rr((16,228,384,242),7,None,1,2)
    c.rr((16,228,362,242),7,1);c.t((16,268),'of 8 hours',F('inter7',18),1,'lm');c.t((384,268),'Alarm 6:20 AM',F('inter9',20),1,'rm');return c
@look('Tiles',IN)
def _():
    c=C();
    def t(b,l,f=0):c.rr(b,14,f,0,2);c.t((b[0]+12,b[1]+9),l,F('inter7',15),1-f)
    t((8,8,262,180),'Now');c.t((135,102),'10:49',F('inter9',82),1,'mm');c.t((250,18),'PM',F('inter7',15),1,'ra')
    t((272,8,392,90),'Monday',1);c.t((332,60),'28',F('inter9',44),0,'mm');t((272,98,392,180),'Inside',1);c.t((334,149),'66°',F('inter9',40),0,'mm')
    t((8,190,196,292),'Alarm tomorrow',1);c.t((102,250),'6:20',F('inter9',52),0,'mm');t((206,190,392,292),'Sleep left',1);c.t((299,250),'7h 31m',F('inter9',38),0,'mm');return c
@look('Week line',IN,'Norulab Semaine')
def _():
    c=C();c.t((200,96),'10:49',fit('inter9','10:49',372),0,'mm');c.t((16,8),'December 28',F('inter7',20));c.t((384,8),'66°',F('inter7',20),0,'ra');c.r((28,212,372,214))
    for k,(d,n) in enumerate(zip('MTWTFSS',(28,29,30,31,1,2,3))):
        x=36+k*54.7;cir(c,x,213,17 if k==0 else 7,0 if k==0 else 1,0,2);c.t((x,186),d,F('inter9',19),0,'mm');
        if k==0:c.t((x,213),'28',F('inter9',16),1,'mm')
        else:c.t((x,236),str(n),F('inter7',15),0,'mm')
        if k<5 and k>0:cir(c,x,213,3,0)
    al(c,274,s=21);return c
@look('Tear-off calendar',IN)
def _():
    c=C(0);c.rr((14,20,178,286),8,1);c.rr((14,20,178,72),8,0,1,2);c.r((16,62,176,72),0);c.r((14,72,178,73),1);c.t((96,46),'DECEMBER',F('oswald-700',26),1,'mm');[cir(c,x,20,6,1,0,2) for x in(56,136)];c.t((96,166),'28',F('oswald-700',140),0,'mm');c.t((96,266),'MONDAY',F('oswald-500',24),0,'mm')
    x=290;c.t((x,86),'10',F('oswald-700',104),1,'mm');c.t((x,196),'49',F('oswald-700',104),1,'mm');c.t((x,270),'6:20 AM · 66°',F('oswald-500',25),1,'mm');return c
@look('Day so far',IN)
def _():
    c=C();c.t((200,82),'10:49',fit('space-grotesk-700','10:49',330),0,'mm');s=F('space-grotesk-700',18);c.t((16,154),'Monday, Dec 28',s);c.t((384,154),'day 95% done',s,0,'ra')
    for k in range(24):
        x=16+k*15.4;f=k<22;h=52
        c.r((x,186,x+11,186+h),0 if f else 1);c.d.rectangle((x,186,x+11,186+h),outline=0)
        if k==22:c.r((x,186+h*(1-.82),x+11,186+h),0)
        if k%6==0:c.t((x,244),('12a','6a','12p','6p')[k//6],F('space-grotesk-500',14))
    al(c,280,0,'space-grotesk-700',19,right='66°');return c
@look('Moon phase',IN)
def _():
    c=C(0);cx,cy,r=294,112,84;a=G(c);d=np.hypot(xx-cx,yy-cy);rnd=random.Random(2)
    g=np.full((H,W),.97)
    for x,y,q in((270,80,20),(306,104,26),(268,130,16),(320,64,12),(296,150,13),(246,104,9)):g[np.hypot(xx-x,yy-y)<q]=.72
    y=np.sqrt(np.clip(r*r-(yy-cy)**2,0,None));m=(d<r)&(xx-cx<y*.52);tone(a,m,g);a[(d<r)&~m]=0;a[(abs(d-r)<.8)]=1;P(c,a);c.t((14,14),'Monday, Dec 28',F('fraunces-600',21),1);c.t((12,44),'10',F('fraunces-900',98),1);c.t((12,134),'49',F('fraunces-900',98),1);s=F('fraunces-600',20);c.t((cx,220),'Waning gibbous',s,1,'mm');al(c,272,1,'fraunces-600',22,right='66°');return c
@look('Binary',IN)
def _():
    c=C(0)
    for k,ch in enumerate('1049'):
        for b in range(4):
            x=62+k*66+(18 if k>1 else 0);y=54+b*50;on=int(ch)>>(3-b)&1
            cir(c,x,y,19,1 if on else None,1,2)
        c.t((62+k*66+(18 if k>1 else 0),248),ch,F('jetbrains-mono-800',27),1,'mm')
    for b in range(4):c.t((22,54+b*50),str(8>>b),F('jetbrains-mono-700',18),1,'mm')
    s=F('jetbrains-mono-800',19);x=390;c.t((x,36),'MON',s,1,'ra');c.t((x,60),'28',s,1,'ra');c.t((x,110),'66°',s,1,'ra');c.t((x,180),I['alarm'],F('mdi',26),1,'ra');c.t((x,212),'6:20',s,1,'ra');c.t((x,236),'AM',s,1,'ra');return c
@look('Truchet weave',IN)
def _():
    q=random.Random(1049);a=np.ones((H,W),np.uint8);z=40
    for j in range(8):
        for i in range(10):
            f=q.random()<.5;X,Y=xx-i*z,yy-j*z;m=(X>=0)&(X<z)&(Y>=0)&(Y<z)
            for u,v in(((0,0),(z,z)) if f else ((z,0),(0,z))):
                d=np.hypot(X-u,Y-v);a[m&(abs(d-z/2)<7)]=0;a[m&(abs(d-z/2)<2)]=1
    c=C();P(c,a);c.rr((36,74,364,212),18,1,0,4);c.t((200,132),'10:49',F('syne-800',68),0,'mm');c.t((200,190),'Mon 28 · 66° · Alarm 6:20',F('syne-700',18),0,'mm');return c
@look('Rings',IN)
def _():
    c=C(0);cx,cy=140,150
    for r,v,lab in((128,49/60,'MIN'),(102,10.82/12,'HR'),(76,.95,'DAY')):
        a=G(c);d=np.hypot(xx-cx,yy-cy);an=np.degrees(np.arctan2(xx-cx,cy-yy))%360;b=abs(d-r)<9;tone(a,b,.16);a[b&(an<v*360)]=1;P(c,a)
        for q in(0,v*360):x,y=pol(cx,cy,r,q);cir(c,x,y,9.3,1)
    c.t((cx,cy),'66°',F('nunito-900',42),1,'mm');s=F('nunito-800',22);x=388;c.t((x,20),'Mon, Dec',s,1,'ra') if 0 else c.t((x,18),'Mon 28',s,1,'ra');c.t((x,112),'10',F('nunito-900',72),1,'rm');c.t((x,176),'49',F('nunito-900',72),1,'rm');c.t((x,250),'6:20 AM',s,1,'ra');return c
@look('Contour map',IN)
def _():
    g=np.zeros((H,W))
    for x,y,s,h in((90,70,70,1),(300,210,90,1.2),(330,40,60,.7),(130,260,70,.8),(210,130,100,.5)):g+=h*np.exp(-((xx-x)**2+(yy-y)**2)/(2*s*s))
    g+=.03*np.sin(xx/17)*np.cos(yy/21);l=(g*13);e=np.floor(l);a=np.ones((H,W),np.uint8);dd=(e!=np.roll(e,1,0))|(e!=np.roll(e,1,1));a[dd]=0;mj=dd&(np.round(l)%4==0);a[mj|np.roll(mj,1,0)|np.roll(mj,1,1)]=0;a[0]=1;a[:,0]=1
    c=C();P(c,a);halo(c,(200,140),'10:49',F('space-grotesk-700',124),0,'mm',9);s=F('space-grotesk-700',20);halo(c,(14,12),'Mon 28 Dec',s,0,'la',5);halo(c,(386,12),'66°',s,0,'ra',5);halo(c,(14,264),'Alarm 6:20 AM',s,0,'la',5);return c
@look('Colour blocks',IN)
def _():
    c=C();
    for b,g in(((0,0,256,176),1),((264,0,400,84),0),((264,92,400,176),.75),((0,184,92,300),.5),((100,184,256,300),1),((264,184,400,300),0)):
        a=G(c);m=(xx>=b[0])&(xx<b[2])&(yy>=b[1])&(yy<b[3]);tone(a,m,g*1.02-.01);P(c,a)
    for q in((256,0,263,300),(0,176,400,183),(256,84,400,91),(92,184,99,300)):c.r(q)
    c.t((128,88),'10:49',F('bebas-neue-400',124),0,'mm');f=F('bebas-neue-400',34);c.t((332,42),'MONDAY',f,1,'mm');halo(c,(332,134),'28 DEC',f,0,'mm',6);halo(c,(46,242),'66°',F('bebas-neue-400',42),0,'mm',6);c.t((178,226),'ALARM',F('bebas-neue-400',28),0,'mm');c.t((178,262),'6:20 AM',F('bebas-neue-400',42),0,'mm');c.t((332,242),'PM',F('bebas-neue-400',76),1,'mm');return c
