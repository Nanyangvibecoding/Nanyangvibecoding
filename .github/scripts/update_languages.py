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
cx,cy,R,r=150,180,140,116
parts=[];a=-90
for i,(k,p) in enumerate(items):
    sweep=max(p/100*360-1.2,1);a2=a+sweep
    def pt(ang,rad): return f"{cx+rad*math.cos(math.radians(ang)):.1f},{cy+rad*math.sin(math.radians(ang)):.1f}"
    large=1 if sweep>180 else 0
    parts.append(f'<path d="M{pt(a,R)} A{R},{R} 0 {large} 1 {pt(a2,R)} L{pt(a2,r)} A{r},{r} 0 {large} 0 {pt(a,r)} Z" fill="{colors[i%6]}"/>')
    a+=p/100*360
grooves=''.join(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="#f6f0e2" stroke-opacity="0.10"/>' for rad in range(r+14,R+34,9))
legend=''
for i,(k,p) in enumerate(items):
    y=118+i*34
    legend+=f'<text x="356" y="{y}" fill="#9a8f7a" font-size="12" font-family="Georgia,serif">{i+1:02d}</text><rect x="386" y="{y-10}" width="10" height="10" fill="{colors[i%6]}"/><text x="408" y="{y}" fill="#1c1a17" font-size="17" font-family="Georgia,serif">{k}</text><line x1="520" y1="{y-4}" x2="586" y2="{y-4}" stroke="#1c1a17" stroke-opacity="0.18" stroke-dasharray="1 4"/><text x="592" y="{y}" fill="#c73e1d" font-size="16" font-family="Georgia,serif">{p:.1f}</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="340" viewBox="0 0 680 340">
<rect width="680" height="340" fill="#f6f0e2"/>
<circle cx="{cx}" cy="{cy}" r="{R+36}" fill="#201d18"/>
{grooves}
<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="28s" repeatCount="indefinite"/>{"".join(parts)}</g>
<circle cx="{cx}" cy="{cy}" r="30" fill="#c73e1d"/><circle cx="{cx}" cy="{cy}" r="6" fill="#f6f0e2"/>
<text x="356" y="58" fill="#1c1a17" font-size="44" font-style="italic" font-family="Georgia,serif">Languages</text>
<text x="358" y="82" fill="#9a8f7a" font-size="11" letter-spacing="3" font-family="Georgia,serif">TRACKLIST · SIDE A</text>
<line x1="356" y1="94" x2="630" y2="94" stroke="#1c1a17" stroke-opacity="0.35"/>
{legend}
<text x="356" y="322" fill="#9a8f7a" font-size="11" font-family="Georgia,serif">moving at my own pace</text>
<rect x="646" y="0" width="34" height="340" fill="#c73e1d"/><text x="668" y="170" fill="#f6f0e2" font-size="14" letter-spacing="6" font-family="Georgia,serif" transform="rotate(90 668 170)" text-anchor="middle">SIDE A — 84 BPM</text>
</svg>'''
open('languages.svg','w').write(svg); print(items)
