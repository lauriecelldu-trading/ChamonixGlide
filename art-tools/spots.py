import json,numpy as np,math
from scipy import ndimage as nd
O='original/'
H=np.memmap(O+'height.f32',np.float32,'r',shape=(6801,2501));R=np.memmap(O+'rock.u8',np.uint8,'r',shape=(6801,2501));M=json.load(open(O+'mountain.json'));T=np.load(O+'new.npy')
hz=lambda x,z:float(H[int(round(z+3812)),int(round(x+1250))])
obs=[(a[0],-a[1]) for a in M['poles']+M['rocks']+M['pieces']+M['outcrops']];
for c in M['walls']+M['cornices']:obs+=[(p[0],-p[1]) for p in c['pts']]
obs=np.array(obs);L=[(x,-d) for x,d in M['line']];runs=[(p[0],-p[1]) for r in M['runs'] for p in r['pts']]
D=[]
for a,b in zip(L,L[1:]):
    n=max(1,int(math.dist(a,b)));D+=[(a[0]+(b[0]-a[0])*t/n,a[1]+(b[1]-a[1])*t/n) for t in range(n)]
D=np.array(D);allp=np.array(D.tolist()+runs)
def flat(x,z,r):
    i,j=int(z+3812),int(x+1250);w=np.array(H[i-r:i+r+1,j-r:j+r+1]);gz,gx=np.gradient(w);return float(np.hypot(gx,gz).max()),float(np.hypot(gx.mean(),gz.mean())),int(R[i-r:i+r+1,j-r:j+r+1].max())
def near(z0,lo=11,hi=24,r=4,want=None):
    best=None;k=np.argmin(abs(D[:,1]-z0))
    for kk in range(max(1,k-70),min(len(D)-2,k+70),4):
        x,z=D[kk];dx,dz=D[kk+1]-D[kk-1];n=math.hypot(dx,dz);
        for off in np.arange(-hi,hi+1,2):
            if abs(off)<lo or (want and off*want<0):continue
            X,Z=x-dz/n*off,z+dx/n*off
            if np.hypot(*(allp-[X,Z]).T).min()<lo-.5:continue
            mx,mean,rk=flat(X,Z,r)
            if rk>0 or mx>.62 or np.hypot(*(obs-[X,Z]).T).min()<r+3:continue
            if np.hypot(*(T[:,:2]-[X,Z]).T).min()<r+.5:continue
            # seen from the line above
            ux,uz=D[max(0,kk-28)];hy=hz(ux,uz)+2.5;vis=all(hz(ux+(X-ux)*t,uz+(Z-uz)*t)<hy+(hz(X,Z)+1-hy)*t for t in np.linspace(.15,.92,14))
            s=mx+mean*1.5+abs(abs(off)-lo)*.02+(0 if vis else 5)
            if best is None or s<best[0]:best=(s,round(X,1),round(Z,1),float(off),math.atan2(dx,-dz),vis,mx)
    return best
for z in (2330,2250,2120,1960,1840,1620,1460,1300,1080,860,640,420,200,60,-160,-420,-700,-1100,-1600,-2100):print(z,near(z))
