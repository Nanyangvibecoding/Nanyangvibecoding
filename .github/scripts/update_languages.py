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
colors=['#F5C542','#E4572E','#4b8bbe','#dea584','#a074c4','#7fb069']
cx,cy,R,r=170,170,128,74
parts=[]; legend=''; a=-90
for i,(k,p) in enumerate(items):
    sweep=p/100*360-1.5; a2=a+sweep
    def pt(ang,rad): return f"{cx+rad*math.cos(math.radians(ang)):.1f},{cy+rad*math.sin(math.radians(ang)):.1f}"
    large=1 if sweep>180 else 0
    parts.append(f'<path d="M{pt(a,R)} A{R},{R} 0 {large} 1 {pt(a2,R)} L{pt(a2,r)} A{r},{r} 0 {large} 0 {pt(a,r)} Z" fill="{colors[i%6]}"/>')
    y=92+i*38
    legend+=f'<text x="350" y="{y}" fill="#8b949e" font-size="13" font-family="Georgia,serif">{i+1:02d}</text><rect x="382" y="{y-11}" width="12" height="12" rx="2" fill="{colors[i%6]}"/><text x="404" y="{y}" fill="#D6DEEB" font-size="17" font-family="Georgia,serif">{k}</text><text x="560" y="{y}" fill="#F5C542" font-size="16" font-weight="bold" font-family="Georgia,serif">{p:.1f}%</text>'
    a+=p/100*360
grooves=''.join(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="#ffffff" stroke-opacity="0.06"/>' for rad in (140,150,160))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="340" viewBox="0 0 680 340">
<rect width="680" height="340" rx="24" fill="#0B1026"/>
<circle cx="{cx}" cy="{cy}" r="162" fill="#11162e"/>
{grooves}
<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="24s" repeatCount="indefinite"/>
{"".join(parts)}</g>
<circle cx="{cx}" cy="{cy}" r="34" fill="#E4572E"/>
<circle cx="{cx}" cy="{cy}" r="7" fill="#0B1026"/>
<text x="350" y="52" fill="#F5C542" font-size="15" letter-spacing="4" font-family="Georgia,serif">SIDE A · LANGUAGES</text>
{legend}
<text x="350" y="322" fill="#8b949e" font-size="12" font-family="Georgia,serif">84 BPM · moving at my own pace</text>
</svg>'''
open('languages.svg','w').write(svg); print(items)
