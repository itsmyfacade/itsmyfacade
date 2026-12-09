"""V8 profile renderer. Python 3.12; install Pillow and NumPy. All animation is procedural and reproducible."""
from pathlib import Path
from math import sin,cos,pi
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'
OUT.mkdir(parents=True,exist_ok=True)
N=48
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
 w,h=(780,540) if mobile else (1280,455)
 image=bg(w,h)
 yy,xx=np.mgrid[:h,:w];u=xx/w;phase=(t+.12)%1
 dx=((u-phase+.5)%1)-.5
 gaussian=np.exp(-.5*(dx/.093)**2)
 vertical=np.exp(-.5*((yy-(.52*h+.13*(xx-w*.5)))/(h*.63))**2)
 wave=gaussian*vertical
 p=np.array(image,dtype=np.float32)
 att=.32+.68*np.clip(xx/w,0,1)
 p[:,:,0]+=20*wave*att;p[:,:,1]+=91*wave*att;p[:,:,2]+=54*wave*att
 image=Image.fromarray(np.uint8(np.clip(p,0,255)),'RGB').convert('RGBA')
 layer=Image.new('RGBA',(w,h));d=ImageDraw.Draw(layer)
 for k in range(15):
  y=int(h*(.30+.025*k)+7*sin(2*pi*t+k*.5))
  pts=[(x,int(y+19*sin(x*.014+2*pi*t+k*.24)+7*sin(x*.035-2*pi*t))) for x in range(0,w+15,16)]
  d.line(pts,fill=(35,155+int(55*k/15),148+int(60*k/15),max(7,26-k)),width=2)
 image=Image.alpha_composite(image,layer)
 crest=Image.new('RGBA',(w,h));c=ImageDraw.Draw(crest)
 for shift in [-w,0,w]:
  x0=phase*w+shift
  c.line([(int(x0+y*.16),y) for y in range(-40,h+40,4)],fill=(80,245,166,185),width=3)
  c.line([(int(x0+y*.16+9),y) for y in range(-40,h+40,6)],fill=(44,194,221,80),width=3)
 image=Image.alpha_composite(image,crest.filter(ImageFilter.GaussianBlur(18)))
 image=Image.alpha_composite(image,crest)
 shadow=Image.new('RGBA',(w,h));s=ImageDraw.Draw(shadow)
 lw=int(w*.52) if not mobile else w
 for x in range(0,lw,7):
  a=int(155*(1-x/(lw+1))**1.3)
  s.rectangle((x,0,x+7,h),fill=(3,8,8,a))
 image=Image.alpha_composite(image,shadow);d=ImageDraw.Draw(image)
 for i in range(58):
  x=int(w*(.55+.42*((i*47)%97)/97));y=int(35+(i*73)%(h-75))
  lum=.4+.6*(.5+.5*sin(2*pi*t+i*1.3))
  d.ellipse((x-1,y-1,x+1,y+1),fill=(int(42*lum),int(153*lum),int(115*lum),180))
 # Procedural three-dimensional contour manifold, not a cube or faux badge
 cx,cy=(964,214) if not mobile else (587,335)
 sx=175 if not mobile else 135;sy=122 if not mobile else 95
 for j in range(15):
  depth=(j-7)/7;coords=[]
  for k in range(165):
   a=2*pi*k/164
   z=sin(3*a+2*pi*t+2*depth)*.28+cos(2*a-2*pi*t)*.17
   r=1+.12*sin(4*a+2*pi*t+j*.22)
   px=cx+sx*(.45+.55*abs(depth))*r*cos(a+depth*.31)+33*z
   py=cy+sy*(.39+.52*abs(depth))*sin(a)+28*depth*sin(2*pi*t)+14*z
   coords.append((round(px),round(py)))
  mix=j/14
  color=(int(31+54*mix),int(105+98*(1-mix)),int(125+78*mix),int(30+115*(1-abs(depth))))
  d.line(coords,fill=color,width=1 if j%3 else 2,joint='curve')
 for i in range(18):
  a=2*pi*(i/18+t*.12)
  x=cx+sx*.9*cos(a);y=cy+sy*.81*sin(a);r=2 if i%3 else 3
  d.ellipse((x-r,y-r,x+r,y+r),fill=(106,224,178,220))
 d.ellipse((cx-7,cy-7,cx+7,cy+7),fill=(122,228,198,155))
 d.ellipse((cx-3,cy-3,cx+3,cy+3),fill=(220,251,243,230))
 left=34 if mobile else 45
 avail='OPEN TO REMOTE OPPORTUNITIES';ss=15 if mobile else 13
 pw=size(d,avail,ss,True,True)+75;py=30 if mobile else 32
 d.rounded_rectangle((left,py,left+pw,py+40),radius=20,fill=(13,32,25,230),outline=(45,108,76,255),width=1)
 d.ellipse((left+14,py+15,left+24,py+25),fill=(64,217,132,255))
 txt(d,(left+37,py+11),avail,ss,(205,246,218,255),True,True)
 if not mobile:
  txt(d,(left,113),'ONEIDY CONSTANZA',44,(247,249,248,255),True)
  txt(d,(left,168),'GARCIA.',58,(249,250,249,255),True)
  d.line((left,242,622,242),fill=(64,166,113,150),width=2)
  txt(d,(left,265),'APPLIED AI  /  SOFTWARE ENGINEERING',19,(180,235,199,255),True)
  txt(d,(left,308),'Building intelligent systems that show their work.',16,(219,233,226,255))
  txt(d,(left,421),'PYTHON   •   RETRIEVAL   •   EVIDENCE   •   TESTING',12,(149,190,169,255),False,True)
 else:
  txt(d,(left,101),'ONEIDY CONSTANZA',35,(247,249,248,255),True)
  txt(d,(left,147),'GARCIA.',51,(249,250,249,255),True)
  d.line((left,220,520,220),fill=(64,166,113,150),width=2)
  txt(d,(left,240),'APPLIED AI / SOFTWARE ENGINEERING',16,(180,235,199,255),True)
  txt(d,(left,272),'Evidence-grounded software and systems.',15,(219,233,226,255))
  txt(d,(left,511),'PYTHON  •  RETRIEVAL  •  EVALUATION',12,(167,200,178,255),False,True)
 return image.convert('RGB')
