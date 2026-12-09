"""V8 profile renderer. Python 3.12; install Pillow and NumPy. All animation is procedural and reproducible."""
from pathlib import Path
from math import sin,cos,pi
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'
OUT.mkdir(parents=True,exist_ok=True)
N=40
EM=(49,209,133);CY=(48,202,210);BL=(93,140,245)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
def f(n,b=False,m=False):return ImageFont.truetype(MONO if m else BOLD if b else FONT,n)
def txt(d,xy,s,n,c,b=False,m=False):d.text(xy,s,font=f(n,b,m),fill=c)
def size(d,s,n,b=False,m=False):q=d.textbbox((0,0),s,font=f(n,b,m));return q[2]-q[0]
def bg(w,h,light=False):
 yy,xx=np.mgrid[:h,:w]
 z=np.zeros((h,w,3),np.uint8)
 if light:
  z[:,:,0]=244-np.uint8(3*xx/w)
  z[:,:,1]=245-np.uint8(2*yy/h)
  z[:,:,2]=247-np.uint8(2*xx/w)
 else:
  v=np.exp(-(((xx-w*.78)/(w*.69))**2+((yy-h*.55)/(h*.8))**2))
  z[:,:,0]=7+np.uint8(5*v);z[:,:,1]=11+np.uint8(19*v);z[:,:,2]=13+np.uint8(13*v)
 return Image.fromarray(z,'RGB')

def hero(t,mobile=False):
    w,h=(720,520) if mobile else (1200,430)
    y,x=np.mgrid[:h,:w]
    a=np.zeros((h,w,3),dtype=np.uint8)
    a[:,:,0]=8+np.uint8(5*x/w); a[:,:,1]=13+np.uint8(9*x/w); a[:,:,2]=14+np.uint8(4*y/h)
    im=Image.fromarray(a,'RGB').convert('RGBA')
    ambient=Image.new('RGBA',(w,h));d=ImageDraw.Draw(ambient)
    # Wide soft arcs, no vertical heat spectrum beam or sharp scan line.
    for k in range(3):
        phase=(t+k/3)%1
        for offs in (-1,0,1):
            center=(phase+offs)*w
            pts=[]
            for px in range(-60,w+61,13):
                py=h*(.50+.11*sin(2*pi*(px/w*.80-phase)+k*.65))
                if abs(px-center)<w*.30: pts.append((px,int(py)))
            if len(pts)>1:d.line(pts,fill=(40,164,119,47 if k==0 else 20),width=27 if k==0 else 15,joint='curve')
    im=Image.alpha_composite(im,ambient.filter(ImageFilter.GaussianBlur(38)))
    d=ImageDraw.Draw(im)
    cx,cy=(509,342) if mobile else (931,211)
    scale=.78 if mobile else 1
    for j in range(11):
        rad=(49+j*13)*scale
        color=[(48,115,93,63),(71,164,132,127),(110,192,171,175),(96,147,195,105),(130,192,165,100)][j%5]
        divisions=5 if j%2 else 7
        for seg in range(divisions):
            angle=(j*31+seg*360/divisions+360*t*(.23 if j%2 else -.17))%360
            lift=(7*sin(2*pi*t+j*.31)**6 if j in (3,6,9) else 0)*scale
            r=rad+lift
            d.arc((cx-r,cy-r,cx+r,cy+r),angle,angle+360/divisions*.69,fill=color,width=1 if j%3 else 2)
    for i in range(42):
        a0=2*pi*(i/42+t*.10);r=175*scale;r2=r+(11 if i%7==0 else 5)*scale
        d.line((cx+r*cos(a0),cy+r*sin(a0),cx+r2*cos(a0),cy+r2*sin(a0)),fill=(76,122,104,105),width=1)
    for i in range(9):
        a0=2*pi*(i/9-t*.18);r=112*scale;px=cx+r*cos(a0);py=cy+r*sin(a0)
        d.ellipse((px-3,py-3,px+3,py+3),fill=(122,217,175,210))
    halo=Image.new('RGBA',(w,h));hd=ImageDraw.Draw(halo)
    beat=.56+.44*(.5+.5*sin(2*pi*t));rr=24*scale
    hd.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=(73,191,148,int(88*beat)))
    im=Image.alpha_composite(im,halo.filter(ImageFilter.GaussianBlur(22)));d=ImageDraw.Draw(im)
    d.ellipse((cx-12*scale,cy-12*scale,cx+12*scale,cy+12*scale),fill=(21,71,55,255),outline=(112,214,174,255),width=2)
    d.ellipse((cx-3,cy-3,cx+3,cy+3),fill=(201,250,227,255))
    ox=37 if mobile else 43;oy=26 if mobile else 33
    badge='OPEN TO REMOTE OPPORTUNITIES';fs=13;bw=size(d,badge,fs,True,True)+68
    d.rounded_rectangle((ox,oy,ox+bw,oy+36),radius=18,fill=(13,37,28,255),outline=(43,94,67,255),width=2)
    d.ellipse((ox+13,oy+14,ox+21,oy+22),fill=(83,206,137,255))
    txt(d,(ox+34,oy+10),badge,fs,(211,240,218,255),True,True)
    if mobile:
        txt(d,(ox,89),'ONEIDY CONSTANZA',31,(248,249,248,255),True)
        txt(d,(ox,129),'GARCIA.',48,(248,249,248,255),True)
        d.line((ox,199,650,199),fill=(69,128,93,160),width=2)
        txt(d,(ox,215),'APPLIED AI / SOFTWARE ENGINEERING',15,(164,212,182,255),True)
        txt(d,(ox,248),'Systems built to retrieve, reason and verify.',14,(202,216,205,255))
        txt(d,(ox,492),'PYTHON / EVIDENCE / BACKEND / EVALUATION',11,(131,157,143,255),False,True)
    else:
        txt(d,(ox,112),'ONEIDY CONSTANZA',41,(248,249,248,255),True)
        txt(d,(ox,160),'GARCIA.',55,(248,249,248,255),True)
        d.line((ox,233,585,233),fill=(69,128,93,160),width=2)
        txt(d,(ox,253),'APPLIED AI / SOFTWARE ENGINEERING',17,(164,212,182,255),True)
        txt(d,(ox,292),'Systems built to retrieve, reason and verify.',16,(202,216,205,255))
        txt(d,(ox,395),'PYTHON / EVIDENCE / BACKEND / EVALUATION',11,(131,157,143,255),False,True)
    return im.convert('RGB')
