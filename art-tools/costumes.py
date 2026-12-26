import numpy as np,json,re
src=open('art-tools/bears.py').read();exec(src[:src.index('stand=[')]);exec(src[src.index('def mesh('):src.index('fur=np')])
C=lambda h:(np.array([int(h[i:i+2],16) for i in(0,2,4)])/255)
rng=np.random.default_rng(3)
def noise(v,f,seed):
    r=np.random.default_rng(seed);o=0
    for _ in range(7):
        k=r.normal(size=3);k*=f/np.linalg.norm(k);o=o+np.sin(v@k+r.uniform(0,6.3))
    return o/7
def finish(name,L,box,k,h,colour,puff=None):
    v,f=mesh(L,box,h,k)
    if puff:
        a,b,c=(v[f[:,i]] for i in range(3));fn=np.cross(b-a,c-a);n=np.zeros_like(v)
        for i in range(3):np.add.at(n,f[:,i],fn)
        n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;v=v+n*puff(v)[:,None]
    c=colour(v);c=c*(.80+.20*np.clip(v[:,1:2]/.9,0,1));out[name]=pack(v,f,c);print(name,len(v),len(f))
def paint(c,w,col):w=np.clip(w,0,1)[:,None];c[:]=c*(1-w)+col*w
ball=lambda v,p,r,s=.012:np.clip((r-np.linalg.norm(v-np.array(p),axis=1))/s,0,1)
out={}
legs=lambda s,top,r:[(cap,(-.05,top,.20*s),(.10,.45,.19*s),r[0],r[1]),(cap,(.10,.45,.19*s),(-.02,.14,.17*s),r[1],r[2]),(ell,(.06,.09,.17*s),(.20,.10,.12))]
# a blow-up dinosaur: big head, silly arms, long tail
rex=[(ell,(-.05,1.05,0),(.46,.58,.42)),(cap,(-.35,.92,0),(-.95,.80,0),.30,.17),(cap,(-.95,.80,0),(-1.45,.98,0),.17,.05),(cap,(.05,1.45,0),(.22,1.95,0),.30,.25),(ell,(.30,2.10,0),(.33,.25,.27)),(cap,(.42,2.12,0),(.88,2.07,0),.20,.165),(cap,(.38,1.88,0),(.78,1.82,0),.13,.095)]
for s in(1,-1):rex+=legs(s,.80,(.27,.18,.14))+[(cap,(.30,1.42,.24*s),(.52,1.34,.25*s),.075,.06),(cap,(.52,1.34,.25*s),(.62,1.42,.22*s),.055,.05),(ell,(.42,2.33,.15*s),(.09,.09,.08))]
def rexc(v):
    c=np.tile(C('2fbf4a'),(len(v),1));st=np.sin(v[:,0]*13+v[:,1]*5+.6*np.abs(v[:,2])*9);back=(v[:,0]<.22-.10*np.abs(v[:,1]-1.2))|(v[:,1]>2.2)
    paint(c,(st>.35)*back*1.,C('0f8a3c'));paint(c,np.clip((v[:,0]-.20-.0*v[:,1])/.05,0,1)*(v[:,1]>.62)*(v[:,1]<1.80)*(np.abs(v[:,2])<.27),C('ffe45c'))
    paint(c,(v[:,1]<.20)*1.,C('ff8a1f'))
    m=(v[:,0]>.45)&(v[:,1]<1.99)&(v[:,1]>1.93);paint(c,m*1.,C('7a1024'));z=(v[:,0]>.45)&(np.abs(v[:,1]-1.985)<.035)&(np.sin(v[:,0]*46+np.abs(v[:,2])*40)>0);paint(c,z*1.,C('ffffff'))
    for s in(1,-1):paint(c,ball(v,(.47,2.35,.20*s),.085),C('ffffff'));paint(c,ball(v,(.515,2.36,.225*s),.045),C('101014'));paint(c,ball(v,(1.03,2.13,.07*s),.035),C('0b5a28'))
    return c
finish('rex',rex,((-1.6,1.15),(-.05,2.6),(-.6,.6)),.09,.062,rexc)
# a yeti in an orange scarf
yeti=[(ell,(-.02,1.12,0),(.44,.62,.52)),(cap,(-.02,1.45,0),(.02,1.72,0),.50,.42),(ell,(.08,2.02,0),(.34,.34,.35)),(ell,(.30,1.95,0),(.14,.20,.22))]
for s in(1,-1):yeti+=legs(s,.75,(.26,.21,.19))+[(cap,(.0,1.62,.44*s),(.18,1.22,.70*s),.20,.17),(cap,(.18,1.22,.70*s),(.50,1.28,.66*s),.17,.15),(ell,(.60,1.30,.66*s),(.15,.13,.13))]
def yetc(v):
    c=np.tile(C('e9f7ff'),(len(v),1));paint(c,noise(v,16,1)*1.6+.15,C('9fd8f5'))
    face=((v[:,0]>.27)&(np.abs(v[:,2])<.21)&(np.abs(v[:,1]-1.96)<.19));paint(c,face*1.,C('4f8fd6'))
    paint(c,((np.abs(v[:,1]-1.70+.15*(v[:,0]-.1))<.085)&(np.abs(v[:,2])<.52))*1.,C('ff6a1a'));paint(c,((np.abs(v[:,2]-.12)<.09)&(v[:,0]>.30)&(v[:,1]<1.70)&(v[:,1]>1.22))*1.,C('ff6a1a'))
    for s in(1,-1):paint(c,ball(v,(.44,2.03,.085*s),.062),C('ffffff'));paint(c,ball(v,(.485,2.03,.085*s),.035),C('101014'));paint(c,ball(v,(.68,1.30,.66*s),.13),C('4f8fd6'))
    m=(v[:,0]>.36)&(np.abs(v[:,1]-1.86+1.6*v[:,2]**2*-1)<.022)&(np.abs(v[:,2])<.13);paint(c,m*1.,C('15264a'));paint(c,(v[:,1]<.18)*1.,C('4f8fd6'));return c
