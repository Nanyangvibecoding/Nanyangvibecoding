import json,urllib.request,collections
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'kison','Accept':'application/vnd.github+json'})
    return json.load(urllib.request.urlopen(req,timeout=30))
repos=get('https://api.github.com/users/Nanyangvibecoding/repos?per_page=100&type=owner')
tot=collections.Counter()
for r in repos:
    if r['fork']: continue
    try:
        for k,v in get(r['languages_url']).items(): tot[k]+=v
    except Exception: pass
total=sum(tot.values()) or 1
items=[(k,v/total*100) for k,v in tot.most_common(6) if v/total*100>=0.5]
colors={'TypeScript':'#3178c6','JavaScript':'#f1e05a','Python':'#3572A5','HTML':'#e34c26','CSS':'#663399','Rust':'#dea584','GDScript':'#355570'}
W,H=720,44+len(items)*34
rows=''
for i,(k,p) in enumerate(items):
    y=40+i*34
    rows+=f'<text x="0" y="{y+5}" fill="#D6DEEB" font-size="15" font-family="Georgia,serif">{k}</text>'
    rows+=f'<rect x="150" y="{y-8}" width="{p*4.6:.0f}" height="10" rx="5" fill="{colors.get(k,"#F5C542")}"/>'
    rows+=f'<text x="{160+p*4.6:.0f}" y="{y+5}" fill="#8b949e" font-size="14">{p:.1f}%</text>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{rows}</svg>'
open('languages.svg','w').write(svg); print(items)