def architecture(t):
    w,h=1200,370;im=Image.new('RGB',(w,h),(247,248,250));d=ImageDraw.Draw(im)
    txt(d,(36,30),'FLAGSHIP ARCHITECTURE',20,(29,38,41),True)
    txt(d,(36,66),'Document evidence and investigation reasoning, connected through an explicit API boundary',13,(94,103,111))
    for x,edge in ((28,(201,214,210)),(626,(202,212,219))):
        d.rounded_rectangle((x,111,x+546,302),radius=14,fill=(255,255,255),outline=edge,width=2)
        d.line((x+12,150,x+534,150),fill=(220,230,225),width=2)
    txt(d,(47,123),'PROVENYXIS',19,(33,118,87),True)
    txt(d,(642,123),'AEGIS',19,(51,95,153),True)
    left=[('INGEST','Documents + OCR'),('PRESERVE','Version + provenance'),('RETRIEVE','Auth + hybrid ranking')]
    right=[('INVESTIGATE','Typed workflow'),('REASON','Structured analysis'),('VERIFY','Citation checks')]
    def block(x,y,name,sub,color):
        d.rounded_rectangle((x,y,x+151,y+82),radius=11,fill=(250,252,253),outline=(191,205,208),width=2)
        d.rounded_rectangle((x+10,y+11,x+25,y+26),radius=4,fill=color)
        txt(d,(x+10,y+35),name,12,(30,40,45),True)
        txt(d,(x+10,y+57),sub,10,(95,107,117))
    for j,(name,sub) in enumerate(left):block(47+j*169,171,name,sub,(38,141,101))
    for j,(name,sub) in enumerate(right):block(645+j*169,171,name,sub,(60,115,171))
    d.line((560,215,640,215),fill=(74,142,126),width=3)
    d.polygon([(633,209),(642,215),(633,221)],fill=(63,153,115))
    pos=576+60*t;d.ellipse((pos-4,211,pos+4,219),fill=(38,177,114))
    txt(d,(531,277),'POST /v1/retrieve',11,(51,113,91),True,True)
    d.line((36,331,1166,331),fill=(218,225,228),width=1)
    txt(d,(36,346),'LOCAL-FIRST EVIDENCE PIPELINE / AUTHORIZATION BEFORE DELIVERY / SOURCE-BOUND RESULTS',10,(102,115,121),False,True)
    return im
def toolbelt():
    w,h=1200,420;im=Image.new('RGB',(w,h),(248,249,251));d=ImageDraw.Draw(im)
    txt(d,(35,22),'Engineering toolbelt',24,(27,38,43),True)
    d.line((35,67,1165,67),fill=(216,222,227),width=2)
    groups=[
    ('AI SYSTEMS & RETRIEVAL',[('LANGGRAPH',(40,125,89)),('RAG',(44,142,124)),('AWS BEDROCK',(67,106,183)),('EMBEDDINGS',(80,127,173)),('RANK FUSION',(116,104,169)),('EVALUATION',(41,141,110))]),
    ('BACKEND & DATA',[('PYTHON',(45,106,180)),('FASTAPI',(28,136,133)),('POSTGRESQL',(50,118,155)),('SQLITE',(109,116,172)),('SUPABASE',(50,134,105)),('REST APIs',(53,121,169))]),
    ('ENGINEERING & DELIVERY',[('TYPESCRIPT',(44,110,184)),('REACT',(62,129,202)),('DOCKER',(66,120,172)),('PYTEST',(147,100,173)),('PLAYWRIGHT',(131,90,147)),('GITHUB ACTIONS',(57,115,153))])]
    for j,(group,items) in enumerate(groups):
        y=92+j*103;txt(d,(40,y),group,15,(68,75,86),True);x=40
        for name,color in items:
            ww=size(d,name,13,True,True)+36
            d.rounded_rectangle((x,y+32,x+ww,y+72),radius=9,fill=(255,255,255),outline=color,width=2)
            txt(d,(x+18,y+43),name,13,color,True,True);x+=ww+12
        d.line((40,y+92,1161,y+92),fill=(225,228,233),width=1)
    return im
def gif(name,render):
    frames=[render(i/N).quantize(colors=128,method=Image.Quantize.FASTOCTREE) for i in range(N)]
    path=OUT/name;frames[0].save(path,save_all=True,append_images=frames[1:],duration=110,loop=0,optimize=True,disposal=2)
    check=Image.open(path);assert check.n_frames==N and path.stat().st_size<5000000,(name,check.n_frames,path.stat().st_size)
    print(name,check.size,check.n_frames,path.stat().st_size)
if __name__=='__main__':
    gif('unlock-hero.gif',lambda t:hero(t,False))
    gif('unlock-mobile.gif',lambda t:hero(t,True))
    gif('flagship-system.gif',architecture)
    hero(0).save(OUT/'unlock-hero-poster.png')
    hero(0,True).save(OUT/'unlock-mobile-poster.png')
    architecture(0).save(OUT/'flagship-system-poster.png')
    toolbelt().save(OUT/'toolbelt.png')
