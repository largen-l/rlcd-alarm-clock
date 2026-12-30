from base import *
from looks_numbers_analog import WO,RE,SC,IN
# ---- words
@look('Word clock',WO,'InkyPi Word')
def _():
    c=C(0);g=['ITLISASTIME','ACQUARTERDC','TWENTYFIVEX','HALFBTENFTO','PASTERUNINE','ONESIXTHREE','FOURFIVETWO','EIGHTELEVEN','SEVENTWELVE','TENSEOCLOCK']
    on={(0,0),(0,1),(0,3),(0,4)}|{(1,0)}|{(1,k) for k in range(2,9)}|{(3,9),(3,10)}|{(7,k) for k in range(5,11)}
    f=F('inter9',22);thin=F('inter4',15)
    for r,row in enumerate(g):
        for k,ch in enumerate(row):
            p=(30+k*25,20+r*27);c.t(p,ch,f if(r,k) in on else thin,1,'mm')
    a=G(c)
    for r in range(10):
        for k in range(11):
            if(r,k) not in on:
                x,y=30+k*25,20+r*27;b=a[y-12:y+13,x-12:x+13];b[(np.add.outer(np.arange(b.shape[0]),np.arange(b.shape[1]))%2)==0]=0
    P(c,a);s=F('inter7',19);x=388;c.t((x,12),'Mon 28',s,1,'ra');c.t((x,38),'66°',s,1,'ra');c.t((x,234),I['alarm'],F('mdi',26),1,'ra');c.t((x,264),'6:20',s,1,'ra');c.t((14,284),'minute 49',F('inter7',14),1,'lm') if 0 else None
    for k in range(4):cir(c,346+k*12,150,3,1 if k<4 else None,1)
    return c
@look('Spelled out',WO)
def _():
    c=C();f=F('dm-serif-display-400',78);c.t((14,86),'ten',f,0,'ls');c.t((14,150),'forty-',f,0,'ls');c.t((14,214),'nine',f,0,'ls');s=F('inter7',20);x=386;c.t((x,18),'Monday',s,0,'ra');c.t((x,44),'Dec 28',s,0,'ra');c.t((x,70),'66°',s,0,'ra');c.t((x,196),'PM',s,0,'ra');c.r((14,240,386,241));al(c,266,s=20);return c
@look('About eleven',WO)
def _():
    c=C(0);c.t((16,20),"it's nearly",F('fredoka-300',44),1);c.t((14,66),'ten to',F('fredoka-700',88),1);c.t((14,146),'eleven',F('fredoka-700',88),1);al(c,268,1,'fredoka-700',22,right='Mon 28 · 66°');return c
@look('Typewriter',WO)
def _():
    c=C();f=F('special-elite-400',23);s=F('special-elite-400',66)
    for y in range(12,300,24):cir(c,12,y,4,None,0) if y%48==12 else None
    c.t((34,18),'Monday, December 28, 1926'.replace('1926','2026'),f);c.t((34,60),'The time is now',f);c.t((34,96),'10:49 p.m.',s);c.t((34,180),'It is 66 degrees inside.',f);c.t((34,210),'Wake me at 6:20 a.m.',f);c.r((34,238,232,240));c.t((34,254),'- the management',f);return c
@look('Front page',WO)
def _():
    c=C();c.t((200,24),'The Bedroom Times',F('unifrakturcook-700',38),0,'mm');c.r((10,48,390,49));s=F('courier-prime-700',14);c.t((12,53),'MONDAY, DEC. 28',s);c.t((388,53),'66° INSIDE',s,0,'ra');c.r((10,70,390,73))
    c.t((200,120),'10:49',fit('playfair-display-900','10:49',290),0,'mm') if 0 else c.t((200,122),'10:49 P.M.',fit('playfair-display-900','10:49 P.M.',376),0,'mm')
    c.r((10,170,390,171));c.t((12,180),'Alarm Set',F('playfair-display-900',30));c.t((12,214),'For 6:20',F('playfair-display-900',30));c.t((12,256),'Snooze still an',F('playfair-display-700',17));c.t((12,275),'option, say sources',F('playfair-display-700',17))
    c.r((206,180,207,290))
    for k in range(9):
        y=184+k*12;c.r((218,y,388-(47 if k in(3,8) else (k*7)%9),y+3)) if 0 else fill(c,(yy>=y)&(yy<y+5)&(xx>=218)&(xx<388-(60 if k in(3,8) else (k*7)%9)),.55)
    return c
