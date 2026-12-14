import math
from PIL import Image, ImageDraw, ImageFont, ImageOps
OUT="/home/user/centerburg-course-planning/courses/design-techniques/planning/week-18/poster-blend/"
EX="/home/user/centerburg-course-planning/courses/design-techniques/planning/week-17/shape-builder-lab/examples/"
FD="/usr/share/fonts/opentype/inter/InterDisplay-"; SER="/usr/share/fonts/truetype/crosextra/Caladea-"
def F(w,s): return ImageFont.truetype(FD+w+".otf",s)
def S(w,s): return ImageFont.truetype(SER+w+".ttf",s)
K=2  # supersample
def lerp(a,b,t): return a+(b-a)*t
def lc(a,b,t): return tuple(int(round(lerp(a[i],b[i],t))) for i in range(3))
def logo(name,color,h):
    im=Image.open(EX+name+"-4-finished.png").convert("L")
    m=ImageOps.invert(im).point(lambda v:255 if v>100 else v*2.5)
    bb=m.getbbox(); m=m.crop(bb); w=int(m.width*h/m.height); m=m.resize((w,h),Image.LANCZOS)
    t=Image.new("RGBA",m.size,color+(255,)); t.putalpha(m); return t
def circle(d,cx,cy,r,c): d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=c)
def blend(d,A,B,n):
    # A,B=(cx,cy,r,color); n = intermediate steps; A drawn first (back)
    for i in range(n+2):
        t=i/(n+1); circle(d,lerp(A[0],B[0],t),lerp(A[1],B[1],t),lerp(A[2],B[2],t),lc(A[3],B[3],t))
def text(d,xy,s,f,c,anchor="la"): d.text(xy,s,font=f,fill=c,anchor=anchor)
def fit(s,w,weight="Black",start=400):
    z=start
    while F(weight,z).getlength(s)>w: z-=2
    return F(weight,z)
