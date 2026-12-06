import re,json,glob
ids=['a35f0975ebdfb96e7','a7628c92932e500d8','a71144c6bc046bca4','a0ad9af062a7b6248','a865f89ddabbd9f52','a337ec37acf31a126']
FS={};HX={}
def num(x):
    x=x.strip().replace(',','').replace('$','').replace('%','')
    if not x: return None
    try: return float(x)
    except: return x
for a in ids:
    try: txt=open(f'/tmp/claude-0/-home-claude/8343c0ee-669b-5f0c-a429-6fa5c8a9a674/tasks/{a}.output',encoding='utf8').read().replace('\\n','\n')
    except: continue
    for m in re.finditer(r'(?m)^\s*F\|([A-Z.]{1,6})\|([^\n"]*)',txt):
        p=m.group(2).split('|')
        p+=['']*(13-len(p))
        FS[m.group(1)]=dict(sh=num(p[0]),cap=num(p[1]),pe=num(p[2]),pb=num(p[3]),ps=num(p[4]),roe=num(p[5]),cash=num(p[6]),debt=num(p[7]),si=num(p[8]),sp=num(p[9]),sa=p[10].strip(),wt=p[11].strip(),as_=p[12].strip())
    for m in re.finditer(r'(?m)^\s*H\|([A-Z.]{1,6})\|([^\n"]*)',txt):
        rows=[]
        for it in m.group(2).split(','):
            q=it.strip().split(':')
            if len(q)>=2 and re.fullmatch(r'\d{4}-\d\d-\d\d',q[0]):
                try: rows.append([q[0],float(q[1].replace('$','')),float(q[2].replace(',','')) if len(q)>2 and q[2] else 0])
                except: pass
        if len(rows)>=5: HX[m.group(1)]=rows
for v in FS.values():
    v['as']=v.pop('as_')
    for k in list(v):
        if v[k] in (None,''): v[k]=None
json.dump(FS,open('fs.json','w'),ensure_ascii=False);json.dump(HX,open('hx.json','w'),ensure_ascii=False)
print(len(FS),len(HX))
