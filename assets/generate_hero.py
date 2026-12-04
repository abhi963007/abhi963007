"""Spider-Verse style hero: full-width ASCII web, a spider that drops in on a thread, glitch layers."""
import math
from xml.sax.saxutils import escape
OUT=__file__.rsplit("/",1)[0]+"/"
BG="#0b0b0f"; RED="#ff3366"; CY="#00e5ff"; DIM="#3a3a4a"; MID="#4a4a5c"
FONT="font-family=\"'Fira Code','JetBrains Mono','DejaVu Sans Mono',Menlo,Consolas,monospace\""
W,H=900,380; CWD,CH=6,9
cols,rows=W//CWD,H//CH
g=[[" "]*cols for _ in range(rows)]
def plot(px,py,c):
    x=int(px//CWD);y=int(py//CH)
    if 0<=x<cols and 0<=y<rows and g[y][x]==" ": g[y][x]=c
hx,hy=W/2,-20
def ch(a):
    a%=180
    if a<12 or a>168: return "-"
    if 78<a<102: return "|"
    return "\\" if a<90 else "/"
for a in range(12,180,13):
    r=math.radians(a)
    for i in range(0,1100,3):
        plot(hx+i*math.cos(r),hy+i*math.sin(r),ch(180-a if a>90 else a) if False else ("|" if 80<a<100 else ("/" if a>90 else "\\")))
for k in range(1,11):
    rad=k*46
    for a10 in range(0,1800,6):
        r=math.radians(a10/10)
        sag=1+0.0
        plot(hx+rad*math.cos(r),hy+rad*math.sin(r)*1.0,"." if k%2 else ":")
lines=["".join(r) for r in g]
body="".join(f'<text x="0" y="{(i+1)*CH}" font-size="9" fill="{DIM}" {FONT} xml:space="preserve" textLength="{cols*CWD}">{escape(l)}</text>' for i,l in enumerate(lines))
SC,SR=66,30
sg=[[" "]*SC for _ in range(SR)]
def sp_put(x,y,c,force=False):
    x=int(round(x));y=int(round(y))
    if 0<=x<SC and 0<=y<SR and (force or sg[y][x]==" "): sg[y][x]=c
def seg(x0,y0,x1,y1):
    n=int(max(abs(x1-x0),abs(y1-y0)*2))*2+1
    dx,dy=x1-x0,(y1-y0)*1.6
    c="|" if abs(dx)<abs(dy)*0.35 else "_" if abs(dy)<abs(dx)*0.25 else ("/" if dx*dy<0 else "\\")
    for i in range(n+1):
        t=i/n; sp_put(x0+(x1-x0)*t,y0+(y1-y0)*t,c)
cx,cy=SC/2,14
# legs (behind body): start, knee, foot
for side in (-1,1):
    for (sy,kx,ky,fx,fy) in [(-3,13,-10,27,-5),(-1,19,-6,30,2),(2,19,0,30,9),(5,14,6,25,14)]:
        x0,y0=cx+side*4,cy+sy
        k=(cx+side*kx,cy+ky); f=(cx+side*fx,cy+fy)
        seg(x0,y0,*k); seg(k[0],k[1],*f)
# abdomen (filled, shaded)
shade="@%#*+=-:. "
for y in range(SR):
    for x in range(SC):
        ex=(x-cx)/10.0; ey=(y-(cy+3))/(6.2)
        d=ex*ex+ey*ey
        if d<=1: sg[y][x]=shade[min(len(shade)-2,int((d**0.8)*len(shade)*0.75))]
# head
for y in range(SR):
    for x in range(SC):
        ex=(x-cx)/5.2; ey=(y-(cy-5))/3.4
        d=ex*ex+ey*ey
        if d<=1: sg[y][x]="@" if d<0.5 else "#"
# eyes & fangs
for dx in (-2.6,2.6): sp_put(cx+dx,cy-6,"O",True); sp_put(cx+dx*0.5,cy-5,"o",True)
sp_put(cx-1,cy-3,"v",True); sp_put(cx+1,cy-3,"v",True)
# hourglass mark on abdomen
for i,(dx,dy) in enumerate([(-2,1),(0,2),(2,1),(-1,4),(1,4),(-2,6),(2,6),(0,5)]): sp_put(cx+dx,cy+dy,"X",True)
spider=["".join(r).rstrip() for r in sg]
spider=[l for l in spider]
FS=10
sw=SC*FS*0.6
sx=(W-sw)/2
def block(fill,cls,dx=0):
    return f'<g class="{cls}" transform="translate({dx},0)">'+"".join(
        f'<text x="{sx:.1f}" y="{36+i*FS*0.98:.1f}" font-size="{FS}" fill="{fill}" {FONT} xml:space="preserve" textLength="{len(l)*FS*0.6:.1f}">{escape(l)}</text>' for i,l in enumerate(spider))+"</g>"
thread="".join(f'<text x="{W/2-3}" y="{-400+i*10}" font-size="10" fill="{MID}" {FONT}>|</text>' for i in range(0,60))
sp=block(CY,"gl1",-3)+block(RED,"gl2",0)
body+=f'<g class="drop">{thread}<g class="bob">{sp}</g></g>'
msgs=[("WEB-NET ONLINE",CY),("SPIDEY-SENSE: TINGLING",RED),("FULL-STACK  //  PYTHON  //  GENAI",CY)]
for i,(m,c) in enumerate(msgs):
    w=len(m)*16*0.6
    body+=f'<g class="msg" style="animation-delay:{i*3}s"><text x="{(W-w)/2:.1f}" y="362" font-size="16" fill="{c}" {FONT} xml:space="preserve" textLength="{w:.1f}">{escape(m)}</text><text x="{(W-w)/2+2:.1f}" y="360" font-size="16" fill="{RED if c==CY else CY}" opacity=".35" {FONT} xml:space="preserve" textLength="{w:.1f}">{escape(m)}</text></g>'
css="""
.drop{animation:dr 2.2s cubic-bezier(.2,.8,.3,1) both}
@keyframes dr{from{transform:translateY(-240px)}to{transform:none}}
.bob{animation:bob 3.4s ease-in-out 2.2s infinite alternate}
@keyframes bob{from{transform:translateY(0)}to{transform:translateY(-14px)}}
.gl1,.gl2{animation:gl 4s steps(1) infinite}
.gl1{opacity:.55}.gl2{animation-delay:.07s}
@keyframes gl{0%,86%,100%{transform:translateX(0)}88%{transform:translateX(7px)}90%{transform:translateX(-6px)}93%{transform:translateX(3px)}}

.msg{opacity:0;animation:ms 9s infinite}
@keyframes ms{0%{opacity:0}4%,28%{opacity:1}33%,100%{opacity:0}}
"""
open(OUT+"ascii_hero.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><style>{css}</style><rect width="{W}" height="{H}" rx="14" fill="{BG}"/>{body}</svg>')
