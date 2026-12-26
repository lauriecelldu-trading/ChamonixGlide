import cv2,numpy as np,json,re
from scipy import ndimage as nd
rng=np.random.default_rng(5);f32=np.float32
def load(p):return cv2.imread(p).astype(f32)/255
F=load('work/f-p4f.jpg');K=load('work/f-p4k.jpg')
d=np.abs(F-K).max(2);kb=K.max(2)
m=((d<.075)&(kb>.035)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));m=nd.binary_fill_holes(m).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats(m);big=1+s[1:,4].argmax();keep=np.zeros_like(m)
dil=cv2.dilate((l==big).astype(np.uint8),np.ones((9,9)))
for i in range(1,n):
    if s[i,4]>25 and (dil&(l==i)).any():keep|=(l==i).astype(np.uint8)
# holes between the limbs must stay open: where the full picture differs from black, it is background
keep[(d>.16)]=0
A=cv2.GaussianBlur(keep.astype(f32),(0,0),.8);A=np.clip((A-.35)/.5,0,1)
ys,xs=np.where(A>.5);x0,x1,y0,y1=xs.min()-6,xs.max()+6,ys.min()-6,ys.max()+6
SK=K[y0:y1,x0:x1];SA=A[y0:y1,x0:x1];print('skier',SK.shape)
B=load('dist/billow.webp')[:1536,:,0]if False else cv2.imread('dist/billow.webp',cv2.IMREAD_UNCHANGED)
if B.ndim==3:B=B[:,:,0]
B=B[:1536].astype(f32)/255
puffs=[B[r*256+3:r*256+253,c*256+3:c*256+253] for r in range(2,6) for c in range(6)]
def over(im,x,y,size,ang,tex,col,a):
    h,w=im.shape[:2];s=size/tex.shape[0];M=cv2.getRotationMatrix2D((tex.shape[1]/2,tex.shape[0]/2),ang,s);M[0,2]+=x-tex.shape[1]/2;M[1,2]+=y-tex.shape[0]/2
    t=cv2.warpAffine(tex,M,(w,h),flags=cv2.INTER_CUBIC)[...,None].clip(0,1)*a;im*=1-t;im+=t*np.array(col,f32)
