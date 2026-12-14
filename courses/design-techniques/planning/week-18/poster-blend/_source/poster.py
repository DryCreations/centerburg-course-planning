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

W,H=1100*K,1700*K; M=80*K; N=(27,42,74); I=(160,216,239)
def details(d,x,y,c,lines,anchor):
    when,where,extra,host=lines
    text(d,(x,y),when,F("Bold",46*K),c,anchor)
    text(d,(x,y+66*K),where,S("Regular",36*K),c,anchor)
    text(d,(x,y+116*K),extra,S("Italic",31*K),c,anchor)
    text(d,(x,y+172*K),host,F("Bold",26*K),c,anchor)
# ---------- Step images (900 x 560) ----------
SW,SH=900*K,560*K; WH=(255,255,255); NV=(38,52,78); IC=(120,196,230)
def step(name,fn):
    im=Image.new("RGB",(SW,SH),WH); d=ImageDraw.Draw(im); fn(im,d); fin(im,name)
A=(230*K,280*K,150*K,NV); B=(690*K,280*K,60*K,IC)
step("blend-1-two-shapes.png",lambda im,d:(circle(d,*A[:3],A[3]),circle(d,*B[:3],B[3])))
step("blend-2-smooth.png",lambda im,d:blend(d,A,B,90))
step("blend-3-steps.png",lambda im,d:blend(d,A,B,4))
def spine_img(im,d):
    pts=[(lerp(130,770,t)*K,(280+150*math.sin(t*math.pi*2))*K) for t in [i/200 for i in range(201)]]
    n=14
    for i in range(n):
        t=i/(n-1); x,y=pts[int(t*200)]; circle(d,x,y,lerp(70,22,t)*K,lc(NV,IC,t))
    d.line(pts,fill=(230,80,60),width=4*K)
step("blend-4-spine.png",spine_img)
step("blend-5-concentric.png",lambda im,d:blend(d,(450*K,280*K,260*K,NV),(450*K,280*K,40*K,IC),9))
def stack(im,d):
    f=F("Black",380*K)
    for i in range(10,-1,-1):
        t=i/10; text(d,(450*K+8*K*i,40*K+8*K*i),"5K",f,lc(IC,NV,t) if i else IC,"ma")
