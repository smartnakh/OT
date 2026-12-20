import re
def parse(path):
    out=[];txt=open(path,encoding='utf-8').read()
    for blk in re.split(r'\n\s*\n',txt):
        m=re.search(r'(\d+):(\d+):(\d+\.\d+)\s+-->\s+(\d+):(\d+):(\d+\.\d+)',blk)
        if not m: continue
        g=[float(x) for x in m.groups()]
        s=g[0]*3600+g[1]*60+g[2]; e=g[3]*3600+g[4]*60+g[5]
        body=blk[m.end():].strip()
        spk=None
        v=re.match(r'<v ([^>]+)>',body)
        if v: spk=v.group(1); body=body[v.end():]
        body=re.sub(r'<[^>]+>','',body).replace('\n',' ').strip()
        out.append(dict(s=s,e=e,text=body,spk=spk,raw=blk))
    return out