@look('Boarding pass',WO)
def _():
    c=C(0);c.rr((8,20,392,280),14,1);c.r((8,34,392,66),0);c.rr((8,20,392,66),14,0,1,2);c.r((9,50,391,66),0);c.t((22,43),'NIGHT FLIGHT',F('barlow-condensed-700',26),1,'lm');c.t((378,43),'MON 28 DEC',F('barlow-condensed-700',26),1,'rm')
    l=F('inter7',13);b=F('barlow-condensed-700',46);c.t((22,78),'NOW',l);c.t((20,90),'10:49',F('barlow-condensed-700',96));c.t((22,196),'WAKE UP',l);c.t((22,210),'6:20',b);c.t((126,196),'CABIN',l);c.t((126,210),'66°',b);c.t((204,196),'SLEEP',l);c.t((204,210),'7H31',b)
    for y in range(72,278,10):c.r((300,y,301,y+5))
    cir(c,300,68,9,0);cir(c,300,281,9,0)
    rnd=random.Random(5);y=78
    while y<266:
        h=rnd.choice([1,2,2,3,5]);c.r((322,y,376,y+h-1));y+=h+rnd.choice([1,2,3])
    return c
@look('Receipt',WO)
def _():
    c=C(0);a=G(c);a[(xx>66)&(xx<334)&(yy>8)&(yy<284+((xx-66)%14-7).__abs__())]=1;P(c,a);f=F('courier-prime-700',19)
    c.t((200,28),'** GOOD NIGHT **',f,0,'mm');c.t((200,50),'MON 12/28/2026',f,0,'mm');c.t((200,68),'-'*21,f,0,'mm');c.t((200,112),'10:49',F('courier-prime-700',80),0,'mm');c.t((200,148),'-'*21,f,0,'mm')
    for k,(l,r) in enumerate((('ROOM','66 F'),('ALARM','6:20 AM'),('SLEEP LEFT','7H 31M'))):c.t((84,162+k*24),l,f);c.t((316,162+k*24),r,f,0,'ra')
    c.t((200,262),'10492812',F('libre-barcode-39-400',46),0,'mm');return c
@look('Handwritten note',WO)
def _():
    c=C(1);a=G(c);a[(yy%28<1)&(yy>50)]=0;a[(abs(xx-46)<1)]=0;P(c,a);f=F('caveat-700',38)
    halo(c,(60,6),'Monday the 28th',f,0,'la',2);halo(c,(58,44),'10:49',F('caveat-700',146),0,'la',3);halo(c,(330,144),'pm',f,0,'la',2);halo(c,(60,204),'wake up at 6:20 !!',f,0,'la',2);halo(c,(60,246),"(it's 66° in here)",f,0,'la',2);return c
# ---- retro
@look('Command prompt',RE,'Watchy DOS')
def _():
    c=C(0);f=F('vt323-400',29);L=['C:\\BEDROOM> time','','','','','C:\\BEDROOM> dir','ALARM    SET   6:20 AM','ROOM     TMP   66 F','MONDAY   DAY   12-28-26','C:\\BEDROOM> _']
    for k,s in enumerate(L):c.t((14,6+k*29),s,f,1)
    c.t((12,30),'10:49 PM',F('vt323-400',112),1);return c