def architecture(t):
 w,h=1200,280;image=bg(w,h,True).convert('RGBA');d=ImageDraw.Draw(image)
 txt(d,(30,24),'EVIDENCE PATH',21,(27,35,40,255),True)
 txt(d,(30,56),'A bounded investigation workflow, from request to supported response',13,(91,101,109,255))
 d.line((30,89,1170,89),fill=(208,213,220,255),width=2)
 names=[('REQUEST','Typed input'),('RETRIEVAL','Documents'),('OPERATIONS','Read-only SQL'),('SYNTHESIS','Findings'),('VALIDATION','Citation IDs'),('RESPONSE','Evidence + gaps')]
 cols=[(47,118,94),(47,142,170),(65,119,211),(108,113,193),(48,162,111),(196,136,62)]
 starts=[25+i*198 for i in range(6)]
 for j,((name,sub),col,x) in enumerate(zip(names,cols,starts)):
  outline=tuple(int(165+v*.24) for v in col)
  d.rounded_rectangle((x,116,x+173,214),radius=12,fill=(252,253,254,255),outline=outline+(255,),width=2)
  d.rounded_rectangle((x+12,130,x+38,156),radius=7,fill=col+(255,))
  txt(d,(x+20,134),str(j+1),12,(255,255,255,255),True,True)
  txt(d,(x+13,166),name,13,(35,44,50,255),True)
  txt(d,(x+13,189),sub,12,(107,116,125,255))
  if j<5:
   x1=x+175;x2=starts[j+1]-2
   d.line((x1,166,x2,166),fill=(177,190,190,255),width=3)
   d.polygon([(x2-5,162),(x2,166),(x2-5,170)],fill=(70,148,116,255))
   pos=(t*5-j*.73)%1
   if pos<.90:
    p=x1+(x2-x1)*pos/.90
    d.ellipse((p-4,162,p+4,170),fill=(40,190,125,255))
 txt(d,(30,247),'Conceptual path. Retrieved sources are evidence, not executable instructions.',12,(104,113,122,255))
 return image.convert('RGB')
def toolbelt():
 im=bg(1200,260,True);d=ImageDraw.Draw(im)
 txt(d,(30,23),'ENGINEERING TOOLBELT',21,(32,39,45),True)
 groups=[('AI & RETRIEVAL',['RAG','LANGGRAPH','EMBEDDINGS','BEDROCK','EVALUATION'],[(33,130,91),(37,137,129),(55,115,176),(98,102,180),(154,118,72)]),('BACKEND & DATA',['PYTHON','FASTAPI','SQL','POSTGRESQL','SUPABASE'],[(51,120,187),(40,137,154),(70,113,170),(52,112,129),(87,112,184)]),('QUALITY & DELIVERY',['PYTEST','PLAYWRIGHT','DOCKER','GITHUB ACTIONS'],[(141,113,175),(67,131,186),(51,112,147),(66,118,177)])]
 y=66
 for title,labels,colors in groups:
  txt(d,(32,y),title,13,(93,101,110),True);x=210
  for label,color in zip(labels,colors):
   width=size(d,label,12,True,True)+34
   fill=tuple(int(245+(v-128)*.035) for v in color)
   d.rounded_rectangle((x,y-6,x+width,y+25),radius=9,fill=fill,outline=color,width=2)
   txt(d,(x+17,y+2),label,12,color,True,True);x+=width+12
  y+=64
 return im
def gif(name,render):
 frames=[render(i/N).quantize(colors=128,method=Image.Quantize.FASTOCTREE) for i in range(N)]
 path=OUT/name
 frames[0].save(path,save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True,disposal=2)
 check=Image.open(path)
 assert check.n_frames==N and path.stat().st_size<5_000_000
 print(name,check.size,check.n_frames,path.stat().st_size)
if __name__=='__main__':
 gif('hero-v8.gif',lambda t:hero(t,False))
 gif('hero-mobile-v8.gif',lambda t:hero(t,True))
 gif('evidence-v8.gif',architecture)
 hero(0).save(OUT/'hero-v8-poster.png')
 hero(0,True).save(OUT/'hero-mobile-v8-poster.png')
 architecture(0).save(OUT/'evidence-v8-poster.png')
 toolbelt().save(OUT/'toolbelt-v8.png')
