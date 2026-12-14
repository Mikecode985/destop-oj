import io, json
pids = ['lqa04-p3','lqa10-e1','lqa13-e4','lqa15-p3','lqa16-p2','lqa17-p2','lqa18-e2','lqa18-p3','lqa20-p2','lqa21-p4','lqa28-j4-t5']
bank = json.load(io.open('data/problems.json', encoding='utf-8'))
P = {p['id']: p for p in bank['problems']}
for pid in pids:
    p = P[pid]
    s = (p.get('samples') or [{}])[0]
    p['tests'] = [{'in': s.get('in',''), 'out': s.get('out','')}]
json.dump(bank, io.open('data/problems.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('reset', len(pids))
