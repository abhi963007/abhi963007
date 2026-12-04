import math, pyfiglet
from xml.sax.saxutils import escape
OUT="/home/user/abhi963007/assets/"
BG="#0b0b0f"; RED="#ff3366"; DRED="#e30022"; CY="#00e5ff"; DIM="#34343f"; TXT="#e6e6e6"
FONT="font-family=\"'Fira Code','JetBrains Mono','DejaVu Sans Mono',Menlo,Consolas,monospace\""
CW=0.6  # char width ratio

def line(s,x,y,size,fill,cls="",extra=""):
    w=len(s)*size*CW
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {FONT} xml:space="preserve" textLength="{w:.1f}" lengthAdjust="spacing" class="{cls}" {extra}>{escape(s)}</text>'

def svg(w,h,body,css=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>{css}</style><rect width="{w}" height="{h}" rx="14" fill="{BG}"/>{body}</svg>'

def web(cols,rows,flip=False):
    """ASCII spider web in a quarter: hub at top-left corner of grid."""
    g=[[" "]*cols for _ in range(rows)]
    def plot(x,y,c):
        x=int(round(x));y=int(round(y))
        if 0<=x<cols and 0<=y<rows and g[y][x]==" ": g[y][x]=c
    asp=0.5 # char height ~2x width
    spokes=[0,18,36,54,72,90]
    R=cols*0.95
    for a in spokes:
        r=math.radians(a)
        dx,dy=math.cos(r),math.sin(r)*1.0
        for i in range(int(R*2)):
            t=i/2
            x=t*dx; y=t*dy*asp
            ch="-" if a<15 else "|" if a>75 else ("\\" if a>45 else "\\")
            if 15<=a<=45: ch="\\" 
            plot(x,y,ch if a not in(0,90) else ("-" if a==0 else "|"))
    for k in range(1,7):
        rad=k*R/6.2
        pts=[]
        for j in range(0,91):
            r=math.radians(j)
            pts.append((rad*math.cos(r),rad*math.sin(r)*asp))
        for (x,y) in pts: plot(x,y,".")
        for a in spokes:
            r=math.radians(a); plot(rad*math.cos(r),rad*math.sin(r)*asp,"o")
    lines=["".join(r) for r in g]
    if flip: lines=[l[::-1].translate(str.maketrans("\\/","/\\")) for l in lines]
    return lines

# ---------- 1. TITLE ----------
art=pyfiglet.figlet_format("ABHIRAM",font="ansi_shadow").rstrip("\n").split("\n")
W,H=900,360; fs=17; tw=len(art[0])*fs*CW; x0=(W-tw)/2
body=""
wl=web(34,14); sz=11
for i,l in enumerate(wl): body+=line(l,10,26+i*sz*1.0,sz,DIM)
wr=web(34,14,flip=True)
for i,l in enumerate(wr): body+=line(l.rjust(34),W-10-34*sz*CW,26+i*sz*1.0,sz,DIM)
# spider on thread
sp=[
r"  /\    /\  ",
r" //\\__//\\ ",
r"  \\(@@)//  ",
r" =-\\\\//-=- ",
r"  / //\\ \  ",
r" /_/    \_\ ",
]
sx=772
thread="".join(f'<text x="{sx+ (len(sp[0])*13*CW)/2 -4:.1f}" y="{-300+i*12}" font-size="12" fill="{DIM}" {FONT}>:</text>' for i in range(0,62))
spider="".join(line(l,sx,60+i*13,13,RED,"leg" if i>=3 else "") for i,l in enumerate(sp))
body+=f'<g class="swing">{thread}{spider}</g>'
ty=150
for i,l in enumerate(art):
    body+=line(l,x0,ty+i*fs*1.05,fs,RED,"tl",f'style="animation-delay:{i*0.18+0.2:.2f}s"')
sub="FULL-STACK PYTHON DEVELOPER  ::  GENAI  ::  SPIDEY-SENSE ENABLED"
sf=15; subw=len(sub)*sf*CW
body+=f'<clipPath id="c"><rect class="type" x="{(W-subw)/2}" y="250" width="{subw}" height="30"/></clipPath>'
body+=f'<g clip-path="url(#c)">'+line(sub,(W-subw)/2,272,sf,CY)+'</g>'
body+=line("> swinging through code webs_",(W-27*13*CW)/2,320,13,TXT,"blink")
css=f"""
.tl{{opacity:0;animation:rise .8s ease forwards}}
@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.swing{{animation:sw 4.5s ease-in-out infinite alternate}}
@keyframes sw{{from{{transform:translateY(0)}}to{{transform:translateY(150px)}}}}
.leg{{animation:fl 1s steps(2) infinite}}
@keyframes fl{{50%{{fill:{DRED}}}}}
.type{{animation:ty 3s steps(40) .6s both}}
@keyframes ty{{from{{width:0}}to{{width:{subw}px}}}}
.blink{{animation:bl 1.2s steps(2) infinite}}
@keyframes bl{{50%{{opacity:.35}}}}
"""
open(OUT+"ascii_title.svg","w").write(svg(W,H,body,css))

# ---------- 2. ABOUT terminal ----------
rows=[
("$ whoami",CY),
("  Abhiram A K  //  Full-Stack Python Developer",TXT),
("$ cat location.txt",CY),
("  Pala, Kerala, India",TXT),
("$ ls passions/",CY),
("  generative-ai/   web-development/   problem-solving/",TXT),
("$ cat focus.txt",CY),
("  Building scalable solutions with modern technologies",TXT),
("$ echo $SPIDEY_SENSE",CY),
("  tingling... a bug is nearby. 🕷",RED),
]
fs=15; lh=26; W=900; H=60+len(rows)*lh+30
b=line("+"+"-"*70+"+",30,28,13,DIM)
b+=line(("| ● ● ●   spider@web-net: ~/about").ljust(71)+"|",30,46,13,RED)
b+=line("+"+"-"*70+"+",30,64,13,DIM)
for i,(t,c) in enumerate(rows):
    b+=line(t,40,92+i*lh,fs,c,"row",f'style="animation-delay:{i*0.7:.1f}s"')
b+=f'<rect x="40" y="{92+len(rows)*lh-16}" width="9" height="16" fill="{RED}" class="cur" style="animation-delay:{len(rows)*0.7:.1f}s"/>'
css="""
.row{opacity:0;animation:show .01s forwards}
@keyframes show{to{opacity:1}}
.cur{opacity:0;animation:cu 1s steps(2) infinite}
@keyframes cu{0%{opacity:1}50%{opacity:0}}
"""
open(OUT+"ascii_about.svg","w").write(svg(W,H,b,css))

# ---------- 3. STACK ----------
def box(title,items,w=26):
    out=["+-[ "+title+" ]"+"-"*(w-len(title)-6)+"+"]
    for it in [i for i in items if i]: out.append("| "+it.ljust(w-3)+"|")
    out.append("+"+"-"*(w-1)+"+")
    return out
cats=[
 box("LANGUAGES",["Python","JavaScript","HTML5","CSS3"]),
 box("FRAMEWORKS",["Django","React","Tailwind CSS","Firebase"]),
 box("DATABASES",["MySQL","SQLite","",""]),
 box("TOOLS",["Git","GitHub","Docker",""]),
 box("AI / MODERN TECH",["Ollama / LLMs","Prompt Engineering","Generative AI",""]),
]
fs=14; cw=fs*CW; lh=19
bx=[(30,60),(30+27*cw+14,60),(30+54*cw+28,60),(30,60+6*lh+14),(30+27*cw+14,60+6*lh+14)]
W,H=900,60+14*lh+60
b=line("// TECH STACK  ::  the web I weave",30,34,15,CY)
for ci,(c,(x,y)) in enumerate(zip(cats,bx)):
    for i,l in enumerate(c):
        col=RED if i==0 else (DIM if i==len(c)-1 else TXT)
        b+=line(l,x,y+i*lh,fs,col,"row",f'style="animation-delay:{ci*0.5+i*0.08:.2f}s"')
# spider crawling along bottom
trail="-"*72
b+=line(".  "+"-.-"*20,30,H-22,13,DIM)
b+=f'<g class="crawl">'+line("/\\(oo)/\\",0,H-22,13,RED)+'</g>'
css=f"""
.row{{opacity:0;animation:show .3s forwards}}
@keyframes show{{to{{opacity:1}}}}
.crawl{{animation:cr 7s linear infinite}}
@keyframes cr{{from{{transform:translateX(20px)}}to{{transform:translateX({W-120}px)}}}}
"""
open(OUT+"ascii_stack.svg","w").write(svg(W,H,b,css))

# ---------- 4. DIVIDER ----------
d="o" + "=-"*38 + "=o"
W,H=900,56
b=line(d,(W-len(d)*13*CW)/2,34,13,DIM)
b+='<g class="dv">'+line("/\\(oo)/\\",0,34,13,RED)+'</g>'
css=f"@keyframes dv{{from{{transform:translateX(40px)}}to{{transform:translateX({W-130}px)}}}}.dv{{animation:dv 6s ease-in-out infinite alternate}}"
open(OUT+"ascii_divider.svg","w").write(svg(W,H,b,css))

# ---------- 5. FOOTER ----------
foot=[r"   \    /\    /   ",r"    )  ( ')  (    ",r"   (  /  )  \  )   ",r"    \(__)|   /    "]
foot=[r" /\  /\ ",r"//\\\\//\\\\",r"\\\\(@@)// ",r" =-\\\\//-= "]
msg="WITH GREAT POWER COMES GREAT RESPONSIBILITY"
W,H=900,120
b=line("[ "+msg+" ]",(W-(len(msg)+4)*15*CW)/2,48,15,RED,"blink")
b+=line("see you on the web  //  abhi963007",(W-34*13*CW)/2,86,13,CY)
css=f".blink{{animation:bl 2s ease-in-out infinite}}@keyframes bl{{50%{{opacity:.45}}}}"
open(OUT+"ascii_footer.svg","w").write(svg(W,H,b,css))
print("done")
