// ---- the skier: two skis, two poles and a stance that faces the way she goes ----
var skiGeo=(parts)=>{let P=[],N=[],C=[],I=[];for(let f of parts)f((p,n,c)=>(P.push(...p),N.push(...n),C.push(...c),P.length/3-1),(...i)=>I.push(...i));let g=new Mn;g.setAttribute("position",new Bn(P,3));g.setAttribute("color",new Bn(C,3));g.setIndex(I);g.computeVertexNormals();return g},
skiLin=h=>[16,8,0].map(s=>{let v=(h>>s&255)/255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4}),
skiBox=(x0,x1,y0,y1,z0,z1,h)=>(v,t)=>{let c=skiLin(h),q=(a,b,d,e)=>{let i=[a,b,d,e].map(p=>v(p,[0,1,0],c));t(i[0],i[1],i[2],i[0],i[2],i[3])},p=(x,y,z)=>[x?x1:x0,y?y1:y0,z?z1:z0];q(p(0,1,0),p(0,1,1),p(1,1,1),p(1,1,0));q(p(0,0,0),p(1,0,0),p(1,0,1),p(0,0,1));q(p(0,0,1),p(1,0,1),p(1,1,1),p(0,1,1));q(p(0,0,0),p(0,1,0),p(1,1,0),p(1,0,0));q(p(1,0,0),p(1,1,0),p(1,1,1),p(1,0,1));q(p(0,0,0),p(0,0,1),p(0,1,1),p(0,1,0))},
skiTube=(a,b,r0,r1,h,n=8)=>(v,t)=>{let c=skiLin(h),k=[];for(let e=0;e<2;e++)for(let i=0;i<=n;i++){let w=i/n*Math.PI*2,r=e?r1:r0;k.push(v([Math.cos(w)*r,e?b:a,Math.sin(w)*r],[0,0,0],c))}for(let i=0;i<n;i++){let A=k[i],B=k[i+n+1];t(A,B,A+1,A+1,B,B+1)}},
skiRainbow=[0xe8483f,0xf58a2e,0xffd23f,0x46b45a,0x2f8fd8,0x8a5bd0];
function skiMake(n){
  // One ski: x runs forward, from the middle of the boot.
  let plank=(v,t)=>{let S=[],xs=[];for(let i=0;i<=44;i++)xs.push(-.80+1.76*i/44);
    for(let x of xs){let k=(x+.80)/1.76,tip=Math.max(0,(x-.62)/.34),tail=Math.max(0,(-.68-x)/.12),w=.043+.017*Math.pow(Math.abs(k-.45)/.55,2);w*=Math.sqrt(Math.max(.02,1-Math.pow(Math.max(0,(x-.80)/.165),2)))*(1-.35*tail*tail);
      let y=.17*tip*tip+.02*tail*tail,h=.010+.012*Math.max(0,1-Math.abs(x)/.75),d=Math.abs(x-.02),band=Math.floor((x-.36)/.075),back=Math.floor((-.34-x)/.06),
      c=band>=0&&band<6?skiRainbow[band]:back>=0&&back<6?skiRainbow[back]:x>.80||x<-.69?0x19b7c4:0xf7f6f0;S.push([x,y,h,w,skiLin(c)])}
    let e=skiLin(0x20262e),b=skiLin(0x19b7c4),R=(q,a,z)=>{for(let i=1;i<q.length;i++){let[A,B]=[q[i-1],q[i]];z?t(A[0],B[1],B[0],A[0],A[1],B[1]):t(A[0],B[0],B[1],A[0],B[1],A[1])}};
    let top=[],bot=[],l=[],r=[];S.forEach(([x,y,h,w,c],i)=>{let push=(o)=>{top.push([v([x,y+h,-w],[0,1,0],o),v([x,y+h,w],[0,1,0],o)])};push(c);if(S[i+1]&&S[i+1][4].join()!==c.join())push(S[i+1][4]);
      bot.push([v([x,y,-w],[0,-1,0],b),v([x,y,w],[0,-1,0],b)]);l.push([v([x,y+h,-w],[0,0,-1],e),v([x,y,-w],[0,0,-1],e)]);r.push([v([x,y+h,w],[0,0,1],e),v([x,y,w],[0,0,1],e)])});
    R(top,0,1);R(bot,0,0);R(l,0,0);R(r,0,1)};
  let ski=skiGeo([plank,skiBox(.10,.175,.02,.075,-.034,.034,0x23282f),skiBox(.075,.11,.02,.055,-.040,.040,0xffd23f),skiBox(-.215,-.12,.02,.10,-.036,.036,0x23282f),skiBox(-.235,-.20,.02,.075,-.028,.028,0x19b7c4),skiBox(-.12,.10,.018,.034,-.036,.036,0x2b3138)]),
  pole=skiGeo([skiTube(.075,-.055,.016,.0145,0x20242b,10),skiTube(.09,.075,.012,.018,0x20242b,10),skiTube(-.055,-.40,.0085,.008,0x19b7c4),skiTube(-.40,-.94,.008,.0062,0xf7f6f0),skiTube(-.94,-1.03,.0062,.0035,0x9aa2ab),skiTube(-.945,-.955,.010,.045,0xffd23f,12),skiTube(-.955,-.962,.045,.010,0xffd23f,12)]);
  let m=n.material({vertexColors:!0,gloss:.45,side:Fn}),g=new Un,mk=q=>{let s=new sn(q,m);s.frustumCulled=!1;s.layers.enable(1);g.add(s);return s};m.name="skis";
  return{group:g,skis:[mk(ski),mk(ski)],poles:[mk(pole),mk(pole)]}}
