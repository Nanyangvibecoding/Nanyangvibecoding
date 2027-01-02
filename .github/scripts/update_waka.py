import json,urllib.request,re,datetime
req=urllib.request.Request('https://api.github.com/gists/5aee465ef8f51bcddc0bbed07ff52ed4',headers={'User-Agent':'kison'})
gist=json.load(urllib.request.urlopen(req,timeout=30))
c=list(gist['files'].values())[0]['content']
def grab(label):
    m=re.search(label+r'\.+ *(.+)',c); return m.group(1).strip() if m else ''
def fmt(v):
    m=re.match(r'(.+?)\.+([\d.]+%)',v); return f"{m.group(1).strip()} ({m.group(2)})" if m else v
model,editor=fmt(grab('Model')),fmt(grab('Editor'))
tin,tout=grab('Tokens in'),grab('Tokens out')
def num(s):
    m=re.match(r'([\d.]+)([KM]?)',s); v=float(m.group(1)); return v*(1000 if m.group(2)=='K' else 1000000 if m.group(2)=='M' else 1)
total=num(tin)+num(tout); total_s=f"{total/1000:.1f}K" if total<1000000 else f"{total/1000000:.2f}M"
for fn in ('README.md','README.zh-CN.md'):
 s=open(fn).read()
 s=re.sub(r'(Top AI Model|主力 AI 模型): .*',lambda m:f'{m.group(1)}: {model}',s)
 s=re.sub(r'(Top Editor|主力编辑器): .*',lambda m:f'{m.group(1)}: {editor}',s)
 s=re.sub(r'(Tokens In|输入 Tokens): .*',lambda m:f'{m.group(1)}: {tin}',s)
 s=re.sub(r'(Tokens Out|输出 Tokens): .*',lambda m:f'{m.group(1)}: {tout}',s)
 s=re.sub(r'(Total Tokens|总 Tokens): .*',lambda m:f'{m.group(1)}: {total_s}',s)
 now=datetime.datetime.now(datetime.timezone.utc).strftime('%d/%m/%Y %H:%M:%S')
 s=re.sub(r'(Last Updated on|最后更新于) .*',lambda m:f'{m.group(1)} {now} UTC',s)
 open(fn,'w').write(s); print(model,editor,tin,tout,total_s)
