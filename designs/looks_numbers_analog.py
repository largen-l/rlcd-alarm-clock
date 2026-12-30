from base import *
BIG='Big numbers';AN='Analog';WO='Words and paper';RE='Retro tech';SC='Scenes';IN='Useful and patterns'
for n,fn,t in(('Flip clock',A,BIG),('Digital watch',BB,RE),('Magazine',E,BIG),('Landscape',D,SC)):look(n,t,'','')(lambda fn=fn:fn('idle'))
@look('Tower',BIG)
def _():
    c=C();f=F('anton-400',152);c.t((14,146),'10',f,0,'ls');c.t((14,288),'49',f,0,'ls')
    x=212;s=F('inter7',22);c.r((x-14,20,x-12,288));c.t((x,20),'Monday',F('anton-400',40));c.t((x,72),'December 28',s);c.t((x,102),'66° inside',s)
    c.t((x,206),'PM',F('anton-400',30));al(c,270,l=x,right='',s=24);return c
@look('Half and half',BIG)
def _():
    c=C();c.r((0,0,199,300));f=F('barlow-condensed-700',222);c.t((100,142),'10',f,1,'mm');c.t((300,142),'49',f,0,'mm');s=F('inter7',21)
    c.t((14,14),'Mon, Dec 28',s,1);c.t((386,14),'66°',s,0,'ra');c.t((14,284),'PM',s,1,'ls');al(c,276,l=214,right='',s=21);return c
@look('Solid and outline',BIG)
def _():
    c=C(0);f=F('unbounded-900',128);c.t((200,92),'10',f,1,'mm')
    m=M((200,204),'49',f);a=G(c);a[outline(m,2)]=1;P(c,a);s=F('unbounded-700',15)
    c.t((14,20),'MON 28',s,1);c.t((386,20),'66°',s,1,'ra');c.t((386,92),'PM',s,1,'rm');c.t((14,280),'ALARM',s,1,'ls');c.t((386,280),'6:20 AM',s,1,'rs');return c
@look('Wood type',BIG)
def _():
    c=C();c.d.rectangle((6,6,393,293),outline=0,width=5);c.d.rectangle((14,14,385,285),outline=0)
    c.t((200,40),'MONDAY, DECEMBER 28',fit('alfa-slab-one-400','MONDAY, DECEMBER 28',330),0,'mm')
    c.t((200,142),'10:49',fit('ultra-400','10:49',350),0,'mm');c.r((30,214,370,217));c.r((30,220,370,220))
    c.t((200,248),'WAKE AT 6:20 A.M.',fit('alfa-slab-one-400','WAKE AT 6:20 A.M.',300),0,'mm');return c
@look('Featherweight',BIG)
def _():
    c=C();c.t((200,132),'10:49',fit('poiret-one-400','10:49',372),0,'mm');s=F('poiret-one-400',27)
    for d in(0,1):c.t((16+d,14),'monday, december 28',s);c.t((384-d,14),'66°',s,0,'ra');c.t((16+d,250),'alarm  6:20 am',s);c.t((384-d,250),'pm',s,0,'ra')
    return c
@look('Off the page',BIG)
def _():
    c=C(0);f=F('anton-400',232);c.t((-8,150),'10',f,1,'lm');c.t((408,150),'49',f,1,'rm')
    c.r((0,128,400,172),0);s=F('inter7',21);c.t((14,150),'Mon, Dec 28',s,1,'lm');c.t((200,150),'66°',s,1,'mm');al(c,150,1,l=258,right='',s=21);return c
@look('Fade',BIG)
def _():
    c=C();m=M((200,132),'10:49',fit('inter9','10:49',376));fill(c,m,grad(m,-.05,.95));a=G(c);a[outline(m,1)]=0;P(c,a)
    s=F('inter7',21);c.t((16,14),'Monday, Dec 28',s);c.t((384,14),'66°',s,0,'ra');c.t((384,212),'PM',s,0,'ra');al(c);return c
@look('Scanlines',BIG)
def _():
    c=C(0);m=M((200,128),'10:49',fit('righteous-400','10:49',372));a=G(c);y0=np.where(m)[0].min();t=(yy-y0)/(np.where(m)[0].max()-y0)
    a[m&((yy%10)<(9.5-t*7))]=1;P(c,a);s=F('righteous-400',24);c.t((16,14),'Monday',s,1);c.t((384,14),'Dec 28',s,1,'ra');al(c,264,1,'righteous-400',24,right='66°');return c
