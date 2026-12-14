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
CF="HOSTED BY HARBOR POINT ZOO"; INFO_Y=1430*K

# ---------- 1. Polar Plunge (blend, clipped) ----------
def polar():
    im=Image.new("RGB",(W,H),N); d=ImageDraw.Draw(im)
    cx,cy=W//2,880*K
    blend(d,(cx,cy,640*K,N),(cx,cy,300*K,I),11)
    lg=logo("penguin",N,520*K); im.paste(lg,(cx-lg.width//2,cy-lg.height//2+15*K),lg)
    f=fit("PENGUIN",int((W-2*M)*0.92)); text(d,(M-f.getbbox("P")[0],M-40*K),"PENGUIN",f,I)
    text(d,(M-f.getbbox("P")[0],M-40*K+f.getbbox("PENGUIN")[3]+8*K),"PARADE",f,I)
    details(d,M,INFO_Y,I,["Saturdays in January  |  11 AM","Harbor Point Zoo, Penguin Plaza, 410 Harbor Road","Watch the penguins waddle through the plaza. Free with admission.",CF])
    lockup(im,I); return im

# ---------- 2. Learn to Swim (pattern) ----------
def learn():
    cell=150*K; band=600*K
    im=Image.new("RGB",(W,H),I)
    big=logo("penguin",N,104*K); small=ImageOps.mirror(big)
    for r in range(4):
        lg=big if r%2==0 else small; off=cell//2 if r%2 else 0; y0=-3*K+r*cell
        for x in range(-cell+off,W+cell,cell):
            im.paste(lg,(x+(cell-lg.width)//2,y0+(cell-lg.height)//2),lg)
    d=ImageDraw.Draw(im); d.rectangle([0,band,W,H],fill=N); seam=band-70*K
    f=fit("ZOO WINTER",W-2*M,"Black",220*K); y=seam+250*K
    text(d,(M,y),"ZOO WINTER",f,I); y+=f.getbbox("ZOO WINTER")[3]+12*K
    f2=fit("CAMP",W-2*M,"Black",500*K); text(d,(M,y),"CAMP",f2,I)
    details(d,M,INFO_Y,I,["December 28 to 30  |  9 AM to 3 PM","Harbor Point Zoo Education Center, 410 Harbor Road","Ages 6 to 11. Meet the keepers. $90 for all 3 days.",CF])
    lockup(im,I); return im

# ---------- 3. Dive In (photo clipped into type) ----------
def dive():
    im=Image.new("RGB",(W,H),N)
    mask=Image.new("L",(W,H),0); dm=ImageDraw.Draw(mask)
    words=["SEA","TURTLE","DAY"]; fs_=[fit(w_,W-2*M,"Black",1400*K) for w_ in words]
    hs=[f_.getbbox(w_)[3]-f_.getbbox(w_)[1] for f_,w_ in zip(fs_,words)]
    gap=55*K; total=sum(hs)+2*gap; y=M+40*K+max(0,(INFO_Y-140*K-M-total)//2)
    for word,f in zip(words,fs_):
        bb=f.getbbox(word)
        dm.text((M-bb[0],y-bb[1]),word,font=f,fill=255); y+=bb[3]-bb[1]+gap
    box=mask.getbbox()
    ph=Image.open(PH+"sea-turtle.jpg").convert("L"); ph=ImageEnhance.Contrast(ph).enhance(1.8)
    ph=ImageOps.autocontrast(ph,cutoff=2); ph=ImageOps.colorize(ph,black=(90,150,190),white=(235,246,252))
    bw,bh=box[2]-box[0],box[3]-box[1]; sc=max(bw/ph.width,bh/ph.height)*1.5
    ph=ph.resize((int(ph.width*sc),int(ph.height*sc)),Image.LANCZOS)
    tcy=box[1]+bh//2; px=W//2-int(ph.width*0.52); py=tcy-int(ph.height*0.45)
    px=min(box[0],max(box[2]-ph.width,px)); py=min(box[1],max(box[3]-ph.height,py))
    layer=Image.new("RGB",(W,H),N); layer.paste(ph,(px,py))
    im.paste(layer,(0,0),mask); d=ImageDraw.Draw(im)
    details(d,M,INFO_Y,I,["Saturday, May 22  |  10 AM to 2 PM","Harbor Point Zoo Aquarium, 410 Harbor Road","See feeding time up close and meet the keepers.",CF])
    lockup(im,I); return im

# ---------- 4. Letter Night (blend on a spine, visible steps) ----------
def letter():
    L=(31,77,58); G=(226,238,178)
    im=Image.new("RGB",(W,H),L); d=ImageDraw.Draw(im)
    fs=fit("NIGHT",W*0.62); text(d,(M,M),"NIGHT",fs,G); h=fs.getbbox("NIGHT")[3]
    text(d,(M,M+h+5*K),"CRAWL",fs,G)
    lg=ImageOps.mirror(logo("snail",G,370*K)); sx,sy=M-20*K,920*K
    im.paste(lg,(sx,sy),lg)
    gx,gy=sx+lg.width+30*K, sy+lg.height-14*K   # ground point behind the foot
    P=[(gx,gy),(1010*K,gy),(1060*K,600*K),(640*K,570*K)]
    def spine(t):
        u=1-t; return tuple(u**3*P[0][j]+3*u*u*t*P[1][j]+3*u*t*t*P[2][j]+t**3*P[3][j] for j in (0,1))
    n=18
    for i in range(n-1,-1,-1):
        t=i/(n-1); x,y=spine(t); circle(d,x,y,lerp(14,46,t)*K,lc(G,L,0.12+0.6*t))
    details(d,W-M,INFO_Y,G,["Friday, June 11  |  8 to 10 PM","Mossy Hollow Nature Center, 22 Creek Road","A flashlight walk to find snails, toads, and owls.","HOSTED BY MOSSY HOLLOW NATURE CENTER"],"ra")
    mk=ImageOps.mirror(logo("snail",G,70*K)); im.paste(mk,(M,H-M-mk.height),mk)
    return im

# ---------- 5. Sunrise 5K (stacked type, smooth steps) ----------
def sunrise():
    C=(142,27,35); Gd=(242,179,61)
    im=Image.new("RGB",(W,H),C); d=ImageDraw.Draw(im)
    X=M
    fe=fit("RAPTOR RUN",990*K-X,"Black",240*K); bb=fe.getbbox("RAPTOR RUN")
    f5=fit("5K",990*K-X-120*K,"Black",800*K); b5=f5.getbbox("5K")
    grp=(bb[3]-bb[1])+70*K+(b5[3]-b5[1])+120*K; ty=M+((INFO_Y-80*K-M)-grp)//2-bb[1]
    text(d,(X-bb[0],ty),"RAPTOR RUN",fe,Gd)
    steps,o=120,1*K
    f5=fit("5K",990*K-X-steps*o,"Black",800*K); b5=f5.getbbox("5K")
    top5=ty+bb[3]+70*K; by=top5-b5[1]; bx=X-b5[0]
    for i in range(steps,-1,-1):
        t=i/steps; text(d,(bx+o*i,by+o*i),"5K",f5,lc(Gd,C,0.25+0.6*t) if i else Gd)
    details(d,X,INFO_Y,Gd,["Saturday, April 17  |  8 AM","Ridgeline Raptor Center, 900 River Drive","$25 feeds our rescued eagles and hawks. Shirt included.","HOSTED BY RIDGELINE RAPTOR CENTER"])
    lg=logo("eagle",Gd,120*K); im.paste(lg,(W-M-lg.width,H-M-lg.height),lg)
    return im

ALL={"penguin-parade":polar,"winter-camp":learn,"sea-turtles":dive,"night-crawl":letter,"raptor-run":sunrise}
for k,fn in ALL.items(): fin(fn(),"example-"+k+".png")