def make(plate,out,W,H,cx,cy,hgt,tilt,pr,burst):
    im=cv2.resize(load(plate),(W,H),interpolation=cv2.INTER_LANCZOS4)
    # brighter, richer dusk
    lum=im.mean(2,keepdims=True);im=np.clip(im,0,1)**.80*1.10;g=im.mean(2,keepdims=True);im=g+(im-g)*1.32
    warm=np.clip((im[...,2:3]-im[...,0:1])*2.2,0,1);cool=1-warm
    im*=1+cool*(np.array([.10,.00,-.07],f32));im=np.clip(im,0,1.4);im=im+(im*im*(3-2*im)-im)*.35
    # a rose afterglow in the clouds round the peak
    yy,xx=np.mgrid[0:H,0:W].astype(f32);gx,gy=pr['peak'];q=np.exp(-(((xx/W-gx)/.30)**2+((yy/H-gy)/.17)**2));sky=np.clip((pr['ridge']-yy/H)/.06,0,1)
    im+=(q*sky*(.25+.9*im.mean(2)))[...,None]*np.array([.17,.20,.60],f32)*.52
    # villagers, and skiers on the lit run
    for (px,py,ph) in pr['folk']:
        x,y,h=px*W,py*H,ph*H*1.12
        if h<4 or h>H*.0125:continue
        c=[(0.24,.30,.90),(.85,.75,.15),(.25,.80,.98),(.72,.35,.55),(.35,.72,.35),(.90,.90,.92),(.75,.45,.95)][rng.integers(7)];c=np.array(c)*.72
        L=max(6,int(h*4));p=np.zeros((L*4,L*4,4),f32);u=L*4/100*.9;k=lambda a,b:(int(50*L*4/100+a*u),int(92*L*4/100-b*u))
        cv2.line(p,k(-4,0),k(-3,36),(.20,.14,.12,1),max(1,int(7*u)),cv2.LINE_AA);cv2.line(p,k(5,0),k(3,36),(.20,.14,.12,1),max(1,int(7*u)),cv2.LINE_AA);cv2.line(p,k(0,36),k(0,60),(*c,1),max(1,int(17*u)),cv2.LINE_AA);cv2.circle(p,k(0,76),max(1,int(9*u)),(.55,.66,.86,1),-1,cv2.LINE_AA);cv2.ellipse(p,k(0,79),(int(9*u),int(8*u)),0,180,360,(*np.array(c)[::-1],1),-1,cv2.LINE_AA)
        if rng.random()<.35:cv2.line(p,k(-12,6),k(16,86),(.75,.7,.2,1),max(1,int(3*u)),cv2.LINE_AA)
        n2=max(5,int(round(h*100/85/.9)));p=cv2.resize(p,(n2,n2),interpolation=cv2.INTER_AREA);X=int(x-n2*.5);Y=int(y-n2*.92)
        if X<0 or Y<0 or X+n2>=W or Y+n2>=H:continue
        cv2.ellipse(im,(int(x+h*.25),int(y)),(int(h*.35)+1,max(1,int(h*.07))),0,0,360,tuple(float(v)*.72 for v in im[int(y),int(x)]),-1,cv2.LINE_AA)
        a=p[...,3:];im[Y:Y+n2,X:X+n2]=im[Y:Y+n2,X:X+n2]*(1-a)+p[...,:3]
    # window and lamp light spills
    small=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA);w=np.clip((small[...,2:3]-small[...,0:1]*1.15-.16)*2.2,0,1);w[:int(H//4*pr['ridge'])]*=.35
    glow=sum(cv2.GaussianBlur(small*w,(0,0),s)*k for s,k in((3,.8),(9,.75),(24,.6)));im+=cv2.resize(glow,(W,H))*np.array([.45,.8,1.12],f32)
    # powder thrown up behind her
    sh,sw=SK.shape[:2];S=hgt*H/sh
    feet=np.array([cx*W-.10*hgt*H,cy*H+.40*hgt*H]);dirn=np.array(burst,f32);dirn/=np.linalg.norm(dirn);side=np.array([-dirn[1],dirn[0]])
    P=np.zeros_like(im);PA=np.zeros((H,W),f32)
    lay=im.copy()
    for i in range(34):
        t=rng.random()**.8;o=rng.normal()*.10*(.4+t*1.5);p=feet+(dirn*t*.62+side*o)*H;sz=(.13+.30*t)*H*rng.uniform(.8,1.2)
        shade=rng.random();col=np.array([.98,.90,.86])*(.78+.2*shade)+np.array([-.10,-.02,.10])*(shade>.6)
        over(lay,p[0],p[1],sz,rng.uniform(0,360),puffs[rng.integers(len(puffs))],col,(.55*(1-t)**.7+.10)*.8)
    im=lay
    def grains(im,n,near):
        for i in range(n):
            t=rng.random()**1.1;o=rng.normal()*.13*(.35+t*1.4);p=feet+(dirn*t*(.78 if not near else .5)+side*o)*H;r=(rng.pareto(2.6)+.6)*(.0011 if not near else .0021)*H;r=min(r,.011*H)
            if not(0<p[0]<W and 0<p[1]<H):continue
            v=.80+.25*rng.random();ax=(max(1,int(r*4)),max(1,int(r*4*rng.uniform(.6,1))));cv2.ellipse(im,(int(p[0]*4),int(p[1]*4)),ax,rng.uniform(0,180),0,360,(v*1.02,v*.98,v*.96),-1,cv2.LINE_AA,2)
        return im
    grains(im,1500,False)
    # the skier, a touch cooler in the shadows, with the alpenglow on her edge
    M=cv2.getRotationMatrix2D((sw/2,sh/2),tilt,S);M[0,2]+=cx*W-sw/2;M[1,2]+=cy*H-sh/2;fl=cv2.INTER_AREA if S<.8 else cv2.INTER_CUBIC
    sk=cv2.warpAffine(SK,M,(W,H),flags=cv2.INTER_CUBIC);a=cv2.warpAffine(SA,M,(W,H),flags=cv2.INTER_CUBIC).clip(0,1)
    l2=sk.mean(2,keepdims=True);sk=sk+(1-np.clip(l2*2.2,0,1))*np.array([.055,.028,.02],f32);sk=np.clip(sk*1.02,0,1)
    r=max(2,H/330);off=np.float32([[1,0,-r*2.2],[0,1,r*1.6]]);inner=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),r),off,(W,H));rim=np.clip(a-inner,0,1)*a
    sk+=rim[...,None]*np.array([.30,.62,1.0],f32)*.75
    halo=cv2.GaussianBlur(a,(0,0),H/60);im+=(halo*(1-a)*.10)[...,None]*np.array([1.,.85,.75],f32)
    im=im*(1-a[...,None])+sk*a[...,None]
    grains(im,150,True)
    # falling snow, near and soft
    fl=np.zeros((H,W),f32)
    for i in range(300):
        r=rng.uniform(.0007,.0022)*H;cv2.circle(fl,(int(rng.random()*W*8),int(rng.random()*H*8)),int(r*8),float(rng.uniform(.3,.85)),-1,cv2.LINE_AA,3)
    fs=np.zeros((H,W),f32)
    for i in range(26):cv2.circle(fs,(int(rng.random()*W),int(rng.random()*H)),int(rng.uniform(.004,.009)*H),float(rng.uniform(.25,.5)),-1,cv2.LINE_AA)
    fl=np.maximum(fl,cv2.GaussianBlur(fs,(0,0),H/420))[...,None];im=im*(1-fl)+fl*np.array([1,.97,.95],f32)
    v=1-.30*np.clip(np.hypot((xx/W-.5)*1.15,(yy/H-.47)*1.2)-.32,0,1)[...,None];im=np.clip(im*v,0,None);im=np.where(im>.8,.8+.2*np.tanh((im-.8)/.2),im)
    cv2.imwrite(out,(im.clip(0,1)*255+.5).astype(np.uint8));return im
def folk(tag):
    L=[]
    for ln in open('work/prw.txt' if tag=='W' else 'work/prt.txt'):
        i=ln.find('PR'+tag)
        if i>0:L+=json.loads(ln[i+3:])
    return np.array(L)
def crowd(tag,areas):
    L=folk(tag);from_=[]
    from scipy.interpolate import LinearNDInterpolator as I
    f=I(L[:,:2],L[:,2:])
    for (x0,x1,z0,z1,n) in areas:
        for i in range(n):
            q=f(rng.uniform(x0,x1),rng.uniform(z0,z1))
            if q.ndim>1:q=q[0]
            if not np.isnan(q).any():from_.append(tuple(q))
    return sorted(from_,key=lambda q:q[1])
A1=[(-4,10,-3388,-3352,16),(-16,-4,-3392,-3372,5),(6,22,-3372,-3350,7),(-10,14,-3235,-3110,60)]
if __name__=='__main__':
    make('work/f-BW.jpg','work/CW.png',2400,1350,.205,.43,.70,4,dict(peak=(.42,.21),ridge=.345,folk=crowd('W',A1)),(-.62,-1.0))
    make('work/f-BT.jpg','work/CT.png',1120,1400,.40,.515,.42,4,dict(peak=(.45,.27),ridge=.37,folk=crowd('T',A1)),(-1.0,-.42))