def fin(im,name):
    im=im.resize((im.width//K,im.height//K),Image.LANCZOS).convert("RGB"); im.save(OUT+name); print(name,im.size)
from PIL import ImageEnhance
import sys
PH="/home/user/centerburg-course-planning/courses/design-techniques/planning/week-17/shape-builder-lab/photos/"
W,H=1100*K,1700*K; M=90*K
N=(27,42,74); I=(160,216,239)
def details(d,x,y,c,lines,anchor="la"):
    when,where,extra,host=lines
    text(d,(x,y),when,F("Bold",44*K),c,anchor)
    text(d,(x,y+64*K),where,S("Regular",35*K),c,anchor)
    text(d,(x,y+112*K),extra,S("Italic",30*K),c,anchor)
    text(d,(x,y+168*K),host,F("Bold",25*K),c,anchor)
def lockup(im,color,name="penguin",h=120*K):
    lg=logo(name,color,h); im.paste(lg,(W-M-lg.width,H-M-lg.height),lg)
CF="HOSTED BY COLD FRONT SWIM CLUB"; INFO_Y=1430*K

# ---------- 1. Polar Plunge (blend, clipped) ----------
def polar():
    im=Image.new("RGB",(W,H),N); d=ImageDraw.Draw(im)
    cx,cy=W//2,880*K
    blend(d,(cx,cy,720*K,N),(cx,cy,230*K,I),12)
    lg=logo("penguin",N,440*K); im.paste(lg,(cx-lg.width//2,cy-lg.height//2+15*K),lg)
    f=fit("PLUNGE",int((W-2*M)*0.86)); text(d,(M-f.getbbox("P")[0],M-40*K),"POLAR",f,I)
    text(d,(M-f.getbbox("P")[0],M-40*K+f.getbbox("POLAR")[3]+8*K),"PLUNGE",f,I)
    details(d,M,INFO_Y,I,["Saturday, January 16  |  10 AM","Lakeside Aquatic Center, 410 Harbor Road","$10 entry goes to the food bank. Free cocoa after.",CF])
    lockup(im,I); return im

# ---------- 2. Learn to Swim (pattern) ----------
def learn():
    cell=150*K; band=740*K
    im=Image.new("RGB",(W,H),I)
    big=logo("penguin",N,104*K); small=ImageOps.mirror(big)
    for r in range(6):
        lg=big if r%2==0 else small; off=cell//2 if r%2 else 0; y0=-95*K+r*cell
        for x in range(-cell+off,W+cell,cell):
            im.paste(lg,(x+(cell-lg.width)//2,y0+(cell-lg.height)//2),lg)
    d=ImageDraw.Draw(im); d.rectangle([0,band,W,H],fill=N); seam=band-70*K
    f=fit("LEARN TO",W-2*M,"Black",220*K); y=seam+140*K
    text(d,(M,y),"LEARN TO",f,I); y+=f.getbbox("LEARN TO")[3]+12*K
    f2=fit("SWIM",W-2*M,"Black",500*K); text(d,(M,y),"SWIM",f2,I)
    details(d,M,INFO_Y,I,["Saturdays, Jan 9 to Feb 27  |  9 AM","Lakeside Aquatic Center, 410 Harbor Road","Ages 5 to 12. $60 for all 8 lessons.",CF])
    lockup(im,I); return im

# ---------- 3. Dive In (photo clipped into type) ----------
def dive():
    im=Image.new("RGB",(W,H),N)
    mask=Image.new("L",(W,H),0); dm=ImageDraw.Draw(mask)
    f=fit("DIVE",W-2*M,"Black",800*K); bb=f.getbbox("DIVE")
    y1=M-bb[1]; dm.text((M-bb[0],y1),"DIVE",font=f,fill=255)
    fi=fit("IN",int((W-2*M)*0.92),"Black",1400*K); bi=fi.getbbox("IN")
    y2=y1+bb[3]+40*K-bi[1]; dm.text((M-bi[0]-15*K,y2),"IN",font=fi,fill=255)
    box=mask.getbbox()
    ph=Image.open(PH+"sea-turtle.jpg").convert("L"); ph=ImageEnhance.Contrast(ph).enhance(1.8)
    ph=ImageOps.colorize(ph,black=I,white=(255,255,255))
    bw,bh=box[2]-box[0],box[3]-box[1]; sc=max(bw/ph.width,bh/ph.height)*1.05
    ph=ph.resize((int(ph.width*sc),int(ph.height*sc)),Image.LANCZOS)
    layer=Image.new("RGB",(W,H),N); layer.paste(ph,(box[0]-(ph.width-bw)//2+270*K,box[1]-(ph.height-bh)//2-40*K))
    im.paste(layer,(0,0),mask); d=ImageDraw.Draw(im)
    ys=y2+bi[3]+60*K
    text(d,(M,ys),"SWIM TEAM TRYOUTS",fit("SWIM TEAM TRYOUTS",W-2*M,"Black",110*K),I)
    details(d,M,INFO_Y,I,["Monday, March 1  |  4 to 6 PM","Lakeside Aquatic Center, 410 Harbor Road","Grades 6 to 12. Bring a suit, a towel, and goggles.",CF])
    lockup(im,I); return im

# ---------- 4. Letter Night (blend on a spine, visible steps) ----------
def letter():
    G=(31,77,58); L=(226,238,178)
    im=Image.new("RGB",(W,H),L); d=ImageDraw.Draw(im)
    fs=fit("LETTER",W*0.62); text(d,(M,M),"LETTER",fs,G); h=fs.getbbox("LETTER")[3]
    text(d,(M,M+h+5*K),"NIGHT",fs,G)
    lg=ImageOps.mirror(logo("snail",G,322*K)); sx,sy=M-20*K,1000*K
    im.paste(lg,(sx,sy),lg)
    gx,gy=sx+lg.width+30*K, sy+lg.height-14*K   # ground point behind the foot
    P=[(gx,gy),(1010*K,gy),(1060*K,600*K),(640*K,570*K)]
    def spine(t):
        u=1-t; return tuple(u**3*P[0][j]+3*u*u*t*P[1][j]+3*u*t*t*P[2][j]+t**3*P[3][j] for j in (0,1))
    n=18
    for i in range(n-1,-1,-1):
        t=i/(n-1); x,y=spine(t); circle(d,x,y,lerp(14,46,t)*K,lc(G,L,0.12+0.6*t))
    details(d,W-M,INFO_Y,G,["Thursday, February 4  |  6 to 8 PM","The Reading Room, 22 Main Street","Write a real letter. Paper and stamps are free.","HOSTED BY SLOW POST PAPER CO."],"ra")
    mk=ImageOps.mirror(logo("snail",G,70*K)); im.paste(mk,(M,H-M-mk.height),mk)
    return im

# ---------- 5. Sunrise 5K (stacked type, smooth steps) ----------
def sunrise():
    C=(142,27,35); Gd=(242,179,61)
    im=Image.new("RGB",(W,H),C); d=ImageDraw.Draw(im)
    X=M
    fe=fit("SUNRISE",990*K-X,"Black",240*K); bb=fe.getbbox("SUNRISE")
    f5=fit("5K",990*K-X-120*K,"Black",800*K); b5=f5.getbbox("5K")
    grp=(bb[3]-bb[1])+70*K+(b5[3]-b5[1])+120*K; ty=M+((INFO_Y-80*K-M)-grp)//2-bb[1]
    text(d,(X-bb[0],ty),"SUNRISE",fe,Gd)
    steps,o=120,1*K
    f5=fit("5K",990*K-X-steps*o,"Black",800*K); b5=f5.getbbox("5K")
    top5=ty+bb[3]+70*K; by=top5-b5[1]; bx=X-b5[0]
    for i in range(steps,-1,-1):
        t=i/steps; text(d,(bx+o*i,by+o*i),"5K",f5,lc(Gd,C,0.25+0.6*t) if i else Gd)
    details(d,X,INFO_Y,Gd,["Saturday, April 17  |  8 AM","Riverside Park Trailhead, 900 River Drive","Run it or walk it. $25 includes a shirt and a medal.","HOSTED BY TALON ATHLETIC"])
    lg=logo("eagle",Gd,120*K); im.paste(lg,(W-M-lg.width,H-M-lg.height),lg)
    return im

ALL={"polar-plunge":polar,"learn-to-swim":learn,"dive-in":dive,"letter-night":letter,"sunrise-5k":sunrise}
for k,fn in ALL.items(): fin(fn(),"example-"+k+".png")
