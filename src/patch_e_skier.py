# ---------- reading the player as a skier ----------
rep('function ez(){let n={seen:!1','''var skiBody={at:-9,lean:0,turn:0,arms:[[0,-.5,.1],[0,-.5,.1]],sure:[0,0]};
// What standing straight looks like for this player and this camera: the middle of the last half minute.
function skiRest(near=.3){let b=[],c=null,due=-9,held=0,sum=0;return{clear(){b.length=0;c=null;due=-9;held=0},read(v,t,dt,calm){if(c===null)c=ae(v,-.5,.5);
  // A turn is not a new way of standing, however long it is held: only what is close to straight counts, or what nobody could mean as a turn.
  let off=Math.abs(v-c)>near;held=off?held+dt:Math.max(0,held-3*dt);if(t-due>.2&&(calm||b.length<12||!off||held>16)){due=t;b.push(v);b.length>150&&b.shift();held>16&&b.length>60&&b.splice(0,b.length-60)}
  let s=[...b].sort((x,y)=>x-y),m=s[s.length>>1],n=b.length;c+=(m-c)*lt(calm?4:n<20?2.5:.35,dt);return v-c}}}
function ez(){let kR=[skiRest(.35),skiRest(.35)],kY=skiRest(.24),kT=0,kL=0;let n={seen:!1''')
# one stance only: facing down the hill, however far the body turns
rep('He=X(.3,.6,Math.abs(xt)),de=xt*n.foot<-.4?de+Je:0,','He=0,de=0,')
rep('n.foot=Math.sin(at)>.25?-1:Math.sin(at)<-.25?1:n.foot,mt=1.9','n.foot=1,mt=1.9')
rep('n.waiting&&(qe=At),It&&(ot=[],st=$e=null);','''0;{It&&(kR[0].clear(),kR[1].clear(),kY.clear(),kT=kL=0);
  // Two ways to ask for a turn, the ones a skier has: tip over to that side, or turn the chest and hips to it.
  let md=$>.5?1:0,calm=n.waiting&&!n.air,ya=-(je+.45*Dt(Xe-je)),yr=Dt(kY.read(Math.abs(ya)<1.9?ya:ya-Math.sign(ya)*Math.PI,At,Je,calm)),
  lr=kR[md].read(md?kt/.20:.55*so/.34+.45*So/.24,At,Je,calm);
  kT=le(kT,yr,lt(18,Je));kL=le(kL,lr,lt(22,Je));
  let yq=Math.sign(kT)*Math.max(0,Math.abs(kT)-.09)/.40,lq=Math.sign(kL)*Math.max(0,Math.abs(kL)-.05);
  Fo=lq*yq>=0?Math.sign(lq||yq)*(Math.max(Math.abs(lq),Math.abs(yq))+.35*Math.min(Math.abs(lq),Math.abs(yq))):lq+yq*.45;Fo=ae(Fo,-1.3,1.3);
  n.skier=skiBody;skiBody.at=performance.now();skiBody.lean=md?kL*.20:kL*.30;skiBody.turn=ae(kT,-1.4,1.4);
  let fx=Math.sin(je),fz=-Math.cos(je),lx=Math.cos(je),lz=Math.sin(je);
  for(let s=0;s<2;s++){let a=rt[11+s],b=rt[15+s],dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],q=lt(14,Je),o=skiBody.arms[s],t=[dx*fx+dz*fz,-dy,(dx*lx+dz*lz)*(s?-1:1)];for(let i=0;i<3;i++)o[i]=le(o[i],ae(t[i],-.62,.62),q);skiBody.sure[s]=le(skiBody.sure[s],X(.4,.7,e[15+s].v)*(e[15+s].y<1?1:0),lt(6,Je))}}
n.waiting&&(qe=At),It&&(ot=[],st=$e=null);''')
# turning the chest is a turn now, not the wind-up of a snowboard spin; in the air it still spins her
rep('n.spin=n.round?0:hn(Vt,He>.5&&Math.abs(Vt)<.1?0:xn,At,Je);','n.spin=0;')
rep('n.round=Be>0?-1:1:','n.round=0:')
# how far she tips is for speed and turn to say, not for the player's back
rep('e.own=Te&&Ae?Math.abs(Ae.over):-1,','e.own=-1,')
_i=g.index('e.lay=Te?le(Math.min(');_j=g.index(',Oe):-1',_i)+len(',Oe):-1');g=g[:_i]+'e.lay=-1'+g[_j:]
# ---------- the way a skier stands ----------
# legs tip in, the chest stays over the outside ski and looks down the hill (angulation and separation)
rep('U.copy(L).lerp(Y,.42*g1).normalize();','''let me=X(500,250,performance.now()-skiBody.at)*(ride.live?1:0);on+=(me-on)*ease(5);
    U.copy(L).lerp(Y,(.50+.38*on)*g1).normalize();UH.copy(L).lerp(Y,(.30+.20*on)*g1).normalize();
    pl1+=((on*skiBody.lean)-pl1)*ease(16);pt1+=((on*skiBody.turn)-pt1)*ease(16);
    // the fall line, seen from the skis: how far round the hill lies
    let hl=Math.hypot(ride.n.x,ride.n.z),fa=0;if(hl>.05&&!air&&ride.speed>2){a.set(ride.n.x/hl,0,ride.n.z/hl);fa=ae(Math.atan2(a.dot(r),a.dot(f)),-1.3,1.3)}
    sep+=(fa*(1-.75*on)*X(2,7,ride.speed)-sep)*ease(4.5);''')
