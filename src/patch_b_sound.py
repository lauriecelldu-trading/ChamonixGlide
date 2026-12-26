rep('let xe=','let xe=',g.count('let xe=')) if 0 else None
i=g.index('xe={pop(Ae,Oe){');g=g[:i]+'''xe={bells(Ae){let k=.075*Ae.power;for(let j=0;j<3;j++){let f=ee(2050,2900);se("sine",f,f*.995,k*ee(.5,1),.32,{attack:.002,delay:j*ee(.05,.11),pan:ee(-.5,.5)});se("sine",f*2.74,f*2.7,k*.35,.16,{attack:.001,delay:j*.07})}},growl(Ae){let k=.16*Ae.power;se("sawtooth",92,58,k*.5,.9,{attack:.12});se("triangle",70,46,k,1.05,{attack:.1});me("brown","lowpass",420,180,k*1.6,.9,{attack:.12})},'''+g[i+len('xe={'):]
# music: a slow tune of its own, from the title on, with short rests
import re
a=g.index('CV=`F5 2');b=g.index('zV={C:0');
tune='''CV=`D5 3 - 1 B4 2 A4 2 | G4 3 - 1 B4 2 D5 2 | E5 4 - 2 D5 1 B4 1 | A4 5 - 3 |
  B4 2 D5 2 G5 3 - 1 | F#5 1 E5 3 - 2 D5 2 | C5 2 E5 2 A4 3 - 1 | B4 2 A4 1 F#4 1 G4 4`,BV="- 12 D6 4 | - 10 G5 6 | - 13 A5 3 | - 11 B5 5",HV=[[8,"G2","B3 D4 A4"],[8,"E3","G3 B3 F#4"],[8,"C3","G3 B3 E4"],[8,"D3","A3 D4 F#4"],[8,"E3","G3 B3 D4"],[8,"C3","E3 G3 D4"],[8,"A2","G3 C4 E4"],[4,"D3","A3 C4 G4"],[4,"G2","B3 D4 G4"]],'''
g=g[:a]+tune+g[b:]
a=g.index('function f(y,x){let d=n.currentTime,m=Math.min(1,d-a),{x:M,z:w}=y.pos;');b=g.index('return i}var Yb="snowbody.music"',a)
g=g[:a]+'function f(y,x){let d=n.currentTime,m=Math.min(1,d-a);a=d;if(p&&!o.sounding)s=d+4+5*Math.random();p=o.sounding;l=i.on?0:l+m;if(p){l>3&&o.stop(1);return}i.on&&(s??=d+1.2,d>s&&o.start(2,5))}'+g[b:]
rep('Ob=.22,','Ob=.3,')
for a,b in (('jacket:"#ef7a2f"','jacket:"#22b8c9"'),('hat:"#168aa3"','hat:"#ffcb26"'),('band:"#ffe08a"','band:"#22b8c9"'),('scarf:"#ffd23f"','scarf:"#e8483f"'),('board:"#ff4f3a"','board:"#8a5bd0"')):rep(a,b)
