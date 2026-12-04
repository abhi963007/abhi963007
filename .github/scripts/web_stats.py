"""Builds assets/ascii_stats.svg (spider-web language radar + stat tiles) from the GitHub API.
Runs inside GitHub Actions with GITHUB_TOKEN. No third-party stats service."""
import json, math, os, urllib.request, collections
from xml.sax.saxutils import escape
USER=os.environ.get("GH_USER","abhi963007"); TOKEN=os.environ.get("GITHUB_TOKEN","")
def api(path):
    r=urllib.request.Request("https://api.github.com"+path,headers={"Authorization":f"Bearer {TOKEN}","Accept":"application/vnd.github+json","User-Agent":"web-stats"} if TOKEN else {"User-Agent":"web-stats"})
    return json.load(urllib.request.urlopen(r,timeout=30))
user=api(f"/users/{USER}")
repos=[r for r in api(f"/users/{USER}/repos?per_page=100&type=owner") if not r["fork"]]
stars=sum(r["stargazers_count"] for r in repos)
langs=collections.Counter()
for r in repos:
    try:
        for k,v in api(f"/repos/{USER}/{r['name']}/languages").items(): langs[k]+=v
    except Exception: pass
try: commits=api(f"/search/commits?q=author:{USER}&per_page=1")["total_count"]
except Exception: commits=None
IGNORE={'Smali','Cython'}  # decompiled / generated code, not hand-written
for k in IGNORE: langs.pop(k,None)
top=langs.most_common(6)
total=sum(v for _,v in top) or 1
BG="#0b0b0f"; RED="#ff3366"; CY="#00e5ff"; DIM="#3a3a4a"; TXT="#e6e6e6"
FONT="font-family=\"'Fira Code','JetBrains Mono','DejaVu Sans Mono',Menlo,Consolas,monospace\""
W,H=900,380
b=f'<text x="30" y="36" font-size="15" fill="{CY}" {FONT}>// SPIDEY-SENSE DASHBOARD</text>'
tiles=[("REPOS",len(repos)),("STARS",stars),("FOLLOWERS",user["followers"]),("COMMITS",commits if commits is not None else "-")]
for i,(k,v) in enumerate(tiles):
    y=70+i*70
    b+=f'<g class="t" style="animation-delay:{i*.4}s">'
    b+=f'<text x="30" y="{y}" font-size="12" fill="{DIM}" {FONT} xml:space="preserve">+--------------------+</text>'
    b+=f'<text x="30" y="{y+22}" font-size="26" fill="{RED}" {FONT} font-weight="700" xml:space="preserve">| {escape(str(v)).ljust(7)}</text>'
    b+=f'<text x="200" y="{y+22}" font-size="12" fill="{DIM}" {FONT}>|</text>'
    b+=f'<text x="150" y="{y+20}" font-size="12" fill="{TXT}" {FONT} text-anchor="end"></text>'
    b+=f'<text x="30" y="{y+40}" font-size="12" fill="{CY}" {FONT} xml:space="preserve">| {k.ljust(18)}|</text>'
    b+=f'<text x="30" y="{y+53}" font-size="12" fill="{DIM}" {FONT} xml:space="preserve">+--------------------+</text></g>'
# radar web
cx,cy,R=620,195,118
n=max(len(top),3)
def pt(i,r): a=-math.pi/2+2*math.pi*i/n; return cx+r*math.cos(a),cy+r*math.sin(a)
for k in range(1,6):
    pts=" ".join(f"{pt(i,R*k/5)[0]:.1f},{pt(i,R*k/5)[1]:.1f}" for i in range(n))
    b+=f'<polygon points="{pts}" fill="none" stroke="{DIM}" stroke-width="1" stroke-dasharray="2 3"/>'
for i in range(n):
    x,y=pt(i,R); b+=f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{DIM}" stroke-dasharray="2 3"/>'
mx=max((v for _,v in top),default=1)
poly=" ".join(f"{pt(i,R*(0.18+0.82*v/mx))[0]:.1f},{pt(i,R*(0.18+0.82*v/mx))[1]:.1f}" for i,(_,v) in enumerate(top))
if top:
    b+=f'<polygon class="pulse" points="{poly}" fill="{RED}" fill-opacity=".22" stroke="{RED}" stroke-width="2"/>'
    for i,(k,v) in enumerate(top):
        x,y=pt(i,R*(0.18+0.82*v/mx)); b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{CY}"/>'
        lx,ly=pt(i,R+26); anc="middle" if abs(lx-cx)<20 else ("start" if lx>cx else "end")
        b+=f'<text x="{lx:.1f}" y="{ly:.1f}" font-size="13" fill="{TXT}" {FONT} text-anchor="{anc}">{escape(k)}</text><text x="{lx:.1f}" y="{ly+14:.1f}" font-size="11" fill="{CY}" {FONT} text-anchor="{anc}">{100*v/total:.0f}%</text>'
b+=f'<text x="620" y="{H-12}" font-size="11" fill="{DIM}" {FONT} text-anchor="middle">language web // share of code across my repos</text>'
css=f".t{{opacity:0;animation:s .5s forwards}}@keyframes s{{to{{opacity:1}}}}.pulse{{transform-origin:{cx}px {cy}px;animation:p 3.5s ease-in-out infinite alternate}}@keyframes p{{from{{transform:scale(.96)}}to{{transform:scale(1.03)}}}}"
open(os.path.join(os.path.dirname(__file__),"..","..","assets","ascii_stats.svg"),"w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><style>{css}</style><rect width="{W}" height="{H}" rx="14" fill="{BG}"/>{b}</svg>')
print("ok",tiles,top)
