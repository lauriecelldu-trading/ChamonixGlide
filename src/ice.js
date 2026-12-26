// ---- glaciers beside the run, arches over it, and the odd costume party on skis ----
var iceData=__ICE__,partyData=__PARTY__;
function iceMake({light:n,terrain:T}){
  let g=new Un,lin=h=>skiLin(h),mix=(a,b,t)=>a.map((x,i)=>x+(b[i]-x)*t),deep=lin(0x0b63b8),mid=lin(0x21b6e6),pale=lin(0xaeeeff),white=lin(0xf6fbff),
  shell=()=>({P:[],C:[],tri(a,b,c,ka,kb,kc){this.P.push(...a,...b,...c);this.C.push(...ka,...(kb||ka),...(kc||ka))},geo(lv=0,amp=.1){let P=this.P,C=this.C;
    // broken, then thawed and frozen again: finer facets, dented, with rounded edges and pale streaks
    let nz=(x,y,z)=>Math.sin(x*1.9+z*1.3+Math.sin(y*1.1)*1.7)*.5+Math.sin(x*4.7-y*3.1+z*2.3)*.3+Math.sin(z*8.3+y*6.1-x*5.2)*.2;
    for(let k=0;k<lv;k++){let N=[],D=[];for(let i=0;i<P.length;i+=9){let v=[0,3,6].map(j=>P.slice(i+j,i+j+3)),c=[0,3,6].map(j=>C.slice(i+j,i+j+3)),m=(a,b)=>a.map((q,j)=>(q+b[j])/2),e=[m(v[0],v[1]),m(v[1],v[2]),m(v[2],v[0])],f=[m(c[0],c[1]),m(c[1],c[2]),m(c[2],c[0])];for(let[a,b,d,p,q,r]of[[v[0],e[0],e[2],c[0],f[0],f[2]],[e[0],v[1],e[1],f[0],c[1],f[1]],[e[2],e[1],v[2],f[2],f[1],c[2]],[e[0],e[1],e[2],f[0],f[1],f[2]]]){N.push(...a,...b,...d);D.push(...p,...q,...r)}}
      let a=amp/(k+1)**1.3,s=1+k*1.4;for(let i=0;i<N.length;i+=3){let[x,y,z]=[N[i]*s,N[i+1]*s,N[i+2]*s];N[i]+=a*nz(y+3,x,z);N[i+1]+=a*.6*nz(z,x+7,y);N[i+2]+=a*nz(x,z+5,y)}P=N;C=D}
    if(lv)for(let i=0;i<P.length;i+=3){let q=nz(P[i]*1.4,P[i+1]*.5,P[i+2]*1.4),w=q>.25?(q-.25)*.9:0,d=q<-.2?1+(q+.2)*.6:1;for(let j=0;j<3;j++)C[i+j]=C[i+j]*d*(1-w)+[.62,.93,1.05][j]*w}
    let q=new Mn;q.setAttribute("position",new Bn(P,3));q.setAttribute("color",new Bn(C,3));q.computeVertexNormals();
    if(lv){let n=q.attributes.normal.array,S=new Map,key=i=>Math.round(P[i]*200)+","+Math.round(P[i+1]*200)+","+Math.round(P[i+2]*200);for(let i=0;i<P.length;i+=3){let k=key(i),a=S.get(k);a||S.set(k,a=[0,0,0]);a[0]+=n[i];a[1]+=n[i+1];a[2]+=n[i+2]}for(let i=0;i<P.length;i+=3){let a=S.get(key(i)),l=Math.hypot(...a)||1,x=n[i]*.3+a[0]/l*.7,y=n[i+1]*.3+a[1]/l*.7,z=n[i+2]*.3+a[2]/l*.7;l=Math.hypot(x,y,z)||1;n[i]=x/l;n[i+1]=y/l;n[i+2]=z/l}}
    return q}}),
  // one broken tower of ice: faceted sides, blue where it is thick, snow on its head
  tower=(s,rnd,cx,cz,R,H,lean,turn)=>{let m=7+Math.floor(rnd()*3),rows=6,ring=[],ph=rnd()*6.28,j=[...Array(m)].map(()=>.72+.5*rnd());
    for(let r=0;r<=rows;r++){let t=r/rows,row=[];for(let i=0;i<m;i++){let a=ph+i/m*6.2832+(rnd()-.5)*.35/m*6,w=R*j[i]*(1-.42*t*t)*(.90+.2*rnd());row.push([cx+Math.cos(a)*w+Math.cos(turn)*lean*t*t*H,-2.4+(H+2.4)*t+(r===rows?(rnd()-.5)*R*.8:(rnd()-.5)*H*.05),cz+Math.sin(a)*w+Math.sin(turn)*lean*t*t*H])}ring.push(row)}
    for(let r=0;r<rows;r++)for(let i=0;i<m;i++){let a=ring[r][i],b=ring[r][(i+1)%m],c=ring[r+1][(i+1)%m],d=ring[r+1][i],t=r/rows,f=()=>mix(mix(deep,mid,Math.min(1,t*1.5+rnd()*.35)),pale,Math.max(0,t*1.1-.35+rnd()*.35)),k=f(),q=f();if(rnd()<.5){s.tri(a,d,c,k);s.tri(a,c,b,q)}else{s.tri(a,d,b,k);s.tri(b,d,c,q)}}
    let top=ring[rows],o=top.reduce((u,p)=>[u[0]+p[0]/m,u[1]+p[1]/m,u[2]+p[2]/m],[0,0,0]),lift=R*.30;
    let hat=top.map(p=>[o[0]+(p[0]-o[0])*1.10,p[1]+.10,o[2]+(p[2]-o[2])*1.10]),in1=top.map(p=>[o[0]+(p[0]-o[0])*.62,p[1]*.4+o[1]*.6+lift,o[2]+(p[2]-o[2])*.62]);
    for(let i=0;i<m;i++){let e=(i+1)%m;s.tri(top[i],hat[i],hat[e],pale);s.tri(top[i],hat[e],top[e],pale);s.tri(hat[i],in1[i],in1[e],white);s.tri(hat[i],in1[e],hat[e],white);s.tri(in1[i],[o[0],o[1]+lift*1.25,o[2]],in1[e],white)}},
  cluster=k=>{let rnd=lo(900+k*17),s=shell(),N=5+Math.floor(rnd()*4),turn=rnd()*6.28;for(let i=0;i<N;i++){let a=rnd()*6.28,d=i?1.4+rnd()*3.4:0,big=i?1:1.35;tower(s,rnd,Math.cos(a)*d*1.35,Math.sin(a)*d*.8,(1.0+rnd()*1.1)*big,(2.6+rnd()*5.2)*big*(1-.08*d),(rnd()-.2)*.16,turn)}return s.geo(1,.34)},
  // an arch you can ski through: 18 m across and 8 high
  arch=k=>{let rnd=lo(400+k*31),s=shell(),n=15,m=7,ring=[];for(let r=0;r<=n;r++){let t=r/n*Math.PI,th=1.25+.75*Math.pow(Math.abs(Math.cos(t)),2),c=[Math.cos(t)*9.4,Math.sin(t)*7.6-(1-Math.sin(t))*3.0,(rnd()-.5)*.5],row=[];for(let i=0;i<m;i++){let a=i/m*6.2832,w=th*(.82+.36*rnd()),u=Math.cos(a)*w,v=Math.sin(a)*w*1.25;row.push([c[0]+Math.cos(t)*u,c[1]+Math.sin(t)*u,c[2]+v])}ring.push(row)}
    for(let r=0;r<n;r++)for(let i=0;i<m;i++){let a=ring[r][i],b=ring[r][(i+1)%m],c=ring[r+1][(i+1)%m],d=ring[r+1][i],up=(Math.cos((i+.5)/m*6.2832)*Math.sin((r+.5)/n*Math.PI)),f=()=>up>.55?white:mix(mix(deep,mid,.35+rnd()*.65),pale,rnd()*.45+.2*Math.max(0,up)),k1=f(),k2=f();s.tri(a,b,c,k1);s.tri(a,c,d,k2)}
    for(let i=0;i<13;i++){let t=(.16+.68*rnd())*Math.PI,x=Math.cos(t)*8.2,y=Math.sin(t)*6.4-(1-Math.sin(t))*3.0,z=(rnd()-.5)*1.6,l=.5+rnd()*1.3,w=.09+.08*rnd();for(let q=0;q<4;q++){let a=q/4*6.2832,b=(q+1)/4*6.2832;s.tri([x+Math.cos(a)*w,y+.5,z+Math.sin(a)*w],[x+Math.cos(b)*w,y+.5,z+Math.sin(b)*w],[x,y-l,z],pale)}}return s.geo(2,.42)},
  mat=n.material({vertexColors:!0,gloss:.85,side:Fn}),cloth=n.material({vertexColors:!0,gloss:.35,side:Fn});mat.name="glacier";cloth.name="party";
  let kinds=[0,1,2,3,4].map(cluster),items=[],solid=[],due=0,add=(q,m,x,z,ry,sc,sit)=>{let o=new sn(q,m);o.layers.enable(1);o.rotation.y=ry;o.scale.setScalar(sc);o.at=[x,z];o.sit=sit;o.position.set(x,0,z);o.visible=!1;o.matrixAutoUpdate=!1;g.add(o);items.push(o);return o};
  for(let[x,z,k,r,s]of iceData.ice){add(kinds[k],mat,x,z,r,s,o=>{let a=2.2*s;o.position.y=Math.min(T.height(x,z),T.height(x+a,z),T.height(x-a,z),T.height(x,z+a),T.height(x,z-a))+.25*a*.6});solid.push([x,z,3.0*s])}
  iceData.arch.forEach(([x,z,h],k)=>{let c=Math.cos(h),s=Math.sin(h),e=[[x+c*9.4,z+s*9.4],[x-c*9.4,z-s*9.4]];add(arch(k),mat,x,z,-h,1,o=>{o.position.y=T.height(x,z);o.rotation.set(0,-h,0)});for(let p of e)solid.push([...p,1.9])});
  // bright pennants down both sides, now and then
  let R=iceData.route,L=[0];for(let i=1;i<R.length;i++)L.push(L[i-1]+Math.hypot(R[i][0]-R[i-1][0],R[i][1]-R[i-1][1]));let all=L[L.length-1],
  on=(s,o)=>{s=ae(s,0,all-1);let a=0,b=L.length-1;while(b-a>1){let m=a+b>>1;L[m]<=s?a=m:b=m}let t=(s-L[a])/(L[b]-L[a]||1);o.x=le(R[a][0],R[b][0],t);o.z=le(R[a][1],R[b][1],t);let p=R[Math.max(0,a-1)],q=R[Math.min(R.length-1,b+1)];o.h=Math.atan2(q[0]-p[0],p[1]-q[1]);return o},
  pen=(h,w)=>{let s=shell(),k=lin(h),r=lin(w),p=lin(0xf7f6f0);for(let i=0;i<6;i++){let a=i/6*6.2832,b=(i+1)/6*6.2832,v=(q,y)=>[Math.cos(q)*.035,y,Math.sin(q)*.035];s.tri(v(a,-.6),v(b,2.5),v(b,-.6),p);s.tri(v(a,-.6),v(a,2.5),v(b,2.5),p)}for(let i=0;i<5;i++){let t=i/5,u=(i+1)/5,y=q=>.10*Math.sin(q*5),A=[t*1.05,2.45-t*.34,y(t)],B=[u*1.05,2.45-u*.34,y(u)],C=[u*1.05,1.77+u*.34,y(u)],D=[t*1.05,1.77+t*.34,y(t)],c=i%2?r:k;s.tri(A,B,C,c);s.tri(A,C,D,c)}return s.geo()},
  pens=[pen(0xff2f6d,0xffd23f),pen(0xffd23f,0x19b7c4),pen(0x19c2d1,0xff7a1a),pen(0x8a4bff,0xffffff)],o={x:0,z:0,h:0};
  for(let s=150,i=0;s<all-300;s+=i%4===3?210:26,i++)for(let e of[-1,1]){on(s,o);let x=o.x+Math.cos(o.h)*7.5*e,z=o.z+Math.sin(o.h)*7.5*e,m=add(pens[i%4],cloth,x,z,-o.h+(e>0?0:Math.PI),1.15,q=>{q.position.y=T.height(x,z)});m.near=260}
  // the costume party: each keeps to the line, makes easy turns, and comes round again further on
  let dec=(s,A)=>{let b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new A(u.buffer)},
  geo=d=>{let p=dec(d.p,Int16Array),c=dec(d.c,Uint8Array),P=new Float32Array(p.length),C=new Float32Array(c.length);for(let i=0;i<p.length;i++){P[i]=p[i]/8e3;C[i]=(c[i]/255)**2.2}let q=new Mn;q.setAttribute("position",new Bn(P,3));q.setAttribute("color",new Bn(C,3));q.setIndex(new an(dec(d.i,Uint16Array),1));q.computeVertexNormals();return q},
  names=["rex","yeti","penguin","flamingo"],skis=skiMake(n).skis[0],rnd=lo(5),who=names.map((k,i)=>{let m=new Un,b=new sn(geo(partyData[k]),cloth);b.layers.enable(1);m.add(b);for(let e of[-1,1]){let s=new sn(skis.geometry,skis.material);s.layers.enable(1);s.position.set(.05,.0,.17*e);m.add(s)}m.visible=!1;m.userData.alive=1;m.rotation.order="YXZ";b.position.y=.04;g.add(m);return{k,m,b,s:0,on:!1,t:rnd()*9,wait:2+i*6,lat:0,phase:rnd()*6,v:9,said:0,off:0,jump:0,vy:0,grow:0,y:0}}),here=0,seen=!1,
  find=p=>{let lo2=0,hi=R.length-1,best=1e9,k=0;if(seen){let c=Math.floor(here/all*R.length);lo2=Math.max(0,c-25);hi=Math.min(R.length-1,c+25)}for(let i=lo2;i<=hi;i++){let d=Math.hypot(R[i][0]-p.x,R[i][1]-p.z);if(d<best){best=d;k=i}}if(best>60&&seen){seen=!1;return find(p)}here=L[k];seen=!0;return best};
  return{group:g,who,solid,items,here:()=>here,update(dt,cam,ride){let p=ride.pos;dt=Math.min(dt,.05);
    if((due-=dt)<0){due=.5;for(let m of items){let far=Math.hypot(cam.position.x-m.at[0],cam.position.z-m.at[1]);m.visible=far<(m.near||500);if(far<700){m.sit(m);m.updateMatrix();m.matrixWorld.copy(m.matrix)}}}
    let away=find(p),turnNo=0;
    for(let w of who){w.t+=dt;
      if(!w.on){w.m.visible=!1;w.wait-=dt*(ride.speed>2?1:0);if(w.wait<0&&away<45&&!ride.seat&&here<all-420&&who.every(o=>!o.on||Math.abs(o.s-here)<60||o.s-here>0)){let back=ride.speed<7&&rnd()<.6;w.s=here+(back?-32:Math.max(75,ride.speed*6)+rnd()*45);if(w.s>5){w.on=!0;w.v=back?15:7.5+2.5*rnd();w.lat=(rnd()<.5?-1:1)*(2.2+1.6*rnd());w.phase=rnd()*6;w.grow=0;w.said=0;w.off=0}}if(!w.on)continue}
      let gap=w.s-here,want=gap>110?6.5:gap<-6?w.v:Math.max(w.v,Math.min(ride.speed*.72,15));w.vs=le(w.vs||want,want,lt(.8,dt));w.s+=w.vs*dt;w.phase+=dt*1.25;
      if(gap<-48||gap>330||w.s>all-60||away>90){w.on=!1;w.wait=7+rnd()*13;continue}
      on(w.s,o);let sw=Math.sin(w.phase),x=o.x+Math.cos(o.h)*(w.lat+2.4*sw+w.off),z=o.z+Math.sin(o.h)*(w.lat+2.4*sw+w.off),dx=x-p.x,dz=z-p.z,d=Math.hypot(dx,dz);
      // room for the player: they always step aside
      let push=X(5.5,1.5,d)*Math.sign(dx*Math.cos(o.h)+dz*Math.sin(o.h)||1);w.off=ae(w.off+push*7*dt-w.off*.25*dt,-6,6);
      if(d<16&&!w.said){w.said=1;w.vy=3.6;ride.events.push(w.k==="rex"||w.k==="yeti"?{type:"growl",power:X(26,6,d)}:{type:"bells",power:X(34,8,d)})}
      let y=T.height(x,z);if(w.vy||w.jump>0){w.vy-=9.8*dt;w.jump+=w.vy*dt;if(w.jump<=0){w.jump=0;w.vy=0}}
      let h=o.h+Math.atan2(2.4*Math.cos(w.phase)*1.25,Math.max(3,w.vs)),sx=Math.sin(h),cz=-Math.cos(h),pitch=Math.atan2(T.height(x+sx*.9,z+cz*.9)-T.height(x-sx*.9,z-cz*.9),1.8),roll=.30*sw*Math.min(1,w.vs/8);
      w.grow=Math.min(1,w.grow+dt*2);w.m.visible=!0;w.y=w.jump>0?Math.max(y,w.y-w.vs*.4*dt):y;w.m.position.set(x,y+w.jump+.13,z);w.m.rotation.set(0,Math.PI/2-h,0);w.m.rotation.set(-roll,Math.PI/2-h,pitch);
      let wob=Math.sin(w.t*7),sc=w.k==="penguin"?.88:w.k==="rex"?1.14:1;w.b.rotation.set(.05*wob+.10*sw,.12*Math.sin(w.t*2.2),-.10-.05*Math.sin(w.t*3.5));w.b.scale.set(1+.02*wob,1-.03*wob,1+.02*wob);w.m.scale.setScalar(sc*(.05+.95*w.grow))}
    if(!(ride.down>0)&&!ride.seat)for(let[x,z,r]of solid){let dx=p.x-x,dz=p.z-z;if(Math.abs(dx)>9||Math.abs(dz)>9)continue;let d=Math.hypot(dx,dz)||1,q=r+.35;if(d<q&&p.y<T.height(x,z)+7){dx/=d;dz/=d;p.x=x+dx*q;p.z=z+dz*q;let v=ride.vel.x*dx+ride.vel.z*dz;if(v<0){ride.vel.x-=v*dx*1.2;ride.vel.z-=v*dz*1.2;v<-2&&ride.events.push({type:"brush",power:Math.min(6,-v),o:{kind:"rock",x,z,r}})}}}}}}