function skiStance(rig){
  let V=()=>new Me,k=ga(),R=new Xt().setFromAxisAngle(new Me(0,1,0),Math.PI/2),Z=new Me(0,0,1),Y=new Me(0,1,0),f=V(),up=V(),r=V(),s=V(),L=V(),U=V(),a=V(),b=V(),c=V(),q=new Xt,q2=new Xt,mx=new Yt,w=1,c1=0,g1=1,yaw=0,sk=0,tw=0,turn=0,plant=[0,0],was=0,
  toes=["L","R"].map(e=>{let d=rig.rest[rig.B["toe"+e]].clone().sub(rig.rest[rig.B["foot"+e]]);return new Xt().setFromAxisAngle(Y,Math.atan2(d.z,d.x))}),
  off=[V(),V()],dir=[V().set(0,-1,0),V().set(0,-1,0)],Ef=["L","R"].map(e=>rig.rest[rig.B["foot"+e]]),sh=["L","R"].map(e=>rig.rest[rig.B["upper"+e]].clone().sub(rig.rest[0])),
  basis=(x,y,o)=>{b.copy(y).addScaledVector(x,-y.dot(x)).normalize();c.crossVectors(x,b);return o.setFromRotationMatrix(mx.makeBasis(x,b,c))};
  k.feet=[V(),V()];k.footQ=[new Xt,new Xt];let out={k,skiQ:[new Xt,new Xt],w:1,dir,update(l,ride,dt,first,terrain){
    pc(k,l);let ease=n=>first?1:lt(n,dt),down=ride.down>0||!!ride.seat;w=first?(down?0:1):ae(w+(down?-1:1)*dt/.28);let W=w*w*(3-2*w);
    f.set(0,0,-1).applyQuaternion(l.boardQ);up.set(0,1,0).applyQuaternion(l.boardQ);r.crossVectors(f,up);
    let air=ride.air?1:0;g1+=((1-air)-g1)*ease(9);
    s.copy(r).addScaledVector(ride.n,-r.dot(ride.n)*g1);s.addScaledVector(f,-s.dot(f)).normalize();
    q.copy(l.boardQ).multiply(R);
    let edge=ae(ride.roll||0,-1.2,1.2)*g1;
    L.subVectors(l.hips,l.board);let H=L.length()||1;L.divideScalar(H);
    let cr=ae((.90-H)/.42);c1+=(cr-c1)*ease(10);tw+=(((ride.crouch||0)*(ride.speed>5?1:.3)*(1-air*.4))-tw)*ease(7);
    // Which way is up for the body: its own lean in the air, mostly the world's on the snow.
    U.copy(L).lerp(Y,.42*g1).normalize();
    let vh=Math.hypot(ride.vel.x,ride.vel.z),an=0;if(vh>1.5&&!air){a.copy(ride.vel);an=Math.atan2(a.dot(r),a.dot(f));if(Math.abs(an)>Math.PI/2)an-=Math.sign(an)*Math.PI}
    yaw+=(-ae(an,-1.2,1.2)*.62-yaw)*ease(8);turn+=((ride.steer||0)-turn)*ease(6);
    let slow=X(4.5,2.2,ride.speed)*X(.25,.9,ride.speed)*(1-air)*(1-X(0,.4,ride.brake||0));sk+=slow*dt*5.6;let sw=Math.sin(sk)*slow;
    let bare=ride.bare?1:0;
    // hips a little behind the boots, lower when tucked
    k.board.copy(l.board);k.boardQ.copy(l.boardQ).slerp(q,W);
    a.copy(l.board).addScaledVector(L,H*(1-.10*tw)).addScaledVector(f,-.035-.12*c1-.05*tw+.05*bare).addScaledVector(s,.05*sw);
    k.hips.copy(l.hips).lerp(a,W);
    let pitch=(p,y,o)=>{basis(f,U,o);o.multiply(q2.setFromAxisAngle(Y,y)).multiply(q2.setFromAxisAngle(Z,-p));return o},Q=out.tmp;
    pitch(.10+.42*c1+.22*tw-.10*bare,yaw*.55,Q);k.hipsQ.copy(l.hipsQ).slerp(Q,W);
    pitch(.24+.62*c1+.62*tw-.20*bare,yaw+.10*sw,Q);k.chestQ.copy(l.chestQ).slerp(Q,W);
    let st=ride.steer||0,sg=Math.abs(st)>.35?Math.sign(st):0;if(sg&&sg!==was&&!air&&ride.speed>4)plant[sg>0?1:0]=1;if(sg)was=sg;
    for(let i=0;i<2;i++){let e=i?1:-1;plant[i]=Math.max(0,plant[i]-dt*2.6);let pl=Math.sin(Math.PI*plant[i]);
      // hands, from the shoulder, in the chest's own frame: forward, up, out
      a.set(.31,-.27,.15);b.set(.40,-.02,-.10);a.lerp(b,tw);b.set(.10,-.10,.40);a.lerp(b,(1-g1)*(1-tw*.6));b.set(.10,-.43,.16);a.lerp(b,bare);
      a.x+=.10*pl+.13*sw*e;a.y+=-.05*pl-.10*e*edge*(1-tw);a.z+=.05*Math.abs(edge);
      if(ride.grab>.05&&i===1)a.lerp(b.set(.12,-.52,.12),ae(ride.grab));
      a.z*=e;off[i].lerp(a,ease(9));
      a.copy(sh[i]).add(off[i]).applyQuaternion(k.chestQ).add(k.hips);k.hand[i].copy(l.hand[i]).lerp(a,W);
      a.set(-.45,-.75,.75*e).applyQuaternion(k.chestQ);k.elbow[i].copy(l.elbow[i]).lerp(a,W);
      a.copy(f).addScaledVector(up,.15).addScaledVector(s,.06*e);k.knee[i].copy(l.knee[i]).lerp(a,W);
      k.palm[i].slerp(q2.identity(),W);k.turn[i]*=1-W;k.held[i]*=1-W;k.free[i]*=1-W;k.limp[i]*=1-W;k.drift[i]=0;k.quick[i]*=1-W;
      // boots side by side, the inside one a little ahead in a turn
      a.copy(l.board).addScaledVector(s,(.115+.03*c1)*e).addScaledVector(up,.14).addScaledVector(f,-.06-.07*edge*e*(1-air)+.10*sw*e);
      b.copy(Ef[i]).applyQuaternion(l.boardQ).add(l.board);k.feet[i].copy(b).lerp(a,W);
      out.skiQ[i].copy(k.boardQ).multiply(q2.identity().slerp(toes[i],1-W).invert());
      if(slow>.01)out.skiQ[i].multiply(q2.setFromAxisAngle(Y,-e*.16*slow*W));
      k.footQ[i].copy(out.skiQ[i]).multiply(toes[i]);
      // the pole trails behind the hand, and never goes into the snow
      a.copy(Y).multiplyScalar(-(.86-.72*tw-.12*(1-g1)+.14*bare)).addScaledVector(f,-.52-.45*tw+.30*pl+.40*bare).addScaledVector(s,e*(.10+.12*(1-g1)));a.normalize();dir[i].lerp(a,ease(11)).normalize()}
    out.w=W;return k},tmp:new Xt};return out}
function skiPlace(kit,st,rig,ride,terrain){let k=st.k,a=skiPlace.a??=new Me,b=skiPlace.b??=new Me,Y=skiPlace.y??=new Me(0,1,0);
  for(let i=0;i<2;i++){let m=kit.skis[i];m.quaternion.copy(st.skiQ[i]);a.set(.06,-.137,0).applyQuaternion(st.skiQ[i]);m.position.copy(k.feet[i]).add(a);
    let p=kit.poles[i],e="LR"[i];a.copy(rig.rel[rig.B["middle0"+e]]).multiplyScalar(.95).applyQuaternion(rig.Q[rig.B["hand"+e]]).add(rig.P[rig.B["hand"+e]]);
    b.copy(st.dir[i]);for(let j=0;j<4;j++){let x=ride.pos.x+a.x+b.x*1.02,z=ride.pos.z+a.z+b.z*1.02,g=terrain.height(x,z)+(ride.deep||0)*.6-(ride.pos.y+a.y+b.y*1.02);if(g<=.015)break;b.y+=g/1.02;b.normalize()}
    p.position.copy(a);p.quaternion.setFromUnitVectors(Y,b.negate())}}