@look('Old desktop',RE,'Watchy MacPaint')
def _():
    c=C();a=G(c);a[(xx+yy)%2==0]=0;P(c,a);c.r((0,0,400,22),1);c.r((0,22,400,22));f=F('chicago',16) if 0 else F('silkscreen-700',16);c.t((12,11),'File   Alarm   Music',f,0,'lm');c.t((390,11),'66 F',f,0,'rm')
    def win(x,y,w,h,t):
        c.r((x+4,y+4,x+w+3,y+h+3));c.d.rectangle((x,y,x+w,y+h),fill=255,outline=0,width=2)
        for q in range(y+6,y+20,3):c.r((x+5,q,x+w-5,q))
        l=int(f.getlength(t));c.r((x+w//2-l//2-6,y+3,x+w//2+l//2+6,y+20),1);c.t((x+w//2,y+12),t,f,0,'mm');c.r((x+10,y+5,x+22,y+18),1);c.d.rectangle((x+11,y+6,x+21,y+17),outline=0);c.r((x,y+22,x+w,y+23))
    win(20,40,310,146,'Monday, Dec 28');c.t((175,126),'10:49',F('pixelify-sans-700',112),0,'mm');win(170,204,212,78,'Alarm');c.t((276,254),'6:20 AM',F('pixelify-sans-700',36),0,'mm')
    c.d.rectangle((40,214,92,256),fill=255,outline=0,width=2);c.d.rectangle((47,220,85,246),outline=0);c.r((52,256,80,262));c.r((34,266,98,282),1);c.t((66,274),'Music',f,0,'mm');return c
def dots(c,x0,y0,s,p,r,off=True,ink=1,font='press-start-2p-400',sz=8,sq=False):
    f=F(font,sz);w=int(f.getlength(s));m=Image.new('L',(w,sz+2));d=ImageDraw.Draw(m);d.fontmode='1';d.text((0,0),s,font=f,fill=255);b=np.array(m)>127;ys=np.where(b.any(1))[0];b=b[ys[0]:ys[-1]+1]
    for j in range(b.shape[0]):
        for i in range(b.shape[1]):
            x,y=x0+i*p,y0+j*p
            if b[j,i]:cir(c,x,y,r,ink) if not sq else c.r((x-r,y-r,x+r,y+r),ink)
            elif off:cir(c,x,y,.8,ink)
    return b.shape
@look('Dot matrix',RE)
def _():
    c=C(0);dots(c,8,72,'10:49',10,4.2);s=F('doto-900',26);c.t((14,14),'MONDAY 28 DEC',s,1);c.t((386,14),'66°F',s,1,'ra');c.r((0,48,400,49),1);c.r((0,172,400,173),1)
    dots(c,58,196,'6:20AM',6,2.4);c.t((14,218),I['alarm'],F('mdi',34),1,'lm');c.t((200,274),'TOMORROW MORNING',s,1,'mm');return c
@look('Flip dots',RE,'Norulab Magnetique')
def _():
    c=C();p=12.4;f=F('press-start-2p-400',8);cols,rows=32,24;g=np.zeros((rows,cols),bool)
    def put(s,x,y,sz=8,fn='press-start-2p-400'):
        m=Image.new('L',(cols,rows));d=ImageDraw.Draw(m);d.fontmode='1';d.text((x,y),s,font=F(fn,sz),fill=255);g[:]|=np.array(m)>127
    D={'0':'757','1':'1','4':'4'}
    P5={'0':['111','101','101','101','101','101','111'],'1':['010','110','010','010','010','010','111'],'4':['101','101','101','111','001','001','001'],'9':['111','101','101','111','001','001','111'],'6':['111','100','100','111','101','101','111'],'2':['111','001','001','111','100','100','111'],':':['0','0','1','0','1','0','0']}
    x=0
    for ch in'10:49':
        for j,r in enumerate(P5[ch]):
            for i,v in enumerate(r):
                if v=='1':
                    k=2 if ch!=':' else 2
                    for a in range(k):
                        for b in range(k):g[2+j*2+b,x+i*2+a]=1
        x+=len(P5[ch][0])*2+1
    x=16
    for ch in'6:20':
        for j,r in enumerate(P5[ch]):
            for i,v in enumerate(r):
                if v=='1' and 17+j<24:g[17+j,x+i]=1
        x+=len(P5[ch][0])+1
    c.r((0,0,400,300),0)
    for j in range(rows):
        for i in range(cols):
            X,Y=8+i*12.4,8+j*12.35
            cir(c,X,Y,5,1 if g[j,i] else 0,None if g[j,i] else 1)
    c.r((0,206,190,300),0);s=F('inter7',21);c.t((14,220),'Mon, Dec 28',s,1);c.t((14,250),'66°   Alarm',s,1);return c
@look('Glow tubes',RE)
def _():
    c=C(0);f=F('nunito-600',112)
    for x,ch in zip((14,106,212,304),'1049'):
        c.d.rounded_rectangle((x,34,x+82,206),40,outline=255,width=2);a=G(c);m=(xx>x+4)&(xx<x+78)&(yy>44)&(yy<202);mesh=m&(((xx+yy)%8==0)|((xx-yy)%8==0));a[mesh]=1;P(c,a);halo(c,(x+41,122),ch,f,1,'mm',7);c.r((x+8,206,x+74,218),1)
        for k in range(5):c.r((x+16+k*12,219,x+18+k*12,226),1)
    cir(c,201,96,5,1);cir(c,201,146,5,1);s=F('oswald-500',22);c.t((14,16),'MONDAY 28',s,1,'lm');c.t((386,16),'66°',s,1,'rm');c.r((0,228,400,229),1);al(c,262,1,'oswald-500',24);return c
@look('Departures',RE,'Norulab Quai 08')
def _():
    c=C(0);b=F('barlow-condensed-700',34);h=F('inter7',14)
    def row(y,s,n,x0=12,w=22,ht=36):
        for k in range(n):
            x=x0+k*(w+2);c.rr((x,y,x+w,y+ht),3,None,1,1);ch=s[k] if k<len(s) else ' ';c.t((x+w/2+1,y+ht/2),ch,b,1,'mm');c.r((x,y+ht//2,x+w,y+ht//2),0)
    f=F('barlow-condensed-700',120)
    for x,ch in zip((12,88,176,252),'1049'):c.rr((x,14,x+70,130),6,1);c.t((x+35,72),ch,f,0,'mm');c.r((x,71,x+70,73),0)
    cir(c,167,52,5,1);cir(c,167,92,5,1);s=F('inter9',24);c.t((388,16),'PM',s,1,'ra');c.t((388,100),'66°',s,1,'ra')
    for k,(l,t) in enumerate((('TODAY','MON 28 DEC'),('NEXT','WAKE UP 6:20'),('STATUS','ON TIME'))):
        y=144+k*50;c.t((12,y+18),l,h,1,'lm');row(y,t,12,84,24)
    return c
@look('Radio dial',RE)
def _():
    c=C();c.rr((6,6,393,293),22,None,0,4);c.rr((20,20,380,130),10,0);f=F('righteous-400',17)
    def X(m):return 36+m*328/60
    for m in range(0,61):c.r((X(m),52,X(m)+1,52+(22 if m%10==0 else 14 if m%5==0 else 8)),1)
    for m in range(0,61,10):c.t((X(m)+1,38),str(m),f,1,'mm')
    for h in range(1,13):c.t((36+(h-1)*328/11,108),str(h),F('righteous-400',22 if h==10 else 15),1,'mm')
    c.rr((36+9*328/11-17,94,36+9*328/11+17,122),6,None,1,2);c.r((X(49)-2,50,X(49)+3,88),1)
    c.t((24,146),'10:49',F('righteous-400',78));s=F('righteous-400',21);c.t((26,238),'Monday 28 · 66°',s);c.t((26,262),'Alarm 6:20 AM',s)
    for x,r in((324,48),):
        cir(c,x,214,r,0);cir(c,x,214,r-7,None,1,1)
        for k in range(24):ln(c,[pol(x,214,r-5,k*15),pol(x,214,r,k*15)],2,1)
        ln(c,[pol(x,214,14,294),pol(x,214,32,294)],5,1)
    return c
@look('Mix tape',RE)
def _():
    c=C();c.rr((8,8,391,250),16,0);c.rr((28,24,371,186),8,1);c.r((28,46,371,48),0);c.t((40,28),'A',F('inter9',18));c.t((360,28),'MON 28 DEC',F('inter7',16),0,'ra')
    c.t((200,86),'10:49',F('caveat-700',84),0,'mm');c.rr((66,122,334,176),26,0)
    for x in(102,298):cir(c,x,149,21,1);cir(c,x,149,10,0);[ln(c,[pol(x,149,8,k*60),pol(x,149,15,k*60)],4,0,False) for k in range(6)]
    c.r((146,132,254,166),1);a=G(c);m=(np.hypot(xx-102,yy-149)<66)&(xx>=146)&(xx<=254)&(yy>=132)&(yy<=166);a[m]=0;P(c,a)
    c.d.polygon([(92,250),(106,204),(294,204),(308,250)],fill=0,outline=255,width=2);cir(c,140,232,6,1);cir(c,260,232,6,1);al(c,276,0,'inter7',21,right='66°');return c
@look('Pixel quest',RE)
def _():
    c=C();u=8;a=G(c)
    def spr(x,y,rows,z=6):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!=' ':a[y+j*z:y+(j+1)*z,x+i*z:x+(i+1)*z]=0 if ch=='#' else 1
    for x,y in((26,60),(290,44)):spr(x,y,['  ####  ',' #oooo##',"#ooooooo#",'#########'],5)
    a[252:,:]=0
    for x in range(0,400,24):a[258:262,x+4:x+18]=1;a[274:278,(x+14)%400:(x+26)%400]=1
    spr(330,192,['  ####  ',' #oooo# ','########',' #o##o# ',' #o##o# ',' #o##o# ',' #o##o# ','########','########','########'],6)
    spr(60,204,['  ###  ',' ##### ',' #o#o# ',' ##### ','  ###  ','#######',' # # # ',' #   # '],6)
    for x in(170,200,230):spr(x,212,[' ## ','#oo#','#oo#',' ## '],5)
    P(c,a);c.t((204,132),'10:49',F('press-start-2p-400',64),0,'mm');f=F('press-start-2p-400',14);c.t((12,12),'MON 28',f);c.t((200,12),'66°F',f,0,'ma') if 0 else c.t((214,12),'TEMP 66',f,0,'ma');c.t((388,12),'PM',f,0,'ra');c.t((200,270),'NEXT LEVEL 6:20 AM',f,1,'mm') if 0 else None
    c.r((0,256,400,300),0);c.t((200,278),'NEXT LEVEL 6:20 AM',f,1,'mm');return c
@look('Falling blocks',RE,'Watchy Tetris')
def _():
    c=C();P5={'0':['111','101','101','101','111'],'1':['01','11','01','01','01'],'4':['101','101','111','001','001'],'9':['111','101','111','001','111']};z=18
    def blk(x,y,s=0,z=z):
        c.r((x,y,x+z-2,y+z-2),0);
        if s==0:c.d.rectangle((x+3,y+3,x+z-5,y+z-5),outline=255)
        elif s==1:c.r((x+4,y+4,x+z-6,y+z-6),1)
    c.d.rectangle((8,8,272,292),outline=0,width=4);x0=14
    for (ox,oy),ch in zip(((2,1),(8,1),(2,8),(8,8)),'1049'):
        for j,r in enumerate(P5[ch]):
            for i,v in enumerate(r):
                if v=='1':blk(x0+(ox+i)*z+(z if ch=='1' else 0),14+(oy+j)*z,0 if oy<5 else 1)
    for k in range(14):
        if k not in(6,):blk(x0+k*z,14+14*z,0)
    f=F('press-start-2p-400',14);s=F('press-start-2p-400',11);x=286;c.t((x,14),'MON 28',f);c.t((x,54),'TEMP',s);c.t((x,72),'66 F',f);c.t((x,112),'ALARM',s);c.t((x,130),'6:20',f);c.t((x,152),'AM',f);c.t((x,192),'NEXT',s)
    for p in((0,0),(1,0),(1,1),(2,1)):blk(x+p[0]*18,214+p[1]*18,0)
    return c
@look('Oscilloscope',RE,'Norulab Impulsion')
def _():
    c=C(0);a=G(c);a[((xx%40==0)&(yy%5==0))|((yy%40==20)&(xx%5==0))]=1;t=xx[0];w=150+14*np.sin(t/13);k=49/60*400;w-=92*np.exp(-((t-k)/7)**2)-46*np.exp(-((t-k-20)/7)**2)
    for i in range(399):
        lo,hi=sorted((w[i],w[i+1]));a[int(lo)-2:int(hi)+3,i]=1
    P(c,a);halo(c,(14,16),'10:49',F('michroma-400',56),1,'la',6);halo(c,(18,86),'MON 28 DEC',F('michroma-400',14),1,'la',5);halo(c,(14,226),'ALARM 6:20 AM',F('michroma-400',18),1,'la',6);halo(c,(14,258),'66°F   MINUTE 49',F('michroma-400',14),1,'la',5);return c
@look('Studio meters',RE)
def _():
    c=C();
    for x,v,l,t in((12,.82,'HOUR','10'),(206,49/60,'MINUTE','49')):
        c.rr((x,12,x+182,150),10,None,0,3);cx,cy=x+91,156
        for k in range(13):an=-42+k*84/12;ln(c,[pol(cx,cy,104,an),pol(cx,cy,118 if k%3 else 124,an)],3 if k<9 else 6,0,False)
        a=G(c);r=np.hypot(xx-cx,yy-cy);a[(abs(r-104)<1.3)&(abs(np.degrees(np.arctan2(xx-cx,cy-yy)))<42)]=0;P(c,a);ln(c,[(cx,148),pol(cx,cy,112,-42+84*v)],4,0,False);c.r((x+3,132,x+179,147),0);c.t((cx,140),l,F('inter9',13),1,'mm')
    c.t((200,200),'10:49',F('orbitron-900',82),0,'mm');al(c,268,0,'orbitron-700',19,right='MON 28 · 66°');return c
@look('Bedside radio',RE)
def _():
    c=C(0);f=F('dseg7-classic-700',104);w=f.getlength('88:88');c.t(((400-w)/2,56),'10:49',f,1);cir(c,16,62,5,1);c.t((10,72),'PM',F('inter7',13),1);cir(c,16,144,5,1);c.t((6,154),'ALM',F('inter7',13),1);a=G(c);P(c,a)
    s=F('dseg7-classic-700',34);c.r((14,206,386,207),1);c.t((14,236),'6:20',s,1);c.t((118,250),'AM',F('inter7',16),1);c.t((178,236),'12-28',s,1);c.t((334,236),'66',s,1);c.t((14,216),'WAKE',F('inter7',12),1);c.t((178,216),'DATE',F('inter7',12),1);c.t((334,216),'°F',F('inter7',12),1);c.t((200,18),'MONDAY',F('inter7',18),1,'ma');return c
