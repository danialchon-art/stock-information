import re,json,glob
nx={}
for a in ['a51e43a6b1474624b','a4d3c28a53adce0e9']:
    try: txt=open(f'/tmp/claude-0/-home-claude/8343c0ee-669b-5f0c-a429-6fa5c8a9a674/tasks/{a}.output',encoding='utf8').read().replace('\\n','\n').replace('\\"','"')
    except: continue
    for m in re.finditer(r'(?m)^\s*([A-Z]{2,5})\|(\d\d/\d\d|)\|([^|\n]{1,20})\|([^|\n]{3,120})\|([^|\n]{10,500})\|(호재|악재|중립)\|(https?://[^\s|"\\]+)',txt):
        t,d,k,h,s,v,u=m.groups(); nx.setdefault(t,{})[u]=[d,k,h,s,v,u]
out={t:list(d.values()) for t,d in nx.items()}
json.dump(out,open('nx.json','w'),ensure_ascii=False);print(len(out),sum(len(v) for v in out.values()),sorted(out))
