import numpy as np,base64,json
from skimage.measure import marching_cubes
def cap(P,a,b,r0,r1):
    a,b=np.array(a,float),np.array(b,float);d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(r0+(r1-r0)*t)
def ell(P,c,r):
    q=(P-np.array(c))/np.array(r);k=np.linalg.norm(q,axis=-1);return (k-1)*min(r)
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def join(P,L,k=.12):
    d=None
    for f in L:
        v=f[0](P,*f[1:-1]) if isinstance(f[-1],str) else f[0](P,*f[1:]);d=v if d is None else smin(d,v,k)
    return d
def leg(top,mid,foot,r):# hip, knee, foot
    return [(cap,top,mid,r[0],r[1]),(cap,mid,foot,r[1],r[2]),(ell,(foot[0]+.07,.075,foot[2]),(.19,.085,.135))]
stand=[(cap,(-.62,.98,0),(.42,.95,0),.40,.37),(ell,(-.75,.93,0),(.42,.43,.38)),(ell,(-.1,.80,0),(.62,.36,.37)),(ell,(.5,.98,0),(.36,.37,.33)),(cap,(.6,1.02,0),(.92,1.12,0),.29,.24),(cap,(-1.12,.95,0),(-1.2,.86,0),.07,.05)]
stand+=leg((.52,.8,.2),(.42,.42,.2),(.36,.12,.2),(.20,.15,.125))+leg((.52,.8,-.2),(.66,.42,-.2),(.74,.12,-.2),(.20,.15,.125))+leg((-.75,.78,.2),(-.55,.45,.21),(-.60,.12,.21),(.27,.17,.13))+leg((-.75,.78,-.2),(-.78,.45,-.21),(-.98,.12,-.21),(.27,.17,.13))
sit=[(ell,(-.30,.45,0),(.50,.45,.46)),(cap,(-.22,.6,0),(.12,1.12,0),.42,.33),(ell,(.12,1.15,0),(.32,.34,.31)),(cap,(.14,1.25,0),(.34,1.50,0),.28,.23),(cap,(-.72,.3,0),(-.82,.24,0),.07,.05)]
for s in(1,-1):sit+=[(cap,(.2,1.05,.21*s),(.42,.55,.2*s),.19,.14),(cap,(.42,.55,.2*s),(.40,.12,.19*s),.14,.12),(ell,(.48,.075,.19*s),(.19,.085,.135)),(cap,(-.3,.36,.33*s),(.22,.26,.42*s),.25,.17),(ell,(.42,.16,.46*s),(.13,.19,.11))]
head=[(cap,(-.42,-.13,0),(-.08,0,0),.255,.195),(ell,(.02,.02,0),(.20,.165,.165)),(cap,(.12,-.01,0),(.36,-.075,0),.105,.075),(ell,(.30,-.10,0),(.12,.06,.07)),(ell,(-.10,.165,.135),(.05,.062,.05)),(ell,(-.10,.165,-.135),(.05,.062,.05))]
def mesh(L,box,h,k):
    (x0,x1),(y0,y1),(z0,z1)=box;ax=[np.arange(a,b+h,h) for a,b in box];P=np.stack(np.meshgrid(*ax,indexing='ij'),-1)
    d=join(P,L,k);v,f,_,_=marching_cubes(d,0,spacing=(h,)*3);v+=np.array([x0,y0,z0]);return v,f
def pack(v,f,col):
    q=np.round(v*8000).astype('<i2');return dict(v=len(v),n=len(f),p=base64.b64encode(q.tobytes()).decode(),c=base64.b64encode(np.clip(col*255,0,255).astype(np.uint8).tobytes()).decode(),i=base64.b64encode(f.astype('<u2').tobytes()).decode())
fur=np.array([.86,.815,.73])
def shade(v,L,k,extra=None):
    c=np.tile(fur,(len(v),1));c*= (0.70+.30*np.clip(v[:,1:2]/1.1,0,1));return c
out={}
v,f=mesh(stand,((-1.4,1.3),(-.05,1.5),(-.6,.6)),.056,.13);c=shade(v,0,0);out['stand']=pack(v,f,c);print(len(v),len(f))
v,f=mesh(sit,((-1.0,.8),(-.05,1.9),(-.75,.75)),.056,.13);c=shade(v,0,0);out['sit']=pack(v,f,c);print(len(v),len(f))
v,f=mesh(head,((-.8,.6),(-.5,.4),(-.4,.4)),.030,.05);c=np.tile(fur,(len(v),1))
def blot(p,r,col,soft=.012):
    d=np.linalg.norm((v-np.array(p))/np.array([1,1,1]),axis=1);w=np.clip((r-d)/soft,0,1)[:,None];c[:]=c*(1-w)+np.array(col)*w
for s in(1,-1):blot((.155,.075,.115*s),.030,(.02,.02,.025),.008);blot((-.07,.17,.14*s),.032,(.45,.36,.33),.02)
blot((.435,-.055,0),.052,(.02,.02,.025));m=(abs(v[:,1]+.115)<.012)&(v[:,0]>.24);c[m]=(.16,.12,.12)
out['head']=pack(v,f,c);print(len(v),len(f))
open('data/bears.json','w').write(json.dumps(out,separators=(',',':')));print(len(json.dumps(out)))
