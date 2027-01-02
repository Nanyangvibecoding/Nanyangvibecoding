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
colors=['#d9a441','#c73e1d','#3a6ea5','#b08968','#7d6ba8','#5a9367']
cx,cy,R,r=170,170,128,74
parts=[]; legend=''; a=-90
for i,(k,p) in enumerate(items):
    sweep=p/100*360-1.5; a2=a+sweep
    def pt(ang,rad): return f"{cx+rad*math.cos(math.radians(ang)):.1f},{cy+rad*math.sin(math.radians(ang)):.1f}"
    large=1 if sweep>180 else 0
    parts.append(f'<path d="M{pt(a,R)} A{R},{R} 0 {large} 1 {pt(a2,R)} L{pt(a2,r)} A{r},{r} 0 {large} 0 {pt(a,r)} Z" fill="{colors[i%6]}"/>')
    y=92+i*38
    legend+=f'<text x="350" y="{y}" fill="#9a8f7a" font-size="13" font-family="Georgia,serif">{i+1:02d}</text><rect x="382" y="{y-11}" width="12" height="12" rx="2" fill="{colors[i%6]}"/><text x="404" y="{y}" fill="#1a1a2e" font-size="17" font-family="Georgia,serif">{k}</text><text x="560" y="{y}" fill="#c73e1d" font-size="16" font-weight="bold" font-family="Georgia,serif">{p:.1f}%</text>'
    a+=p/100*360
grooves=''.join(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="#1a1a2e" stroke-opacity="0.08"/>' for rad in (140,150,160))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="340" viewBox="0 0 680 340">
<rect width="680" height="340" rx="4" fill="#fbf7ee"/><rect x="12" y="12" width="656" height="316" fill="none" stroke="#1a1a2e" stroke-opacity="0.25"/>
<circle cx="{cx}" cy="{cy}" r="162" fill="#f7f2e7"/>
{grooves}
<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="24s" repeatCount="indefinite"/>
{"".join(parts)}</g>
<circle cx="{cx}" cy="{cy}" r="34" fill="#c73e1d"/>
<circle cx="{cx}" cy="{cy}" r="7" fill="#fbf7ee"/>
<text x="350" y="52" fill="#1a1a2e" font-size="15" letter-spacing="4" font-family="Georgia,serif">SIDE A · LANGUAGES</text>
{legend}
<text x="350" y="322" fill="#9a8f7a" font-size="12" font-family="Georgia,serif">84 BPM · moving at my own pace</text>
</svg>'''
open('languages.svg','w').write(svg); print(items)
