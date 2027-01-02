import json,urllib.request,urllib.parse,datetime,re
def zh_desc(name,desc):
    if name in DESC_ZH: return DESC_ZH[name]
    try:
        u='https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=zh-CN&dt=t&q='+urllib.parse.quote(desc)
        req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
        data=json.load(urllib.request.urlopen(req,timeout=20))
        return ''.join(x[0] for x in data[0] if x[0]) or desc
    except Exception:
        return desc
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'kison','Accept':'application/vnd.github+json'})
    return json.load(urllib.request.urlopen(req,timeout=30))
repos=get('https://api.github.com/users/Nanyangvibecoding/repos?sort=pushed&per_page=30&type=owner')
own=[r for r in repos if not r['fork'] and r['name'] not in ('Nanyangvibecoding','blog-comments','wakatime-box-runner')]
DESC_ZH={'FirstSignal':'极简 AI 垂直信号雷达，支持 macOS 与 Windows。','velvet-dl':'VelvetDL — 11 个站点一键成人视频下载器。'}
blocks=[];blocks_zh=[]
for i,r in enumerate(own[:6],1):
    desc=(r['description'] or '').strip()
    desc=re.sub(r'^[^\w]+','',desc)
    desc=desc.split('. ')[0].rstrip('.')+'.'
    if len(desc)>110: desc=desc[:107]+'…'
    date=datetime.datetime.fromisoformat(r['pushed_at'].replace('Z','+00:00')).strftime('%b %d, %Y')
    blocks.append(f"#### {i:02d} — [{r['name']}]({r['html_url']})\n\n*{desc}*\n\n<sub>{r['language'] or ''} · Updated {date}</sub>")
    d=datetime.datetime.fromisoformat(r['pushed_at'].replace('Z','+00:00'))
    blocks_zh.append(f"#### {i:02d} — [{r['name']}]({r['html_url']})\n\n*{zh_desc(r['name'],desc)}*\n\n<sub>{r['language'] or ''} · 更新于 {d.year} 年 {d.month} 月 {d.day} 日</sub>")
body="\n\n".join(blocks);body_zh="\n\n".join(blocks_zh)
for fn in ('README.md','README.zh-CN.md'):
 s=open(fn).read()
 foot='常驻在线 — [xyf.dpdns.org](https://xyf.dpdns.org) · [博客](https://blog.xyf.dpdns.org)' if 'zh' in fn else 'Always live — [xyf.dpdns.org](https://xyf.dpdns.org) · [Blog](https://blog.xyf.dpdns.org)'
 new=f"<!--START_SECTION:now-->\n{body_zh if 'zh' in fn else body}\n\n<sub>{foot}</sub>\n<!--END_SECTION:now-->"
 s=re.sub(r'<!--START_SECTION:now-->.*?<!--END_SECTION:now-->',new,s,flags=re.S)
 open(fn,'w').write(s); print(body)
