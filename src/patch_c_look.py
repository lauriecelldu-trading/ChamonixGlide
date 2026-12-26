rep('float z=dot(p,F), x=dot(p,vec2(-F.y,F.x)), along=z/max(uBoard[6].z,.3)','float z=dot(p,F), x0=dot(p,vec2(-F.y,F.x)), x=(abs(x0)-.118)*(x0<0.?-1.:1.), along=z/max(uBoard[6].z,.3)')
rep('float wide=uBoard[1].w*(a<.56?','float wide=.40*uBoard[1].w*(a<.56?')
rep('uBoard[1].z*clamp(x,-wide,wide)+bend','uBoard[1].z*clamp(x0,-.17,.17)+bend')
rep('float h0=max(uBoard[1].w*.148,.04)','float h0=max(uBoard[1].w*.060,.03)')
# name, logo and words
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
NAME='Chamonix Glide'
def word(s,size,x,y,track,w):
    f=TTFont('dist/jost.woff2')
    if 'fvar' in f:f=instantiateVariableFont(f,{'wght':w})
    gs=f.getGlyphSet();cm=f.getBestCmap();k=size/f['OS/2'].sCapHeight;out=''
    for ch in s:
        n=cm[ord(ch)];p=SVGPathPen(gs,ntos=lambda v:('%.1f'%v).rstrip('0').rstrip('.'));gs[n].draw(TransformPen(p,(k,0,0,-k,x,y)));out+=p.getCommands();x+=gs[n].width*k+track
    return out,x-track
try:
    a,xa=word('CHAMONIX',98,0,99,9,640);b,xb=word('GLIDE',56,0,190,20,560)
    k=xa
    def tracks():
        import math
        o=''
        for d in (0,15):
            P=[];n=40;x0=xb+34;x1=k
            for i in range(n+1):
                t=i/n;x=x0+(x1-x0)*t;P.append((x,163+d*.8+17*math.sin(t*math.pi*2.1)*(1-t*.35)-34*t*t,(1.6+4.4*(1-t))*.62))
            up=[(x,y-w) for x,y,w in P];dn=[(x,y+w) for x,y,w in P][::-1]
            o+='M'+'L'.join('%.1f %.1f'%q for q in up+dn)+'Z'
        return o
    LOGO=a+b+tracks();W=round(k,1);H=196
except KeyError as e:raise SystemExit('font lacks '+str(e))
import re
i=g.index('function Kb(n=NV){');j=g.index('var Ez={l:180',i);g=g[:i]+'function Kb(){return{d:%s,width:%s,top:-1.2,height:%s}}'%(json.dumps(LOGO),W,H)+g[j:]
rep('t.alt="Snowbody: a snowboarder on a summit above the clouds"','t.alt="Chamonix Glide: a skier on a summit above the clouds"')
rep('aria-label="Snowbody, credits"','aria-label="Chamonix Glide, credits"')
rep('Snowbody was made with Claude.','Chamonix Glide is a skiing remix of Snowbody, a snowboarding game that was made with Claude.')
g=g.replace('Snowbody rides best','Chamonix Glide runs best')
rep('Ride with\nyour body','Ski with\nyour body')
t=open('original/index.html').read()
def ix(a,b,n=1):
    global t;c=t.count(a);assert c==n,('index',a[:60],c);t=t.replace(a,b)
ix('<title>Snowboard</title>','<title>Chamonix Glide</title>')
ix('Drop in above the clouds and ride a whole mountain down to a village at dusk. Steer with your body in front of a camera, or with the keys.','Drop in above the clouds and ski a whole snowy mountain down to a village at dusk, past polar bears, igloos and reindeer.')
ix('property="og:title" content="Snowbody"','property="og:title" content="Chamonix Glide"')
ix('Ride a whole mountain down to a village at dusk, with your own body.','Ski a whole mountain down to a village at dusk.')
t=re.sub(r'<svg class="mark" viewBox="[^"]*"([^>]*)aria-label="Snowbody"><path d="[^"]*"/>',lambda m:'<svg class="mark" viewBox="0 -1.2 %s %s"%saria-label="Chamonix Glide"><path d="%s"/>'%(W,H,m[1],LOGO),t);assert 'aria-label="Chamonix Glide"' in t
ix('Snowbody rides best','Chamonix Glide runs best')
ix('<b>Ride with&#10;your body</b>','<b>Ski with&#10;your body</b>')
ix("fill='%2314233f'/%3E%3C/g%3E%3C/svg%3E","fill='%2314233f'/%3E%3C/g%3E%3C/svg%3E")
ico="<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><clipPath id='c'><rect width='64' height='64' rx='14'/></clipPath><g clip-path='url(#c)'><path fill='#22b8c9' d='M0 0h64v64H0z'/><circle cx='48' cy='14' r='7' fill='#ffcb26'/><path d='M-4 64L20 16l10 18 7-11 31 41z' fill='#fff'/><path d='M20 16l10 18-6 8-5-6-7 5z' fill='#cfe6f2'/><path d='M22 62q8-9 3-17M31 62q9-9 3-18' fill='none' stroke='#f4b8c8' stroke-width='3.4' stroke-linecap='round'/></g></svg>"
from urllib.parse import quote
t=re.sub(r'(<link rel="icon" href=")[^"]*"',lambda m:m[1]+'data:image/svg+xml,'+quote(ico,safe=" /:='")+'"',t)
for a,b in (('jacket:"#ef7a2f"','jacket:"#22b8c9"'),('hat:"#168aa3"','hat:"#ffcb26"'),('band:"#ffe08a"','band:"#22b8c9"'),('scarf:"#ffd23f"','scarf:"#e8483f"'),('board:"#ff4f3a"','board:"#8a5bd0"')):ix(a,b)
open('dist/index.html','w').write(t)
rep('vec2 o=vec2(max(abs(d.x)-w,0.),max(abs(d.z)-.775,0.)); float r=sqrt(dot(o,o)+d.y*d.y*.7); return 1.-vec2(.74,.5)*exp(-r*55.)','vec2 o=vec2(max(abs(abs(d.x)-.118)-w*.38,0.),max(abs(d.z)-.775,0.)); float r=sqrt(dot(o,o)+d.y*d.y*.7); return 1.-vec2(.50,.34)*exp(-r*48.)')
rep('return f.x*f.y*clamp(face*1.2+.1,0.,1.); }','return .38*f.x*f.y*clamp(face*1.2+.1,0.,1.); }')
rep('[[1.08,!0,[1.75,1.72,1.72],1],[.96,!0,[1.45,1.42,1.42],.9],[.92,!0,[1.62,1.55,1.5],.9],[.70,!1,[1.9,1.86,1.82],.6]]','[[1.08,!0,[2.3,2.45,2.7],1],[.96,!0,[1.9,2.0,2.2],.9],[.92,!0,[2.5,2.6,2.75],.9],[.70,!1,[2.6,2.7,2.85],.6]]')
