import os, sys, html, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cases import CASES
B = os.path.dirname(os.path.abspath(__file__)) + '/build'
os.makedirs(B, exist_ok=True)
E = html.escape
KIND = {'P': 'Principles of Business Administration Event', 'IS': 'Individual Series Event',
        'TDM': 'Team Decision Making Event', 'PFL': 'Personal Financial Literacy Event'}

CSS = """@font-face{font-family:Gotham;src:url(Gotham-Bold.ttf)}
@page{size:Letter;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Arial,Helvetica,sans-serif;color:#1a1a1a;font-size:8.4pt;line-height:1.45}
.pg{width:8.5in;height:11in;padding:.42in .5in .7in;position:relative;page-break-after:always;overflow:hidden}
.logo{position:absolute;top:.33in;right:.5in;width:1.2in}
.kick{font-family:Gotham,Arial;font-size:6pt;letter-spacing:2px;color:#cc0000;text-transform:uppercase;margin-top:4px}
h1{font-family:Gotham,Arial;font-size:17pt;line-height:1.08;text-transform:uppercase;margin-top:4px;max-width:5.4in}
.rb{width:.75in;height:3px;background:#cc0000;margin:6px 0 12px}
h2{font-family:Gotham,Arial;font-size:8.2pt;letter-spacing:.8px;text-transform:uppercase;border-bottom:1px solid #ddd;padding-bottom:4px;margin:13px 0 7px;display:flex;justify-content:space-between}
h2 .t{color:#cc0000}
p{margin-bottom:6px} ol,ul{margin:0 0 6px 16px} li{margin-bottom:2px}
.ft{position:absolute;left:.5in;right:.5in;bottom:.38in;display:flex;justify-content:space-between;font-family:Gotham,Arial;font-size:5.6pt;letter-spacing:1.6px;color:#999;text-transform:uppercase;border-top:1px solid #ddd;padding-top:6px}
.lab{font-family:Gotham,Arial;font-size:5.8pt;letter-spacing:1.4px;color:#cc0000;text-transform:uppercase}
.kv{width:100%;border-collapse:collapse}.kv td{border-bottom:1px solid #e3e3e3;padding:5px 0;vertical-align:top}.kv td:first-child{width:1.25in}
.meth{width:100%;border-collapse:collapse;border:1px solid #e3e3e3}.meth td{padding:8px 8px;border-bottom:1px solid #e3e3e3;vertical-align:middle}
.meth .n{font-family:Gotham,Arial;font-size:12pt;color:#cc0000;width:.35in;text-align:center}.meth .l{font-family:Gotham,Arial;font-size:6.6pt;width:1.3in;letter-spacing:.4px}
.meth .tm{font-family:Gotham,Arial;color:#cc0000;text-align:right;width:.6in;font-size:7pt}
.meth tr.hi td{background:#cc0000;color:#fff}.meth tr.hi .n,.meth tr.hi .tm{color:#fff}
.redbox{background:#cc0000;color:#fff;padding:9px 12px;margin:8px 0}.redbox .lab{color:#fff}
.redbox .wl{border-bottom:1px solid rgba(255,255,255,.75);height:.3in}
.pyr{display:grid;gap:6px;margin-top:6px}.pyr div{border:1px solid #e3e3e3;border-top:3px solid #cc0000;padding:5px 6px;font-size:7pt;color:#777}
.box{border:1px solid #e3e3e3;padding:8px 10px}.box .lab{display:block;margin-bottom:3px}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.ln{border-bottom:1px solid #c9c9c9;height:.27in}
.row{display:flex;align-items:flex-end;gap:8px;border-bottom:1px solid #e3e3e3;min-height:.3in;padding:4px 0}
.row .lab{width:1.05in;flex:none;padding-bottom:1px}.row .h{color:#999;font-size:7pt}
.chk{display:flex;gap:8px;align-items:flex-start;padding:5px 0;border-bottom:1px solid #eee}.chk i{flex:none;width:10px;height:10px;border:1.5px solid #cc0000;margin-top:2px}
.ev{border:1px solid #e3e3e3;margin-bottom:9px}.ev .hd{background:#f2f2f2;padding:5px 8px;font-weight:bold;font-size:7.6pt}.ev .hd b{color:#cc0000;font-family:Gotham,Arial;margin-right:6px}
.ev .r{display:flex;border-top:1px solid #e3e3e3;min-height:.31in}.ev .r .lab{width:1.05in;padding:6px 8px;border-right:1px solid #e3e3e3;flex:none}
.pink{background:#fbe6e6;border-left:3px solid #cc0000;padding:8px 12px;margin:10px 0}.pink .ttl{font-family:Gotham,Arial;font-size:7pt;letter-spacing:.8px;margin-bottom:3px}
table.t{width:100%;border-collapse:collapse;font-size:7.4pt}table.t th{background:#cc0000;color:#fff;font-family:Gotham,Arial;font-size:5.8pt;letter-spacing:1px;text-transform:uppercase;padding:5px 6px;text-align:center}
table.t td{border:1px solid #e3e3e3;padding:5px 6px;vertical-align:top}table.t td.k{font-weight:bold;width:2.2in}table.t td.c{white-space:nowrap;text-align:left;width:1.45in}table.t td.p{width:.5in}
.small{font-size:7pt;color:#777}
"""

