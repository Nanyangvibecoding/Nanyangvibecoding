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
colors=['#c9973a','#c73e1d','#3a6ea5','#b08968','#7d6ba8','#5a9367']
legend=''
for i,(k,p) in enumerate(items):
    y=132+i*34
    legend+=f'<text class="muted" x="150" y="{y}" font-size="12">{i+1:02d}</text><rect x="182" y="{y-10}" width="10" height="10" fill="{colors[i%6]}"/><text class="ink" x="204" y="{y}" font-size="18">{k}</text><line class="dots" x1="330" y1="{y-4}" x2="452" y2="{y-4}"/><text class="accent" x="462" y="{y}" font-size="17">{p:.1f}</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="340" viewBox="0 0 680 340">
<style>
text{{font-family:Georgia,'Times New Roman',serif}}
.ink{{fill:#55504a}} .muted{{fill:#8a7c64}} .accent{{fill:#c73e1d}} .rule{{stroke:#8a7c64;stroke-opacity:.55}} .dots{{stroke:#8a7c64;stroke-opacity:.45;stroke-dasharray:1 4}}
@media (prefers-color-scheme: light){{.ink{{fill:#1c1a17}} .muted{{fill:#7a6c55}} .rule{{stroke:#1c1a17;stroke-opacity:.35}}}}
@media (prefers-color-scheme: dark){{.ink{{fill:#ece5d8}} .muted{{fill:#a99c84}} .accent{{fill:#e0653f}} .rule{{stroke:#ece5d8;stroke-opacity:.35}} .dots{{stroke:#a99c84;stroke-opacity:.5}}}}
</style>
<text class="accent" x="150" y="34" font-size="11" letter-spacing="5">SIDE A — 84 BPM</text>
<text class="ink" x="148" y="78" font-size="44" font-style="italic">Languages</text>
<text class="muted" x="150" y="100" font-size="11" letter-spacing="3">TRACKLIST · SIDE A</text>
<line class="rule" x1="150" y1="112" x2="500" y2="112"/>
{legend}
<line class="rule" x1="150" y1="318" x2="500" y2="318"/>
<text class="muted" x="150" y="336" font-size="11">CAT. NO. KISON-84 · moving at my own pace</text>
<line x1="530" y1="30" x2="530" y2="310" stroke="#c73e1d" stroke-width="2"/>
<text class="accent" x="548" y="170" font-size="12" letter-spacing="5" transform="rotate(90 548 170)" text-anchor="middle">SIDE A — 84 BPM</text>
</svg>'''
open('languages.svg','w').write(svg); print(items)
