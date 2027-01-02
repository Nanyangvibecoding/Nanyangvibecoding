import json,urllib.request,collections,math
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
colors={'TypeScript':'#3178c6','JavaScript':'#f1e05a','Python':'#4b8bbe','HTML':'#e34c26','CSS':'#a074c4','Rust':'#dea584'}
cx,cy,R,r=150,150,110,62
parts=[]; legend=''; a=-90
for i,(k,p) in enumerate(items):
    sweep=p/100*360; a2=a+sweep
    def pt(ang,rad): return f"{cx+rad*math.cos(math.radians(ang)):.1f},{cy+rad*math.sin(math.radians(ang)):.1f}"
    large=1 if sweep>180 else 0
    parts.append(f'<path d="M{pt(a,R)} A{R},{R} 0 {large} 1 {pt(a2,R)} L{pt(a2,r)} A{r},{r} 0 {large} 0 {pt(a,r)} Z" fill="{colors.get(k,"#F5C542")}"/>')
    y=78+i*36
    legend+=f'<rect x="310" y="{y-12}" width="14" height="14" rx="3" fill="{colors.get(k,"#F5C542")}"/><text x="334" y="{y}" fill="#D6DEEB" font-size="17" font-family="Georgia,serif">{k}</text><text x="520" y="{y}" fill="#F5C542" font-size="17" font-weight="bold">{p:.1f}%</text>'
    a=a2
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="300" viewBox="0 0 640 300"><rect width="640" height="300" rx="20" fill="#0B1026"/><text x="310" y="42" fill="#F5C542" font-size="16" font-weight="bold" font-family="Georgia,serif">Languages</text>{"".join(parts)}{legend}</svg>'
open('languages.svg','w').write(svg); print(items)