def lc(s): return s[0].lower() + s[1:]
def page(kick, title, body, fl, fr, n):
    return (f'<div class="pg"><img class="logo" src="logo.png"><div class="kick">{E(kick)}</div><h1>{E(title)}</h1><div class="rb"></div>'
            f'{body}<div class="ft"><span>{E(fl)}</span><span>Page {n}</span></div></div>')
lines = lambda n: ''.join('<div class="ln"></div>' for _ in range(n))
def row(lab, hint='', n=1):
    return ''.join(f'<div class="row"><span class="lab">{E(lab) if i == 0 else ""}</span><span class="h">{E(hint) if i == 0 else ""}</span></div>' for i in range(n))

def student(c):
    code, team = c['code'], c['kind'] == 'TDM'
    np_ = len(c['pis']); tot = 9
    pres = 15 if team else 10; prep = 30 if team else 10
    fl = f'Anchor Bay DECA · {code} Practice Case'
    pg = []
    times = ['0:45', '1:30', '9–10 min', 'Inside each', '2:30'] if team else ['0:30', '1:00', '5–6 min', 'Inside each', '2:00']
    steps = [('Introduce', 'Greeting, name, role, purpose.'), ('The Answer', 'Situation, complication, your solution. Then forecast the indicators.'),
             ('The Reasoning', 'One indicator at a time. Open with the point, not its name. End each with a bridge back to the solution.'),
             ('The Evidence', 'Inside every indicator: Define, Explain, Connect, Above & Beyond.'), ('Summarize & Close', "Restate the solution, how you'd measure it, then thank the judge.")]
    meth = ''.join(f'<tr class="{"hi" if i == 1 else ""}"><td class="n">{i+1}</td><td class="l">{E(a.upper())}</td><td>{E(b)}</td><td class="tm">{t}</td></tr>' for i, ((a, b), t) in enumerate(zip(steps, times)))
    pyr = f'<div class="pyr" style="grid-template-columns:repeat({np_},1fr)">' + ''.join(f'<div><span class="lab">Indicator {i+1}</span><br>A reason your solution works</div>' for i in range(np_)) + '</div>'
    pg.append(page('Read this first', 'The Anchor Bay Method',
        '<p style="font-size:8.8pt">Say your solution first, then prove it layer by layer. The judge should hear your answer in the first minute; everything after that is proof.</p>'
        f'<table class="meth">{meth}</table><h2>Your Pyramid</h2>'
        '<div class="redbox" style="text-align:center"><span class="lab">The Answer: Your Solution</span><br>One sentence you could say out loud.</div>' + pyr +
        '<p style="margin-top:8px">Under each indicator sits its D-E-C-A: <b>Define</b> the term, <b>Explain</b> how it works, <b>Connect</b> it to this business, then go <b>Above &amp; Beyond</b> with a number, example or next step.</p>'
        '<h2>How to use this packet</h2><ol><li><b>The Case</b> and <b>Situation</b>: read twice, underline the ask.</li><li><b>Worksheet</b>: break the case down and write your solution in one sentence.</li>'
        '<li><b>Your Pyramid</b> and <b>The Evidence</b>: one opening line and one D-E-C-A per indicator.</li>'
        f'<li><b>Script Outline</b>: present out loud (up to {pres} minutes). Time yourself.</li><li><b>Partner Checklist</b>: a teammate, parent or friend gives you one strength and one fix.</li></ol>', fl, '', 1))
    # 2 the case
    instr = (f'<li>The event consists of {"a team" if team else "an individual"} role-play. You will have {prep} minutes to review this information and prepare your presentation, and up to {pres} minutes to present to the judge.</li>'
             f'<li>You may make notes to use during the presentation.{" Both team members must take part in the presentation." if team else ""}</li>'
             '<li>You will be evaluated on how well you demonstrate the performance indicators and career competencies listed below, and on your solution.</li>'
             '<li>Turn in all of your notes and event materials when you have completed the role-play.</li>')
    kv = ''.join(f'<tr><td class="lab">{a}</td><td>{E(b)}</td></tr>' for a, b in [('Career cluster', c['cluster']), ('Instructional area', c['area']), ('Company', c['company']), ('Your role', c['role']), ("Judge's role", c['judge'])])
    pg.append(page(f'{KIND[c["kind"]]} · Practice Case', c['name'],
        f'<table class="kv">{kv}</table><h2>Participant Instructions</h2><ul>{instr}</ul><h2>Performance Indicators</h2><ol>' + ''.join(f'<li>{E(p)}</li>' for p in c['pis']) + '</ol>'
        '<div class="g2" style="margin-top:10px"><div class="box"><span class="lab">Solution</span><b>Unique · Practical · Effective</b><p class="small" style="margin-top:4px">Stand out from other competitors, fit this business\'s budget and your role, and get the result the judge needs.</p></div>'
        '<div class="box"><span class="lab">Career Competencies</span><b>Critical Thinking · Communication · Decision Making</b><p class="small" style="margin-top:4px">Reason it through, speak clearly and with confidence, and commit to a choice.</p></div></div>', fl, '', 2))
    # 3 situation
    you = f'Your team serves as {lc(c["role"])}' if team else f'You are the {lc(c["role"])}'
    jt = c['jt']
    disc = ''
    if team and c.get('discuss'):
        disc = f'<p style="margin-top:8px"><b>THE {E(jt.upper())} WANTS YOUR TEAM TO DISCUSS:</b></p><ul>' + ''.join(f'<li>{E(d)}</li>' for d in c['discuss']) + '</ul>'
    close = (f'The role-play begins with {"your team" if team else "you"} in {E(c["setting"])}. The {E(jt)} (judge) will greet {"your team" if team else "you"} and {"ask you to explain" if c.get("explain") else "ask to hear your ideas"}. '
             f'After you have presented and answered the judge\'s questions, the judge will conclude the role-play by thanking you for your work.')
    pg.append(page(f'{code} · The Situation', c['company'],
        f'<p class="small">{E(you)}. The {E(lc(c["judge"]))} is your judge. Setting: {E(c["setting"])}.</p>' + ''.join(f'<p style="font-size:8.8pt">{E(s)}</p>' for s in c['sit']) +
        f'<div class="redbox"><span class="lab">Your Task</span><br><span style="font-size:8.8pt">{E(c["task"])}</span></div>{disc}<p>{close}</p><h2>Notes</h2>' + lines(9 if team else 12), fl, '', 3))
    # 4 worksheet
    we = "we'll" if team else "I'll"
    pg.append(page(f'{code} · Role-Play Worksheet', 'Break Down the Case',
        row('Your role') + row("Judge's role") + row('Where') + row('The ask', n=2) + row('Budget / limits') +
        '<div class="redbox"><span class="lab">Solution in one sentence</span><div class="wl"></div><div class="wl"></div></div>'
        '<h2>Situation · Complication · Solution · Forecast</h2>' + row('Situation', 'What is true right now?') + row('Complication', "What changed, or what's the problem?") +
        row('Solution', 'Your answer, said first.') + row('Forecast', f'"To get there, {we} ..." (name each indicator as a point)') +
        '<h2>Test your solution</h2><div class="g2"><div><div class="chk"><i></i><span><b>Unique:</b> would 15 competitors say this?</span></div><div class="chk"><i></i><span><b>Practical:</b> can I do this in my role, with this budget?</span></div></div>'
        '<div><div class="chk"><i></i><span><b>Effective:</b> does it fix the judge\'s problem?</span></div><div class="chk"><i></i><span><b>Measurable:</b> how would we know it worked?</span></div></div></div>', fl, '', 4))
    # 5 pyramid
    cards = ''.join(f'<div class="box" style="border-top:3px solid #cc0000;{"grid-column:1/-1;" if (np_ == 5 and i == 4) else ""}"><span class="lab">{i+1} · {E(p)}</span><span class="small">Opening line (the point, not the PI name):</span>{lines(3 if np_ == 5 else 4)}</div>' for i, p in enumerate(c['pis']))
    pg.append(page(f'{code} · The Anchor Bay Method', 'Your Pyramid',
        '<div class="redbox" style="text-align:center"><span class="lab">The Answer: Your Solution</span><div class="wl"></div><div class="wl"></div></div>'
        f'<div class="g2">{cards}</div><p style="margin-top:8px">Each card is one reason your solution works. Start each indicator with the sentence on its card, then prove it with D-E-C-A on the next page.</p>'
        '<h2>Bridges</h2><p class="small">End every indicator by tying it back to the solution: "And that\'s why ..."</p>' + lines(3), fl, '', 5))
    # 6-7 evidence
    labs = ['Open with the point', 'Define', 'Explain', 'Connect', 'Above & Beyond', 'Bridge'] + (['Who says it'] if team else [])
    ev = lambda i, p: f'<div class="ev"><div class="hd"><b>{i+1}</b>{E(p)}</div>' + ''.join(f'<div class="r"><span class="lab">{E(l)}</span><span></span></div>' for l in labs) + '</div>'
    first = 3
    pg.append(page(f'{code} · D-E-C-A', 'The Evidence (1 of 2)', ''.join(ev(i, p) for i, p in enumerate(c['pis'][:first])), fl, '', 6))
    pg.append(page(f'{code} · D-E-C-A', 'The Evidence (2 of 2)', ''.join(ev(i + first, p) for i, p in enumerate(c['pis'][first:])), fl, '', 7))
    # 8 script
    greet = (f'Good afternoon! My name is ____, this is my partner ____, and we\'re {lc(c["role"])} ...' if team else f'Good afternoon! My name is ____, and I\'m the {lc(c["role"])} ...')
    t1, t2, t3 = ('0:45 + 1:30', '9–10 min', '2:30') if team else ('0:30 + 1:00', '5–6 min', '2:00')
    pirows = ''.join(row(f'PI {i+1}{" · who" if team else ""}', p) for i, p in enumerate(c['pis']))
    pg.append(page(f'{code} · Script Outline', 'Present It',
        f'<h2>1–2 · Introduce and Answer <span class="t">{t1}</span></h2>' + row('Greet', greet) + row('Situation') + row('Complication') + row('Solution') + row('Forecast', f'To get there, {we} ...') +
        f'<h2>3–4 · Reasoning and Evidence <span class="t">{t2}</span></h2>' + pirows +
        f'<h2>5 · Summarize and Close <span class="t">{t3}</span></h2>' + row('Restate', '"So, to sum up ..."') + row('Measure', '"We\'ll know it\'s working when ..."') + row('Thank', '"Thank you for your time. What questions do you have?"') +
        '<div class="pink"><div class="ttl">BE READY FOR</div><ul><li>How you would measure whether your solution worked</li><li>The biggest risk in your plan and how you\'d reduce it</li><li>What it costs, and why it\'s worth it</li><li>What you would do first, tomorrow</li></ul></div>', fl, '', 8))
    # 9 checklist
    chks = ['Said the solution in the first minute', 'Forecast every indicator', 'Opened each indicator with the point, not its name', 'Defined, explained, connected and went above and beyond',
            'Bridged back to the solution', 'Summarized, measured and thanked the judge', f'Finished within {pres} minutes'] + (['Both partners spoke and the hand-offs were smooth'] if team else [])
    pg.append(page(f'{code} · Practice Round', 'Partner Checklist',
        '<p>Present to a teammate, parent or friend. They check each box, then give you one strength and one fix.</p>' + ''.join(f'<div class="chk"><i></i><span>{E(x)}</span></div>' for x in chks) +
        '<div class="g2" style="margin-top:14px"><div class="box"><span class="lab">One Strength</span><span class="small">Something a judge would score.</span>' + lines(4) + '</div>'
        '<div class="redbox" style="margin:0"><span class="lab">One Fix</span><br><span style="font-size:7pt">The one change that would help most.</span><div class="wl"></div><div class="wl"></div><div class="wl"></div><div class="wl"></div></div></div>'
        '<h2>Time</h2><div class="g2">' + row('Prep used') + row('Presentation') + '</div>', fl, '', 9))
    return ''.join(x.replace('<span>Page ', '<span>Page ').replace(f'Page {i+1}</span>', f'Page {i+1} of {tot}</span>') for i, x in enumerate(pg))

