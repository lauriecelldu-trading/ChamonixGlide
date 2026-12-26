// ---- cameos beside the run: polar bears, igloos ----
var bearData=__BEARS__;
function alpineMake({light:n,terrain:T,scene:S}){
  let g=new Un,dec=(s,A)=>{let b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new A(u.buffer)},
  geo=d=>{let p=dec(d.p,Int16Array),c=dec(d.c,Uint8Array),P=new Float32Array(p.length),C=new Float32Array(c.length);for(let i=0;i<p.length;i++){P[i]=p[i]/8e3;C[i]=(c[i]/255)**2.2}let q=new Mn;q.setAttribute("position",new Bn(P,3));q.setAttribute("color",new Bn(C,3));q.setIndex(new an(dec(d.i,Uint16Array),1));q.computeVertexNormals();return q},
  fur=n.material({vertexColors:!0,gloss:.12}),snow=n.material({vertexColors:!0,gloss:.2,side:Fn});fur.name="polar bear";snow.name="igloo";
  let G={stand:geo(bearData.stand),sit:geo(bearData.sit),head:geo(bearData.head)},rnd=lo(77),mesh=(q,m)=>{let s=new sn(q,m);s.layers.enable(1);return s},
  bears=[],solid=[],homes=[],due=0;
  function bear(x,z,face,pose="stand",size=1){let o=new Un,b=mesh(G[pose],fur),h=mesh(G.head,fur),s=1.12*size;o.sit=()=>{o.position.y=T.height(x,z)-.05*size;if(pose==="stand"){let f=a=>T.height(x+Math.sin(face)*a,z-Math.cos(face)*a);o.rotation.z=Math.atan2(f(.8)-f(-.8),1.6)}};o.at=[x,z];homes.push(o);
    o.position.set(x,0,z);o.scale.setScalar(s);o.rotation.set(0,Math.PI/2-face,0);
    o.rotation.order="YXZ";o.sit();
    pose==="stand"?h.position.set(1.18,1.24,0):h.position.set(.62,1.66,0);size<.8&&h.scale.setScalar(1.22);
    o.add(b,h);o.userData.alive=1;g.add(o);bears.push({o,b,h,x,z,face,pose,size,t:rnd()*9,look:0,nod:0,rest:pose==="sit"?-.05:-.12,said:0});solid.push([x,z,1.05*size]);return o}
  function dome(){let P=[],N=[],C=[],I=[],v=(p,c)=>(P.push(...p),C.push(...c),P.length/3-1),quad=(a,b,c,d,k)=>{let i=v(a,k);v(b,k);v(c,k);v(d,k);I.push(i,i+1,i+2,i,i+2,i+3)},
    R=1.95,H=1.75,pt=(th,ph,r)=>[Math.cos(th)*Math.cos(ph)*(R+r),Math.sin(ph)*(H+r),Math.sin(th)*Math.cos(ph)*(R+r)],
    block=(f,u0,u1,v0,v1,c,d=.10)=>{let e=.10*(u1-u0),w=.10*(v1-v0),s=.02,a=f(u0+e*.2,v0+w*.2,s-.06),b=f(u1-e*.2,v0+w*.2,s-.06),q=f(u1-e*.2,v1-w*.2,s-.06),r=f(u0+e*.2,v1-w*.2,s-.06),A=f(u0+e,v0+w,d),B=f(u1-e,v0+w,d),Q=f(u1-e,v1-w,d),K=f(u0+e,v1-w,d),k=c.map(x=>x*.86);quad(A,K,Q,B,c);quad(a,A,B,b,k);quad(b,B,Q,q,k);quad(q,Q,K,r,k);quad(r,K,A,a,k)},
    joint=[.50,.62,.76],white=()=>{let k=.86+.10*rnd();return[k*.97,k*.99,k]},rows=7;
    for(let i=0;i<rows;i++){let a=i/rows*1.45,b=(i+1)/rows*1.45,m=Math.max(5,Math.round(15*Math.cos((a+b)/2))),o=(i%2)*.5;for(let j=0;j<m;j++){let u0=(j+o)/m*6.2832,u1=(j+1+o)/m*6.2832,md=Math.atan2(Math.sin((u0+u1)/2),Math.cos((u0+u1)/2));if(Math.abs(md)<.42&&i<3)continue;block((u,w,r)=>pt(u,w,r),u0,u1,a,b,white())}}
    for(let i=0;i<10;i++)for(let j=0;j<28;j++){let f=(a,b)=>pt(a/28*6.2832,b/10*1.5708,.0);quad(f(j,i),f(j,i+1),f(j+1,i+1),f(j+1,i),joint)}
    // a foot of packed snow, so that it stands on a slope
    for(let j=0;j<28;j++){let e=(u,y,r)=>[Math.cos(u)*(R+r),y,Math.sin(u)*(R+r)],u=j/28*6.2832,w=(j+1)/28*6.2832,k=[.86,.89,.93];quad(e(u,-1.5,.55),e(u,.12,.09),e(w,.12,.09),e(w,-1.5,.55),k)}
    // the way in: a low vault of blocks, and lamplight inside
    let W=.62,tun=(u,x,r)=>[x,Math.sin(u)*(.95+r)-.02,Math.cos(u)*(W+r)];
    for(let i=0;i<3;i++)for(let j=0;j<7;j++)block((u,w,r)=>tun(u,w,r),j/7*Math.PI,(j+1)/7*Math.PI,1.55+i*.42,1.55+(i+1)*.42,white(),.12);
    for(let j=0;j<14;j++){let a=j/14*Math.PI,b=(j+1)/14*Math.PI;quad(tun(a,1.4,0),tun(b,1.4,0),tun(b,2.8,0),tun(a,2.8,0),joint);let p=tun(a,2.81,.10),q=tun(b,2.81,.10);quad(tun(a,2.81,-.04),tun(b,2.81,-.04),q,p,[.9,.92,.95]);
      let i0=v([1.75,.02,0],[5.2,2.5,.75]);v(tun(a,1.75,-.03),[1.9,.75,.2]);v(tun(b,1.75,-.03),[1.9,.75,.2]);I.push(i0,i0+1,i0+2)}
    let q=new Mn;q.setAttribute("position",new Bn(P,3));q.setAttribute("color",new Bn(C,3));q.setIndex(I);q.computeVertexNormals();return q}
  let D=dome();
  function igloo(x,z,face,s=1){let m=mesh(D,snow);m.sit=()=>{let y=T.height(x,z);m.position.y=y+(s>1.2?.16:Math.min(.7,Math.max(0,T.height(x+Math.sin(face)*2.7*s,z-Math.cos(face)*2.7*s)-y))-.03)};m.position.set(x,0,z);m.sit();m.at=[x,z];homes.push(m);m.rotation.y=Math.PI/2-face;m.scale.setScalar(s);g.add(m);solid.push([x,z,2.1*s]);return m}
  for(let[k,...a]of alpineSpots)k==="igloo"?igloo(...a):bear(...a);
  for(let c of g.children)c.traverse(o=>{o.frustumCulled=!0});
  return{group:g,bears,update(dt,cam,ride){let p=ride.pos;
    // the mountain arrives in pieces: everyone finds the ground again until it is there
    if((due-=dt)<0){due=.5;for(let m of homes){let far=Math.hypot(cam.position.x-m.at[0],cam.position.z-m.at[1]);m.visible=far<700;if(far<900)m.sit()}}
    for(let b of bears){let dx=p.x-b.x,dz=p.z-b.z,d=Math.hypot(dx,dz),far=Math.hypot(cam.position.x-b.x,cam.position.z-b.z);if(far>420)continue;b.t+=dt;
      let to=Dt(Math.atan2(dx,-dz)-b.face),see=d<70&&Math.abs(to)<2.2,w=see?ae(to,-1.15,1.15):.45*Math.sin(b.t*.35);b.look+=(w-b.look)*Math.min(1,dt*2.4);b.nod+=((see?.10:-.10+.12*Math.sin(b.t*.5))-b.nod)*Math.min(1,dt*2);
      b.h.rotation.set(0,-b.look,b.rest+b.nod+.02*Math.sin(b.t*1.3));let br=1+.010*Math.sin(b.t*1.5);b.b.scale.set(1,br,br);
      if(d<26&&b.size>.8&&!b.said&&ride.speed>1){b.said=1;ride.events.push({type:"growl",power:X(26,8,d)})}if(d>90)b.said=0}
    if(!ride.air&&!(ride.down>0)&&!ride.seat)for(let[x,z,r]of solid){let dx=p.x-x,dz=p.z-z,d=Math.hypot(dx,dz)||1,R=r+.35;if(d<R){dx/=d;dz/=d;p.x=x+dx*R;p.z=z+dz*R;let v=ride.vel.x*dx+ride.vel.z*dz;if(v<0){ride.vel.x-=v*dx*1.2;ride.vel.z-=v*dz*1.2;v<-2&&ride.events.push({type:"brush",power:Math.min(6,-v),o:{kind:"rock",x,z,r}})}}}}}}
