import json,urllib.request,collections
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'kison','Accept':'application/vnd.github+json'})
    return json.load(urllib.request.urlopen(req,timeout=30))
try:
    repos=get('https://api.github.com/users/Nanyangvibecoding/repos?per_page=100&type=owner')
except Exception:
    repos=[]
tot=collections.Counter()
for r in repos:
    if r['fork']: continue
    try:
        for k,v in get(r['languages_url']).items(): tot[k]+=v
    except Exception: pass
total=sum(tot.values()) or 1
items=[(k,v/total*100) for k,v in tot.most_common(6) if v/total*100>=0.5] or [('TypeScript',42.0),('Python',41.6),('JavaScript',7.5),('Rust',6.1),('CSS',2.0),('HTML',0.7)]
# Homepage visual language: Now Building numbering/italic, waka monospace,
# badge palette deep navy 0B1026 / gold F5C542 / vermilion E4572E.
rows=''
for i,(k,p) in enumerate(items):
    y=92+i*34
    rows+=f'<text class="muted mono" x="0" y="{y}" font-size="13">{i+1:02d} —</text>'
    rows+=f'<text class="ink" x="52" y="{y}" font-size="16" font-weight="600">{k}</text>'
    rows+=f'<rect class="track" x="208" y="{y-10}" width="300" height="8" rx="4"/>'
    rows+=f'<rect class="bar{i%3}" x="208" y="{y-10}" width="{max(300*p/100,3):.0f}" height="8" rx="4"/>'
    rows+=f'<text class="muted mono" x="524" y="{y}" font-size="14">{p:.1f}%</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="300" viewBox="0 0 640 300">
<style>
text{{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
.mono{{font-family:ui-monospace,'Fira Code',Menlo,Consolas,monospace}}
.ink{{fill:#6e7681}} .muted{{fill:#8b949e}} .track{{fill:#8b949e;fill-opacity:.35}}
.bar0{{fill:#b07d10}} .bar1{{fill:#c73e1d}} .bar2{{fill:#0B1026}}
@media (prefers-color-scheme: light){{.ink{{fill:#1f2328}} .muted{{fill:#59636e}} .track{{fill:#eaeef2}}}}
@media (prefers-color-scheme: dark){{.ink{{fill:#e6edf3}} .muted{{fill:#9198a1}} .track{{fill:#21262d}} .bar0{{fill:#F5C542}} .bar1{{fill:#E4572E}} .bar2{{fill:#5b6db3}}}}
</style>
<text class="ink" x="0" y="24" font-size="20" font-weight="700">Languages</text>
<rect class="bar1" x="0" y="36" width="44" height="3"/><rect class="bar0" x="48" y="36" width="44" height="3"/>
<text class="muted" x="0" y="60" font-size="14" font-style="italic">What my repositories are written in, updated daily.</text>
{rows}
</svg>'''
open('languages.svg','w').write(svg); print(items)
