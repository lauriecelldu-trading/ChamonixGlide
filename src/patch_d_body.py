# the skier faces the way she goes, and so may the player
rep('f.set(0,0,-1).applyQuaternion(l.boardQ);up.set(0,1,0).applyQuaternion(l.boardQ);r.crossVectors(f,up);',
 '''f.set(0,0,-1).applyQuaternion(l.boardQ);up.set(0,1,0).applyQuaternion(l.boardQ);
    // Tail first on a board is still nose first on skis: she turns round with them, quickly, so that her chest is always downhill.
    {let sw=ride.switch?-1:1,d=f.x*Math.sin(ride.heading)*sw-f.z*Math.cos(ride.heading)*sw;if(first||Math.abs(d)>.2)back=d<0?1:0;let to=back*Math.PI;pivot=first?to:pivot+ae(to-pivot,-13*dt,13*dt)}
    q2.setFromAxisAngle(up,pivot);f.applyQuaternion(q2);r.crossVectors(f,up);let sgn=Math.cos(pivot);bq.copy(q2).multiply(l.boardQ);''')
rep('q.copy(l.boardQ).multiply(R);\n','q.copy(bq).multiply(R);\n')
rep('let edge=ae(ride.roll||0,-1.2,1.2)*g1;','let edge=ae(ride.roll||0,-1.2,1.2)*g1*sgn;')
rep('yaw=0,sk=0,tw=0,turn=0,plant=[0,0],was=0,','yaw=0,sk=0,tw=0,turn=0,plant=[0,0],was=0,pivot=0,back=0,bq=new Xt,')
# a living-room hop is a jump
rep('vc=At-ke<.9?4.2:le(2.5,1.9,ju)-.25*$','vc=At-ke<.9?3.4:le(2.5,1.9,ju)*le(.62,1,He)-.2*$')
rep('||yt>.05&&Aa>1.2&&At-ke>.9)','||yt>le(.03,.05,He)&&Aa>le(.75,1.2,He)&&At-ke>.9)')
rep('.75+(Aa-1.9)*.12,.3,1)','.75+(Aa-1.9)*.12+.12*(1-He),.4,1)')
rep('Ge>.6&&At-Ie>.7&&(Aa>vc','Ge>.6&&At-Ie>le(1.05,.7,He)&&(Aa>vc')
# words
rep('Stand sideways and lean.\nNo video','Lean, turn and hop.\nNo video')
rep('Then stand sideways.\nNo video','Then stand facing the screen.\nNo video')
rep('U.looked<3?"Stand sideways"','U.looked<3?"Face the screen"')
rep('H(U?"As on a board.":qb.small,U?`Stand\nsideways`:qb.words)','H(U?"As on skis.":qb.small,U?`Face\nthe screen`:qb.words)')
rep('`Stand sideways\nand hold still.`','`Face the screen\nand hold still.`')
rep('vv(s,xc.stand(0,m)','vv(s,xc.sway(0)')
rep('xc.stand(y):xc.lean(y*.75)','xc.sway(0):xc.sway(y*.75)')
import re as _r
a_=g.index('if(a.board!==!1){let C=Ku(');b_=g.index('p(K,D,.085,.085,M0.board,-9)}',a_)+len('p(K,D,.085,.085,M0.board,-9)}')
g=g[:a_]+'if(a.board!==!1)for(let C of[0,1]){let T=Ku(e.an[C],e.toe[C]),H=e.face.x,B=e.face.z;p(ns(T.x-H*.55,T.y-.06,T.z-B*.55),ns(T.x+H*1.05,T.y-.2,T.z+B*1.05),.075,.075,M0.board,-9)}'+g[b_:]
# the cover stays until somebody starts
rep('it.level<2&&(O.style.transitionDuration=".6s"),O.classList.add("clear"),setTimeout(()=>O.remove(),800)})',
 'let go=()=>{O.classList.add("set");if(!/\\b(gone|asked|heard|guests|away)\\b/.test(a.className))return setTimeout(go,60);O.style.transitionDuration=".7s",O.classList.add("clear"),setTimeout(()=>O.remove(),900)};go()})')
t=open('dist/index.html').read()
def ix(a,b,n=1):
    global t;c=t.count(a);assert c==n,('index',a[:60],c);t=t.replace(a,b)
ix('Stand sideways and lean.&#10;No video','Lean, turn and hop.&#10;No video')
ix('Then stand sideways.','Then stand facing the screen.')
ix('at(xt,G.lean(0))','at(xt,G.sway(0))');ix('at(xt,G.stand(0))','at(xt,G.sway(0))')
a_=t.index('if(r.board!==!1){');b_=t.index('k.board,-9)}',a_)+len('k.board,-9)}')
t=t[:a_]+'if(r.board!==!1)for(let i of[0,1]){let x=V(e.an[i],e.toe[i]),$=e.face.x,H=e.face.z;c(m(x.x-$*.55,x.y-.06,x.z-H*.55),m(x.x+$*1.05,x.y-.2,x.z+H*1.05),.075,.075,k.board,-9)}'+t[b_:]
# the cover: a poster, not the live scene
a_=t.index('var st=()=>{if(!J.isConnected)');b_=t.index('st();addEventListener("resize",st);',a_);t=t[:a_]+t[b_+len('st();addEventListener("resize",st);'):]
css='''#first.set b,#first.set p{display:none!important}#first:not(.clear)~.hf .cap{border-color:#fffc!important;color:#fff!important;box-shadow:inset 0 0 0 1px #fffa!important}#first:not(.clear)~.hf button{color:#fff!important}
#first i{opacity:0}#first img{object-position:30% 60%}#first::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0b163000 48%,#0b16307a 82%,#0b163099);}
#first b,#first p{color:#fff!important;text-shadow:0 0 14px #0b1630,0 0 5px #0b1630!important}#first b{left:auto!important;right:3%;bottom:3%!important}
#first:not(.clear)~.hf .title{color:#fff;text-shadow:0 .05em .5em #0b1630cc}#first:not(.clear)~.hf .mark{filter:drop-shadow(0 .3vh 1vh #0b163099)}.hf .title{transition:opacity .2s,color .5s!important}
@media (max-aspect-ratio:1/1){#first img{object-position:50% 50%}#first::after{background:linear-gradient(180deg,#0b163080,#0b163000 24%,#0b163000 62%,#0b1630b0)}}
'''
ix('</head>','<style>'+css+'</style>\n</head>')
open('dist/index.html','w').write(t)