step("blend-6-stacked-type.png",stack)
def clip(im,d):
    # left: blend spilling past a frame; right: clipped
    lay=Image.new("RGB",(SW,SH),WH); dl=ImageDraw.Draw(lay)
    blend(dl,(230*K,300*K,200*K,NV),(230*K,300*K,30*K,IC),8)
    fr=(110*K,150*K,350*K,450*K)
    ghost=Image.blend(Image.new("RGB",(SW,SH),WH),lay,0.3); im.paste(ghost.crop((0,0,SW//2,SH)),(0,0))
    im.paste(lay.crop(fr),fr[:2]); d.rectangle(fr,outline=(230,80,60),width=4*K)
    sub=lay.crop(fr); im.paste(sub,(530*K,120*K))
    d.text((450*K,300*K),"→",font=F("Bold",60*K),fill=NV,anchor="mm")
step("blend-7-clipping-mask.png",clip)

# ---------- Thumbnails (3 quick layouts) ----------
TW,TH=1200*K,700*K; GR=(90,90,90)
im=Image.new("RGB",(TW,TH),WH); d=ImageDraw.Draw(im)
def thumb(x,lab,fn):
    w,h=300*K,464*K; y=70*K
    d.rectangle([x,y,x+w,y+h],outline=GR,width=4*K); fn(x,y,w,h)
    text(d,(x+w/2,y+h+30*K),lab,F("Bold",34*K),NV,"ma")
def bars(x,y,w,n,gap=22*K,th=6*K):
    for i in range(n): d.rectangle([x,y+i*gap,x+w,y+i*gap+th],fill=GR)
def xbox(x0,y0,x1,y1):
    d.rectangle([x0,y0,x1,y1],outline=GR,width=4*K); d.line([x0,y0,x1,y1],fill=GR,width=3*K); d.line([x0,y1,x1,y0],fill=GR,width=3*K)
def A(x,y,w,h):
    d.rectangle([x+30*K,y+30*K,x+w-30*K,y+110*K],fill=GR); circle_o=(x+w/2,y+260*K,100*K)
    d.ellipse([circle_o[0]-100*K,circle_o[1]-100*K,circle_o[0]+100*K,circle_o[1]+100*K],outline=GR,width=4*K)
    bars(x+70*K,y+390*K,w-140*K,3)
def B(x,y,w,h):
    d.rectangle([x+25*K,y+30*K,x+200*K,y+70*K],fill=GR); d.rectangle([x+25*K,y+80*K,x+230*K,y+110*K],fill=GR)
    d.line([(x+90*K,y+340*K),(x+200*K,y+300*K),(x+250*K,y+150*K)],fill=GR,width=6*K); xbox(x+40*K,y+300*K,x+120*K,y+360*K)
    bars(x+130*K,y+390*K,w-155*K,3)
def Cc(x,y,w,h):
    xbox(x+110*K,y+25*K,x+190*K,y+95*K); d.rectangle([x+30*K,y+110*K,x+w-30*K,y+140*K],fill=GR)
    d.text((x+w/2,y+160*K),"5K",font=F("Black",190*K),fill=None,stroke_width=3*K,stroke_fill=GR,anchor="ma")
    bars(x+60*K,y+400*K,w-120*K,3)
thumb(60*K,"Centered",A); thumb(450*K,"Diagonal",B); thumb(840*K,"Giant type",Cc)
fin(im,"thumbnails-example.png")

# ---------- Hierarchy: before and after ----------
im=Image.new("RGB",(1200*K,800*K),WH); d=ImageDraw.Draw(im)
def mini(x,good):
    w,h=420*K,650*K; y=40*K
    d.rectangle([x,y,x+w,y+h],fill=N)
    lines=["POLAR PLUNGE","Saturday, January 16","10 AM","Lakeside Aquatic Center","Cold Front Swim Club"]
    if not good:
        for i,l in enumerate(lines): text(d,(x+w/2,y+90*K+i*110*K),l,F("Bold",36*K),I,"ma")
    else:
        f=fit("PLUNGE",w-50*K,"Black",200*K); text(d,(x+w/2,y+40*K),"POLAR",f,I,"ma"); text(d,(x+w/2,y+130*K),"PLUNGE",f,I,"ma")
        blend(d,(x+w/2,y+380*K,150*K,N),(x+w/2,y+380*K,50*K,I),6)
        text(d,(x+w/2,y+540*K),"Saturday, January 16  |  10 AM",F("Bold",24*K),I,"ma")
        text(d,(x+w/2,y+575*K),"Lakeside Aquatic Center. Hosted by Cold Front Swim Club.",S("Regular",20*K),I,"ma")
    text(d,(x+w/2,y+h+30*K),"No hierarchy" if not good else "Clear hierarchy",F("Bold",34*K),NV,"ma")
mini(110*K,False); mini(670*K,True)
fin(im,"hierarchy-before-after.png")

# ---------- Anatomy: labeled poster ----------
po=Image.open(OUT+"example-polar-plunge.png").resize((780,1206),Image.LANCZOS)
AW,AH=1500,1300
im=Image.new("RGB",(AW,AH),WH); im.paste(po,(40,47)); d=ImageDraw.Draw(im)
sc=780/1100; X0,Y0=40,47
PX=[(640,170),(1010,560),(660,1450),(680,1513),(800,1560),(570,1608),(1000,1560)]
labs=[(0,"1  Event name","The biggest thing, read first"),
      (0,"2  Focal point","Blend, pattern, or clipped photo"),
      (0,"3  When","Day, date, and time"),
      (0,"4  Where","A place name and an address"),
      (0,"5  One detail","Cost, what to bring, or why"),
      (0,"6  Host","Your company's real name"),
      (0,"7  Your logo","Same spot on every poster")]
ly=[110,330,700,820,940,1060,1180]
for (py,t,sub),y,(qx,qy) in zip(labs,ly,PX):
    px=X0+qx*sc; pyy=Y0+qy*sc
    d.line([(px,pyy),(880,y+28)],fill=(230,80,60),width=3); d.ellipse([px-7,pyy-7,px+7,pyy+7],fill=(230,80,60))
    d.text((900,y),t,font=F("Bold",40),fill=NV); d.text((900,y+50),sub,font=S("Regular",32),fill=(80,80,80))
im.save(OUT+"poster-anatomy.png"); print("anatomy")

# ---------- Clipping mask showcase: blend inside text ----------
CW,CH=900*K,560*K
lay=Image.new("RGB",(CW,CH),WH); dl=ImageDraw.Draw(lay)
blend(dl,(450*K,280*K,520*K,NV),(450*K,280*K,40*K,IC),14)
mask=Image.new("L",(CW,CH),0); dm=ImageDraw.Draw(mask)
fT=F("Black",300*K); dm.text((450*K,290*K),"PLUNGE",font=fit("PLUNGE",CW-80*K,"Black",320*K),fill=255,anchor="mm")
im=Image.new("RGB",(CW,CH),WH); im.paste(lay,(0,0),mask); fin(im,"clip-into-text.png")

# ---------- Edit a blend ----------
im=Image.new("RGB",(SW,SH),WH); d=ImageDraw.Draw(im)
blend(d,(170*K,150*K,100*K,NV),(730*K,150*K,40*K,IC),5)
blend(d,(170*K,420*K,100*K,NV),(730*K,420*K,40*K,(242,179,61)),5)
d.text((800*K,285*K),"Recolor the end shape",font=F("Bold",30*K),fill=NV,anchor="rm")
fin(im,"blend-8-edit.png")


# ---------- Pattern steps ----------
PH="/home/user/centerburg-course-planning/courses/design-techniques/planning/week-17/shape-builder-lab/photos/"
def pfill(w,h,cell,lh,fg=N,bg=I,y0=0):
    im=Image.new("RGB",(w,h),bg); big=logo("penguin",fg,lh); sm=ImageOps.mirror(big)
    for r in range(-1,h//cell+2):
        lg=big if r%2==0 else sm; off=cell//2 if r%2 else 0
        for x in range(-cell+off,w+cell,cell): im.paste(lg,(x+(cell-lg.width)//2,y0+r*cell+(cell-lg.height)//2),lg)
    return im
RED=(230,80,60)
def pat(name,kind):
    im=Image.new("RGB",(SW,SH),WH); d=ImageDraw.Draw(im); x0,y0,x1,y1=250*K,40*K,650*K,520*K
    if kind==1: d.rectangle([x0,y0,x1,y1],outline=RED,width=4*K)
    else:
        cell,lh=(150*K,104*K) if kind!=3 else (90*K,62*K)
        p=pfill(x1-x0,y1-y0,cell,lh); im.paste(p,(x0,y0))
        if kind==4:
            d.rectangle([x0,y0+250*K,x1,y1],fill=N)
            text(d,(x0+25*K,y0+280*K),"LEARN TO",F("Black",64*K),I); text(d,(x0+25*K,y0+350*K),"SWIM",F("Black",100*K),I)
    fin(im,name)
pat("pattern-1-rectangle.png",1); pat("pattern-2-filled.png",2); pat("pattern-3-scaled.png",3); pat("pattern-4-panel.png",4)

# ---------- Photo clip steps ----------
def photo_step(name,kind):
    im=Image.new("RGB",(SW,SH),WH); d=ImageDraw.Draw(im)
    ph=Image.open(PH+"sea-turtle.jpg").convert("RGB"); ph=ph.resize((760*K,int(760*K*ph.height/ph.width)),Image.LANCZOS).crop((0,0,760*K,480*K))
    if kind>=2:
        g=ImageEnhance.Contrast(ph.convert("L")).enhance(1.8)
        ph=g.convert("RGB") if kind==2 else ImageOps.colorize(g,black=I,white=(255,255,255))
    f=F("Black",300*K)
    if kind<=3:
        im.paste(ph,(70*K,40*K))
        if kind==3:
            d.text((450*K,280*K),"DIVE",font=f,fill=None,stroke_width=4*K,stroke_fill=RED,anchor="mm")
    else:
        bg=Image.new("RGB",(SW,SH),N); lay=Image.new("RGB",(SW,SH),N); lay.paste(ph,(70*K,40*K))
        m=Image.new("L",(SW,SH),0); ImageDraw.Draw(m).text((450*K,280*K),"DIVE",font=f,fill=255,anchor="mm")
        bg.paste(lay,(0,0),m); im=bg
    fin(im,name)
from PIL import ImageEnhance
for k,nm in enumerate(["photo-1-placed.png","photo-2-grayscale.png","photo-3-tinted-text.png","photo-4-clipped.png"],1): photo_step(nm,k)