@look('Crate stencil',BIG)
def _():
    c=C();a=G(c);b=(yy<26)|(yy>273);a[b&(((xx+yy)%40)<20)]=0;P(c,a)
    c.t((200,132),'10:49',fit('stardos-stencil-700','10:49',360),0,'mm');s=F('stardos-stencil-700',25)
    c.t((16,36),'MON 28 DEC',s);c.t((384,36),'66°F',s,0,'ra');al(c,246,0,'stardos-stencil-700',26,right='PM');return c
@look('Race number',BIG,'Norulab Echappee')
def _():
    c=C();m=Image.new('L',(520,300));d=ImageDraw.Draw(m);d.fontmode='1';d.text((250,128),'10:49',font=F('unbounded-900',100),fill=255,anchor='mm')
    m=m.transform((400,300),Image.AFFINE,(1,.28,20,0,1,0));a=G(c);m=np.array(m)>127
    for k in range(5):
        q=((xx+.28*yy)>-20+0*k)&(abs(yy-(92+k*20))<3)&((xx+.28*yy)<70-k*7);a[q]=0
    a[outline(m,6)]=1;a[m]=0;P(c,a);c.r((0,206,400,300));s=F('unbounded-700',19);c.t((16,14),'MON 28',s);c.t((384,14),'66°',s,0,'ra')
    c.t((16,228),'NEXT START',F('unbounded-700',13),1);c.t((16,250),'6:20 AM',F('unbounded-900',26),1);a=G(c);ch=(xx>270)&(yy>212);a[ch]=((xx//14+yy//14)%2)[ch];P(c,a);return c
@look('Diner script',BIG)
def _():
    c=C(0);c.t((200,40),'Monday the 28th',F('pacifico-400',30),1,'mm');c.t((200,140),'10:49',fit('shrikhand-400','10:49',350),1,'mm')
    a=G(c);w=218+5*np.sin(xx/9);a[(abs(yy-w)<2)]=1;P(c,a);al(c,258,1,'pacifico-400',25,right='66°');return c
@look('Art deco',BIG)
def _():
    c=C(0);a=G(c);an=np.degrees(np.arctan2(300-yy,xx-200));r=np.hypot(xx-200,yy-300);a[(r>120)&((an%10)<4)]=1;a[(r<258)&(r>120)]=0
    for q in(258,252,124,118):a[abs(r-q)<1.2]=1
    P(c,a);c.t((200,124),'10:49',F('limelight-400',98),1,'mm');c.t((200,206),'MONDAY 28',F('limelight-400',22),1,'mm') if 0 else None
    c.t((200,214),'MONDAY · 28',F('limelight-400',20),1,'mm');c.t((200,252),'6:20 AM',F('limelight-400',28),1,'mm');c.t((200,278),'alarm',F('limelight-400',17),1,'mm');return c
@look('Old book',BIG)
def _():
    c=C();f=F('unifrakturcook-700',142);c.r((14,14,150,190));m=F('unifrakturcook-700',130);c.t((82,100),'10',m,1,'mm')
    for q in(18,22):c.d.rectangle((q,q,164-q,204-q),outline=255)
    c.t((270,96),'49',f,0,'mm');s=F('unifrakturcook-700',28);c.t((164,158),'Monday, Dec. 28',s);c.r((14,208,386,209));c.r((14,212,386,213));c.t((14,226),'The bells shall ring at 6:20',s);c.t((14,258),'It is 66 degrees within',s);return c
@look('Pop',BIG)
def _():
    c=C();d=np.hypot((xx%10)-5,(yy%10)-5);c2=np.hypot(xx-200,yy-130);a=(d>np.clip((c2-70)/46,0,4.6)).astype(np.uint8);P(c,a)
    pts=[pol(200,128,(1.0 if k%2 else .76)*(1),k*10) for k in range(36)];pts=[(200+(x-200)*188,128+(y-128)*112) for x,y in pts]
    c.d.polygon(pts,fill=255,outline=0,width=4);c.t((200,128),'10:49',F('bungee-400',88),0,'mm');c.r((0,244,400,300),1);c.r((0,242,400,245));al(c,272,0,'bungee-400',22,right='MON 28');return c
@look('Building blocks',BIG)
def _():
    c=C();m=M((190,120),'10:49',fit('rubik-mono-one-400','10:49',352));a=G(c)
    for k in range(18,0,-1):
        s=np.roll(np.roll(m,k,0),k,1);a[s]=((yy+xx)%4<2)[s] if k<18 else 0
    a[outline(m,2)]=0;a[m]=1;P(c,a);s=F('inter9',21);c.t((16,14),'MONDAY 28',s);c.t((384,14),'66°',s,0,'ra');al(c,264,0,'inter9',22);return c
@look('Neon',BIG,'Norulab Motel 59')
def _():
    c=C(0);c.t((200,118),'10:49',fit('monoton-400','10:49',372),1,'mm');c.rr((8,48,391,188),20,o=1,w=2)
    rnd=random.Random(1)
    for k in range(26):x,y=rnd.randrange(400),rnd.randrange(44);c.r((x,y,x+k%2,y+k%2),1)
    c.t((200,24),'monday night',F('pacifico-400',24),1,'mm');c.t((200,218),'WAKE-UP CALL',F('righteous-400',22),1,'mm');c.t((200,256),'6:20 AM',F('righteous-400',42),1,'mm');return c
@look('Swiss poster',BIG)
def _():
    c=C();c.t((8,176),'10',F('inter9',232),0,'ls');c.r((0,200,400,300));c.t((392,284),'49',F('inter9',104),1,'rs');s=F('inter7',20)
    x=304;c.t((x,16),'Monday',s);c.t((x,40),'28 Dec',s);c.t((x,64),'66°',s);c.t((x,152),'PM',s);c.t((16,216),'Alarm',s,1);c.t((16,242),'6:20 AM',F('inter9',30),1);return c
# ---- analog
@look('Station clock',AN)
def _():
    c=C();cx=146;cy=150
    cir(c,cx,cy,140,None,0,5)
    for k in range(60):ln(c,[pol(cx,cy,102 if k%5==0 else 120,k*6),pol(cx,cy,130,k*6)],10 if k%5==0 else 3,0,False)
    ln(c,[pol(cx,cy,-26,324.5),pol(cx,cy,74,324.5)],15,0,False);ln(c,[pol(cx,cy,-26,294),pol(cx,cy,112,294)],10,0,False)
    f=F('inter7',22);x=386;c.t((x,16),'Monday',f,0,'ra');c.t((x,44),'Dec 28',f,0,'ra');c.t((x,132),'66°',F('inter9',44),0,'ra');c.t((x,226),'Alarm',f,0,'ra');c.t((x,252),'6:20',F('inter9',34),0,'ra');return c
@look('Dots',AN,'','')
def _():
    c=C(0);cx,cy=200,150
    for k in range(60):x,y=pol(cx,cy,134,k*6);cir(c,x,y,6 if k%5==0 else 1.5,1)
    hands(c,cx,cy,66,106,11,7,1);cir(c,cx,cy,9,1);cir(c,cx,cy,4,0);s=F('inter7',19)
    c.t((12,12),'MON',s,1);c.t((12,34),'28',s,1);c.t((388,12),'66°',s,1,'ra');c.t((12,288),'10:49',s,1,'ls');c.t((388,288),'6:20',s,1,'rs');c.t((388,264),I['alarm'],F('mdi',24),1,'rs');return c
@look('Roman',AN)
def _():
    c=C();cx,cy=150,150;cir(c,cx,cy,143,None,0,3);cir(c,cx,cy,137,None,0,1);cir(c,cx,cy,92,None,0,1);f=F('cinzel-900',25)
    for k,n in enumerate(['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']):
        w=int(f.getlength(n))+6;g=Image.new('L',(w,34));dd=ImageDraw.Draw(g);dd.fontmode='1';dd.text((w/2,17),n,font=f,fill=255,anchor='mm');g=g.rotate(-k*30,expand=True);x,y=pol(cx,cy,114,k*30);q=np.array(g)>110;a=np.array(c.im);px,py=int(x-g.width/2),int(y-g.height/2);a[py:py+g.height,px:px+g.width][q]=0;c.paste(Image.fromarray(a),(0,0))
    for ang,L,w in((324.5,66,8),(294,104,6)):
        tip=pol(cx,cy,L,ang);b=pol(cx,cy,L*.62,ang);c.d.polygon([pol(cx,cy,w/2,ang-90),pol(*b,w,ang-90),tip,pol(*b,w,ang+90),pol(cx,cy,w/2,ang+90)],fill=0)
    cir(c,cx,cy,8,0);s=F('cinzel-700',20);x=348;c.t((x,40),'MON',s,0,'mm');c.t((x,76),'28',F('cinzel-900',42),0,'mm');c.r((x-34,106,x+34,107));c.t((x,136),'66°',F('cinzel-700',30),0,'mm');c.r((x-34,166,x+34,167));c.t((x,196),I['alarm'],F('mdi',30),0,'mm');c.t((x,230),'6:20',F('cinzel-900',30),0,'mm');c.t((x,258),'AM',s,0,'mm');return c
@look('Twin bell',AN)
def _():
    c=C();cx,cy=130,164
    for s in(-1,1):
        ln(c,[(cx+s*66,cy+86),(cx+s*88,cy+118)],14);
        x,y=cx+s*62,cy-104;im=Image.new('L',(W,H));d=ImageDraw.Draw(im);d.pieslice((x-44,y-34,x+44,y+54),180,360,fill=255);im=im.rotate(-s*28,center=(x,y+10));a=G(c);a[np.array(im)>127]=0;P(c,a)
    ln(c,[(cx,cy-104),(cx,cy-134)],8);c.rr((cx-18,cy-146,cx+18,cy-130),5,0);cir(c,cx,cy,108,0);cir(c,cx,cy,94,1)
    f=F('nunito-900',25)
    for k in range(12):c.t(pol(cx,cy,76,k*30),str(k or 12),f,0,'mm')
    hands(c,cx,cy,42,64,10,7);cir(c,cx,cy,8,0);s=F('nunito-800',24);x=262
    c.t((x,24),'Monday',s);c.t((x,52),'Dec 28',s);c.t((x,112),'10:49',F('nunito-900',46));c.t((x,164),'66°',s);c.t((x,218),'Alarm',s);c.t((x,244),'6:20 AM',F('nunito-900',29));return c
@look('Zoomed dial',AN)
def _():
    c=C();cx,cy=330,330;f=F('inter9',58)
    for k in range(-60,8):
        a=k*3
        if k%2==0:ln(c,[pol(cx,cy,300 if k%10 else 284,a),pol(cx,cy,322,a)],8 if k%10==0 else 2,0,False)
    for h in(9,10,11,12):x,y=pol(cx,cy,240,h*30);c.t((x,y),str(h),f,0,'mm')
    ln(c,[(cx,cy),pol(cx,cy,190,324.5)],16);ln(c,[(cx,cy),pol(cx,cy,296,294)],7);c.r((0,0,118,96),0);s=F('inter7',20);c.t((12,12),'Mon 28',s,1);c.t((12,38),'66°',s,1);c.t((12,64),'6:20 AM',s,1);return c
@look('Day and night ring',AN,'Norulab Plein jour')
def _():
    c=C();cx,cy=150,150;r=np.hypot(xx-cx,yy-cy);an=(np.degrees(np.arctan2(xx-cx,cy-yy))+180)%360 # midnight bottom
    hr=an/15;a=G(c);ring=(r<142)&(r>108);day=(hr>8)&(hr<17.2);a[ring&~day]=0;a[ring&day]=1;tw=ring&(((hr>7)&(hr<=8))|((hr>=17.2)&(hr<18.2)));a[tw]=bay(np.full((H,W),.5))[tw];a[abs(r-142)<1.5]=0;a[abs(r-108)<1.5]=0;P(c,a)
    for h in range(0,24,3):x,y=pol(cx,cy,92,h*15+180);c.t((x,y),str(h),F('inter7',15),0,'mm')
    x,y=pol(cx,cy,125,22.82*15+180);cir(c,x,y,14,1,0,3);cir(c,x,y,6,0);x,y=pol(cx,cy,125,6.33*15+180);cir(c,x,y,9,1);c.t((x,y),I['bell'],F('mdi',15),0,'mm')
    c.t((cx,cy-6),'10:49',F('inter9',46),0,'mm');c.t((cx,cy+28),'PM',F('inter7',18),0,'mm');s=F('inter7',22);x=386;c.t((x,16),'Monday',s,0,'ra');c.t((x,44),'Dec 28',s,0,'ra');c.t((x,72),'66°',s,0,'ra');c.t((x,226),'Alarm',s,0,'ra');c.t((x,252),'6:20',F('inter9',32),0,'ra');return c
@look('Gradient sweep',AN,'InkyPi Gradient')
def _():
    c=C();an=np.degrees(np.arctan2(xx-200,150-yy))%360;h,m=324.5,294
    g=np.where((an>=m)&(an<h),(an-m)/(h-m),((an-h)%360)/((m-h)%360));P(c,bay(1.02-g))
    for a,L in((h,86),(m,132)):ln(c,[(200,150),pol(200,150,L,a)],15,0);ln(c,[(200,150),pol(200,150,L,a)],7,1)
    s=F('inter9',22)
    for xy,t,q in(((14,14),'Mon 28','la'),((386,14),'66°','ra'),((14,286),'10:49 PM','ls'),((386,286),'6:20 AM','rs')):halo(c,xy,t,s,0,q,5)
    return c
@look('Horizon dial',AN,'InkyPi Divided')
def _():
    c=C();c.r((0,150,400,300));cir(c,200,150,128,1,0,1);m=(np.hypot(xx-200,yy-150)<128)&(yy>=150);a=G(c);a[m]=1;P(c,a);cir(c,200,150,128,None,0,10);cir(c,200,150,133,None,1,4)
    a=G(c);P(c,a)
    for k in range(12):ln(c,[pol(200,150,98,k*30),pol(200,150,110,k*30)],5,0,False)
    hands(c,200,150,60,92,9,6);cir(c,200,150,7,0);s=F('inter7',21);c.t((12,12),'Mon',s);c.t((12,38),'Dec 28',s);c.t((388,12),'66°',s,0,'ra');c.t((12,288),'10:49',s,1,'ls');c.t((388,288),'6:20',s,1,'rs');c.t((388,262),I['alarm'],F('mdi',25),1,'rs');return c
def gear(c,x,y,r,n,ph=0,f=0,hole=True):
    pts=[]
    for k in range(n):
        for d,q in((0,r-7),(.2,r+3),(.5,r+3),(.7,r-7)):pts.append(pol(x,y,q,(k+d)*360/n+ph))
    c.d.polygon(pts,fill=255*f,outline=255*(1-f),width=2)
    if hole:
        cir(c,x,y,r*.62,1-f)
        for k in range(5):ln(c,[(x,y),pol(x,y,r*.64,k*72+ph)],max(4,int(r*.12)),f,False)
        cir(c,x,y,r*.18,f,1-f,2)
@look('Clockwork',AN,'Norulab Eclisse')
def _():
    c=C(0)
    for x,y,r,n,p in((92,96,78,22,3),(205,190,64,18,6),(318,92,82,24,0),(330,248,58,16,5),(66,246,54,15,2)):gear(c,x,y,r,n,p,1)
    halo(c,(200,140),'10:49',F('oswald-700',118),1,'mm',10);s=F('oswald-500',23);halo(c,(200,24),'Monday, December 28',s,1,'mm',6);halo(c,(200,264),'Alarm 6:20 AM    66°',s,1,'mm',7);return c
@look('Three dials',AN)
def _():
    c=C();
    for cx,cy,r,n,v,l,st in((130,132,112,60,49,'MIN',10),(312,86,66,12,10.8,'HOUR',2),(312,226,50,24,6.33,'ALARM',6)):
        cir(c,cx,cy,r,None,0,3)
        for k in range(n):ln(c,[pol(cx,cy,r-(12 if k%st==0 else 6),k*360/n),pol(cx,cy,r-2,k*360/n)],3 if k%st==0 else 1,0,False)
        if r>100:
            for k in range(0,60,10):c.t(pol(cx,cy,r-28,k*6),str(k or 60),F('oswald-500',22),0,'mm')
        elif r>60:
            for k in range(0,12,3):c.t(pol(cx,cy,r-22,k*30),str(k or 12),F('oswald-500',18),0,'mm')
        ln(c,[pol(cx,cy,-14,v*360/n),pol(cx,cy,r-14,v*360/n)],5,0);cir(c,cx,cy,8,0);c.t((cx,cy+r*.36),l,F('oswald-500',13),0,'mm')
    s=F('oswald-700',24);c.t((14,256),'10:49 PM',s);c.t((130,256),'Mon 28',F('oswald-500',24));c.t((246,256),'66°',F('oswald-500',24),0,'ra');return c
@look('Fan gauge',AN,'Norulab Palmette')
def _():
    c=C(0);cx,cy=200,232;m=(np.hypot(xx-cx,yy-cy)<190)&(yy<cy);a=G(c);an=np.degrees(np.arctan2(xx-cx,cy-yy));sh=((an+90)//15).astype(int)%2==0;a[m]=1;a[m&sh&(np.hypot(xx-cx,yy-cy)<146)]=bay(np.full((H,W),.72))[m&sh&(np.hypot(xx-cx,yy-cy)<146)];P(c,a)
    for k in range(13):
        a=-90+k*15
        if 0<k<12:c.t(pol(cx,cy,168,a),str(k),F('oswald-700',25),0,'mm')
    ln(c,[(cx,cy),pol(cx,cy,142,-90+10.82*15)],11);ln(c,[(cx,cy),pol(cx,cy,120,-90+49*3)],4);cir(c,cx,cy,16,0,1,3);s=F('oswald-500',23);c.t((14,270),'10:49 PM',s,1,'lm');c.t((200,270),'Mon 28 · 66°',s,1,'mm');c.t((386,270),'Alarm 6:20',s,1,'rm');return c
