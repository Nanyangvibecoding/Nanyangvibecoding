import json,urllib.request,datetime,re
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'kison','Accept':'application/vnd.github+json'})
    return json.load(urllib.request.urlopen(req,timeout=30))
repos=get('https://api.github.com/users/Nanyangvibecoding/repos?sort=pushed&per_page=30&type=owner')
own=[r for r in repos if not r['fork'] and r['name'] not in ('Nanyangvibecoding','blog-comments','wakatime-box-runner')]
icons={'FirstSignal':'📡','velvet-dl':'⬇️'}
now=datetime.datetime.now(datetime.timezone.utc)
blocks=[]
for r in own[:6]:
    pushed=datetime.datetime.fromisoformat(r['pushed_at'].replace('Z','+00:00'))
    days=(now-pushed).days
    when='today 🔥' if days==0 else 'yesterday' if days==1 else f'{days} days ago'
    desc=(r['description'] or '').strip()
    icon=icons.get(r['name'],'🛠️')
    stars=f" · ⭐ {r['stargazers_count']}" if r['stargazers_count'] else ''
    blocks.append(f"### {icon} [{r['name']}]({r['html_url']}) · `{when}`{stars}\n\n{desc}\n\n`{r['language'] or ''}` · last push {r['pushed_at'][:10]}")
body="\n\n---\n\n".join(blocks)
s=open('README.md').read()
new=f"<!--START_SECTION:now-->\n{body}\n\n🌐 Always live: [xyf.dpdns.org](https://xyf.dpdns.org) · ✍️ [Blog](https://blog.xyf.dpdns.org)\n<!--END_SECTION:now-->"
s=re.sub(r'<!--START_SECTION:now-->.*?<!--END_SECTION:now-->',new,s,flags=re.S)
open('README.md','w').write(s); print(body)
