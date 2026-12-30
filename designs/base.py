"""Shared helpers for the other looks, and the list R that every look adds itself to."""
from first_four import *
from first_four import A,BB,E,D
yy,xx=np.mgrid[:H,:W].astype(float)
def G(c):return (np.array(c.im)>127).astype(np.uint8)
def P(c,a):c.paste(Image.fromarray((np.asarray(a)>0).astype(np.uint8)*255),(0,0))
def M(xy,s,f,a='mm',sw=0):
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m);d.fontmode='1';d.text(xy,s,font=f,fill=255,anchor=a,stroke_width=sw);return np.array(m)>127
def fill(c,m,v):
    a=G(c);v=np.broadcast_to(v,(H,W));a[m]=(bay(v.astype(float)) if v.dtype!=np.uint8 else v)[m];P(c,a)
def ln(c,p,w=1,ink=0,cap=True):
    c.d.line(p,fill=255*ink,width=w,joint='curve')
    if cap and w>3:
        for x,y in(p[0],p[-1]):c.d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=255*ink)
def cir(c,x,y,r,f=None,o=None,w=1):c.d.ellipse((x-r,y-r,x+r,y+r),fill=None if f is None else f*255,outline=None if o is None else o*255,width=w)
def pol(cx,cy,r,deg):t=math.radians(deg-90);return(cx+r*math.cos(t),cy+r*math.sin(t))
def hands(c,cx,cy,rh,rm,wh,wm,ink=0,h=10,m=49,back=0):
    for r,w,a in((rh,wh,(h%12+m/60)*30),(rm,wm,m*6)):
        ln(c,[pol(cx,cy,back,a+180),pol(cx,cy,r,a)],w,ink)
def al(c,y=262,ink=0,f='inter7',s=21,l=16,r=384,right='Tomorrow',left='6:20 AM'):
    c.t((l,y),I['alarm'],F('mdi',int(s*1.3)),ink,'lm');c.t((l+s*1.3+7,y),left,F(f,s),ink,'lm')
    if right:c.t((r,y),right,F(f,s),ink,'rm')
def grad(m,a,b,vert=True):
    y,x=np.where(m);t=((yy-y.min())/(y.max()-y.min()) if vert else (xx-x.min())/(x.max()-x.min()));return np.clip(a+(b-a)*t,0,1)
def outline(m,w=2):
    im=Image.fromarray((m*255).astype(np.uint8));from PIL import ImageFilter as Q
    return (np.array(im.filter(Q.MaxFilter(2*w+1)))>127)&~m
R=[]
def look(name,cat,src='',note=''):
    def d(fn):R.append((name,cat,src,note,fn));return fn
    return d
def fit(n,s,w,mx=400):
    z=mx
    while F(n,z).getlength(s)>w:z-=2
    return F(n,z)
