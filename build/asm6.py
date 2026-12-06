import json
t=open('template12.html',encoding='utf8').read()
data=open('data.js',encoding='utf8').read();eng=open('engine.js',encoding='utf8').read()
c=open('catalyst.html',encoding='utf8').read()
news=c[c.index('const S="https://www.sec.gov/Archives/edgar/data/'):c.index('function draw(){')]
for k,v in (('/*__DATA__*/',data),('/*__ENGINE__*/',eng),('/*__NEWS__*/',news)): t=t.replace(k,v)
n=json.load(open('news.json',encoding='utf8'))
j=lambda x:json.dumps(x,ensure_ascii=False).replace('</','<\\/')
t=t.replace('/*__NEWS24__*/[]',j(n['NEWS24'])).replace('/*__NEWS7__*/[]',j(n['NEWS7'])).replace('/*__UNI__*/[]',j(json.load(open('uni2.json',encoding='utf8'))))
t=t.replace('/*__RK__*/{vol:[],val:[],risk:[]}',j(json.load(open('rk.json',encoding='utf8'))))
t=t.replace('/*__FS__*/{}',j(json.load(open('fs.json',encoding='utf8')))).replace('/*__HX__*/{}',j(json.load(open('hx.json',encoding='utf8'))))
t=t.replace('/*__NX__*/{}',j(json.load(open('nx.json',encoding='utf8'))))
open('page12.html','w',encoding='utf8').write(t);print(len(t),'__' in t and t.count('/*__'))
