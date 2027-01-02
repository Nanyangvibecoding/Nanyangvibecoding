import json,urllib.request,datetime,re
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'kison','Accept':'application/vnd.github+json'})
    return json.load(urllib.request.urlopen(req,timeout=30))
repos=get('https://api.github.com/users/Nanyangvibecoding/repos?sort=pushed&per_page=30&type=owner')
own=[r for r in repos if not r['fork'] and r['name'] not in ('Nanyangvibecoding','blog-comments','wakatime-box-runner')]
rows=[]
for r in own[:6]:
    d=r['pushed_at'][:10]
    desc=(r['description'] or '').strip()
    if len(desc)>90: desc=desc[:87]+'…'
    lang=r['language'] or ''
    rows.append(f"| {d} | [{r['name']}]({r['html_url']}) | {desc} | {lang} |")
table="| Updated | Project | What | Stack |\n|---|---|---|---|\n"+"\n".join(rows)
s=open('README.md').read()
new=f"<!--START_SECTION:now-->\n{table}\n\n🌐 Always live: [xyf.dpdns.org](https://xyf.dpdns.org) · ✍️ [Blog](https://blog.xyf.dpdns.org)\n<!--END_SECTION:now-->"
if '<!--START_SECTION:now-->' in s:
    s=re.sub(r'<!--START_SECTION:now-->.*?<!--END_SECTION:now-->',new,s,flags=re.S)
else:
    s=re.sub(r'\*\*Now Building\*\*.*?(?=<div align=center>)',f"**Now Building**\n\n{new}\n\n",s,flags=re.S)
open('README.md','w').write(s); print(table)
