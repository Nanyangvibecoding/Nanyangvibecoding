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
 s=re.sub(r'Top AI Model: .*',f'Top AI Model: {model}',s)
 s=re.sub(r'Top Editor: .*',f'Top Editor: {editor}',s)
 s=re.sub(r'Tokens In: .*',f'Tokens In: {tin}',s)
 s=re.sub(r'Tokens Out: .*',f'Tokens Out: {tout}',s)
 s=re.sub(r'Total Tokens: .*',f'Total Tokens: {total_s}',s)
 now=datetime.datetime.now(datetime.timezone.utc).strftime('%d/%m/%Y %H:%M:%S')
 s=re.sub(r'Last Updated on .*',f'Last Updated on {now} UTC',s)
 open(fn,'w').write(s); print(model,editor,tin,tout,total_s)
