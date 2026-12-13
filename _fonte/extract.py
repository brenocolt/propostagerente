import docx, json, re, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
PROP = os.path.join(HERE, '..', '..', 'Entrega Desafio PSGI 2026.2', 'Breno Colt - Desafio PSGI 2026.2.docx')
FULL = os.path.join(HERE, 'caderno_full.json')
H = re.compile(r'^(\d(?:\.\d){1,2})\. ?(.*)$')
d = docx.Document(PROP)
prop, order, cur, closing = {}, [], None, []
for p in d.paragraphs:
    t = p.text.strip()
    if not t or t.startswith('Aprofundamento da seção'): continue
    m = H.match(t)
    if m and len(t) < 90 and not t.endswith('.'):
        cur = m.group(1); prop[cur] = {'title': m.group(2).strip(), 'paras': []}; order.append(cur); continue
    if re.match(r'^\d\. ', t): cur = None; continue
    if t.startswith('Com estas propostas'): closing.append(t); cur = None; continue
    if cur is None: continue
    lead = ''
    if p.runs and p.runs[0].bold and p.runs[0].text.strip().endswith('.') and len(p.runs[0].text) < 60:
        lead = p.runs[0].text.strip(); t = t[len(p.runs[0].text):].strip()
    prop[cur]['paras'].append([lead, t])
D = json.load(open(FULL))
cad, mode, sec, sub = {}, 'body', None, None
for st, lead, t in D:
    if t == '3. ANEXOS:': mode = 'anx'; continue
    if t == '4. REFERÊNCIAS:': mode = 'ref'; continue
    if mode != 'body': continue
    if st == 'L1': sec = None; continue
    if t.startswith('Com estas propostas') or t.startswith('Meu objetivo') or t in ('Breno Colt', 'Candidato à Gerência de Inovação'): continue
    if st == 'L2':
        m = H.match(t); sec = m.group(1) if m and m.group(1).startswith('2.') else None
        if sec: cad[sec] = {'title': m.group(2).strip(), 'subs': [{'id': sec, 'title': '', 'blocks': []}]}; sub = cad[sec]['subs'][0]
        continue
    if not sec: continue
    if st == 'L3':
        m = H.match(t); sub = {'id': m.group(1), 'title': m.group(2).strip(), 'blocks': []}; cad[sec]['subs'].append(sub); continue
    if st == 'L4': sub['blocks'].append(['h', '', t]); continue
    sub['blocks'].append(['p', lead or '', t])
for s in cad.values():
    if not s['subs'][0]['blocks']: s['subs'].pop(0)
refs = [t for st, l, t in D if False]
json.dump({'prop': prop, 'order': order, 'cad': cad, 'closing': closing}, open(os.path.join(HERE, 'data.json'), 'w'), ensure_ascii=False, indent=0)
print(order)
for k, v in cad.items(): print(k, v['title'], [x['id'] for x in v['subs']], sum(len(b[2].split()) for x in v['subs'] for b in x['blocks']))
