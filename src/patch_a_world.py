import json
spots=json.load(open('data/spots.json'))
spots=[s if s[0]=='igloo' else s for s in spots]
rep('async function VR(n,e,t,o,i,a){','var alpineSpots='+json.dumps(spots,separators=(',',':'))+';\n'+open('src/alpine.js').read().replace('__BEARS__',open('data/bears.json').read())+'\nasync function VR(n,e,t,o,i,a){')
rep('O.rider=D,g.add(B.sky,G.group,U.group,D.group,_.group)','O.rider=D;let CG=alpineMake({light:B,terrain:C});g.add(CG.group),g.add(B.sky,G.group,U.group,D.group,_.group)')
rep('U.update(we,O.cam,Y),R.update(Y,V.state)','U.update(we,O.cam,Y),CG.update(we,O.cam,Y),R.update(Y,V.state)')
# reindeer: pale coats, white manes, antlers for all; and herds on the upper mountain
rep('[[1.04,!0,[1.25,1.2,1.15],.8],[.92,!1,[.92,.88,.84]],[.88,!1,[.84,.8,.77]],[.66,!1,[1.02,.96,.9]]]','[[1.08,!0,[1.75,1.72,1.72],1],[.96,!0,[1.45,1.42,1.42],.9],[.92,!0,[1.62,1.55,1.5],.9],[.70,!1,[1.9,1.86,1.82],.6]]')
herds=[(26.9,2250.6,.48,22),(180.9,1793.5,.33,-16),(153.7,861.8,.22,-18),(-432.8,-697.9,-.30,-14)]
rep('spots:K}});yield;let I=yield*r5(L9','spots:K}});E.unshift(...%s.map(([x,z,h,o])=>({x,z,heading:h,off:o,spots:y.map((q,i)=>f(x+i%%2*3.6-1.5,z+i*2.6-4,1.3))})));E.sort((a,b)=>b.z-a.z);yield;let I=yield*r5(L9'%json.dumps(herds,separators=(',',':')))
rep('V.t+=B;let ie=0,he=V.b.pose;','V.t+=B;Z<34&&V===y[0]&&(V.bell=(V.bell||0)-B)<0&&(V.bell=.55+.5*s(),G.events.push({type:"bells",power:X(34,8,Z)}));let ie=0,he=V.b.pose;')
# snow falling: three bands on the upper mountain as well as the cloud
rep('a.uSnow.value=.75*X(330,400,y)*X(640,560,y)','a.uSnow.value=.95*X(1700,1760,y)*X(1905,1850,y)+.95*X(1330,1390,y)*X(1560,1500,y)+.95*X(860,920,y)*X(1090,1030,y)+.8*X(330,400,y)*X(640,560,y)')
rep('p=bB(n,1500)','p=bB(n,3200)')
rep('size=flake?.0035+.0045*fract(seed.w*37.):.0016','size=flake?.009+.014*pow(fract(seed.w*37.),2.):.0016')
rep('landLit(p))*1.3+e*(.35','landLit(p))*2.6+e*(.6')
rep('p=bB(n,3200)','p=bB(n,5200)')