rep('let vh=Math.hypot(ride.vel.x,ride.vel.z),an=0;','let UC=U,vh=Math.hypot(ride.vel.x,ride.vel.z),an=0;')
rep('yaw+=(-ae(an,-1.2,1.2)*.62-yaw)*ease(8);','yaw+=(-ae(an,-1.2,1.2)*.45-yaw)*ease(8);')
rep('let pitch=(p,y,o)=>{basis(f,U,o);o.multiply(q2.setFromAxisAngle(Y,y)).multiply(q2.setFromAxisAngle(Z,-p));return o},Q=out.tmp;','let pitch=(p,y,o,u=U,ro=0)=>{basis(f,u,o);o.multiply(q2.setFromAxisAngle(Y,y)).multiply(q2.setFromAxisAngle(XA,ro)).multiply(q2.setFromAxisAngle(Z,-p));return o},Q=out.tmp;')
rep('pitch(.10+.42*c1+.22*tw-.10*bare,yaw*.55,Q);','pitch(.10+.42*c1+.22*tw-.10*bare,yaw*.55-sep*.18-pt1*.6,Q,UH,pl1*.6);')
rep('pitch(.24+.62*c1+.62*tw-.20*bare,yaw+.10*sw,Q);k.chestQ.copy(l.chestQ).slerp(Q,W);','''pitch(.24+.62*c1+.62*tw-.20*bare,yaw+.10*sw-sep*.42-pt1*1.3,Q,U,pl1*1.35);k.chestQ.copy(l.chestQ).slerp(Q,W);
    // eyes where she is going: into the turn, level with the horizon
    pitch(.10+.12*tw,yaw*.8-sep*.25-pt1*1.15-.30*ae(turn,-1,1)*(1-on*.6),Q,Y,pl1*.35);k.headQ.copy(l.headQ).slerp(Q,W*.85);''')
rep('a.z*=e;off[i].lerp(a,ease(9));','''if(on>.01){let m=skiBody.arms[i],su=skiBody.sure[i]*on*(.45+.5*X(.16,.42,Math.hypot(m[0]-.05,m[1]+.5,m[2]-.12)));a.lerp(b.set(m[0]+.06,m[1]*.95,m[2]),su)}
      a.z*=e;off[i].lerp(a,ease(on>.3?16:9));''')
# the outside leg long and loaded, the inside one bent, tucked up and ahead
rep('a.copy(l.board).addScaledVector(s,(.115+.03*c1)*e).addScaledVector(up,.14).addScaledVector(f,-.06-.07*edge*e*(1-air)+.10*sw*e);',
 'a.copy(l.board).addScaledVector(s,(.125+.03*c1+.05*Math.min(1,Math.abs(edge)))*e).addScaledVector(up,.14).addScaledVector(f,-.06+.11*ae(edge*1.4,-1,1)*e*(1-air)+.10*sw*e);')
rep('pivot=0,back=0,bq=new Xt,','pivot=0,back=0,bq=new Xt,on=0,pl1=0,pt1=0,sep=0,UH=new Me,XA=new Me(1,0,0),')
# ---------- glaciers, pennants and the costume party ----------
rep('async function VR(n,e,t,o,i,a){',open('src/ice.js').read().replace('__ICE__',open('data/ice.json').read()).replace('__PARTY__',open('data/costumes.json').read())+'\nasync function VR(n,e,t,o,i,a){')
rep('g.add(CG.group),','g.add(CG.group);let IG=iceMake({light:B,terrain:C});IG.group.userData.kit=IG;g.add(IG.group),')
rep('CG.update(we,O.cam,Y),','CG.update(we,O.cam,Y),IG.update(we,O.cam,Y),')
# ---------- colours that pop ----------
rep('return clamp((c-.0025)*1.022,0.,1.); }`','c=clamp(c,0.,1.); float hi=max(c.r,max(c.g,c.b)), lo=min(c.r,min(c.g,c.b)), sat=(hi-lo)/max(hi,.02), y0=dot(c,vec3(.2126,.7152,.0722)); c=max(mix(vec3(y0),c,1.+.42*(1.-.45*sat)*smoothstep(.02,.16,sat)),0.); c=mix(c,c*c*(3.-2.*c),.16); return clamp((c-.0025)*1.022,0.,1.); }`')

# the game refreshes only what it is told moves
rep('v.moves(y),v.moves(g.rider)','v.moves(y),v.moves(g.rider),y.parent.traverse(a9=>{a9.userData.alive&&v.moves(a9)})')
