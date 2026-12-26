src=open('art-tools/spots.py').read();exec(src[:src.index('def near(')])
rng=np.random.default_rng(11);keep=json.load(open('data/spots.json'));own=np.array([s[1:3] for s in keep]);out=[];arches=[];flags=[]
S=np.r_[0,np.cumsum(np.hypot(*np.diff(D,axis=0).T))]
for k in range(40,len(D)-30,1):
    if D[k,1]<-1000:break
    x,z=D[k];dx,dz=D[k+3]-D[k-3];n=math.hypot(dx,dz)
    if k%30==0:
        for side in(1,-1):
            best=None
            for _ in range(60):
                off=side*rng.uniform(15,42);X,Z=x-dz/n*off,z+dx/n*off
                if np.hypot(*(allp-[X,Z]).T).min()<13.5 or np.hypot(*(obs-[X,Z]).T).min()<6 or np.hypot(*(T[:,:2]-[X,Z]).T).min()<4.5 or np.hypot(*(own-[X,Z]).T).min()<12:continue
                if out and np.hypot(*(np.array([o[:2] for o in out])-[X,Z]).T).min()<24:continue
                mx,mean,rk=flat(X,Z,4)
                if mx>1.3 or rk>120:continue
                s=mx+abs(off)*.015
                if best is None or s<best[0]:best=(s,round(X,1),round(Z,1))
            if best:out.append([best[1],best[2],int(rng.integers(5)),round(float(rng.uniform(0,6.28)),2),round(float(rng.uniform(.7,1.35)),2)])
    if len(arches)<5 and (not arches or S[k]-arches[-1][4]>420) and S[k]>230:
        c=[(x-dz/n*o,z+dx/n*o) for o in(-9.2,9.2)];hs=[hz(*p) for p in c];h=hz(x,z)
        turn=abs((math.atan2(*(D[k+16]-D[k]))-math.atan2(*(D[k]-D[k-16]))+math.pi)%(2*math.pi)-math.pi)
        if max(abs(v-h) for v in hs)<2.4 and all(np.hypot(*(obs-p).T).min()>4.5 and np.hypot(*(T[:,:2]-p).T).min()>3 for p in c) and np.hypot(*(obs-[x,z]).T).min()>8 and np.hypot(*(own-[x,z]).T).min()>16 and turn<.35 and not any(flat(*p,2)[2]>60 for p in c):
            arches.append([round(x,1),round(z,1),round(math.atan2(dx,-dz),3),1.0,S[k]])
out=[o for o in out if all(math.dist(o[:2],a[:2])>17 for a in arches)]
R0=[[round(float(D[i,0]),1),round(float(D[i,1]),1)] for i in range(0,len(D),7)]
json.dump(dict(ice=out,arch=[a[:4] for a in arches],route=R0),open('data/ice.json','w'),separators=(',',':'));print(len(out),arches,len(R0),R0[:2],R0[-1])