def judge(c):
    code, team = c['code'], c['kind'] == 'TDM'
    fl = f'Judge Packet · {code} Practice Case · Do not share with participants'
    pres = 15 if team else 10
    who = 'participants' if team else 'participant'
    pl = f'The participants are {lc(c["role"])}.' if team else f'The participant is the {lc(c["role"])}.'
    pg = []
    pg.append(page(f"Judge's Instructions · {code}", c['name'],
        f'<p><b>Your role:</b> {E(c["judge"])}{"" if c["company"].title().lower() in c["judge"].lower() else " of " + E(c["company"])}. {E(pl)}</p><h2>The Situation</h2>' + ''.join(f'<p>{E(s)}</p>' for s in c['sit']) +
        f'<p><b>The ask:</b> {E(c["task"])}</p><h2>How the role-play runs</h2><ol><li>Greet the {who} and {("ask him or her to explain" if c.get("explain") else ("ask to hear their ideas" if team else "ask to hear his or her ideas"))}.</li>'
        f'<li>Let {"them" if team else "the participant"} present without interrupting (up to {pres} minutes).</li><li>Ask both questions below, in order.</li><li>Thank {"them" if team else "the participant"} and close the role-play, then score.</li></ol>'
        '<div class="pink"><div class="ttl">REQUIRED JUDGE QUESTIONS</div><ol>' + ''.join(f'<li>{E(q)}</li>' for q, _ in c['qs']) + '</ol></div>', fl, '', 1))
    pg.append(page(f"Judge's Instructions · {code}", 'What to look for',
        f'<div class="redbox"><span class="lab">Sample Solution</span><br><span style="font-size:8pt">{E(c["sample"])}</span></div>'
        '<p class="small">A sample, not the only right answer. Reward any solution that is unique, practical and effective for this business.</p>'
        '<table class="t"><tr><th>Performance indicator</th><th>A strong response defines, explains, connects and goes above and beyond</th></tr>' +
        ''.join(f'<tr><td class="k">{i+1}. {E(p)}</td><td>{E(l)}</td></tr>' for i, (p, l) in enumerate(zip(c['pis'], c['look']))) + '</table>'
        '<h2>Strong answers to your questions</h2><table class="t"><tr><th>Question</th><th>Listen for</th></tr>' +
        ''.join(f'<tr><td class="k">Q{i+1}. {E(q)}</td><td>{E(a)}</td></tr>' for i, (q, a) in enumerate(c['qs'])) + '</table>', fl, '', 2))
    wt = {'P': ' In Principles events, the role-play is weighted two times the exam score.', 'TDM': " In Team Decision Making events, the role-play is one-third of the team's total score.", 'IS': '', 'PFL': ''}[c['kind']]
    lv = [('Novice', 'Little or no understanding; ideas are missing, wrong or not connected to the case.'), ('Developing', 'Basic understanding; defines terms but gives generic ideas with little application.'),
          ('Proficient', 'Clear understanding; explains and connects ideas to this business with sound reasoning.'), ('Exemplary', 'Deep, original application; connects every idea to the case and goes above and beyond.')]
    cat = [('Performance indicators', 'Each indicator is defined, explained, connected to the case and taken above and beyond.'),
           ('Solution', '<b>Unique</b>: stands out from what other competitors would say. <b>Practical</b>: doable in this role and budget. <b>Effective</b>: achieves what the business needs.'),
           ('Career competencies', '<b>Critical thinking</b>: reasons through the problem. <b>Communication</b>: clear, confident, organized. <b>Decision making</b>: commits to a choice and defends it.'),
           ('Overall impression', 'Professional presence, use of time and answers to your questions.')]
    pg.append(page(f"Judge's Instructions · {code}", 'How to score',
        f'<p>Score out of 100 points using the evaluation form. Judge the depth of application at each level, not the amount of content.{wt}</p>'
        '<table class="t"><tr><th>Level</th><th>What it looks like</th></tr>' + ''.join(f'<tr><td class="k" style="width:1.3in">{a}</td><td>{b}</td></tr>' for a, b in lv) + '</table>'
        '<h2>Categories</h2><table class="t"><tr><th>Category</th><th>Look for</th></tr>' + ''.join(f'<tr><td class="k" style="width:1.3in">{a}</td><td>{b}</td></tr>' for a, b in cat) + '</table>'
        '<h2>Moving a participant up a level</h2><ul><li><b>Novice → Developing:</b> they name and define the term.</li><li><b>Developing → Proficient:</b> they connect it to this company with specifics.</li>'
        '<li><b>Proficient → Exemplary:</b> they add a number, example, measure or next step no one else would.</li></ul>', fl, '', 3))
    if c['kind'] in ('P', 'PFL'):
        ps, ov, tot = '0-1-2-3 / 4-5-6-7 / 8-9-10-11 / 12', '0-1-2-3 / 4-5-6 / 7-8-9 / 10', 'Total (indicators 48 · solution 24 · competencies 18 · overall 10 = 100)'
    else:
        ps, ov, tot = '0-1-2-3 / 4-5-6 / 7-8-9 / 10', '0-1-2 / 3-4-5 / 6-7 / 8', 'Total (indicators 50 · solution 24 · competencies 18 · overall 8 = 100)'
    rows = [(f'{i+1}. {p}', ps) for i, p in enumerate(c['pis'])] + [(f'Solution: {x}', '0-1-2 / 3-4-5 / 6-7 / 8') for x in ('Unique', 'Practical', 'Effective')] + \
           [(f'Career competency: {x}', '0-1 / 2-3 / 4-5 / 6') for x in ('Critical Thinking', 'Communication', 'Decision Making')] + [("Overall impression and responses to the judge's questions", ov)]
    pg.append(page("Judge's Evaluation Form · Practice", f'{code} Evaluation',
        '<div class="g2">' + row('Participant' + ('s' if team else '')) + row('Judge') + row('Date') + '</div>'
        '<table class="t" style="margin-top:10px"><tr><th>Did the participant' + ('s' if team else '') + ':</th><th>Novice / Developing / Proficient / Exemplary</th><th>Points</th></tr>' +
        ''.join(f'<tr><td>{E(a)}</td><td class="c">{b}</td><td class="p"></td></tr>' for a, b in rows) + f'<tr><td colspan="3" style="text-align:right;font-weight:bold">{tot}</td></tr></table>'
        '<div class="g2" style="margin-top:14px"><div class="box"><span class="lab">One Strength</span>' + lines(4) + '</div><div class="box"><span class="lab">One Fix</span>' + lines(4) + '</div></div>', fl, '', 4))
    return ''.join(x.replace(f'Page {i+1}</span>', f'Page {i+1} of 4</span>') for i, x in enumerate(pg))

doc = lambda body: f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
def run(cases, outdir=B, only=()):
    jobs = []
    for c in cases:
        if only and c['code'] not in only: continue
        nm = c.get('file', c['code'])
        open(f'{B}/{nm}-student.html', 'w').write(doc(student(c))); jobs.append([f'{nm}-student.html', f'{nm}-practice-case.pdf'])
        if not c.get('student_only'):
            open(f'{B}/{nm}-judge.html', 'w').write(doc(judge(c))); jobs.append([f'{nm}-judge.html', f'{nm}-judge-packet.pdf'])
    json.dump(jobs, open(f'{B}/jobs.json', 'w'))
    print(len(jobs), 'html files')
if __name__ == '__main__':
    run(CASES, only=sys.argv[1:])
