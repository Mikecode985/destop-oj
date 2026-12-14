# -*- coding: utf-8 -*-
"""用参考解跑每题的样例输入，比对题面样例输出（只跑样例，不做全量测试）。"""
import json, io, os, re, subprocess
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = os.path.join(ROOT, 'data', '_audit_bin')
norm = lambda s: re.sub(r'\s+', ' ', (s or '').replace('\r\n', '\n')).strip()

data = json.load(io.open(os.path.join(ROOT, 'data', 'problems.json'), encoding='utf-8'))
ps = data['problems']
rows = []

def run_one(p):
    exe = os.path.join(BIN, p['id'] + '.exe')
    if not os.path.exists(exe):
        return None
    out = []
    for i, s in enumerate(p.get('samples') or []):
        try:
            r = subprocess.run([exe], input=(s.get('in') or '').encode(), capture_output=True, timeout=4)
        except subprocess.TimeoutExpired:
            out.append({'sample': i, 'why': 'timeout'}); continue
        got = r.stdout.decode('utf-8', 'replace')
        if norm(got) != norm(s.get('out')):
            out.append({'sample': i, 'got': norm(got)[:120], 'want': norm(s.get('out'))[:120]})
    return (p['id'], p['label'], p['title'], out) if out else None

with ThreadPoolExecutor(max_workers=6) as ex:
    for res in ex.map(run_one, ps):
        if res: rows.append(res)

io.open(os.path.join(ROOT, 'data', 'sample_audit.txt'), 'w', encoding='utf-8').write(
    '\n'.join('%s | %s | %s\n  %s' % (r[0], r[1], r[2], r[3]) for r in rows))
print('problems with wrong samples:', len(rows))
for r in rows[:15]:
    print(r[0], '|', r[1], '|', r[2][:30], '|', r[3])
