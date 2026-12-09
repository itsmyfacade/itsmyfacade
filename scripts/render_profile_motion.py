from PIL import Image, ImageDraw, ImageFont, ImageFilter
from math import sin, cos, pi
from pathlib import Path

OUT = Path("assets")
OUT.mkdir(exist_ok=True)
W,H,N=1000,355,36
F="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
M="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
font=lambda n,b=False,m=False:ImageFont.truetype(M if m else B if b else F,n)
NAVY=(6,10,19); TEXT=(239,243,252); MUTED=(151,169,197); BLUE=(109,159,250); VIOLET=(146,122,227)
def polygon(d,coords,color,line=None):
    d.polygon(coords,fill=color)
    if line:d.line(coords+[coords[0]],fill=line,width=2,joint="curve")
def base():
    im=Image.new("RGB",(W,H),NAVY);p=im.load()
    for y in range(H):
        for x in range(W):
            v=int(12*(x/W)**1.8+7*y/H)
            p[x,y]=(min(28,6+v//3),min(36,10+v//2),min(60,19+v))
    return im
def cloud(im,x,y,rad,color):
    layer=Image.new("RGBA",(W,H));d=ImageDraw.Draw(layer)
    d.ellipse((x-rad,y-rad,x+rad,y+rad),fill=(*color,45))
    return Image.alpha_composite(im.convert("RGBA"),layer.filter(ImageFilter.GaussianBlur(38))).convert("RGB")
def label(d,xy,s,n,c,b=False,m=False):d.text(xy,s,font=font(n,b,m),fill=c)
def hero(t):
    im=cloud(base(),755,158,165,(47,68,151));d=ImageDraw.Draw(im)
    for i in range(57):
        x=550+(i*73%440);y=17+(i*113%322);lum=.38+.42*sin(2*pi*t+i*1.3)
        c=tuple(int(z*lum) for z in (142,173,244));r=1 if i%8 else 2
        d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    d.rounded_rectangle((28,25,320,60),17,fill=(15,26,46),outline=(55,79,117),width=1)
    d.ellipse((43,39,51,47),fill=(101,162,255))
    label(d,(60,35),"OPEN TO REMOTE OPPORTUNITIES",12,(201,216,246),m=True)
    label(d,(31,94),"ONEIDY CONSTANZA",38,TEXT,True)
    label(d,(31,137),"GARCIA.",45,TEXT,True)
    d.line((31,191,487,191),fill=(55,80,135),width=2)
    label(d,(32,211),"APPLIED AI  /  PYTHON ENGINEERING",16,(174,198,255),True)
    label(d,(32,251),"Building reliable systems around intelligent models.",15,(203,212,229))
    d.rounded_rectangle((32,287,491,327),7,fill=(11,21,39),outline=(43,60,95))
    label(d,(45,297),"> evidence.verify()",14,(130,174,255),m=True)
    label(d,(284,297),"STATUS: GROUNDED",12,(172,164,255),m=True)
    cx,cy=765,174+5*sin(2*pi*t);tilt=.15*sin(2*pi*t)
    for r in [82,112,143]:
        d.arc((cx-r,cy-r,cx+r,cy+r),int(360*t+r),int(360*t+r)+245,fill=(48,76,129),width=2)
    for i in range(11):
        a=2*pi*(i/11+t*.3);x=cx+139*cos(a);y=cy+76*sin(a)
        d.ellipse((x-3,y-3,x+3,y+3),fill=BLUE if i%2 else VIOLET)
    top=(cx,cy-77);left=(cx-91+tilt*20,cy-29);right=(cx+91+tilt*20,cy-29)
    mid=(cx,cy+20);bottom=(cx,cy+111)
    polygon(d,[top,right,mid,left],(35,52,91),(85,122,197))
    polygon(d,[left,mid,bottom,(left[0],left[1]+91)],(24,41,74),(64,93,153))
    polygon(d,[right,mid,bottom,(right[0],right[1]+91)],(14,28,58),(64,92,157))
    sh=42+6*sin(2*pi*t)
    polygon(d,[(cx,cy-int(sh)),(cx+49,cy-7),(cx,cy+19),(cx-49,cy-7)],(39,61,110),(146,179,248))
    d.ellipse((cx-12,cy-18,cx+12,cy+6),fill=(55,99,178),outline=(133,184,254),width=2)
    d.ellipse((cx-4,cy-10,cx+4,cy-2),fill=(237,247,255))
    x0=574+int(120*t);d.line((x0,313,x0+30,313),fill=(76,120,214),width=2)
    label(d,(32,337),"KISSIMMEE, FL    /    REMOTE FIRST",10,MUTED,m=True)
    return im
def pipeline(t):
    im=cloud(base(),515,130,130,(48,63,151));d=ImageDraw.Draw(im)
    label(d,(28,25),"AEGIS / EVIDENCE PIPELINE",17,TEXT,True)
    label(d,(742,27),"BOUNDED WORKFLOW",11,MUTED,m=True)
    d.line((28,61,972,61),fill=(39,55,86),width=2)
    stages=[("INPUT","Request + context"),("RETRIEVE","Docs + read-only SQL"),("SYNTHESIZE","Structured findings"),("VERIFY","Citation-ID checks")]
    centers=[131,376,621,866];y=151
    for idx,(name,sub) in enumerate(stages):
        cx=centers[idx];dy=4*sin(2*pi*t+idx*.7)
        top=(cx,y-54+dy);left=(cx-77,y-12+dy);right=(cx+77,y-12+dy)
        mid=(cx,y+28+dy);bottom=(cx,y+88+dy)
        polygon(d,[top,right,mid,left],(33+idx*2,49,87+idx*3),(91,132,205))
        polygon(d,[left,mid,bottom,(left[0],left[1]+60)],(21,35,65),(57,83,137))
        polygon(d,[right,mid,bottom,(right[0],right[1]+60)],(13,25,51),(57,83,137))
        polygon(d,[(cx,y-30+dy),(cx+41,y-8+dy),(cx,y+16+dy),(cx-41,y-8+dy)],(45,64,111),(138,167,242))
        r=8+2*sin(2*pi*t+idx);d.ellipse((cx-r,y-15+dy-r,cx+r,y-15+dy+r),fill=(73,121,213))
        d.ellipse((cx-3,y-18+dy,cx+3,y-12+dy),fill=(232,242,255))
        w=d.textbbox((0,0),name,font=font(14,True))[2]
        label(d,(cx-w//2,278),name,14,TEXT,True)
        ww=d.textbbox((0,0),sub,font=font(11))[2]
        label(d,(cx-ww//2,304),sub,11,MUTED)
        if idx<3:
            start=cx+78;end=centers[idx+1]-78
            d.line((start,138,end,138),fill=(45,65,101),width=3)
            dot=start+(end-start)*t
            d.ellipse((dot-4,134,dot+4,142),fill=BLUE)
    d.line((28,337,972,337),fill=(40,58,90),width=1)
    label(d,(28,344),"RETRIEVAL  /  STRUCTURED ANALYSIS  /  CITATION VERIFICATION",9,MUTED,m=True)
    return im
def save(path,render):
    frames=[render(i/N).quantize(colors=96,method=Image.Quantize.FASTOCTREE) for i in range(N)]
    frames[0].save(path,save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True,disposal=2)
    print(path, path.stat().st_size)
save(OUT/"hero-motion.gif",hero)
save(OUT/"pipeline-motion.gif",pipeline)
