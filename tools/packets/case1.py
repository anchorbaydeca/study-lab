import json, re, sys
sys.path.insert(0,'.')
from case1_pis import M
import gen
R='/home/claude/study-lab'
# 1. verify wording against official lists
def clean(s):
    s=s.replace('ﬀ','ff').replace('ﬁ','fi').replace('ﬂ','fl').replace('ﬃ','ffi').replace('’',"'").replace('“','"').replace('”','"')
    s=re.sub(r'(?<=[a-z])[5:(](?=[a-z])','ti',s); s=s.replace('wriU','writ').replace('leU','lett').replace('paUern','pattern')
    return re.sub(r'\s+',' ',s)
official=' '.join(clean(open(f'pi/{f}.txt').read()) for f in ['core','mkt','fin','ht','ent','bma'])+' '+clean(open('pi/pfl2.txt').read())
bad=[(k,p) for k,v in M.items() for p,_ in v if p not in official]
print('not found verbatim:',bad)
d=json.load(open(f'{R}/data/roleplays.json'))
EV={e['ev']:e for e in d['events']}
KIND={'principles':'P','pfl':'PFL','tdm':'TDM','series':'IS'}
CL={'marketing':'Marketing','finance':'Finance','hospitality':'Hospitality and Tourism','bma':'Business Management and Administration','entrepreneurship':'Entrepreneurship','pfl':'Personal Financial Literacy'}
strip=lambda s:re.sub(r'^(the|a|an) ','',s)
cases=[]
for c in d['cases']:
    if c['id'] not in M: continue
    c['pis']=[p for p,_ in M[c['id']]]; c['look']=[l for _,l in M[c['id']]]
    e=EV[c['ev']]; role=strip(c['you']); judge=strip(c['judge'])
    jt=re.split(r' of | who ',judge)[0]
    cases.append(dict(code=c['ev'],file=c['id'],name=e['name'],kind=KIND[e['type']],cluster=CL[e['cl']],area=c['area'],company=c['company'],
        role=role[0].upper()+role[1:],judge=judge[0].upper()+judge[1:],jt=jt,setting=c['where'],sit=c['situation'],task=c['ask'],
        discuss=c.get('discuss'),pis=c['pis'],sample=c['sample'],look=c['look'],qs=list(zip(c['jq'],c['jqa']))))
json.dump(d,open(f'{R}/data/roleplays.json','w'),ensure_ascii=False,indent=1)
gen.run(cases)
print(len(cases),'cases rebuilt')
