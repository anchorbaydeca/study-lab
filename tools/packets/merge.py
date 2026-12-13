import json, re, shutil, sys, pymupdf
sys.path.insert(0,'.')
from cases import CASES
R='/home/claude/study-lab'
d=json.load(open(f'{R}/data/roleplays.json'))
meta=json.load(open('meta_nw.json'))
lc=lambda s:s[0].lower()+s[1:]
EVT={e['ev']:e for e in d['events']}
if 'MCS' not in EVT:
    i=[e['ev'] for e in d['events']].index('SEM')
    d['events'].insert(i,{'ev':'MCS','name':'Marketing Communications Series','cl':'marketing','type':'series','areas':['Promotion']})
    EVT={e['ev']:e for e in d['events']}
norm=lambda s:s.lower().replace('resources','resource')
def scen(ev,area):
    e=EVT[ev]
    if e['type']!='series' or len(e['areas'])<2: return None,area
    for i,a in enumerate(e['areas']):
        if norm(a)==norm(area): return i+1,a
    return None,area
def opener(jt,team): return f"The {jt} will greet {'your team' if team else 'you'} and ask to hear your ideas. After you present and answer two questions, the {jt} will end the role-play by thanking you for your work."
TITLES={'ASM':'No surprises at the service counter','BFS':'Before the next fake invoice','BLTDM':'Safe after dark','BTDM':'Buying for a cautious holiday','FTDM':'Banking on falling rates',
 'HTDM':'Making winter pay','TTDM':'Winter on the Water','PEN':'From shoebox to bank loan','PHT':'The wrong dinner','PMK':'Your best night out','PFL':'Covering the first apartment',
 'PBM':'Northwood DECA Day: A first-year growth plan','AAM':'Northwood DECA Day: The commuter line','MCS':'Northwood DECA Day: Launching e-bikes','SEM':"Northwood DECA Day: Next season's fans",
 'PFN':'Northwood DECA Day: Careers in Finance Night','STDM':'Northwood DECA Day: Filling Harbor Lights','ENT':'Northwood DECA Day: Choosing the next venture','FMS':'Northwood DECA Day: The FreshWay Kitchen launch',
 'ETDM':"Northwood DECA Day: Trailhead's first marketing plan",'MTDM':'Northwood DECA Day: Taking Halcyon global','BSM':'Northwood DECA Day: Is the medical market real?','HRM':'Northwood DECA Day: Staffing the new location'}
JQ={'BSM':(["Why not just send the survey? It's free and fast.","What would the research have to show for you to recommend entering the medical market?"]),
    'HRM':(["Managers say they don't have time for a long orientation in a busy restaurant. What do you say?","Many of these hires are 16 and 17. What do we need to keep in mind?"])}
new=[]
def nextn(ev): return max([c['n'] for c in d['cases'] if c['ev']==ev]+[0])+1
d['cases']=[c for c in d['cases'] if not c.get('src')=='claude-bc']  # idempotent
for c in CASES:
    ev=c['code']; team=c['kind']=='TDM'; n=nextn(ev); sc,area=scen(ev,c['area'])
    x={'id':f'{ev}-{n}','ev':ev,'n':n,'area':area,'title':TITLES[ev],'company':c['company'],'you':(lc(c['role']) if team else 'the '+lc(c['role'])),
       'judge':'the '+lc(c['judge']),'where':c['setting'],'situation':c['sit'],'ask':c['task'],'open':opener(c['jt'],team),'pis':c['pis'],'src':'claude-bc'}
    if sc: x['scenario']=sc
    if team and c.get('discuss'): x['discuss']=c['discuss']
    if c.get('qs'): x['jq']=[q for q,_ in c['qs']]; x['jqa']=[a for _,a in c['qs']]; x['sample']=c['sample']; x['look']=c['look']
    elif ev in JQ: x['jq']=JQ[ev]
    d['cases'].append(x); new.append((x['id'],f'out/{ev}-practice-case.pdf',f'out/{ev}-judge-packet.pdf'))
# Northwood cases from PDFs
for ev in ['PBM','AAM','MCS','SEM','PFN','STDM','ENT','FMS','ETDM','MTDM']:
    s=pymupdf.open(f'src/{ev}_student.pdf'); j=pymupdf.open(f'src/{ev}_judge.pdf')
    bl=[b[4].replace('\n',' ').strip() for b in s[2].get_text('blocks') if 60<b[1]<740]
    m=re.match(r'You are (.+?)\. The (.+?) is your judge\. Setting: (.+?)\.?$',bl[0]); you,judge,where=m.groups()
    ti=bl.index('YOUR TASK'); sit=bl[1:ti]; ask=bl[ti+1]
    team=EVT[ev]['type']=='tdm'; disc=None
    di=[i for i,b in enumerate(bl) if 'WANTS YOUR TEAM TO DISCUSS' in b]
    if di:
        disc=[]
        for b in bl[di[0]+1:]:
            if b.startswith('You will have') or b.startswith('The role-play') or b=='NOTES': break
            disc.append(b)
    jtm=re.search(r'The (.+?) \(judge\)',' '.join(sit)) ; jt=jtm.group(1) if jtm else lc(judge)
    p2=s[1].get_text(); pis=[re.sub(r'\s+',' ',x).strip() for x in re.findall(r'^\d\. (.+)$',p2,re.M)]
    jt1=re.sub(r'\s+',' ',j[0].get_text()); jq=re.findall(r'\d\. ([^?]+\?)',jt1.split('REQUIRED JUDGE QUESTIONS')[1])[:2]
    n=nextn(ev); sc,area=scen(ev,meta[ev]['area'])
    you2=you if team else you
    x={'id':f'{ev}-{n}','ev':ev,'n':n,'area':area,'title':TITLES[ev],'company':meta[ev]['company'],'you':re.sub(r'^the ','',you) if team else you,'judge':'the '+judge,'where':where,
       'situation':sit,'ask':ask,'open':opener(jt,team),'pis':pis,'jq':jq,'src':'claude-bc'}
    if sc: x['scenario']=sc
    if disc: x['discuss']=disc
    d['cases'].append(x); new.append((x['id'],f'out/{ev}-practice-case.pdf',f'out/{ev}-judge-packet.pdf'))
order={e['ev']:i for i,e in enumerate(d['events'])}
d['cases'].sort(key=lambda c:(order[c['ev']],c['n']))
json.dump(d,open(f'{R}/data/roleplays.json','w'),ensure_ascii=False,indent=1)
for cid,sp,jp in new:
    shutil.copy(sp,f'{R}/pdf/roleplays/{cid}-student.pdf'); shutil.copy(jp,f'{R}/pdf/roleplays/{cid}-judge.pdf')
print(len(d['events']),'events',len(d['cases']),'cases')
for c in d['cases']:
    if c.get('src'): print(c['id'],c.get('scenario'),c['area'],'|',c['you'],'|',c['judge'],'|',len(c['situation']),len(c['pis']),'disc' if c.get('discuss') else '', len(c.get('jq',[])))
