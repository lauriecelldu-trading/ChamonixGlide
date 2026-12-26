import re,gzip,sys
g=open('original/game.js').read()
def rep(a,b,n=1):
    global g;c=g.count(a);assert c==n,(a[:80],c);g=g.replace(a,b)
rep('function J8(n){',open('src/ski.js').read()+'\nfunction J8(n){')
rep('b[Ie].copy(Es[Ie]).applyQuaternion(se.boardQ).add(se.board);','se.feet?b[Ie].copy(se.feet[Ie]):b[Ie].copy(Es[Ie]).applyQuaternion(se.boardQ).add(se.board);')
rep('l[Re.c].copy(se.boardQ),h[Re.c].copy(b[Ie])','l[Re.c].copy(se.footQ?se.footQ[Ie]:se.boardQ),h[Re.c].copy(b[Ie])')
rep('l[mo["toe"+zr[Ie]]].copy(se.boardQ)}','l[mo["toe"+zr[Ie]]].copy(se.footQ?se.footQ[Ie]:se.boardQ)}')
rep('e.add(o.mesh,i.mesh);let w=o.who.head','e.add(o.mesh,i.mesh);i.mesh.visible=!1;let skiKit=skiMake(n),skiSt=skiStance(o);e.add(skiKit.group);let w=o.who.head')
rep('o.hands.ease(Qe),o.solve(l,Qe),In()','skiSt.w>.3&&(o.hands.set(0,{grip:1}),o.hands.set(1,{grip:1})),o.hands.ease(Qe),o.solve(skiSt.update(l,Tt,Qe,_e),Qe),skiPlace(skiKit,skiSt,o,Tt,Tt.terrain),In()')
for f in sorted(__import__('glob').glob('src/patch_*.py')):exec(open(f).read())
open('dist/game.js','w').write(g)
def leb(n):
    o=b''
    while 1:
        b=n&127;n>>=7;o+=bytes([b|(128 if n else 0)])
        if not n:return o
def pack(name,data):
    s=leb(len(name))+name+gzip.compress(data,9,mtime=0);return b'\0asm\1\0\0\0\0'+leb(len(s))+s
open('dist/game.wasm','wb').write(pack(b'game',g.encode()));print('built',len(g))