finish('yeti',yeti,((-.8,.95),(-.05,2.55),(-1.05,1.05)),.08,.064,yetc,lambda v:.030*noise(v,26,2)*((v[:,0]<.27)|(np.abs(v[:,1]-1.96)>.2)))
# a penguin in a red hat
pen=[(ell,(0,.98,0),(.45,.78,.47)),(ell,(.05,1.72,0),(.31,.32,.31)),(cap,(.30,1.70,0),(.56,1.66,0),.085,.02),(cap,(-.35,.45,0),(-.62,.34,0),.14,.05),(cap,(.02,1.92,0),(-.02,2.10,0),.24,.10),(ell,(-.03,2.24,0),(.10,.10,.10))]
for s in(1,-1):pen+=legs(s,.45,(.18,.13,.11))+[(cap,(.0,1.32,.42*s),(.02,.88,.74*s),.12,.05)]
def penc(v):
    c=np.tile(C('1b2440'),(len(v),1));paint(c,np.clip((v[:,0]-.17)/.04,0,1)*(np.abs(v[:,2])<.36)*(v[:,1]<1.42)*(v[:,1]>.3),C('ffffff'));paint(c,np.clip((v[:,0]-.20)/.03,0,1)*(np.abs(v[:,2])<.20)*(np.abs(v[:,1]-1.70)<.17),C('ffffff'))
    paint(c,((v[:,0]>.345)&(v[:,1]>1.55)&(v[:,1]<1.82)&(np.abs(v[:,2])<.12))*1.,C('ffa51f'));paint(c,(v[:,1]<.22)*1.,C('ffa51f'));paint(c,(v[:,1]>1.93)*1.,C('f0283c'));paint(c,((v[:,1]>1.89)&(v[:,1]<1.98)|(v[:,1]>2.15))*1.,C('fff7e8'))
    for s in(1,-1):paint(c,ball(v,(.33,1.80,.125*s),.042),C('101014'))
    return c
finish('penguin',pen,((-.8,.75),(-.05,2.45),(-.95,.95)),.07,.060,penc)
# a flamingo
fla=[(ell,(-.10,1.02,0),(.55,.42,.40)),(cap,(-.5,1.10,0),(-.85,1.28,0),.22,.06),(cap,(.28,1.18,0),(.46,1.55,0),.18,.115),(cap,(.46,1.55,0),(.26,1.95,0),.115,.10),(cap,(.26,1.95,0),(.36,2.24,0),.10,.10),(ell,(.45,2.30,0),(.19,.165,.15)),(cap,(.58,2.27,0),(.78,2.20,0),.085,.06),(cap,(.78,2.20,0),(.82,2.06,0),.06,.025)]
for s in(1,-1):fla+=legs(s,.80,(.16,.12,.11))+[(cap,(.05,1.20,.30*s),(-.42,1.10,.62*s),.17,.07)]
def flac(v):
    c=np.tile(C('ff5fa2'),(len(v),1));paint(c,noise(v,12,5)*1.4-.1,C('ff93c0'));paint(c,np.clip((-v[:,0]-.45)/.1,0,1)*(v[:,1]>.8),C('e8307c'));paint(c,(np.abs(v[:,2])>.50)*1.,C('e8307c'))
    paint(c,((v[:,0]>.62)&(v[:,1]>1.95))*1.,C('fff3e0'));paint(c,((v[:,0]>.74)&(v[:,1]>1.95)&(v[:,1]<2.20))*1.,C('16161c'));paint(c,(v[:,1]<.55)*1.,C('ffb02e'))
    for s in(1,-1):paint(c,ball(v,(.50,2.35,.13*s),.050),C('ffffff'));paint(c,ball(v,(.52,2.35,.15*s),.030),C('101014'))
    return c
finish('flamingo',fla,((-1.05,1.0),(-.05,2.6),(-.8,.8)),.06,.058,flac)
open('data/costumes.json','w').write(json.dumps(out,separators=(',',':')));print(len(json.dumps(out)))
