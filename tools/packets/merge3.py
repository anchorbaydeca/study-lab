# Adds the set-3 cases (Dec 12, 2026) to data/roleplays.json and copies their PDFs.
import json, shutil, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cases3a import CASES3A
from cases3b import CASES3B
from cases_p2 import CASESP2
EXPLAIN = {'PBM-3', 'PFN-3', 'PEN-2', 'PMK-2'}
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)) + '/out'
d = json.load(open(f'{R}/data/roleplays.json'))
have = {c['id'] for c in d['cases']}
lc = lambda s: s[0].lower() + s[1:]
for c in CASES3A + CASES3B + CASESP2:
    team = c['kind'] == 'TDM'
    who = 'your team' if team else 'you'
    x = dict(id=c['file'], ev=c['code'], n=int(c['file'].split('-')[1]), area=c['area'], title=c['title'], company=c['company'],
             you='the ' + lc(c['role']) if not c['role'].lower().startswith(('co-', 'marketing team', 'marketing consult')) else lc(c['role']),
             judge='the ' + lc(c['judge']), where=c['setting'], situation=c['sit'], ask=c['task'],
             open=f"The {c['jt']} will greet {who} and ask to hear your ideas. After you present and answer two questions, the {c['jt']} will end the role-play by thanking {who} for your work.",
             pis=c['pis'], jq=[q for q, _ in c['qs']], jqa=[a for _, a in c['qs']], sample=c['sample'], look=c['look'], src='claude-d7')
    if c['file'] in EXPLAIN:
        x['open'] = f"The {c['jt']} will greet you and ask you to explain. After you explain and answer two questions, the {c['jt']} will end the role-play by thanking you."
        x['src'] = 'claude-d7'
    if c.get('scenario'): x['scenario'] = c['scenario']
    if c.get('discuss'): x['discuss'] = c['discuss']
    d['cases'] = [y for y in d['cases'] if y['id'] != x['id']] + [x]
    shutil.copy(f"{OUT}/{c['file']}-practice-case.pdf", f"{R}/pdf/roleplays/{c['file']}-student.pdf")
    shutil.copy(f"{OUT}/{c['file']}-judge-packet.pdf", f"{R}/pdf/roleplays/{c['file']}-judge.pdf")
order = {e['ev']: i for i, e in enumerate(d['events'])}
d['cases'].sort(key=lambda c: (order[c['ev']], c['n']))
json.dump(d, open(f'{R}/data/roleplays.json', 'w'), ensure_ascii=False, indent=1)
print(len(d['cases']), 'cases')
