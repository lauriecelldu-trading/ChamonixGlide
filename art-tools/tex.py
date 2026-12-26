import numpy as np,PIL.Image as I
O='dist/'
def hsv(a):return np.array(I.fromarray(a.astype(np.uint8)).convert('HSV')).astype(float)
from scipy import ndimage as nd
def recol(a,m,col,ref,g=.85):
    y=a@[.3,.55,.15];v=np.clip((y/ref)**g,.12,1.25)[...,None];m=nd.gaussian_filter(m.astype(float),.7)[...,None];return a*(1-m)+np.array(col,float)*v*m
import shutil,os
S='original/textures/';os.makedirs(S,exist_ok=True)
for f in('r4-hat-colour','r4-jacket-colour','r4-scarf-colour'):
  for p in('small-',''):
    n=p+f+'.webp'
    if not os.path.exists(S+n):shutil.copy(O+n,S+n)
    a=np.array(I.open(S+n).convert('RGB')).astype(float);h=hsv(a);H,s=h[...,0]*360/255,h[...,1]
    if 'hat' in f:
        teal=(H>150)&(H<215)&(s>60);yel=(H>25)&(H<60)&(s>95);a=recol(recol(a,teal,(255,205,38),108),yel&~teal,(34,186,204),165)
    if 'jacket' in f:
        b=a.copy();y=a@[.3,.55,.15]
        org=((H<31)|(H>345))&(s>95)&(y>28);teal=(H>150)&(H<200)&(s>70)
        a=recol(a,org,(36,190,208),118,.8);a=recol(a,teal,(246,170,192),95,.7)
    if 'scarf' in f:
        y=a@[.3,.55,.15];wh=s<70;v=np.where(wh,y/215,y/172);v=np.clip(v,.6,1.15);hh,ww=y.shape
        cols=np.array([(232,60,58),(248,140,40),(255,212,52),(70,184,92),(46,140,222),(146,92,214)],float)
        yy=(np.arange(hh)[:,None]+hh*.012*np.sin(np.arange(ww)[None]/ww*2*np.pi*6))/hh*6;k=np.floor(yy).astype(int)%6
        a=cols[k]*v[...,None]
    I.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+n,quality=90,method=6)
w=[I.open(O+f).resize((360,360)) for f in('r4-hat-colour.webp','r4-jacket-colour.webp','r4-scarf-colour.webp')];m=I.new('RGB',(1080,360))
for i,x in enumerate(w):m.paste(x,(i*360,0))
m.save('work/tex.png')
