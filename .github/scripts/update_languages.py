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
colors=['#c9973a','#c73e1d','#3a6ea5','#b08968','#7d6ba8','#5a9367']
cx,cy,R,r=168,182,94,76
parts=[];a=-90
for i,(k,p) in enumerate(items):
    sweep=max(p/100*360-1.2,1);a2=a+sweep
    def pt(ang,rad): return f"{cx+rad*math.cos(math.radians(ang)):.1f},{cy+rad*math.sin(math.radians(ang)):.1f}"
    large=1 if sweep>180 else 0
    parts.append(f'<path d="M{pt(a,R)} A{R},{R} 0 {large} 1 {pt(a2,R)} L{pt(a2,r)} A{r},{r} 0 {large} 0 {pt(a,r)} Z" fill="{colors[i%6]}"/>')
    a+=p/100*360
grooves=''.join(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="#f6f0e2" stroke-opacity="{0.12 if (rad//3)%2 else 0.066:.3f}" stroke-width="0.7"/>' for rad in range(36,R+22,3))
legend=''
for i,(k,p) in enumerate(items):
    y=118+i*34
    legend+=f'<text x="356" y="{y}" fill="#8a7c64" font-size="12" font-family="Georgia,serif">{i+1:02d}</text><rect x="386" y="{y-10}" width="10" height="10" fill="{colors[i%6]}"/><text x="408" y="{y}" fill="#1c1a17" font-size="17" font-family="Georgia,serif">{k}</text><line x1="520" y1="{y-4}" x2="586" y2="{y-4}" stroke="#1c1a17" stroke-opacity="0.24" stroke-dasharray="1 4"/><text x="592" y="{y}" fill="#c73e1d" font-size="16" font-family="Georgia,serif">{p:.1f}</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="340" viewBox="0 0 680 340">
<defs><radialGradient id="disc" cx="38%" cy="34%"><stop offset="0%" stop-color="#3a362f"/><stop offset="55%" stop-color="#211e1a"/><stop offset="100%" stop-color="#14120f"/></radialGradient>
<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#fff" stop-opacity="0.20"/><stop offset="45%" stop-color="#fff" stop-opacity="0"/><stop offset="100%" stop-color="#fff" stop-opacity="0.10"/></linearGradient><clipPath id="panelclip"><rect x="336" y="18" width="330" height="304" rx="16"/></clipPath></defs>
<rect x="336" y="18" width="330" height="304" rx="16" fill="#f7f1e3" fill-opacity="0.96" stroke="#1c1a17" stroke-opacity="0.22"/>
<g clip-path="url(#panelclip)"><rect x="636" y="18" width="30" height="304" fill="#c73e1d"/></g>
<text x="653" y="170" fill="#f6f0e2" font-size="13" letter-spacing="5" font-family="Georgia,serif" transform="rotate(90 653 170)" text-anchor="middle">SIDE A — 84 BPM</text>
<circle cx="{cx+3}" cy="{cy+6}" r="{R+24}" fill="#000" fill-opacity="0.16"/>
<circle cx="{cx}" cy="{cy}" r="{R+24}" fill="url(#disc)" stroke="#f6f0e2" stroke-opacity="0.28" stroke-width="1.2"/>
{grooves}
<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="28s" repeatCount="indefinite"/>{"".join(parts)}</g>
<circle cx="{cx}" cy="{cy}" r="{R+24}" fill="url(#sheen)"/>
<circle cx="{cx}" cy="{cy}" r="34" fill="#c73e1d"/><circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="#f6f0e2" stroke-opacity="0.35"/>
<circle cx="{cx}" cy="{cy}" r="27" fill="none" stroke="#f6f0e2" stroke-opacity="0.5" stroke-dasharray="2 3"/>
<text x="{cx}" y="{cy-10}" fill="#f6f0e2" font-size="8" letter-spacing="2" text-anchor="middle" font-family="Georgia,serif">SIDE A</text>
<text x="{cx}" y="{cy+18}" fill="#f6f0e2" font-size="8" letter-spacing="1" text-anchor="middle" font-family="Georgia,serif">84 BPM</text>
<circle cx="{cx}" cy="{cy}" r="5" fill="#f6f0e2"/><circle cx="{cx}" cy="{cy}" r="5" fill="none" stroke="#1c1a17" stroke-opacity="0.3"/>
<path d="M{cx} {cy} L{cx+86} {cy-92} A120 120 0 0 1 {cx+104} {cy-40} Z" fill="#ffffff" fill-opacity="0.07"/>
<g stroke="#8a7f6a" stroke-width="5" stroke-linecap="round"><line x1="292" y1="52" x2="238" y2="118"/></g>
<circle cx="292" cy="52" r="13" fill="#2a2722"/><circle cx="292" cy="52" r="5" fill="#c9b896"/>
<rect x="228" y="112" width="20" height="10" rx="2" fill="#c73e1d" transform="rotate(48 238 117)"/>
<text x="356" y="62" fill="#1c1a17" font-size="43" font-style="italic" font-family="Georgia,serif">Languages</text>
<text x="358" y="84" fill="#8a7c64" font-size="11" letter-spacing="3" font-family="Georgia,serif">TRACKLIST · SIDE A</text>
<line x1="356" y1="96" x2="612" y2="96" stroke="#1c1a17" stroke-opacity="0.35"/>
{legend}
<text x="356" y="310" fill="#8a7c64" font-size="11" font-family="Georgia,serif">CAT. NO. KISON-84 · moving at my own pace</text>
</svg>'''
open('languages.svg','w').write(svg); print(items)
