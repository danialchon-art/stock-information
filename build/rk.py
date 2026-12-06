import re,json
rk={'vol':[],'val':[],'risk':[]}
for l in open('rk_vv.txt'):
    p=l.strip().split('|')
    if p[0]=='A': rk['vol'].append(dict(t=p[2],n=p[3],p=float(p[4]),pct=float(p[5]),v=float(p[6]),cap=float(p[7])))
    else: rk['val'].append(dict(t=p[2],n=p[3],p=float(p[4]),pct=float(p[5]),v=float(p[6]),cap=float(p[7])))
txt=open('/tmp/claude-0/-home-claude/8343c0ee-669b-5f0c-a429-6fa5c8a9a674/tasks/af63cfb8524e16ade.output',encoding='utf8').read().replace('\\n','\n')
seen=set()
for m in re.finditer(r'(?m)^\s*(상폐확정|파산|상장요건미달|계속기업의문|희석)\|([^|\n]+)\|([^|\n]+)\|(\d\d/\d\d)\|([^|\n]{20,700})\|(높음|중간)\|(https?://[^\s|"\\]+)',txt):
    c,t,n,d,s,lv,u=m.groups()
    k=(c,t,n)
    if k in seen: continue
    seen.add(k)
    if not re.fullmatch(r'[A-Z]{2,5}',t): t=''
    rk['risk'].append(dict(c=c,t=t,n=n,d=d,s=s,lv=lv,u=u))
json.dump(rk,open('rk.json','w'),ensure_ascii=False)
print(len(rk['vol']),len(rk['val']),len(rk['risk']))
